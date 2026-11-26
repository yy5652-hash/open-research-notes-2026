"""Exact one-exponential certificates at minimum levels 10 and 14."""

from bisect import bisect_left
from fractions import Fraction as F
from math import factorial


CELL = 32
SCALE = 1 << 88


def exponential_grid():
    # Alternating Taylor bounds for exp(-1/32), propagated by directed rounding.
    lower = sum(F((-1)**j, CELL**j * factorial(j)) for j in range(16))
    upper = lower + F(1, CELL**16 * factorial(16))
    lower_step = (lower.numerator * SCALE) // lower.denominator
    upper_step = -((-upper.numerator * SCALE) // upper.denominator)
    low = high = SCALE
    grid = [(low, high)]
    for _ in range(32 * CELL):
        low = low * lower_step // SCALE
        high = (high * upper_step + SCALE - 1) // SCALE
        grid.append((low, high))
    return grid


def certify(a, cost, grid):
    radii = [F(i, CELL)**a / factorial(a) for i in range(len(grid))]
    tails = []
    for i, (lower, upper) in enumerate(grid):
        s = F(i, CELL)
        tilted = sum(s**j / factorial(j) for j in range(a + 1))
        tails.append((F(lower, SCALE) * tilted, F(upper, SCALE)))

    # Positive part of u*R - 1, minorized by integrating u*R - 1
    # on a tail X>=s. Testing either near-optimal grid threshold is valid.
    def gain(u):
        i = min(bisect_left(radii, 1 / u), len(radii) - 1)
        return max([F(0)] + [u * tails[j][0] - tails[j][1]
                              for j in {max(0, i - 1), i}])

    first = F(1, 512)
    j = 8 * CELL
    small = radii[j] * tails[j][0] / (32 * (1 + first * radii[j]))
    if small <= cost:
        raise ArithmeticError("Small-amplitude check failed")

    # For u>=2^14 use G>=u and L <= 1+sqrt(2)u+cost*u^2.
    last = F(2**14)
    if 1 / last**2 + F(3, 2) / last + cost >= 1:
        raise ArithmeticError("Large-amplitude check failed")

    # 7/24 < 1-1/sqrt(2). This minorizes the cyclic angular gain minus
    # its Wigner negative part by ((7/24)*t-1)_+ at every radius.
    if (1 - F(7, 24))**2 <= F(1, 2):
        raise ArithmeticError("Linear minorant coefficient")
    leaves = 0
    for exponent in range(-9, 14):
        pending = [(F(2)**exponent, F(2)**(exponent + 1))]
        while pending:
            lo, hi = pending.pop()
            value = (gain(lo) / lo)**2 + 2 * gain(F(7, 24) * lo) / hi**2
            if value > cost:
                leaves += 1
            else:
                if (hi - lo) / lo < F(1, 1 << 20):
                    raise ArithmeticError(f"Unresolved amplitude at {lo}")
                mid = (lo + hi) / 2
                pending.extend(((lo, mid), (mid, hi)))
    print(f"PASS minimum level {2*a}; self cost {cost}; {leaves} bridge leaves")


if __name__ == "__main__":
    grid = exponential_grid()
    certify(5, F(1991, 2000), grid)
    certify(7, F(4999, 5000), grid)
