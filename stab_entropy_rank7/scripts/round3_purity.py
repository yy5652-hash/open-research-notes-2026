"""Exact physical comparisons and small finite certificates for round 3."""
from fractions import Fraction
from itertools import combinations, product
from math import prod
from random import Random

from round2_ambient import closed, purity
from round2_physical import ROOT, conj, mul, norm2, scale, total

ZERO = (0, 0)


def correlation_purity(state):
    """Square autocorrelations of derivatives, enumerating only nonzero entries."""
    support = {i: v for i, v in enumerate(state) if v != ZERO}
    diffs = {}
    for i, u in support.items():
        for j, v in support.items():
            diffs.setdefault(i ^ j, []).append((i, mul(u, conj(v))))
    mass = sum(map(norm2, support.values()))
    moment = 0
    for derivative in diffs.values():
        corr = {}
        for i, u in derivative:
            for j, v in derivative:
                h = i ^ j
                corr[h] = total((corr.get(h, ZERO), mul(u, conj(v))))
        moment += sum(map(norm2, corr.values()))
    return Fraction(moment, mass**4)


def frame(dim, rng, near, rank=8):
    rows = [[(int(i == j), 0) for j in range(rank)] for i in range(dim)]
    # Imaginary and real escape rotations, followed by internal and general rotations.
    pairs = [(rng.randrange(rank), rng.randrange(rank, dim))] if dim > rank else []
    pairs += [tuple(rng.sample(range(rank), 2)), tuple(rng.sample(range(dim), 2))]
    for i, j in pairs:
        a, b, d = (399, 40, 401) if near else (3, 4, 5)
        phase = ROOT[rng.randrange(4)]
        prev = rows
        rows = [[scale(d, v) for v in row] for row in prev]
        rows[i] = [total((scale(a,u), scale(-b,mul(conj(phase),v))))
                   for u,v in zip(prev[i],prev[j])]
        rows[j] = [total((scale(b,mul(phase,u)), scale(a,v)))
                   for u,v in zip(prev[i],prev[j])]
    return rows


def physical():
    rng = Random(3128)
    spectra = [(10**7+v for v in range(7,-1,-1)),
               (9,6,4,4,4,4,4,4), (5,5,5,5,5,5,3,1), (12,4,4,4,4,4,4,1),
               (16,16,16,16,16,12,4,1), (11,9,7,6,5,4,2,1)]
    ratios = []
    for spectrum in spectra:
        mu = tuple(spectrum)
        for left_dim, right_dim, near in [(8,16,False), (16,16,True), (16,16,False)]:
            left, right = frame(left_dim, rng, near), frame(right_dim, rng, near)
            state = [total(scale(m,mul(x,y)) for m,x,y in zip(mu,a,b))
                     for a in left for b in right]
            value = correlation_purity(state)
            if not ratios or len(ratios) == 4:
                assert value == purity(state)
            ratio = value / closed(mu)
            assert 0 < ratio <= 1
            ratios.append(ratio)
    print('exact orbit points', len(ratios), 'strictly below', sum(x < 1 for x in ratios))
    print('largest ratio', max(ratios))


def cube(f):
    g = range(len(f))
    return sum(f[x]*f[x^a]*f[x^b]*f[x^a^b]*f[x^c]*f[x^a^c]*f[x^b^c]*f[x^a^b^c]
               for x,a,b,c in product(g,repeat=4))


def conditional_frames():
    rng = Random(6392)
    mu = (13,12,11,5,4,3,2,1)
    controls = [(3,4), (5,12)]
    frames = []
    for c in controls:
        rows = []
        for weight, phase in zip(c, ((1,0),(0,1))):
            unitary = frame(8,rng,False)
            rows.extend([[scale(weight,mul(phase,v)) for v in row] for row in unitary])
        frames.append(rows)
    left, right = frames
    def evaluate(left, right):
        state = [total(scale(m,mul(u,v)) for m,u,v in zip(mu,a,b)) for a in left for b in right]
        return correlation_purity(state)
    bound = closed(mu) * prod(Fraction(cube(c), sum(x*x for x in c)**4) for c in controls)
    assert evaluate(left,right) <= bound < closed(mu)
    # Replace the first frame by distinct computational syndromes.
    labels = rng.sample(range(16),8)
    distinguished = [[(int(labels[j] == i),0) for j in range(8)] for i in range(16)]
    b = [sum(x*m for (x,_),m in zip(row,mu)) for row in distinguished]
    assert evaluate(distinguished,right) <= Fraction(cube(b),sum(m*m for m in mu)**4) <= closed(mu)
    print('controlled complex frames and distinct Pauli syndromes: exact bounds passed')


def small_certificates():
    f = [11,0,1,0,9,0,0,7,0,6,0,5,4,0,0,2]
    reference = cube(sorted(f, reverse=True))
    assert (cube(f),reference) == (3697314513,7276693113)
    assert correlation_purity([(x,0) for x in f]) == Fraction(cube(f), sum(x*x for x in f)**4)
    assert all(cube([max(x,f[i^v]) if not i & (1 << (v.bit_length()-1))
                     else min(x,f[i^v]) for i,x in enumerate(f)]) >= cube(f) for v in range(1,16))
    flats = set()
    for k in range(4):
        for basis in combinations(range(1,8), k):
            s = {0}
            for h in basis:
                s |= {j^h for j in s}
            for x in range(8):
                flats.add(frozenset(j^x for j in s))
    assert [sum(len(s) == k for s in flats) for k in [1,2,4,8]] == [8,28,14,1]
    p = Fraction(1,128)
    # sqrt(p)<=1 suffices for the remainder estimate.
    assert 14 + 28*p + 8*p + p*p < 15
    assert 8*Fraction(1,32)**2 == p
    assert Fraction(7,8)**7 / (2*Fraction(9,8)) > 15*p

    outliers = [Fraction(3,4),Fraction(1,4),Fraction(1,16)]
    delta = prod(outliers)
    gaps = []
    for parity in (0,1):
        weights = [prod(v for bit,v in zip(bits,outliers) if bit)
                   for bits in product(range(2),repeat=3) if sum(bits)%2 == parity]
        for k in range(1,5):
            for subset in combinations(weights,k):
                gaps.append((sum(subset)/2)**2 - sum(x*x+delta for x in subset)/2)
    assert len(gaps)==30 and max(gaps)==Fraction(-1545,262144)
    print('15 binary sorts, affine leakage counts, radius and 30 parity tests passed')


if __name__ == '__main__':
    small_certificates()
    physical()
    conditional_frames()
