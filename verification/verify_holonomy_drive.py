from math import pi, sqrt

import numpy as np
from scipy.linalg import expm
from scipy.optimize import brentq


def directed_coefficient(signs, peak):
    """Ordered dwell coefficient on a directed path, without hop phases."""
    size = len(signs[0])
    shift = np.diag(np.ones(size - 1), -1)
    product = np.eye(size, dtype=complex)
    for row in signs:
        generator = shift - 1j * peak * np.diag(row)
        product = expm(generator / len(signs)) @ product
    return product[-1, 0]


def hopping_matrix(axis_dot):
    """Site order is s, L, R, v, left spare, right spare."""
    identity = np.eye(2)
    pauli_z = np.diag([1, -1])
    pauli_x = np.array([[0, 1], [1, 0]])
    alpha, beta = 0.81, 1.19
    a = np.cos(alpha) * identity + 1j * np.sin(alpha) * pauli_z
    b_axis = axis_dot * pauli_z + sqrt(1 - axis_dot**2) * pauli_x
    b = np.cos(beta) * identity + 1j * np.sin(beta) * b_axis
    hopping = np.zeros((12, 12), dtype=complex)
    for source, target, transport in [
        (0, 1, identity), (1, 2, identity), (2, 3, identity),
        (0, 4, identity), (4, 1, a), (2, 5, b), (5, 3, identity),
    ]:
        source_block = slice(2 * source, 2 * source + 2)
        target_block = slice(2 * target, 2 * target + 2)
        hopping[target_block, source_block] = transport
        hopping[source_block, target_block] = transport.conj().T
    q = np.cos(alpha) * np.cos(beta) + axis_dot * np.sin(alpha) * np.sin(beta)
    return hopping, a, b, q


def target_block(propagator):
    return propagator[6:8, 0:2]


def driven_walk(hopping, duration, intervals):
    product = np.eye(12, dtype=complex)
    for fraction, normalized_drive in intervals:
        diagonal = np.diag(np.repeat(normalized_drive, 2))
        product = expm(-1j * fraction * (duration * hopping + diagonal)) @ product
    return product


def main():
    midpoint = np.diag(np.repeat([1, 1, -1, -1, 1, -1], 2))
    sitewise = np.array([
        [-1, 1, 1, 1, 1, -1],
        [-1, -1, 1, 1, 1, -1],
        [-1, -1, -1, 1, 1, -1],
    ])
    direct = sitewise[:, :4]
    left_detour = sitewise[:, [0, 4, 1, 2, 3]]
    right_detour = sitewise[:, [0, 1, 2, 5, 3]]
    for peak in (0.2, 1.5, pi, 4.1):
        assert abs(directed_coefficient(direct, peak) - np.sin(peak) / (6 * peak)) < 1e-14

    c = directed_coefficient(left_detour, pi)
    exact_c = (
        243 + 108 * sqrt(3) * pi + 198 * pi**2
        + 1j * (-32 * pi**3 - 81 * sqrt(3) + 18 * sqrt(3) * pi**2 + 108 * pi)
    ) / (2592 * pi**4)
    assert abs(c - exact_c) < 1e-14
    assert abs(directed_coefficient(right_detour, pi) - c.conjugate()) < 1e-14
    assert (c**2).real > 0

    common = brentq(lambda m: 2 * m**3 - 3 * pi * m**2 + pi**3 - 6 * pi, pi, 1.5 * pi)
    ramp_fraction = pi / common
    rest = np.zeros(6)
    ramp = common * np.array([-1, -1, 1, 1, -1, 1])
    common_intervals = [
        ((1 - ramp_fraction) / 2, rest),
        (ramp_fraction, ramp),
        ((1 - ramp_fraction) / 2, rest),
    ]
    duration = 0.003
    common_clicks = []
    for axis_dot in (0.0, 0.7):
        hopping, a, b, q = hopping_matrix(axis_dot)
        half = expm(-1j * duration / 2 * hopping)
        midpoint_block = -target_block(half @ midpoint @ half) / duration**4
        assert np.linalg.norm(midpoint_block - (b - a) / 64) < 1e-4
        assert abs(np.linalg.norm(midpoint_block)**2 / 2 - (1 - q) / 2048) < 5e-6

        drive_intervals = [(1 / 3, pi * row) for row in sitewise]
        sitewise_block = target_block(driven_walk(hopping, duration, drive_intervals)) / duration**4
        assert np.linalg.norm(sitewise_block - (c * a + c.conjugate() * b)) < 1e-4

        common_block = target_block(driven_walk(hopping, duration, common_intervals)) / duration**4
        common_clicks.append(np.linalg.norm(common_block)**2 / 2)
    assert abs(common_clicks[0] - common_clicks[1]) > 1e-5
    print(f"Common peak threshold {common:.14f}")
    print(f"Sitewise left quartic coefficient {c}")
    print("Checked midpoint, common and independent-site controls with the full walk.")


if __name__ == "__main__":
    main()
