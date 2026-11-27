"""A four-dimensional test allowing any fifth packet. Exact Gaussian integers."""
from fractions import Fraction as Q
from itertools import permutations
from random import Random

from codex_round6_audit import ZERO, ONE, add, mul, inner, grams, positive_per, permanent, omit, residual_statistics


def conj(z):
    return z[0], -z[1]


def scale(z, n):
    return n*z[0], n*z[1]


def dot(u, v):
    return inner(list(map(conj, u)), v)


def matmul(a, b):
    return [[dot(row,col) for col in zip(*b)] for row in a]


def minor(a, row, col):
    return [r[:col]+r[col+1:] for i,r in enumerate(a) if i != row]


def det(a):
    total = ZERO
    for p in permutations(range(len(a))):
        n = ONE
        for i,j in enumerate(p):
            n = mul(n, a[i][j])
        inv = sum(x>y for i,x in enumerate(p) for y in p[i+1:])
        total = add(total,scale(n,(-1)**inv))
    assert total[1] == 0
    return total[0]


def matrix_test(atoms, ratio):
    a, g = grams(atoms)
    f, c = positive_per(a), positive_per(g)
    delta = ratio.denominator*f - ratio.numerator*c
    m = [[conj(permanent(minor(g,i,j))) for j in range(4)] for i in range(4)]
    mg = matmul(m,g)
    assert sum(mg[i][i][0] for i in range(4)) == 4*c
    gmg = matmul(g,mg)
    test = [[add(scale(g[i][j],delta),scale(gmg[i][j],-ratio.numerator)) for j in range(4)] for i in range(4)]
    pivots = [det([row[:i] for row in test[:i]]) for i in range(1,5)]
    return delta > 0 and min(pivots)>0, Q(f,c), m


def core_from_seed(seed):
    rng = Random(seed)
    # Triangular leading coefficients certify rank eight.
    return [[(3,0) if i==j else ZERO if j>i else (rng.randrange(-1,2),rng.randrange(-1,2))
            for j in range(8)] for i in range(8)]


def run():
    atoms = core_from_seed(8)
    passed, old, m = matrix_test(atoms, Q(5,4))
    assert passed and old < Q(7,2)
    rng = Random(30003)
    pair = [[(rng.randrange(-2,3),rng.randrange(-2,3)) for _ in range(8)] for _ in range(2)]
    a,g,s,angle,rayleigh = residual_statistics(atoms+pair)
    assert s < 33 and angle < Q(12,25)**2 and rayleigh > Q(5,3)
    deletions = [Q(positive_per(omit(a,{2*i,2*i+1})),positive_per(omit(g,{i}))) for i in range(5)]
    assert max(deletions) < 5
    v = [[g[i][4]] for i in range(4)]
    correction = matmul([list(map(conj,(x[0] for x in v)))],matmul(m,v))[0][0]
    c = positive_per([row[:4] for row in g[:4]])
    assert add(scale(g[4][4],c),correction)==(positive_per(g),0)
    print("core ratio and maximum deletion:", old, max(deletions))
    print("purity, max squared angle, diagonal Rayleigh:",s,angle,rayleigh)
    print("five-packet ratio and uniform lower bound:",Q(positive_per(a),positive_per(g)),Q(5,4))


if __name__ == "__main__":
    run()
