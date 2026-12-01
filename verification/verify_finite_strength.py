#!/usr/bin/env python3
"""Check the three bounded-diagonal-drive examples by finite matrices."""

from math import factorial, sin

import numpy as np
from scipy.linalg import expm


def amplitudes(matrix, source, target, degree):
    """Taylor coefficients of a single transition amplitude."""
    vector = np.eye(matrix.shape[0], dtype=complex)[:, source]
    result = [vector[target]]
    for order in range(1, degree + 1):
        vector = (-1j / order) * (matrix @ vector)
        result.append(vector[target])
    return np.asarray(result)


def probabilities(matrix, source, target, degree):
    series = amplitudes(matrix, source, target, degree)
    return np.convolve(series, series.conjugate()).real[: degree + 1]


def set_hop(matrix, start, end, value=1):
    matrix[end, start] = value
    matrix[start, end] = np.conjugate(value)


def verify_port(matrix, drive, source, target, background_power, contrast_power,
                background_coefficients, contrast_coefficient):
    hypotheses = (matrix + drive, -matrix.conjugate() + drive)
    expansions = [probabilities(h, source, target, contrast_power) for h in hypotheses]
    for expansion, coefficient in zip(expansions, background_coefficients):
        np.testing.assert_allclose(expansion[:background_power], 0, atol=1e-13)
        np.testing.assert_allclose(expansion[background_power], coefficient, atol=1e-13)

    contrast = expansions[0] - expansions[1]
    np.testing.assert_allclose(contrast[:contrast_power], 0, atol=1e-13)
    np.testing.assert_allclose(contrast[contrast_power], contrast_coefficient, atol=1e-13)

    size = matrix.shape[0]
    for time in (0.16, 0.10, 0.06):
        click = np.array([abs(expm(-1j * time * h)[target, source]) ** 2 for h in hypotheses])
        expected_click = np.asarray(background_coefficients) * time ** background_power
        np.testing.assert_allclose(click, expected_click, rtol=0.13, atol=0)
        for eta in (0, time ** background_power, 0.05, 0.99):
            observed = (1 - eta) * click + eta / size
            expected = (1 - eta) * expected_click + eta / size
            denominator = np.sum(np.sqrt(observed)) ** 2
            expected_denominator = np.sum(np.sqrt(expected)) ** 2
            contrast_value = (1 - eta) * (click[0] - click[1])
            expected_contrast = (1 - eta) * contrast_coefficient * time ** contrast_power
            contribution = contrast_value ** 2 / denominator
            expected_contribution = expected_contrast ** 2 / expected_denominator
            np.testing.assert_allclose(contribution, expected_contribution, rtol=0.17, atol=0)


def verify_ring(half_length):
    size = 2 * half_length
    phase = 0.73
    strength = 0.4
    matrix = np.zeros((size, size), dtype=complex)
    for vertex in range(size - 1):
        set_hop(matrix, vertex, vertex + 1)
    set_hop(matrix, size - 1, 0, np.exp(1j * phase))
    drive = np.zeros_like(matrix)
    drive[1, 1] = strength
    background = abs(1 + np.exp(-1j * phase)) ** 2 / factorial(half_length) ** 2
    contrast = 4 * strength * sin(phase) / (factorial(half_length) * factorial(half_length + 1))
    verify_port(matrix, drive, 0, half_length, size, size + 1,
                (background, background), contrast)


def verify_fourier_graph(order):
    root = np.exp(2j * np.pi / order)
    size = 2 * order
    matrix = np.zeros((size, size), dtype=complex)
    for j in range(order):
        for k in range(order):
            set_hop(matrix, order + k, j, root ** (j * k))
    np.testing.assert_allclose(matrix @ matrix, order * np.eye(size), atol=1e-13)

    strength = 0.4
    drive = np.zeros_like(matrix)
    drive[order + 1, order + 1] = strength
    drive[order + 2, order + 2] = 2 * strength
    background = strength ** 2 * abs(root + 2 * root ** 2) ** 2 / 36
    contrast = root.imag * strength ** 3 / 18
    verify_port(matrix, drive, 0, 1, 6, 7, (background, background), contrast)

    for source in range(size):
        for target in range(size):
            first = probabilities(matrix + drive, source, target, 6)
            second = probabilities(-matrix.conjugate() + drive, source, target, 6)
            np.testing.assert_allclose(first, second, atol=1e-13)


def verify_theta_graph():
    matrix = np.zeros((6, 6), dtype=complex)
    for start, end, value in ((0, 2, 1), (2, 1, 1), (0, 3, 1), (3, 1, -1),
                              (0, 4, 1), (4, 5, 1), (5, 1, 1)):
        set_hop(matrix, start, end, value)
    assert (matrix @ matrix)[1, 0] == 0
    strength = 0.4
    drive = np.diag([0, 0, strength, 0, 0, 0])
    backgrounds = ((1 + strength) ** 2 / 36, (1 - strength) ** 2 / 36)
    verify_port(matrix, drive, 0, 1, 6, 6, backgrounds, strength / 9)


if __name__ == "__main__":
    for half_length in (2, 3, 4):
        verify_ring(half_length)
    for order in (3, 4, 5):
        verify_fourier_graph(order)
    verify_theta_graph()
    print("Bounded-drive ring, Fourier graph and theta graph checks passed.")
