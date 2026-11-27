"""Exact certificates for round 10. Run with Python 3 and assertions enabled."""
from fractions import Fraction as Q
from itertools import permutations
from math import comb, factorial, prod
from random import Random


def self_norm(v):
    a = 1 + v*v
    return 120*a**5 + 240*v**5 + 150*a**3*v*v + 100*a*v**4


def bounds():
    minima = []
    for start, h, d in [(0, 2, Q(4, 3)), (50, 1, Q(2))]:
        ratios = []
        for i in range(start, start+50):
            lo, hi = Q(i, 100), Q(i+1, 100)
            for q in range(6):
                for j in range(q+1):
                    coupling = hi**2 if q == 5 and j in (0, 5) else 0
                    row = 120*(comb(j+5, 5) + lo**5*comb(q-j+5, 5) - coupling)
                    assert row > 0
                    r = row**2 / (self_norm(h*hi) * 4**j * d**(2*(q-j)))
                    assert r > 2
                    ratios.append((r, i, q, j))
        minima.append(min(ratios))
    print("2100 squared row ratios; minima with (cell,q,j):", *minima)
    for j, a in [(2, 10), (3, 40), (4, 105)]:
        b = Q(a, 226)
        assert j > 5*b and 1+j+26*b >= 2**j
        for p in range(6):
            assert comb(p+j, j) >= 1+j*p+b*(comb(p+5, 5)-1-5*p)
    for j in range(6):
        assert 24*comb(2+j, j)+11*comb(3+j, j) >= 35*2**j


def permanent(rows):
    """Last-row expansion indexed by the used columns."""
    table = [1]
    for mask in range(1, 1 << len(rows)):
        row = rows[mask.bit_count()-1]
        table.append(sum(row[j]*table[mask ^ (1 << j)]
                         for j in range(len(row)) if mask & (1 << j)))
    return table[-1]


# Integer polynomials modulo z^5-1, subsequently evaluated at a primitive root.
def cyclic(values):
    out = [0]*5
    for degree, coefficient in values:
        out[degree % 5] += coefficient
    return tuple(out)


def multiply(a, b):
    return cyclic((i+j, x*y) for i,x in enumerate(a) for j,y in enumerate(b) if x and y)


def add(a, b):
    return tuple(x+y for x,y in zip(a,b))


def rational_at_root(a):
    assert len(set(a[1:])) == 1
    return a[0]-a[1]


def cyclic_permanent(rows):
    table = [cyclic([(0, 1)])]
    for mask in range(1, 1 << len(rows)):
        row = rows[mask.bit_count()-1]
        total = (0,)*5
        for j, entry in enumerate(row):
            if mask & (1 << j):
                total = add(total, multiply(entry, table[mask ^ (1 << j)]))
        table.append(total)
    return rational_at_root(table[-1])


def pentagon_example():
    def gram(a, b):
        i, left = divmod(a, 2)
        j, right = divmod(b, 2)
        if not left and not right:
            return cyclic([(0, 4), (j-i, 1)])
        if left and right:
            return cyclic([(0, 1+16*(5*(i == j)-1)), (2*(j-i), 1)])
        return cyclic([(0, 2), (2*j-i if not left else j-2*i, 1)])

    raw = [[gram(a, b) for b in range(10)] for a in range(10)]
    coarse = [[add(multiply(raw[2*i][2*j], raw[2*i+1][2*j+1]),
                   multiply(raw[2*i][2*j+1], raw[2*i+1][2*j]))
               for j in range(5)] for i in range(5)]
    f, c = cyclic_permanent(raw), cyclic_permanent(coarse)
    assert f > 0 and c > 0 and f*f > 2*c*c
    print("rank-six cyclotomic example F,C,F/C:", f, c, Q(f, c))
    # Independent check of the self-norm polynomial directly by 5! permutations.
    for v in range(11):
        total = (0,)*5
        for perm in permutations(range(5)):
            term = cyclic([(0, 1)])
            for i, j in enumerate(perm):
                term = multiply(term, cyclic([(0, 1+v*v), (i-j, v), (j-i, v)]))
            total = add(total, term)
        assert rational_at_root(total) == self_norm(v)


