"""Exact coefficient certificates for arbitrary fifth packets on a four-edge path."""
from collections import defaultdict
from fractions import Fraction
from itertools import permutations, product
from math import factorial, prod

DIM = 5


def bump(a, i):
    return tuple(x + (j == i) for j, x in enumerate(a))


def add(p, q, sign=1):
    out = [0] * max(len(p), len(q))
    for i, v in enumerate(p):
        out[i] = v
    for i, v in enumerate(q):
        out[i] += sign * v
    while out and not out[-1]:
        out.pop()
    return out


def mul(p, q):
    if not p or not q:
        return []
    out = [0] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        if x:
            for j, y in enumerate(q):
                out[i+j] += x*y
    return out


def determinant(matrix):
    size = len(matrix)
    total = []
    for seq in permutations(range(size)):
        term = [1]
        for i, j in enumerate(seq):
            term = mul(term, matrix[i][j])
        inversions = sum(i > j for k, i in enumerate(seq) for j in seq[k+1:])
        total = add(total, term, (-1)**inversions)
    return total


def weights(a):
    return prod(factorial(2*x) for x in a), 2**sum(a)*prod(factorial(x) for x in a)


def core():
    # A choice of right endpoints determines its exponent vector uniquely on a path.
    h = {}
    for choices in product(range(2), repeat=4):
        a = (0,) * DIM
        for i, choice in enumerate(choices):
            a = bump(a, i + choice)
        assert a not in h
        h[a] = sum(choices)
    return h


def grams(left, right):
    fine, coarse = defaultdict(int), defaultdict(int)
    for a in left.keys() & right.keys():
        degree = left[a] + right[a]
        w, v = weights(a)
        fine[degree] += w
        coarse[degree] += v
    return tuple([p[i] for i in range(1 + max(p, default=-1))] for p in (fine, coarse))


def value(poly, t):
    return sum(v*t**i for i, v in enumerate(poly))


def main():
    h = core()
    f, c = grams(h, h)
    extended = [{bump(a, i): n for a, n in h.items()} for i in range(DIM)]
    pencil = []
    for left in extended:
        row = []
        for right in extended:
            k, l = grams(left, right)
            row.append(add(mul(c, k), mul(f, l), -1))
        pencil.append(row)
    for j in range(1, DIM+1):
        det = determinant([row[:j] for row in pencil[:j]])
        nonzero = [(i, v) for i, v in enumerate(det) if v]
        assert nonzero and all(i % 2 == 0 for i, v in nonzero)
        print("minor", j, "powers", nonzero[0][0], nonzero[-1][0],
              "nonzero", len(nonzero), "smallest coefficient", min(v for i,v in nonzero))
        assert all(v > 0 for i, v in nonzero)
    print("F4(t), C4(t) ascending:", f, c)
    t = Fraction(9, 25)
    ratio = value(f,t)/value(c,t)
    assert ratio == Fraction(691010549221, 326701304221)
    eps = Fraction(1,128)
    assert ratio*(2-(1+7*eps)**4)**2 > (1+Fraction(9,4)*eps)**8
    assert 2 > (1+7*eps)**4
    print("Sharp ratio at t=9/25:", ratio)


if __name__ == "__main__":
    main()
