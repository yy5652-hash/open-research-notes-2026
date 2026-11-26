"""Exact fourth-moment and transfer checks for CODEX_ROUND4 (standard library)."""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod


def mul(a, b):
    x, y = a
    u, v = b
    return x*u-y*v, x*v+y*u


def conj(a):
    return a[0], -a[1]


def add(a, b):
    return a[0]+b[0], a[1]+b[1]


def norm(a):
    return a[0]**2+a[1]**2


def fourth(a):
    square = mul(a, a)
    return mul(square, square)


def paulis(left, right):
    """Hermitian Pauli matrix elements <left|i^(x.z) X^x Z^z|right>."""
    d = len(left)
    phases = ((1, 0), (0, 1), (-1, 0), (0, -1))
    for x in range(d):
        row = [mul(conj(left[j ^ x]), right[j]) for j in range(d)]
        step = 1
        while step < d:
            for k in range(0, d, 2*step):
                for j in range(k, k+step):
                    a, b = row[j], row[j+step]
                    row[j] = add(a, b)
                    row[j+step] = a[0]-b[0], a[1]-b[1]
            step *= 2
        for z, a in enumerate(row):
            yield mul(phases[(x & z).bit_count() % 4], a)


def purity(vec):
    moments = list(paulis(vec, vec))
    assert all(y == 0 for _, y in moments)
    return F(sum(x**4 for x, _ in moments), len(vec)*sum(map(norm, vec))**4)


def cb(raw):
    """Enumerate the affine words on the sorted Schmidt labels."""
    d = len(raw)
    total = 0
    for i, a, b, c in product(range(d), repeat=4):
        total += (raw[i]*raw[i ^ a]*raw[i ^ b]*raw[i ^ c]*
                  raw[i ^ a ^ b]*raw[i ^ a ^ c]*raw[i ^ b ^ c]*raw[i ^ a ^ b ^ c])
    return F(total, sum(x*x for x in raw)**4)


def mixed_state(raw, left, right):
    """Act on the padded Schmidt diagonal by independent complex Givens gates."""
    d = len(raw)
    matrix = [[(x if i == j else 0, 0) for j in range(d)] for i, x in enumerate(raw)]
    for gates in (left, right):
        for i, j, a, b, den, phase in gates:
            assert a*a+b*b == den*den and norm(phase) == 1
            old = matrix
            matrix = [[mul((den, 0), val) for val in row] for row in old]
            for k, (u, v) in enumerate(zip(old[i], old[j])):
                matrix[i][k] = add(mul((a, 0), u), mul(mul((-b, 0), conj(phase)), v))
                matrix[j][k] = add(mul(mul((b, 0), phase), u), mul((a, 0), v))
        matrix = list(zip(*matrix))
    return [v for row in matrix for v in row]


def partition_check():
    # Three edge variables; halfspaces are nonnegativity and degree <= 1.
    rows = [((-1,0,0),0), ((0,-1,0),0), ((0,0,-1),0),
            ((1,1,0),1), ((1,0,1),1), ((0,1,1),1)]
    def det(r):
        a,b,c = r
        return (a[0]*(b[1]*c[2]-b[2]*c[1]) - a[1]*(b[0]*c[2]-b[2]*c[0])
                + a[2]*(b[0]*c[1]-b[1]*c[0]))
    vertices = set()
    for three in combinations(rows, 3):
        m, rhs = zip(*three)
        if not det(m):
            continue
        x = tuple(F(det([v[:i]+(y,)+v[i+1:] for v,y in three]), det(m)) for i in range(3))
        if all(sum(s*t for s,t in zip(v,x)) <= y for v,y in rows):
            vertices.add(x)
    assert vertices == {(0,0,0),(1,0,0),(0,1,0),(0,0,1),(F(1,2),)*3}
    count = 0
    for x in product((F(0),F(1,3),F(4,5),F(1),F(5,4),F(3)), repeat=3):
        u = [t-1 for t in x]
        v = [u[i]*u[j] for i,j in combinations(range(3),2)]
        L = sum(u)
        g_pairs = [(L+w)**2-L**2/3 for w in v]
        triangle_mean = sum(x[i]*x[j]-1 for i,j in combinations(range(3),2))/2
        gap = 2*sum(w*w for w in v)-sum(v)**2
        assert sum(g_pairs)/2 - triangle_mean**2 == gap/4
        if min(u) < 0 < max(u):
            assert gap >= 0
        count += 1
    return count


