"""Exact tests on Gaussian integer Grams, using a modular square root of -1."""
from fractions import Fraction
from itertools import permutations
from math import factorial
from random import Random

MOD = 2**255 - 19
IM = pow(2, (MOD - 1) // 4, MOD)
assert IM**2 % MOD == MOD - 1


def gram(vectors):
    encoded = [[x + IM*y for x, y in v] for v in vectors]
    dual = [[x - IM*y for x, y in v] for v in vectors]
    return [[sum(x*y for x, y in zip(left, right)) % MOD
             for right in encoded] for left in dual]


def permanent(matrix):
    n = len(matrix)
    subtotal = [0] * (1 << n)
    subtotal[0] = 1
    for mask in range(1, 1 << n):
        row = matrix[mask.bit_count()-1]
        subtotal[mask] = sum(row[j] * subtotal[mask ^ (1 << j)]
                             for j in range(n) if mask & (1 << j)) % MOD
    return subtotal[-1]


def coarse(matrix):
    return [[(matrix[i][j]*matrix[i+1][j+1] + matrix[i][j+1]*matrix[i+1][j]) % MOD
             for j in range(0, 10, 2)] for i in range(0, 10, 2)]


def values(matrix):
    # PSD Gram matrices have real nonnegative permanents. The same holds for P.
    bound = max(matrix[j][j] for j in range(10))
    assert max(factorial(10), factorial(5)*2**5)*bound**10 < MOD
    p = coarse(matrix)
    fine, outer = permanent(matrix), permanent(p)
    assert outer == sum(product(p[i][j] for i, j in enumerate(s))
                        for s in permutations(range(5))) % MOD
    assert 0 < outer <= factorial(5)*2**5*bound**10
    assert 0 < fine <= factorial(10)*bound**10
    return fine, outer


def product(items):
    result = 1
    for item in items:
        result = result * item % MOD
    return result


def lifted(a, t):
    return [[value + (t if i == j else 0) for j, value in enumerate(row)]
            for i, row in enumerate(a)]


def cross_square_sum(a):
    return sum((a[i][j]*a[j][i]) % MOD for i in range(10)
               for j in range(i+1, 10) if i//2 != j//2)


def largest_deletion_ratio(a):
    p = coarse(a)
    ratios = []
    for h in range(5):
        block = [i for i in range(5) if i != h]
        atom = [i for i in range(10) if i//2 != h]
        f = permanent([[a[i][j] for j in atom] for i in atom])
        c = permanent([[p[i][j] for j in block] for i in block])
        ratios.append(Fraction(f, c))
    return max(ratios)


def check_matching_identity(vectors):
    a = gram(vectors)
    p = coarse(a)
    dim = len(vectors[0])
    def quadratics(sign):
        vec = [[x+sign*IM*y for x,y in v] for v in vectors]
        return [[[ (u[i]*v[j]+v[i]*u[j]) % MOD for j in range(dim)] for i in range(dim)]
                for u,v in zip(vec[::2],vec[1::2])]
    h, dual = quadratics(1), quadratics(-1)
    for i in range(5):
        for j in range(i):
            squared = 0
            for r in range(dim):
                for s in range(dim):
                    entry = sum(dual[i][k][r]*h[j][k][s] for k in range(dim))
                    conj = sum(h[i][k][r]*dual[j][k][s] for k in range(dim))
                    squared += (entry*conj) % MOD
            ids = [2*i,2*i+1,2*j,2*j+1]
            fine = permanent([[a[k][l] for l in ids] for k in ids])
            assert fine == p[i][i]*p[j][j] + p[i][j]*p[j][i]%MOD + squared
    mu = Fraction(19,100)
    excess = Fraction(1,2) - 10*mu**2*(Fraction(4,5) + 2*mu + Fraction(9,2)*mu**2
                                        + Fraction(22,5)*mu**3)
    assert excess == Fraction(5600893,1250000000)


def structured_probes():
    simplex = [[5*int(i == j)-1 for j in range(5)] for i in range(5)]
    for k in (2, 4, 8, 16):
        vectors = []
        for i in range(5):
            u, v, w = (simplex[(i+j)%5] for j in range(3))
            vectors.append([(k*x+y, 0) for x,y in zip(u,v)])
            vectors.append([(k*x, z) for x,z in zip(u,w)])
        a = gram(vectors)
        for t in (0, k*k):
            m = lifted(a,t)
            fine, outer = values(m)
            assert fine > outer
            if k == 8:
                purity = sum(Fraction(m[i][j]*m[j][i] % MOD, 100*m[i][i]*m[j][j])
                             for i in range(10) for j in range(10))
                cosine2 = Fraction(m[0][1]*m[1][0] % MOD, m[0][0]*m[1][1])
                p = coarse(m)
                mu2 = max(Fraction(p[i][j]*p[j][i] % MOD, p[i][i]*p[j][j])
                          for i in range(5) for j in range(i))
                print(f'purity={purity}, packet cosine squared={cosine2}, coarse mu^2={mu2}')
                print(f'simplex perturbation k=8, t={t}: ratio={Fraction(fine,outer)}, '
                      f'best deletion ratio={largest_deletion_ratio(m)}')

    # The skew unitary J followed by conjugation makes u and w orthogonal.
    rng = Random(138)
    vectors = []
    for _ in range(5):
        u = [(rng.randrange(-3,4),rng.randrange(-3,4)) for _ in range(4)]
        w = [(-u[1][0],u[1][1]), (u[0][0],-u[0][1]),
             (-u[3][0],u[3][1]), (u[2][0],-u[2][1])]
        v = [(a+2*c-2*d,b+2*c+2*d) for (a,b),(c,d) in zip(u,w)]
        vectors.extend([u,v])
    check_matching_identity(vectors)
    a = gram(vectors)
    for i in range(0,10,2):
        assert 9*((a[i][i+1]*a[i+1][i])%MOD) == a[i][i]*a[i+1][i+1]
    fine, outer = values(a)
    assert 1000000*fine > 1000001*outer
    cross_det = sum((-1)**sum(s[i] > s[j] for i in range(4) for j in range(i+1, 4))
                    * product(a[i][4+s[i]] for i in range(4)) for s in permutations(range(4)))
    assert cross_det % MOD
    print(f'exact boundary 1/3, ratio={Fraction(fine,outer)}, disjoint cross minor nonzero')


def run():
    rng = Random(50204)
    best = {4: None, 10: None}
    # Integer random Grams, and their positive definite unit diagonal increments.
    count = screened = 0
    for _ in range(80):
        vectors = [[(rng.randint(-2, 2), rng.randint(-2, 2)) for _ in range(4)]
                   for _ in range(10)]
        if any(all(x == y == 0 for x, y in row) for row in vectors):
            continue
        a = gram(vectors)
        # A nonsingular first 4x4 Gram minor certifies exact rank four.
        minor = sum((-1)**sum(s[i] > s[j] for i in range(4) for j in range(i+1, 4))
                    * product(a[i][s[i]] for i in range(4)) for s in permutations(range(4)))
        assert minor % MOD
        count += 1
        screened += int(largest_deletion_ratio(a) > 5)
        previous = None
        for rank, t in [(4, 0), (10, 1)]:
            fine, outer = values(lifted(a, t))
            ratio = Fraction(fine, outer)
            assert ratio > 1
            best[rank] = ratio if best[rank] is None else min(best[rank], ratio)
            if previous is not None:
                assert fine-outer >= previous + cross_square_sum(a)
            previous = fine-outer
    print(f'{count} exact rank-four probes; {screened} pass the deletion test')
    for rank, ratio in best.items():
        print(f'probe rank {rank}, minimum exact ratio {ratio}')


if __name__ == '__main__':
    run()
    structured_probes()
