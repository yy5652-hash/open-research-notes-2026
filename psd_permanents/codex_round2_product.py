"""Check the mixed-permanent coefficient formula and its limitation exactly."""
from itertools import combinations
from fractions import Fraction as Q
from math import comb, factorial
from random import Random

from codex_round2_grams import MOD, gram, permanent, values


def compound(b, sets):
    return [[permanent([[b[i][j] for j in t] for i in s]) for t in sets] for s in sets]


def coefficients(b):
    coeffs = []
    per_b = permanent(b)
    for k in range(6):
        subsets = list(combinations(range(5), k))
        comp = [tuple(i for i in range(5) if i not in s) for s in subsets]
        c, d = compound(b, subsets), compound(b, comp)
        h = [[sum(x*y for x,y in zip(crow, drow)) % MOD for drow in d] for crow in c]
        indices = range(len(h))
        trace = sum(h[i][i] for i in indices) % MOD
        square = sum(h[i][j]*h[j][i] for i in indices for j in indices) % MOD
        assert trace == comb(5,k)*per_b
        # Absolute bound from the coefficient's direct four-minor expansion.
        assert factorial_bound(b, k) < MOD
        assert square >= comb(5,k)*per_b**2
        coeffs.append(square)
    return coeffs


def factorial_bound(b, k):
    return comb(5,k)**4*(factorial(k)*factorial(5-k))**2*max(b[i][i] for i in range(5))**10


def run():
    error = sum(comb(5,j)*Q(factorial(5), factorial(5-j)*2500**j) for j in range(1,6))
    low, upper, multiplier = Q(58736,10000), Q(56569,10000), Q(15875,1000)
    assert low**2 < Q(69,2) and upper**2 > 32 and multiplier**2 > 252
    assert low-upper > (upper+multiplier)*error
    print(f'near-parallel perturbation sum {error}')
    rng = Random(102)
    b = gram([[(rng.randrange(-2,3), rng.randrange(-2,3)) for _ in range(4)]
              for _ in range(5)])
    coeff = coefficients(b)
    per_b = permanent(b)
    assert all(4*coeff[k] >= 25*per_b**2 for k in (1, 4))
    assert 2*sum(coeff) >= 69*per_b**2
    for t in range(4):
        color = ((3,t), (t,3))
        a = [[b[i//2][j//2]*color[i%2][j%2] % MOD for j in range(10)] for i in range(10)]
        fine, outer = values(a)
        assert fine == sum(c*9**(5-k)*t**(2*k) for k,c in enumerate(coeff))
        assert fine >= outer

    cross = [[int(i == j) for j in range(5)] for i in range(5)]
    cross[0][1] = cross[1][0] = 1
    cross[1][1] = -1
    mixed = [[(2*int(i == j) if i%2 == j%2 else cross[i//2][j//2])
              for j in range(10)] for i in range(10)]
    leading = permanent(cross)**2-permanent([[x*x for x in row] for row in cross])
    assert leading == -2
    fine, outer = values(mixed)
    print(f'product coefficients checked; unrelated-layer example fine={fine}, outer={outer}, leading={leading}')


if __name__ == '__main__':
    run()