def flag_check():
    # Equal integer norms avoid square roots. Both flags have all XYZ means nonzero.
    a, b = [(4,0),(2,4)], [(1,5),(1,3)]
    flag_norm = sum(map(norm,a))
    assert flag_norm == sum(map(norm,b))
    f, g = [(2,1),(0,1),(1,-2),(3,0)], [(1,-1),(2,3),(-1,2),(1,0)]
    flag_fixtures = [(a,b), ([(6,0),(0,0)],[(0,0),(0,6)]),
                     ([(6,0),(0,0)],[(6,0),(0,0)])]
    for aa,bb in flag_fixtures:
        encoded = [mul(v,flag) for branch,flags in ((f,aa),(g,bb)) for v in branch for flag in flags]
        direct = purity(encoded)
        xa = list(paulis(aa,aa)); yb = list(paulis(bb,bb)); za = list(paulis(aa,bb))
        scale = len(aa)*flag_norm**4
        c = F(sum(x[0]**2*y[0]**2 for x,y in zip(xa,yb)),scale)
        k = F(sum(norm(z)**2 for z in za),scale)
        hh = [fourth(z) for z in za]
        h = (F(sum(z[0] for z in hh),scale),F(sum(z[1] for z in hh),scale))
        assert c <= 1 and norm(h) <= k*k <= 1
        sx = sy = cross = mag = 0
        e = (0,0)
        for (x,_),(y,_),z in zip(paulis(f,f),paulis(g,g),paulis(f,g)):
            sx += x**4
            sy += y**4
            cross += x*x*y*y
            mag += norm(z)**2
            e = add(e,fourth(z))
        den = len(f)*(sum(map(norm,f))+sum(map(norm,g)))**4
        flagged = (purity(aa)*sx + purity(bb)*sy + 6*c*cross + 6*k*mag + 2*mul(h,e)[0])/den
        assert direct == flagged
        baseline = F(sx+sy+6*cross+6*mag,den)
        assert purity(f+g) == baseline+F(2*e[0],den)
        excess = direct-baseline
        assert excess <= 0 or excess**2 <= F(4*norm(e),den**2)
    # No nonidentity physical Pauli has scalar compression on the generic flag support.
    av, bv, trans = list(paulis(a,a)), list(paulis(b,b)), list(paulis(a,b))
    assert all(norm(z) for z in trans)
    assert all(x[0]*y[0] and abs(x[0]) != abs(y[0]) for x,y in zip(av[1:],bv[1:]))


def transfer(raw, lower):
    r, m = len(raw), max(raw)
    alpha = F(sum(x*x for x in raw),r*m*m)
    beta = F(sum(raw),r*m)
    p = 2*(1-lower)
    slope = 4/alpha**3*(1-7*(1-(beta+alpha*(1-p))/2))
    return p, slope


def main():
    print('Partition triples checked:', partition_check())
    flag_check()
    print('Three flag encodings: Pauli identity and phase bound exact.')
    # One fractional triangle genuinely defeats this particular linear majorant.
    assert 2*3-3**2 == -3
    raw8 = (103,102,101,100,99,98,97,80)
    f8 = cb(raw8)
    p, slope = transfer(raw8,f8)
    assert 0 < p < F(1,25) and slope > F(9,5) > 15*p
    assert F(sum(raw8)**2,8*sum(x*x for x in raw8)) < (1-F(1,2048))**2
    print('Rank 8 certificate: p_max =',p,'; slope > 9/5.')
    raw16 = (101,)+(100,)*13+(98,96)
    f16 = cb(raw16)
    assert f16 == purity([(x if i == j else 0,0) for i,x in enumerate(raw16) for j in range(16)])
    p16,s16 = transfer(raw16,F(sum(raw16)**2,16*sum(x*x for x in raw16))**4)
    assert p16 < F(1,1000) and s16 > 3
    left = [(0,12,3,4,5,(0,1)),(3,15,5,12,13,(1,0))]
    right = [(2,14,8,15,17,(0,-1)),(1,10,3,4,5,(0,1))]
    physical = purity(mixed_state(raw16,left,right))
    assert 0 < physical < f16
    print('Rank 16 independent-frame P / CB =',physical/f16)
    leaky = purity(mixed_state(raw8+(0,)*8,left,right))
    assert 0 < leaky < f8
    print('Rank 8 independent-frame 4|4 P / CB =',leaky/f8)
    wide = (17,)+(5,)*13+(2,1)
    assert purity(mixed_state(wide,left,right)) < cb(wide)
    # Each small rotation couples a different logical mode to an unused coordinate.
    # The following rotations inside the code preserve the compressed singular values.
    mild_left = [(0,9,99,20,101,(0,1)),(1,2,3,4,5,(1,0))]
    mild_right = [(2,10,9999,200,10001,(0,-1)),(3,6,5,12,13,(0,1))]
    full = mixed_state(raw8+(0,)*8,mild_left,mild_right)
    core = [full[16*i+j] for i,j in product(range(8),repeat=2)]
    lost = 1-F(sum(map(norm,core)),sum(map(norm,full)))
    nu = list(map(F,raw8))
    nu[0] *= F(99,101)
    nu[2] *= F(9999,10001)
    assert 1-sum(x*x for x in nu)/sum(x*x for x in raw8) == lost
    assert 0 < lost < p
    assert purity(full) - (1-lost)**4*purity(core) <= 15*lost**2
    assert f8 - (1-lost)**4*cb(sorted(nu,reverse=True)) >= slope*lost
    print('Direct compression: measured leakage =',lost)
    # Two independent logical bases, two flags of equal integer norm on each side.
    wide8 = (13,12,11,5,4,3,2,1)
    logical = mixed_state(wide8,[(0,4,3,4,5,(0,1)),(2,7,5,12,13,(1,0))],
                          [(1,5,8,15,17,(1,0)),(3,6,3,4,5,(0,-1))])
    flags = ([(4,0),(2,4)],[(1,5),(1,3)])
    lifted = [mul(logical[8*i+j],mul(flags[i%2][a],conj(flags[(j//4)%2][b])))
              for i,a,j,b in product(range(8),range(2),range(8),range(2))]
    flag_ratio = purity(lifted)/cb(wide8)
    assert 0 < flag_ratio < 1
    print('Rank 8 two-sided flag P / CB =',flag_ratio)
    a = F(63,64)
    e = 2*(1-a**4)
    margin = 4*(1-7*(1-a+e/2))-15*e
    assert e < F(1,4) and margin == F(181021,8388608)
    for r, holes in ((64,1),(128,2)):
        assert F(r-holes,r) == a
    print('High-rank uniform margin =',margin)


if __name__ == '__main__':
    main()