def occupations(vectors):
    dim = len(vectors[0])
    poly = {(0,)*dim: 1}
    for vector in vectors:
        result = {}
        for mon, coefficient in poly.items():
            for j, entry in enumerate(vector):
                if entry:
                    key = mon[:j]+(mon[j]+1,)+mon[j+1:]
                    result[key] = result.get(key, 0)+entry*coefficient
        poly = result
    norm = [0]*6
    for mon, coefficient in poly.items():
        norm[mon[0]] += coefficient**2 * prod(map(factorial, mon))
    return norm


def gram(vectors):
    return [[sum(x*y for x,y in zip(a,b)) for b in vectors] for a in vectors]


def paired_values(raw):
    packet = [[raw[i][j]*raw[i+5][j+5]+raw[i+5][j]*raw[i][j+5]
               for j in range(5)] for i in range(5)]
    return permanent(raw), permanent(packet)


def two_failed_bounds():
    x = [[2*j**3+1, 16, 16*j, 16*(j*j-2)] for j in range(-2, 3)]
    mass = occupations(x)
    moments = [Q(sum(comb(p,k)*mass[p] for p in range(k,6)), sum(mass))
               for k in range(6)]
    assert all(0 < v < 1 for v in moments[1:])
    a = gram(x)
    xy = [[s[0]*v[0] for v in x] for s in x]
    raw = [[2*v for v in a[i]]+xy[i] for i in range(5)]
    raw += [xy[i]+[2*v for v in a[i]] for i in range(5)]
    f, c = paired_values(raw)
    scaled_fine = sum(m*m*Q(1,4)**k for k,m in enumerate(moments))
    assert f == 2**10*sum(mass)**2*scaled_fine
    tilt = sum(m*Q(1,4)**k for k,m in enumerate(moments))
    assert scaled_fine < tilt
    self_ratio = Q(permanent([[v*v for v in row] for row in a]), sum(mass)**2)
    assert scaled_fine**2 > 9*self_ratio*tilt**2
    # Two orthonormal layers sharing their respective uniform unit directions.
    unit_moments = [Q(factorial(k)*comb(5,k), 5**k) for k in range(6)]
    fine = sum(m*m for m in unit_moments)
    assert fine < sum(unit_moments)
    assert fine > sum(Q(factorial(k)*comb(5,k), 25**k) for k in range(6))
    assert all(v for row in raw for v in row) and f > c > 0
    print("two failed one-sided bounds, rank-eight F/C:", Q(f,c))


def probes():
    rng = Random(501010)
    def vectors(rank, count):
        rows = []
        while len(rows) < count:
            row = [rng.randrange(-2, 3) for _ in range(rank)]
            if any(row):
                rows.append(row)
        return rows

    passes, ratios = 0, []
    for trial in range(48):
        x, y = vectors(4, 5), vectors(4, 5)
        if trial % 3 == 0:
            for row in x:
                row[0] = 5 if row[0] >= 0 else -5
        a, b = gram(x), gram(y)
        px, py = occupations(x), occupations(y)
        assert sum(px) == permanent(a) and sum(py) == permanent(b)
        # Twice the full Gram, principal cosine 1/2 between coordinate-zero rays.
        xy = [[s[0]*v[0] for v in y] for s in x]
        raw = [[2*v for v in a[i]]+xy[i] for i in range(5)]
        raw += [[xy[j][i] for j in range(5)]+[2*v for v in b[i]] for i in range(5)]
        f, c = paired_values(raw)
        factor = sum(px[p]*py[q]*sum(comb(p,k)*comb(q,k)*4**(5-k)
                                     for k in range(min(p,q)+1))
                     for p in range(6) for q in range(6))
        assert f == factor and f >= c > 0
        ratios.append(Q(f,c))
        def test(s):
            return (sum(i*v for i,v in enumerate(s)) >= sum(s)
                    and sum(comb(i+5,5)*v for i,v in enumerate(s)) >= 32*sum(s))
        passes += test(px) or test(py)
    print("48 signed rank-one probes; pass either moment test:", passes, "min F/C:", min(ratios))
    general = []
    for i in range(24):
        f, c = paired_values(gram(vectors(5+i%4, 10)))
        assert f >= c > 0
        general.append(Q(f,c))
    print("24 unrestricted real Gram probes; min F/C:", min(general))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    probes()
    pentagon_example()
    bounds()
    two_failed_bounds()
