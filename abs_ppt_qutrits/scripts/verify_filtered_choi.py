"""Independently check filtered Choi spectral and exclusion bounds on rational inputs."""

from fractions import Fraction as F
from itertools import combinations, permutations
from math import prod


def determinant(matrix):
    return sum((-1) ** sum(p[i] > p[j] for i, j in combinations(range(len(p)), 2))
               * prod(matrix[i][j] for i, j in enumerate(p))
               for p in permutations(range(len(matrix))))


def check_filter(left, right):
    x = [a * b for a, b in zip(left, right)]
    q = [left[i] * right[(i + 1) % 3] for i in range(3)]
    s, q_sum, p = sum(x), sum(q), prod(x)
    assert prod(q) == p

    # Rational matrix similar to the block on |ii>.
    block = [[(2 * (i == j) - 1) * x[j] for j in range(3)] for i in range(3)]
    for z in (0, 1, -1, 2):
        shifted = [[z * (i == j) - block[i][j] for j in range(3)] for i in range(3)]
        assert determinant(shifted) == z**3 - s*z**2 + 4*p

    # Rational congruence of S I minus the symmetric block.
    max_bound = [[s / x[i] - 1 if i == j else 1 for j in range(3)] for i in range(3)]
    for size in range(1, 4):
        for indices in combinations(range(3), size):
            assert determinant([[max_bound[i][j] for j in indices] for i in indices]) >= 0

    def cubic(r):
        return r*r*(r+s) - 4*p

    lo, hi = F(0), min(s, q_sum) / 3
    assert cubic(lo) < 0 <= cubic(hi)
    while (hi - lo) * 10**55 >= lo:
        mid = (lo + hi) / 2
        value = cubic(mid)
        if value == 0:
            lo = hi = mid
            break
        if value < 0:
            lo = mid
        else:
            hi = mid
    assert 0 < lo <= hi and cubic(lo) <= 0 <= cubic(hi)

    shift = lo / 49
    trace = s + q_sum - 9 * shift
    t_upper = (hi + 8 * shift) / trace
    mu_upper = (max(s, *q) - shift) / trace
    assert F(0) <= t_upper <= F(1, 5)
    assert mu_upper + t_upper <= 1
    assert 1 - 4*t_upper - 4*t_upper**2 >= (1 - 6*t_upper)**2


def main():
    cases = [([1, 1, 1], [1, 1, 1]), ([1, 4, F(1, 4)], [1, F(1, 4), 4]),
             ([1, 7, F(1, 90)], [1, 21, 90]),
             ([1, 10**12, F(1, 10**12)], [1, F(1, 10**12), 10**12]),
             ([1, F(1, 10**12), F(1, 10**20)], [1, F(1, 7), 3])]
    for left, right in cases:
        check_filter(list(map(F, left)), list(map(F, right)))
    print(f"Exact interval checks: {len(cases)} filters; relative root width < 10^(-55).")


if __name__ == "__main__":
    main()
