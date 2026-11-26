"""Numerical falsification search for the two reference knots, in units of 1/64."""

from itertools import combinations

import numpy as np

SUPPORT = (0, 4, 5, 6, 7)
KNOTS = np.array([3, 9])
BOUNDS = np.array([42, 18])


def channel_on_units():
    """64 D^tensor3 on the Acin support's matrix units."""
    single = np.empty((2, 2, 2, 2))
    eye = np.eye(2)
    for i in range(2):
        for j in range(2):
            single[i, j] = 2 * np.outer(eye[i], eye[j]) + (i == j) * eye
    table = np.empty((5, 5, 8, 8))
    for i, a in enumerate(SUPPORT):
        for j, b in enumerate(SUPPORT):
            blocks = [single[(a >> k) & 1, (b >> k) & 1] for k in (2, 1, 0)]
            table[i, j] = np.kron(np.kron(blocks[0], blocks[1]), blocks[2])
    return table


def eigenvalues(weights, phase, table):
    amplitudes = np.sqrt(weights).astype(complex)
    amplitudes[:, 1] *= np.exp(1j * phase)
    density = amplitudes[:, :, None] * amplitudes[:, None, :].conj()
    return np.linalg.eigvalsh((density.reshape(-1, 25) @ table.reshape(25, 64)).reshape(-1, 8, 8))


def gaps(values):
    return np.maximum(values[:, :, None] - KNOTS, 0).sum(axis=1) - BOUNDS


def calibrate(table):
    product = [[1, 0, 0, 0, 0]]
    bell_with_spectator = np.array([
        [0, .5, 0, 0, .5], [.5, 0, .5, 0, 0], [.5, 0, 0, .5, 0],
    ])
    values = eigenvalues(np.vstack((product, bell_with_spectator)), np.zeros(4), table)
    np.testing.assert_allclose(values[0], [1, 3, 3, 3, 9, 9, 9, 27], atol=1e-12)
    np.testing.assert_allclose(values[1:], np.tile([3, 3, 3, 7, 9, 9, 9, 21], (3, 1)),
                               atol=1e-12)

    # Sweep each biseparable cut at arbitrary Schmidt weights.
    weights = np.linspace(0, .5, 513)
    for a, b in ((1, 4), (0, 2), (0, 3)):
        points = np.zeros((len(weights), 5))
        points[:, a], points[:, b] = weights, 1 - weights
        root = 4 * np.sqrt(1 - 3 * weights * (1 - weights))
        two_use = np.column_stack((5 + root, 5 - root, np.full((len(weights), 2), 3)))
        expected = np.sort(np.concatenate((two_use, 3 * two_use), axis=1), axis=1)
        np.testing.assert_allclose(eigenvalues(points, np.zeros(len(weights)), table),
                                   expected, atol=1e-12)
    print("Product calibration gaps:", gaps(values[:1])[0])
    print("Bell x pure calibration gaps:", gaps(values[1:])[0])


def search(table):
    rng = np.random.default_rng(20261126)
    count = 0
    maximum = np.full((2, 2), -np.inf)
    for size in range(1, 6):
        for face in combinations(range(5), size):
            for concentration in (.15, 1., 4.):
                count_per_batch = 2048
                weights = np.zeros((count_per_batch, 5))
                weights[:, face] = rng.dirichlet([concentration] * size, count_per_batch)
                phases = rng.uniform(0, np.pi, count_per_batch)
                phases[::8], phases[1::8] = 0, np.pi
                values = eigenvalues(weights, phases, table)
                gap = gaps(values)
                count += count_per_batch
                group = int(size == 5)
                maximum[group] = np.maximum(maximum[group], gap.max(axis=0))
    print(f"Sampled {count} points across all 31 nonempty support faces.")
    print("Maximum gaps on proper faces:", maximum[0])
    print("Maximum gaps on full support:", maximum[1])
    assert maximum.max() < 1e-10


if __name__ == "__main__":
    units = channel_on_units()
    calibrate(units)
    search(units)
