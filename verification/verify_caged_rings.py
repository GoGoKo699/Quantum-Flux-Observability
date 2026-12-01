"""Finite checks for the diamond-ring kick-depth theorem. Requires NumPy."""

from itertools import pairwise, product

import numpy as np


def hamiltonian(ring_size, flux):
    matrix = np.zeros((3 * ring_size, 3 * ring_size), dtype=complex)
    for j in range(ring_size):
        port = j
        next_port = (j + 1) % ring_size
        upper_arm = ring_size + j
        lower_arm = 2 * ring_size + j
        link_phase = np.exp(1j * flux) if j == 0 else 1
        edges = (
            (port, upper_arm, 1),
            (port, lower_arm, 1),
            (upper_arm, next_port, link_phase),
            (lower_arm, next_port, -link_phase),
        )
        for source, target, weight in edges:
            matrix[target, source] = weight
            matrix[source, target] = np.conjugate(weight)
    return matrix


def free_evolution(spectrum, duration):
    eigenvalues, eigenvectors = spectrum
    phases = np.exp(-1j * duration * eigenvalues)
    return (eigenvectors * phases) @ eigenvectors.conj().T


def cage_basis(ring_size, flux):
    basis = np.eye(3 * ring_size, dtype=complex)
    for j in range(ring_size):
        upper_arm = ring_size + j
        lower_arm = 2 * ring_size + j
        basis[[upper_arm, lower_arm], upper_arm] = 1 / np.sqrt(2)
        right_phase = np.exp(-1j * flux) if j == 0 else 1
        basis[[upper_arm, lower_arm], lower_arm] = (
            right_phase / np.sqrt(2),
            -right_phase / np.sqrt(2),
        )
    return basis


def check_cage_rephasing(ring_size, flux):
    basis = cage_basis(ring_size, flux)
    base = np.zeros((3 * ring_size, 3 * ring_size))
    for j in range(ring_size):
        for arm in (ring_size + j, 2 * ring_size + (j - 1) % ring_size):
            base[j, arm] = base[arm, j] = np.sqrt(2)
    actual = basis.conj().T @ hamiltonian(ring_size, flux) @ basis
    np.testing.assert_allclose(actual, base, atol=2e-15)


def population_matrix(spectrum, durations, masks):
    unitary = free_evolution(spectrum, durations[0])
    for duration, mask in zip(durations[1:], masks, strict=True):
        unitary = free_evolution(spectrum, duration) @ (mask[:, None] * unitary)
    return abs(unitary) ** 2


def check_subthreshold(ring_size, spectra, random):
    threshold = (ring_size - 1) // 2
    largest_gap = 0.0
    for _ in range(24):
        durations = random.uniform(0, 6, threshold)
        mask_angles = random.uniform(0, 2 * np.pi, (threshold - 1, 3 * ring_size))
        masks = np.exp(1j * mask_angles)
        first, second = (population_matrix(spectrum, durations, masks) for spectrum in spectra)
        largest_gap = max(largest_gap, float(np.max(abs(first - second))))
    assert largest_gap < 2e-13, (ring_size, largest_gap)
    return largest_gap


def split_paths(ring_size):
    middle = ring_size // 2
    source = 0 if ring_size % 2 else ring_size
    target = ring_size + middle
    first_start = 0 if ring_size % 2 else 1
    first = [source, *(ring_size + j for j in range(first_start, middle)), target]
    second = [source, *(ring_size + j for j in range(ring_size - 1, middle, -1)), target]
    return first, second


def selected_coefficient(unitary, paths):
    first, second = (
        np.prod([unitary[target, source] for source, target in pairwise(path)])
        for path in paths
    )
    return first * second.conjugate()


def measured_coefficient(unitary, paths):
    first, second = paths
    alphabet = np.exp(2j * np.pi * np.arange(5) / 5)
    mode_sum = 0j
    cuts = len(first) - 2
    for phases in product(alphabet, repeat=cuts):
        state = unitary[:, first[0]].copy()
        for positive, negative, phase in zip(first[1:-1], second[1:-1], phases, strict=True):
            state[positive] *= phase
            state[negative] *= phase.conjugate()
            state = unitary @ state
        character = np.prod(phases).conjugate() ** 2
        mode_sum += character * abs(state[first[-1]]) ** 2
    return mode_sum / 5**cuts


def check_threshold(ring_size, fluxes, spectra):
    paths = split_paths(ring_size)
    intervals = len(paths[0]) - 1
    assert intervals == 1 + (ring_size - 1) // 2
    for spectrum in spectra:
        unitary = free_evolution(spectrum, 0.8 / intervals)
        actual = measured_coefficient(unitary, paths)
        expected = selected_coefficient(unitary, paths)
        np.testing.assert_allclose(actual, expected, rtol=3e-5, atol=0)

    total_time = 0.05
    duration = total_time / intervals
    coefficients = [
        selected_coefficient(free_evolution(spectrum, duration), paths)
        for spectrum in spectra
    ]
    normalized_gap = (coefficients[0] - coefficients[1]) / duration ** (2 * ring_size)
    predicted_gap = (np.exp(1j * fluxes[0]) - np.exp(1j * fluxes[1])) / (
        2 ** (2 * (ring_size // 2))
    )
    np.testing.assert_allclose(normalized_gap, predicted_gap, rtol=0.01, atol=0)
    return abs(normalized_gap - predicted_gap) / abs(predicted_gap)


def main():
    random = np.random.default_rng(1905)
    fluxes = (0.4, 1.5)
    for ring_size in range(3, 10):
        for flux in fluxes:
            check_cage_rephasing(ring_size, flux)
        spectra = [np.linalg.eigh(hamiltonian(ring_size, flux)) for flux in fluxes]
        subthreshold_gap = check_subthreshold(ring_size, spectra, random)
        leading_error = check_threshold(ring_size, fluxes, spectra)
        print(
            f"r={ring_size}  minimum layers={(ring_size - 1) // 2}  "
            f"subthreshold population gap={subthreshold_gap:.2e}  "
            f"leading coefficient relative error={leading_error:.2e}"
        )


if __name__ == "__main__":
    main()
