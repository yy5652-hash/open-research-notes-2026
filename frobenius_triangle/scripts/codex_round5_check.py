"""Exact witness checks and deterministic tests of the Round 5 Gram model."""

from fractions import Fraction as F

import numpy as np


ALPHA = 3 * np.sqrt(2) / 4


def exact_checks():
    weights = (F(1), F(4), F(1))
    scales = (F(5, 3), F(1), F(3, 5))
    a = sum(s * s for s in weights)
    left = sum((s * h) ** 2 for s, h in zip(weights, scales))
    right = sum((s / h) ** 2 for s, h in zip(weights, scales))
    assert left == right
    z = weights[0] * weights[1] + weights[1] * weights[2]
    x = sum(weights[i] * weights[i - 1] * scales[i] / scales[i - 1]
            for i in (1, 2))
    partial = (a + z) / (left + x)
    assert partial == F(2925, 2693) and partial ** 2 > F(9, 8)
    closed = (a + z + 1) / (left + x + scales[0] / scales[2])
    assert closed ** 2 < F(9, 8)

    d = (F(1), F(1), F(6, 5))
    u = tuple(d[i] ** 2 + d[(i + 1) % 3] ** 2 - d[(i - 1) % 3] ** 2
              for i in range(3))
    p = tuple(u[i] / d[i] for i in range(3))
    q = tuple(2 * d[i] - p[i] for i in range(3))
    assert all(v > 0 for v in p + q)
    assert all(d[i] * p[i] == d[(i + 1) % 3] * q[(i + 1) % 3] for i in range(3))
    edge_sq = tuple(p[i] * q[(i + 1) % 3] for i in range(3))
    assert edge_sq == (F(196, 625), F(216, 125), F(216, 125))
    assert 4 * min(edge_sq) < max(edge_sq)
    assert d[2] > F(9, 8) and F(9, 8) ** 2 > F(9, 8)
    print(f'exact: contraction ratio squared {partial}, closed cycle {closed}')


def complex_normal(rng, n):
    return rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))


def gram_quantities(gram, scales, overlap):
    squared = np.abs(gram) ** 2
    transfer = np.abs(overlap) ** 2
    products = scales[:, None] * scales[None, :]
    ratios = scales[:, None] / scales[None, :]
    a = squared.sum()
    z = transfer.sum()
    left = (squared * products).sum()
    right = (squared / products).sum()
    x = (transfer * ratios).sum()
    return a, z, left, right, x


def verify_case(factor, scales, polar, star=False, threshold=True):
    # factor can replace the positive square root: its other polar factor
    # rotates the unitary.  Construct the actual total and both margins.
    gram = factor.conj().T @ factor
    positive, basis = np.linalg.eigh(gram)
    root = (basis * np.sqrt(positive)) @ basis.conj().T
    overlap = root @ polar.conj().T @ root
    a, z, left, right, x = gram_quantities(gram, scales, overlap)
    q = gram.diagonal().real
    balance = (q / scales).sum() / (q * scales).sum()
    balanced_scales = scales * np.sqrt(balance)
    c = (root * balanced_scales) @ root
    e = (root / balanced_scales) @ root
    p = polar @ c @ polar.conj().T
    total = polar @ gram
    u, singular, vh = np.linalg.svd(total, full_matrices=False)
    svd_modulus = ((u * singular) @ u.conj().T
                   + (vh.conj().T * singular) @ vh) / 2
    quotient_sq = 2 * (a + z) / (balance * left + right / balance + 2 * x)
    assert np.allclose(p, total @ np.linalg.solve(e, total.conj().T), rtol=2e-6, atol=1e-7)
    assert np.isclose(np.trace(p), np.trace(e), rtol=1e-10)
    assert np.isclose(quotient_sq, np.linalg.norm(svd_modulus) ** 2
                      / np.linalg.norm((p + e) / 2) ** 2, rtol=1e-10)

    relaxed = (a + z) / (np.sqrt(left * right) + x)
    if threshold:
        assert relaxed <= ALPHA + 2e-11
    if star:
        ratios = scales[:, None] / scales[None, :]
        active = np.maximum(1 - ALPHA * ratios, 0)
        products = scales[:, None] * scales[None, :]
        t = np.sqrt(right / left)
        costs = ALPHA * (t * products + 1 / (t * products)) / 2 - 1
        assert (active * np.abs(overlap) ** 2).sum() <= (
            costs * np.abs(gram) ** 2).sum() + 1e-8
    return relaxed, quotient_sq


def matrix_checks():
    rng = np.random.default_rng(90713)
    sizes = (2, 3, 4, 5, 6)
    for i in range(250):
        n = sizes[i % len(sizes)]
        factor = complex_normal(rng, n) + 2 * np.eye(n)
        polar = np.linalg.qr(complex_normal(rng, n))[0]
        if i % 5 == 0:
            # Singleton endpoint, with a cluster of nonidentical low scales.
            scales = np.exp(np.r_[rng.uniform(0.2, 2), rng.uniform(0, 0.03, n - 1)])
            if i % 2:
                scales = 1 / scales
        else:
            split = rng.integers(1, n)
            scales = np.r_[np.full(split, np.exp(rng.uniform(0.1, 2))), np.ones(n - split)]
        verify_case(factor, scales, polar, star=True)
    for _ in range(120):
        polar = np.linalg.qr(complex_normal(rng, 3))[0]
        factor = np.diag(np.exp(rng.uniform(-1.5, 1.5, 3)))
        verify_case(factor, np.exp(rng.uniform(-1.5, 1.5, 3)), polar)

    # Search only the remaining two-adjacent-gap region.  Half the draws
    # probe neighborhoods of the rank-two equality chain with three nonzero
    # singular values.  The other half sample general complex Gram factors.
    cycle = np.roll(np.eye(3), 1, axis=0)
    maximum = np.zeros(2)
    identity = np.eye(3)
    for i in range(2400):
        if i % 2 == 0:
            epsilon = 10 ** rng.uniform(-4, -0.3)
            noise = epsilon * complex_normal(rng, 3)
            skew = noise - noise.conj().T
            polar = cycle.T @ np.linalg.solve(identity - skew, identity + skew)
            factor = np.diag([1., 1., np.sqrt(epsilon)]) @ (identity + noise)
            gaps = np.maximum(np.log(ALPHA) + 1e-5,
                              np.log(2) / 4 + epsilon * rng.standard_normal(2))
        else:
            polar = np.linalg.qr(complex_normal(rng, 3))[0]
            factor = complex_normal(rng, 3) @ np.diag(np.exp(rng.uniform(-1, 1, 3)))
            gaps = np.log(ALPHA) + rng.uniform(0, 2, 2)
        scales = np.exp([gaps[0], -gaps[1], 0])
        best = verify_case(factor, scales, polar, threshold=False)
        maximum = np.maximum(maximum, best)
    print('matrix checks: 250 star or two-scale and 120 commuting cases')
    print('search: 2400 complex samples in the two-gap region, maximum squared')
    print(f'  unbalanced {maximum[0]:.15f}, balanced {maximum[1]:.15f}; target {ALPHA:.15f}')


if __name__ == '__main__':
    exact_checks()
    matrix_checks()
