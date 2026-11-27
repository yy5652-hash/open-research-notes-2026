"""Exact two-layer insertion certificate. Run with Python 3 and assertions."""
from fractions import Fraction
from math import comb


def minors(x, y):
    d = (1 + x) * (1 + y)
    h = (1 - x) * (1 - y)
    coarse = d*d + h*h
    left = (6 + 2*x*x, 2 + 6*x*x)
    right = (6 + 2*y*y, 2 + 6*y*y)
    values = [4 * (1 + x*x) * (1 + y*y) - coarse]
    for j, k, v0_squared, v1_squared in (
        (0, 2*(d+h), 1, x*y), (1, 2*(d-h), y, x)
    ):
        a = left[0]*right[j] - coarse - k*v0_squared
        b = left[1]*right[1-j] - coarse - k*v1_squared
        values.extend((a, b, a*b - k*k*x*y))
    return values


def bernstein(values):
    """Recover coefficients from the values at j/n by exact elimination."""
    n = len(values) - 1
    matrix = []
    for j, value in enumerate(values):
        t = Fraction(j, n)
        matrix.append([comb(n, k)*t**k*(1-t)**(n-k)
                       for k in range(n+1)] + [value])
    for j in range(n+1):
        pivot = matrix[j][j]
        assert pivot
        matrix[j] = [a / pivot for a in matrix[j]]
        for i in range(n+1):
            if i != j:
                factor = matrix[i][j]
                matrix[i] = [a - factor*b for a, b in zip(matrix[i], matrix[j])]
    return [row[-1] for row in matrix]


def check():
    grid = [[minors(Fraction(i, 4), Fraction(j, 4)) for j in range(5)]
            for i in range(5)]
    lows = []
    for index in range(7):
        rows = [bernstein([entry[index] for entry in row]) for row in grid]
        lows.append(min(min(bernstein(column)) for column in zip(*rows)))
    assert lows == [0, Fraction(117, 4), Fraction(5, 4), 35,
                    Fraction(35, 4), Fraction(35, 4), 85]
    print("175 exact Bernstein coefficients; minima", *(str(v) for v in lows))


if __name__ == "__main__":
    check()
