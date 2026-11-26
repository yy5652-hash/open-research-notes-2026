"""Direct exact evaluator for the first experiment, using Gaussian integers."""

from fractions import Fraction
from random import Random


def add(x, y):
    return x[0] + y[0], x[1] + y[1]


def multiply(x, y):
    a, b = x
    c, d = y
    return a * c - b * d, a * d + b * c


def conjugate(x):
    return x[0], -x[1]


def dot(row, column):
    value = (0, 0)
    for x, y in zip(row, column, strict=True):
        value = add(value, multiply(x, y))
    return value


def matmul(left, right):
    return [[dot(row, column) for column in zip(*right)] for row in left]


def gram(factor):
    adjoint = [[conjugate(x) for x in row] for row in zip(*factor)]
    return matmul(factor, adjoint)


def trace_power(matrix, power):
    product = matrix
    for _ in range(power - 1):
        product = matmul(product, matrix)
    diagonal = [row[i] for i, row in enumerate(product)]
    assert sum(im for _, im in diagonal) == 0
    return sum(re for re, _ in diagonal)


def partial_trace(matrix, erased):
    stride_kept, stride_erased = (1, 2) if erased == 0 else (2, 1)
    return [[add(matrix[i * stride_kept][j * stride_kept],
                 matrix[i * stride_kept + stride_erased][j * stride_kept + stride_erased])
             for j in range(2)] for i in range(2)]


def scaled_gap(factor):
    matrix = gram(factor)
    trace = trace_power(matrix, 1)
    cube = trace_power(matrix, 3)
    sixth = trace_power(matrix, 6)
    marginals = sum(trace_power(partial_trace(matrix, site), 6) for site in range(2))
    return 6400 * cube**2 - 4096 * sixth - 192 * marginals - 9 * trace**6


def diagonal(values):
    return [[(value if i == j else 0, 0) for j in range(len(values))]
            for i, value in enumerate(values)]


def examples():
    yield "identity", diagonal([1, 1, 1, 1]), None
    yield "zero", diagonal([0, 0, 0, 0]), None
    yield "correlated diagonal", diagonal([1, 2, 3, 1]), None
    yield "product", [[(x, 0) for x in row] for row in
                      [[1, 0, 1, 0], [2, 1, 2, 1], [0, 0, 2, 0], [0, 0, 4, 2]]], None
    yield "Bell", [[(1, 0)], [(0, 0)], [(0, 0)], [(1, 0)]], None

    rng = Random(20261126)
    for i in range(4096):
        rank_bound = 1 + i % 4
        factor = [[(rng.randint(-3, 3), rng.randint(-3, 3))
                   for _ in range(rank_bound)] for _ in range(4)]
        yield f"random {i}", factor, None

    for i in range(256):
        # H = dI - 2vv* has H*H = d²I. Thus H diag(s) has Gram
        # eigenvalues (d s_j)², computable without diagonalization.
        v = [[(rng.randint(-3, 3), rng.randint(-3, 3))] for _ in range(4)]
        vv = gram(v)
        d = trace_power(vv, 1)
        s = sorted([rng.randint(0, 5) for _ in range(4)], reverse=True)
        factor = [[(s[j] * ((d if k == j else 0) - 2 * real), -2 * s[j] * imag)
                   for j, (real, imag) in enumerate(row)] for k, row in enumerate(vv)]
        yield f"isospectral {i}", factor, diagonal([d * x for x in s])


def check_one_site():
    for value, q, r, input_moment, exponent, expected in [
        (2, 9, Fraction(1, 4), 4, 3, Fraction(3, 4)),
        (4, 6, Fraction(1, 10), 4, 4, Fraction(32, 5)),
    ]:
        lhs = r * Fraction(value**q, 2) + (1 - r) * Fraction(value, 2)**q
        gap = lhs - input_moment**exponent
        assert gap == expected
        print(f"direct one-site q={q}: LHS-RHS={gap}")

    for mean in range(21):
        for deviation in range(mean + 1):
            f = (mean + deviation, mean - deviation)
            rhs = Fraction(sum(x**3 for x in f), 2)**2
            lhs = Fraction(sum(x**6 for x in f), 5) + Fraction(3, 5) * mean**6
            assert 5 * (rhs - lhs) == deviation**4 * (15 * mean**2 - 2 * deviation**2)

    # Eq. (27), extrapolated to c=1, on the one-site projector at q=6.
    r = Fraction(2, 5)
    power_after_erasing = Fraction(1, 64)
    moment = r / 2 + (1 - r) * power_after_erasing
    bound = Fraction(6, 5) * r * (Fraction(1, 2) - power_after_erasing)
    assert moment < Fraction(1, 4)
    # log(1/moment) > 2 log(2), log(64) = 6 log(2), log(2) > 2/3.
    coefficient = 2 * moment - 6 * (1 - r) * power_after_erasing
    assert coefficient > 0
    gap_lower = coefficient * Fraction(2, 3) - bound
    assert gap_lower == Fraction(11, 1200)
    print(f"direct extrapolated Eq. (27): entropy minus bound > {gap_lower}")


if __name__ == "__main__":
    check_one_site()
    count = 0
    for name, factor, sorted_diagonal in examples():
        gap = scaled_gap(factor)
        assert gap >= 0, (name, gap, factor)
        if sorted_diagonal is not None:
            assert gap >= scaled_gap(sorted_diagonal), (name, gap)
        if name in {"identity", "zero"}:
            assert gap == 0
        if count < 5:
            print(f"direct {name}: 102400*(RHS-LHS)={gap}")
        count += 1
    print(f"direct two-site checks: {count} inputs, including 256 isospectral comparisons")
