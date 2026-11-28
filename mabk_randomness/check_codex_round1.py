"""Numerical falsification and an exact four-party cross-check."""

from cmath import exp
from itertools import product
from math import comb, cos, pi, sin, sqrt
from random import Random


def published_angle(n):
    k = {2: n / 4 + 0.5, 4: n / 4, 6: 3 * n / 4 + 0.5, 0: 3 * n / 4 + 1}
    return 2 * pi * k[n % 8] / (n + 1)


def coefficient(n, k):
    return 2 ** (-n // 2) * (1 if (n // 2 - k) % 4 in (0, 1) else -1)


def polynomial(n, z):
    return sum(coefficient(n, k) * comb(n, k) * z**k for k in range(n + 1))


def numerical_checks():
    rng = Random(1930)
    phases = [pi * k / 2048 for k in range(-2048, 2049)]
    for n in range(2, 34, 2):
        contact = polynomial(n, exp(1j * published_angle(n)))
        q = 2 ** ((n - 1) / 2)
        s, m = contact.real, contact.imag
        assert m > 0
        for phase in phases:
            assert abs(polynomial(n, exp(1j * phase)) - s) <= m + 1e-11 * q
        if n <= 10:
            terms = [(bits, coefficient(n, sum(bits))) for bits in product((0, 1), repeat=n)]
            for _ in range(256):
                local_phases = [rng.uniform(-pi, pi) for _ in range(n)]
                value = sum(
                    c * exp(1j * sum(x * phi for x, phi in zip(bits, local_phases)))
                    for bits, c in terms
                )
                assert abs(value - s) <= m + 1e-11 * q

    for n in [*range(4, 66, 2), 100, 512, 1024]:
        length = n + 1
        a, b = pi / (4 * length), 2 / length
        epsilon = 1 if n % 4 == 2 else -1
        s = cos(a)**n * sin(a) - epsilon * sin(a)**n * cos(a)
        m = cos(a)**(n + 1) + epsilon * sin(a)**(n + 1)
        assert 0 < s * length / sqrt(2) < 3 / 5
        assert m - s >= 1 - 142 / (125 * length)
        assert cos(b)**n + sin(b)**n <= 1 - 152 / (125 * length)
        for u in [b * k / 512 for k in range(513)]:
            h_prime = (
                cos(u)**(n - 1) * (1 - length * sin(u)**2)
                - epsilon * sin(u)**(n - 1) * (length * cos(u)**2 - 1)
            )
            assert h_prime > 0 and (u > a or h_prime >= 17 / 25)
        for u in phases:
            u /= 4
            value = exp(1j * (pi / 4 + n * u)) * (cos(u)**n + 1j * epsilon * sin(u)**n)
            assert abs(value - s) <= m + 1e-13


def add(left, right):
    a, b = left
    c, d = right
    return a + c, b + d


def multiply(left, right):
    a, b = left
    c, d = right
    return a * c + 5 * b * d, a * d + b * c


def polynomial_product(left, right):
    result = [(0, 0)] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] = add(result[i + j], multiply(a, b))
    return result


def exact_four_party_check():
    # Integer pairs encode a+b*sqrt(5). Work at scale 256.
    shifted = [(5, -1), (16, 0), (24, 0), (-16, 0), (-4, 0)]
    chebyshev = [[1], [0, 1], [-1, 0, 2], [0, -3, 0, 4], [1, 0, -8, 0, 8]]
    squared_norm = [(0, 0)] * 5
    for i, a in enumerate(shifted):
        for j, b in enumerate(shifted):
            for k, c in enumerate(chebyshev[abs(i - j)]):
                squared_norm[k] = add(squared_norm[k], multiply(multiply(a, b), (c, 0)))

    gap = [(-a, -b) for a, b in squared_norm]
    gap[0] = add(gap[0], (1250, 250))
    contact_factor = [(1, -1), (4, 0)]
    factor_squared = polynomial_product(contact_factor, contact_factor)
    assert gap == polynomial_product(factor_squared, [(12, 38), (52, 4), (20, -4)])


if __name__ == "__main__":
    numerical_checks()
    exact_four_party_check()
    print("Numerical checks passed, including 1,280 asymmetric torus samples.")
    print("Exact N=4 factorization verified over Z[sqrt(5)].")
