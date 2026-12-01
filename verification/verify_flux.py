"""Finite checks of phase tagging, short-time readout, and the RP² example."""

from collections import deque
from itertools import combinations, product

import numpy as np
from scipy.linalg import expm
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form


FACETS = tuple(tuple(map(int, s)) for s in (
    "123", "124", "135", "146", "156", "236", "245", "256", "345", "346",
))
NEGATIVE_EDGES = {(2, 5), (2, 6), (3, 4), (3, 6), (4, 5)}


def site_probabilities(step, first, second, masks, phase_count=5):
    """Keep the entire site distribution for each equally likely mask."""
    initial = np.eye(len(step), dtype=complex)[:, first[0]]
    states = np.broadcast_to(initial, (len(masks), len(step))).copy()
    for index, (a, b) in enumerate(zip(first[1:-1], second[1:-1])):
        states = states @ step.T
        phase = np.exp(2j * np.pi * masks[:, index] / phase_count)
        states[:, a] *= phase
        states[:, b] *= phase.conj()
    return np.abs(states @ step.T) ** 2


def phase_schedule(step, first, second, phase_count=5):
    masks = np.array(list(product(range(phase_count), repeat=len(first) - 2)))
    probabilities = site_probabilities(step, first, second, masks, phase_count)
    weights = np.exp(-4j * np.pi * masks.sum(axis=1) / phase_count)
    return probabilities, weights


def path_amplitude(step, path):
    return np.prod([step[v, u] for u, v in zip(path, path[1:])])


def projected_score(probabilities, weights, target, eta=0.0):
    reported = (1 - eta) * probabilities[:, target] + eta / probabilities.shape[1]
    return np.mean(reported * weights)


def verify_extra_paths():
    # The three two-hop arms all contribute at the same leading order. The
    # direct edge, a longer detour, and onsite terms add further contributions.
    h = np.diag([0.2, -0.3, 0.1, 0.4, 0.6, -0.2]).astype(complex)
    for u, v, amplitude in (
        (0, 1, 1.2 + 0.3j), (1, 3, 0.8 - 0.1j),
        (0, 2, 0.7 - 0.4j), (2, 3, 1.1 + 0.6j),
        (0, 4, 0.8j), (4, 3, 1.3 - 0.2j), (0, 3, 0.45 + 0.2j),
        (2, 5, 0.6j), (5, 3, 0.5),
    ):
        h[v, u], h[u, v] = amplitude, amplitude.conjugate()
    a, b, competing = (0, 1, 3), (0, 2, 3), (0, 4, 3)
    step = expm(-0.34j * h)
    expected = path_amplitude(step, a) * path_amplitude(step, b).conjugate()
    assert abs(path_amplitude(step, competing)) > 0.02
    assert abs(expected.imag) > 1e-3
    probabilities, weights = phase_schedule(step, a, b)
    np.testing.assert_allclose(probabilities.sum(axis=1), 1, atol=2e-14)
    for eta in (0.0, 0.13, 0.83, 1.0):
        np.testing.assert_allclose(projected_score(probabilities, weights, 3, eta),
                                   (1 - eta) * expected, atol=2e-15)
    # Four phases alias harmonics +2 and -2; this would discard the imaginary
    # part of the tagged coefficient in this example.
    probabilities, weights = phase_schedule(step, a, b, phase_count=4)
    np.testing.assert_allclose(projected_score(probabilities, weights, 3),
                               expected + expected.conjugate(), atol=2e-15)
    print("Fourier tagging: three competing arms, extra paths, and detector noise verified")


def projective_plane_graph():
    faces = sorted({face for facet in FACETS for size in (1, 2, 3)
                    for face in combinations(facet, size)})
    adjacency = np.zeros((len(faces), len(faces)), dtype=int)
    signed = np.zeros_like(adjacency)
    for u, v in combinations(range(len(faces)), 2):
        left, right = faces[u], faces[v]
        if set(left) < set(right) or set(right) < set(left):
            label = tuple(sorted((left[0], right[0]))) in NEGATIVE_EDGES
            adjacency[u, v] = adjacency[v, u] = 1
            signed[u, v] = signed[v, u] = -1 if label else 1
    return faces, adjacency, signed


def triangle_cycle_coordinates(adjacency):
    edges = [(u, v) for u, v in combinations(range(len(adjacency)), 2)
             if adjacency[u, v]]
    edge_set = set(edges)
    components = [{u} for u in range(len(adjacency))]
    chords = []
    for u, v in edges:
        left = next(group for group in components if u in group)
        right = next(group for group in components if v in group)
        if left is right:
            chords.append((u, v))
        else:
            components.remove(left)
            components.remove(right)
            components.append(left | right)
    assert len(components) == 1
    triangles = [(u, v, w) for u, v, w in combinations(range(len(adjacency)), 3)
                 if {(u, v), (v, w), (u, w)} <= edge_set]
    boundaries = [{(u, v): 1, (v, w): 1, (u, w): -1} for u, v, w in triangles]
    return chords, triangles, Matrix([[boundary.get(edge, 0) for boundary in boundaries]
                                      for edge in chords])


