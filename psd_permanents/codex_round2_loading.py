"""Exact coefficient count for diagonal loading, and direct checks on Gram data."""
from fractions import Fraction as Q
from itertools import combinations, permutations
from math import comb
from random import Random

from codex_round2_grams import MOD, coarse, cross_square_sum, gram, lifted, permanent, values


def matching_credit(x):
    return x**2 * sum(comb(3, h)*(2*x)**h*(1+x*x)**(3-h)
                      * Q((h+2)//2, comb(h+2, 2)) for h in range(4))


def minor(a, indices):
    return [[a[i][j] for j in indices] for i in indices]


def run():
    # For each ordered pair i != j, all 4! permutations routing i to j.
    counts = [[sum(s[i] == j for s in permutations(range(5)))
               for j in range(5)] for i in range(5)]
    assert all(n == 24 for row in counts for n in row)
    debit = Q(2*24*16, 5*2)
    credit = matching_credit(Q(5,4))
    assert debit == Q(384,5) and credit == Q(5364025,65536) and credit > debit
    print(f'loading threshold 5/9, credit {credit}, debit {debit}')

    rng = Random(10452)
    vectors = [[(rng.randrange(-1,2), rng.randrange(-1,2)) for _ in range(4)]
               for _ in range(10)]
    a = gram(vectors)
    p = coarse(a)
    coef = [0]*11
    for size in range(11):
        for keep in combinations(range(10), size):
            full = [j for j in range(5) if 2*j in keep and 2*j+1 in keep]
            singles = [k for k in keep if k//2 not in full]
            outer = permanent(minor(p, full))
            for k in singles:
                outer *= a[k][k]
            term = permanent(minor(a, keep)) - outer
            if size < 10:
                assert term >= 0
            coef[10-size] += term
    assert coef[8] == cross_square_sum(a) and coef[9:] == [0,0]
    for t in (0, 1, 2, 5):
        fine, outer = values(lifted(a, t))
        assert sum(v*t**j for j, v in enumerate(coef)) == fine-outer
    print('1024 exact subset coefficients, four diagonal shifts verified')


if __name__ == '__main__':
    run()
