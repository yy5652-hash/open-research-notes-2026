"""Exact Gram and occupation checks. Gaussian integers are pairs of Python ints."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations_with_replacement
from math import factorial, prod
from random import Random

ZERO, ONE = (0, 0), (1, 0)


def add(a, b):
    return a[0]+b[0], a[1]+b[1]


def mul(a, b):
    return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]


def norm(a):
    return a[0]**2+a[1]**2


def inner(u, v):
    a, b = 0, 0
    for (x, y), (z, w) in zip(u, v):
        a += x*z+y*w
        b += x*w-y*z
    return a, b


def permanent(matrix):
    terms = {0: ONE}
    for row in matrix:
        nxt = defaultdict(lambda: ZERO)
        for mask, coeff in terms.items():
            for j, v in enumerate(row):
                bit = 1 << j
                if not mask & bit and v != ZERO:
                    nxt[mask|bit] = add(nxt[mask|bit], mul(coeff, v))
        terms = nxt
    return terms.get((1 << len(matrix))-1, ZERO)


def grams(atoms):
    g = [[inner(u, v) for v in atoms] for u in atoms]
    p = [[add(mul(g[i][j], g[i+1][j+1]), mul(g[i][j+1], g[i+1][j]))
          for j in range(0, len(g), 2)] for i in range(0, len(g), 2)]
    return g, p


def positive_per(g):
    x, y = permanent(g)
    assert x > 0 and y == 0
    return x


def occupations(atoms):
    """Raw formal variables Y_ij=z_i z_j. Group identical formal monomials first."""
    d = len(atoms[0])
    coords = list(combinations_with_replacement(range(d), 2))
    coarse = {(): ONE}
    for u, v in zip(atoms[::2], atoms[1::2]):
        packet = {}
        for b, (i, j) in enumerate(coords):
            val = mul(u[i], v[j])
            if i != j:
                val = add(val, mul(u[j], v[i]))
            if val != ZERO:
                packet[b] = val
        nxt = defaultdict(lambda: ZERO)
        for b, val in packet.items():
            for a, coef in coarse.items():
                n = tuple(sorted((*a, b)))
                nxt[n] = add(nxt[n], mul(coef, val))
        coarse = {a: v for a, v in nxt.items() if v != ZERO}
    fibers = defaultdict(list)
    c = 0
    for n, coef in coarse.items():
        k = [0]*d
        denom = prod(factorial(n.count(i)) for i in set(n))
        for b in n:
            i, j = coords[b]
            k[i] += 1
            k[j] += 1
            denom *= 1 + (i == j)
        weight = prod(factorial(v) for v in k)
        assert weight >= denom and weight % denom == 0
        fibers[tuple(k)].append(coef)
        c += norm(coef)*denom
    f = 0
    interference = 0
    for k, vals in fibers.items():
        weight = prod(factorial(v) for v in k)
        mass = norm(tuple(map(sum, zip(*vals))))
        f += weight * mass
        interference += weight * (mass-sum(map(norm, vals)))
    return f, c, max(map(len, fibers.values())), interference


def check_expansion(atoms):
    f, c, width, interference = occupations(atoms)
    g, p = grams(atoms)
    assert (f, c) == (positive_per(g), positive_per(p))
    return f, c, width, interference


def residual_statistics(atoms):
    g, p = grams(atoms)
    norms = [g[i][i][0] for i in range(10)]
    purity = sum(Q(norm(g[i][j]), norms[i]*norms[j]) for i in range(10) for j in range(10))
    angle = max(Q(norm(g[i][i+1]), norms[i]*norms[i+1]) for i in range(0,10,2))
    rayleigh = max(sum(Q(norm(u[j]), n) for u,n in zip(atoms,norms)) for j in range(len(atoms[0])))
    return g, p, purity, angle, rayleigh


def omit(matrix, indices):
    return [[v for j,v in enumerate(row) if j not in indices]
            for i,row in enumerate(matrix) if i not in indices]


def path_example():
    atoms = [[ZERO]*7 for _ in range(10)]
    for i in range(5):
        for j in (0, 1):
            u = atoms[2*i+j]
            u[i] = (5, 0)
            u[i+1 if i<4 else 1] = (3*(-1)**j, 0)
            if i == 4:
                u[5+j] = ONE
    g, p, s, angle, rayleigh = residual_statistics(atoms)
    f, c, width, _ = check_expansion(atoms)
    deletion = max(Q(positive_per(omit(g,{2*i,2*i+1})),positive_per(omit(p,{i}))) for i in range(5))
    assert width == 1 and angle < Q(12,25)**2 and s < 33 and rayleigh > Q(5,3) and deletion < 5
    print("rank-seven path ratio, purity, max squared cosine, Rayleigh, max deletion:",
          Q(f,c), s, angle, rayleigh, deletion)


def random_probes():
    rng = Random(610052)
    def entry():
        return rng.randrange(-2,3), rng.randrange(-2,3)
    accepted = 0
    smallest = None
    for d in (5,6,7,8):
        for _ in range(24):
            atoms = [[(3,0) if i == j else ZERO if i < d and j > i else entry()
                      for j in range(d)] for i in range(10)]
            g, p, s, angle, rayleigh = residual_statistics(atoms)
            if angle >= Q(12,25)**2 or s >= (30 if d == 5 else 33) or rayleigh <= {5:Q(129,64),6:Q(17,10)}.get(d,Q(5,3)):
                continue
            ratio = Q(positive_per(g),positive_per(p))
            assert ratio > 1
            accepted += 1
            smallest = ratio if smallest is None else min(smallest,ratio)
    assert accepted
    print("96 exact triangular-rank proposals; filters passed:",accepted,"minimum:",smallest)
    # Four diagonal quadratics and a generic fifth pair, with complex coefficients.
    for trial in range(16):
        d = 5 + trial % 3
        atoms = []
        for i in range(4):
            a, b = entry(), entry()
            for sign in (-1,1):
                u = [ZERO]*d
                u[i] = a if a != ZERO else ONE
                u[i+1] = (sign*b[0], sign*b[1]) if b != ZERO else (sign,0)
                atoms.append(u)
        atoms.extend([[entry() for _ in range(d)] for _ in range(2)])
        f, c, width, _ = check_expansion(atoms)
        assert width == 1 and f > c
    print("16 exact complex diagonal-core trials matched both expansions")
    # Two packets with genuinely destructive interference, plus three spectators.
    a = [[(1,0),(sign,0)]+[ZERO]*3 for sign in (1,1,-1,-1)]
    a.extend([[ONE if j == i else ZERO for j in range(5)] for i in (2,3,4) for _ in range(2)])
    f, c, width, interference = check_expansion(a)
    assert width > 1 and interference < 0 and f >= c
    print("collision example fine, coarse, max fiber size, signed interference:", f,c,width,interference)


if __name__ == "__main__":
    random_probes()
    path_example()
