"""Exact endpoint sign checks for the low-rank arguments in PROOF.md."""

from fractions import Fraction
from math import factorial


E_LOW = Fraction(2718, 1000)
E_HIGH = Fraction(2719, 1000)


def check_rank_three_cells():
    positive, negative = [], []
    for m in range(5, 16):
        for k in range(2, 9):
            if m == 5 and k >= 3:
                continue
            if (2**k - 1) * (6 * (m // 2)) >= m * (m - 1) * (2 * m - 1):
                continue
            size = m * k
            ratio = Fraction(
                3**m * factorial(size + 2)**2,
                (2 * factorial(m) * factorial(k)**m)**2,
            )
            if ratio > E_HIGH**(3 * size):
                positive.append((m, k))
            else:
                assert ratio < E_LOW**(3 * size)
                negative.append((m, k))
    assert len(positive) == 41
    assert negative == [(m, 2) for m in range(5, 9)]
    print("Rank-three endpoint: 41 positive cells; four handled separately.")


def check_hadamard_kronecker_endpoints():
    for n in (4, 5):
        size = n * n
        # Raise exp(f(n)) to the 30th power to eliminate fractional exponents.
        ratio = (
            Fraction(factorial(size + 3), 6 * factorial(n)**n)**30
            * 2**(15 * size)
        )
        assert ratio > E_HIGH**(55 * size + 18)
    assert 8 * Fraction(29, 6)**6 > E_HIGH**11
    print("Rank-two Hadamard–Kronecker: both base orders and growth bound pass.")


if __name__ == "__main__":
    partial_sum = sum((Fraction(1, factorial(k)) for k in range(7)), Fraction())
    assert E_LOW < partial_sum
    assert partial_sum + Fraction(8, 7 * factorial(7)) < E_HIGH
    check_rank_three_cells()
    check_hadamard_kronecker_endpoints()