def shortest_negative_walk(signed, source):
    # Breadth-first search in the two-sheet cover of the signed graph.
    queue = deque([(source, 1, 0)])
    visited = {(source, 1)}
    while queue:
        u, sign, length = queue.popleft()
        if u == source and sign == -1:
            return length
        for v in np.flatnonzero(signed[u]):
            next_state = (v, sign * signed[u, v])
            if next_state not in visited:
                visited.add(next_state)
                queue.append((*next_state, length + 1))
    raise AssertionError("The signed graph has no negative closed walk")


def verify_projective_plane():
    faces, adjacency, signed = projective_plane_graph()
    assert len(faces) == 31
    assert adjacency.sum() == 2 * 90
    chords, triangles, boundaries = triangle_cycle_coordinates(adjacency)
    assert len(chords) == len(triangles) == 60
    assert all(signed[u, v] * signed[v, w] * signed[w, u] == 1
               for u, v, w in triangles)
    smith = smith_normal_form(boundaries, domain=ZZ)
    assert [abs(smith[i, i]) for i in range(60)] == [1] * 59 + [2]
    assert min(shortest_negative_walk(signed, u) for u in range(len(faces))) == 6

    loop = [faces.index(face) for face in ((1,), (1, 2), (2,), (2, 5),
                                          (5,), (1, 5), (1,))]
    assert np.prod([signed[u, v] for u, v in zip(loop, loop[1:])]) == -1
    a, b = loop[:4], loop[:2:-1]
    time = 0.035
    scores = []
    for h in (adjacency, signed):
        step = expm(-1j * h * time / 3)
        probabilities, weights = phase_schedule(step, a, b)
        scores.append(projected_score(probabilities, weights, a[-1]))
    np.testing.assert_allclose((scores[0] - scores[1]) / time**6, 2 / 3**6, rtol=0.003)
    print("Projective plane: Smith invariants 1 (59 times), 2; first negative loop has length 6")


def flux_ring(length, flux):
    h = np.zeros((length, length), dtype=complex)
    for u in range(length - 1):
        h[u, u + 1] = h[u + 1, u] = 1
    h[-1, 0], h[0, -1] = np.exp(1j * flux), np.exp(-1j * flux)
    return h


def ring_test_pair(length, time):
    middle = length // 2
    first = tuple(range(middle + 1))
    second = (0, *range(length - 1, middle - 1, -1))
    first += (middle,) * (len(second) - len(first))
    h = flux_ring(length, 0.7)
    steps = len(second) - 1
    left, weights = phase_schedule(expm(-1j * h * time / steps), first, second)
    right, _ = phase_schedule(expm(-1j * h.conj() * time / steps), first, second)
    return left, right, weights, middle, steps


def squared_hellinger(p, q, eta):
    """Twice the squared Hellinger distance, averaged over observed masks."""
    floor = eta / p.shape[1]
    denominator = np.sqrt((1 - eta) * p + floor) + np.sqrt((1 - eta) * q + floor)
    difference = np.divide((1 - eta) * (p - q), denominator,
                           out=np.zeros_like(denominator), where=denominator != 0)
    return np.mean(np.sum(difference**2, axis=1))


def verify_short_time_scaling():
    times = np.array([0.12, 0.08, 0.055, 0.037, 0.025])
    for length in (3, 4, 5, 6):
        short = length // 2
        clean_exponent = 2 * ((length + 1) // 2)
        detector_laws = (
            ("ideal", lambda t: 0.0, clean_exponent),
            ("fixed floor", lambda t: 0.2, 2 * length),
            ("moving floor (eta=t)", lambda t: t, 2 * length - 1),
            ("crossover", lambda t: t**(2 * short), clean_exponent),
            ("floor below crossover", lambda t: t**8, clean_exponent),
        )
        distances = {name: [] for name, _, _ in detector_laws}
        for time in times:
            p, q, weights, target, steps = ring_test_pair(length, time)
            for name, detector, _ in detector_laws:
                eta = detector(time)
                distances[name].append(squared_hellinger(p, q, eta) / (1 - eta)**2)
            if time == times[-1]:
                eta = 0.2
                gap = (1 - eta) * np.mean((p[:, target] - q[:, target]) * weights)
                expected = (-2j * np.sin(0.7) * (1j ** (steps - short))
                            * (1 - eta) / steps**length)
                np.testing.assert_allclose(gap / time**length, expected, rtol=0.006)
        for name, _, expected in detector_laws:
            values = distances[name]
            slope = np.polyfit(np.log(times[-3:]), np.log(values[-3:]), 1)[0]
            assert abs(slope - expected) < 0.16, (length, name, slope, expected)
            print(f"Ring L={length}: {name:31s} normalized Hellinger-squared slope {slope:.3f}"
                  f" (expected {expected})")


def main():
    verify_extra_paths()
    verify_projective_plane()
    verify_short_time_scaling()


if __name__ == "__main__":
    main()
