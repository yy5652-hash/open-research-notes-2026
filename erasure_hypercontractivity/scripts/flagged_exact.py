"""Independent exact evaluation through the 9-dimensional flagged output."""

from fractions import Fraction
from itertools import product
from math import isqrt

from partial_trace_exact import examples, scaled_gap


def matmul(left, right):
    columns = list(zip(*right))
    return [[sum(x * y for x, y in zip(row, column, strict=True))
             for column in columns] for row in left]


def realification(real, imag):
    return [a + [-x for x in b] for a, b in zip(real, imag, strict=True)] + [
        b + a for a, b in zip(real, imag, strict=True)]


def twice_d(i, j):
    yield i, j, 2
    if i == j:
        yield 2, 2, 1


def unit_images():
    images = []
    for i, j in product(range(4), repeat=2):
        a, b = divmod(i, 2)
        c, d = divmod(j, 2)
        for (u, v, m), (s, t, n) in product(twice_d(a, c), twice_d(b, d)):
            images.append((i, j, 3 * u + s, 3 * v + t, m * n))
    return images


IMAGES = unit_images()
WEIGHTS = [a * b for a, b in product((2, 2, 6), repeat=2)]


def flagged_gap(factor):
    real = [[a for a, _ in row] for row in factor]
    imag = [[b for _, b in row] for row in factor]
    lifted = realification(real, imag)
    x = matmul(lifted, list(zip(*lifted)))
    x3 = matmul(matmul(x, x), x)
    rhs = Fraction(sum(x3[i][i] for i in range(8)), 8)**2

    # The scaled image is 4 D^{⊗2}(X), assembled by matrix units.
    out_real = [[0] * 9 for _ in range(9)]
    out_imag = [[0] * 9 for _ in range(9)]
    for i, j, row, col, coefficient in IMAGES:
        out_real[row][col] += coefficient * x[i][j]
        out_imag[row][col] += coefficient * x[i + 4][j]
    out = realification(out_real, out_imag)
    cube = matmul(matmul(out, out), out)
    sixth = matmul(cube, cube)
    weighted = sum(w * (sixth[i][i] + sixth[i + 9][i + 9])
                   for i, w in enumerate(WEIGHTS))
    lhs = Fraction(weighted, 2 * 4 * 25 * 4**6)
    return rhs - lhs


def check_one_site():
    for value, p_num, p_den, q, numerator, denominator, expected in [
        (2, 3, 1, 9, 1, 4, Fraction(3, 4)),
        (4, 3, 2, 6, 1, 10, Fraction(32, 5)),
    ]:
        # D(diag(value, 0)) has flagged diagonal (value, 0, value/2).
        flagged = (Fraction(value), Fraction(0), Fraction(value, 2))
        weights = (numerator, numerator, 2 * (denominator - numerator))
        lhs = sum(w * x**q for w, x in zip(weights, flagged, strict=True)) / (2 * denominator)
        power = value**p_num
        if p_den == 2:
            root = isqrt(power)
            assert root**2 == power
            power = root
        assert (q * p_den) % p_num == 0
        rhs = Fraction(power, 2)**(q * p_den // p_num)
        assert lhs - rhs == expected
        print(f"flagged one-site q={q}: LHS={lhs}, RHS={rhs}, LHS-RHS={lhs - rhs}")

    # Bound both logarithms independently by the odd-power series for log.
    t = Fraction(253, 387)
    log_reciprocal_lower = 2 * (t + t**3 / 3 + t**5 / 5)
    u = Fraction(1, 3)
    log_64_upper = 12 * (u + u**3 / (3 * (1 - u**2)))
    gap_lower = (67 * log_reciprocal_lower - 3 * log_64_upper) / 320 - Fraction(93, 400)
    assert gap_lower > Fraction(27, 640)
    print("flagged extrapolated Eq. (27): entropy minus bound > 27/640")


if __name__ == "__main__":
    check_one_site()
    count = 0
    for name, factor, sorted_diagonal in examples():
        gap = flagged_gap(factor)
        assert gap == Fraction(scaled_gap(factor), 102400), (name, gap)
        assert gap >= 0, (name, gap)
        if sorted_diagonal is not None:
            diagonal_gap = flagged_gap(sorted_diagonal)
            assert diagonal_gap == Fraction(scaled_gap(sorted_diagonal), 102400), name
            assert gap >= diagonal_gap, (name, gap, diagonal_gap)
        count += 1
    print(f"flagged cross-check: exact agreement on {count} inputs and 256 sorted diagonals")
