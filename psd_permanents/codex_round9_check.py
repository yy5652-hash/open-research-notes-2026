"""Exact finite checks for CODEX_ROUND9. Standard library, Gaussian integers."""
from fractions import Fraction
from itertools import permutations
from math import factorial, prod
from random import Random
from typing import NamedTuple


class G(NamedTuple):
    r: int
    i: int = 0

    def __add__(self, b):
        if isinstance(b, int):
            return G(self.r + b, self.i)
        return G(self.r + b.r, self.i + b.i)

    __radd__ = __add__

    def __mul__(self, b):
        if isinstance(b, int):
            return G(self.r * b, self.i * b)
        return G(self.r * b.r - self.i * b.i, self.r * b.i + self.i * b.r)

    __rmul__ = __mul__

    def conj(self):
        return G(self.r, -self.i)

    def norm(self):
        return self.r**2 + self.i**2


def dot(x, y):
    return sum((a.conj() * b for a, b in zip(x, y)), G(0))


def gram(v):
    return [[dot(x, y) for y in v] for x in v]


def permanent(a):
    # Row subset recurrence; no conjugation on permutation products.
    n = len(a)
    dp = [G(0)] * (1 << n)
    dp[0] = G(1)
    for mask in range(1, 1 << n):
        row = a[mask.bit_count() - 1]
        for j in range(n):
            if mask >> j & 1:
                dp[mask] += dp[mask ^ (1 << j)] * row[j]
    return dp[-1]


def fine_coarse(a):
    ix = range(0, len(a), 2)
    p = [[a[i][j] * a[i+1][j+1] + a[i][j+1] * a[i+1][j] for j in ix] for i in ix]
    f, c = permanent(a), permanent(p)
    assert f.i == c.i == 0
    return f.r, c.r


def coefficients(values):
    # Convert the Newton forward basis to monomials on 0,...,n.
    out = [Fraction(0)] * len(values)
    basis = [Fraction(1)]
    for j in range(len(out)):
        for k, v in enumerate(basis):
            out[k] += values[0] * v
        values = [b-a for a, b in zip(values, values[1:])]
        basis = [(a-j*b)/(j+1) for a, b in zip([0]+basis, basis+[0])]
    assert all(x.denominator == 1 for x in out)
    return [int(x) for x in out]


def add_gram(a, d, t):
    return [[x + t*y for x, y in zip(row, inc)] for row, inc in zip(a, d)]


def angle_data(a):
    n = len(a)
    square = lambda i,j: Fraction(a[i][j].norm(), a[i][i].r*a[j][j].r)
    return sum(square(i,j) for i in range(n) for j in range(n)), max(square(i,i+1) for i in range(0,n,2))


def aligned_sample(a, y, d):
    old = gram([v for partner in y for v in (a, partner)])
    residual = gram(d)
    assert all(z.i == 0 and z.r >= 0 for row in residual for z in row)
    m = len(y)
    inc = [[G(0) if i % 2 or j % 2 else residual[i//2][j//2]
            for j in range(2*m)] for i in range(2*m)]
    f, c = zip(*(fine_coarse(add_gram(old,inc,t)) for t in range(m+2)))
    fc, cc = coefficients(f[:-1]), coefficients(c[:-1])
    assert all(sum(v*(m+1)**k for k,v in enumerate(co)) == last
               for co,last in ((fc,f[-1]),(cc,c[-1])))
    assert all(x >= factorial(m-l)*z >= 0 for l,(x,z) in enumerate(zip(fc,cc)))
    return add_gram(old,inc,1), fc, cc


def determinant(a):
    return sum(((-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p))) *
                prod(a[i][j] for i,j in enumerate(p)) for p in permutations(range(len(a)))), G(0))


def dense_example():
    a = [G(1)]*4
    y = [[G(8*(i==j) + 1, (i+2*j)%3-1) for j in range(4)] for i in range(4)]
    y.append([G(3,1),G(-4,2),G(5,-2),G(-2,3)])
    d = [[G(8*(i==j)+1) for j in range(4)] for i in range(4)] + [[G(4)]*4]
    mat, f, c = aligned_sample(a,y,d)
    minors = []
    for i in range(5):
        dy = determinant(y[:i]+y[i+1:])
        dd = determinant(d[:i]+d[i+1:])
        minors.append(dy.norm()*dd.norm())
    assert min(minors) > 0
    assert all(z != G(0) for row in mat for z in row)
    tri = mat[1][3]*mat[3][5]*mat[5][1]
    assert tri.i != 0
    print("dense F_l",f,"C_l",c)
    print("eight-atom deletion determinants",minors)
    print("purity, max cosine squared",angle_data(mat),"triangle",tri,"ratio",Fraction(sum(f),sum(c)))


def cofactor_orientation():
    a = [[G(1),G(0,1)],[G(0,1),G(2)],[G(1),G(1,1)]]
    b = [[G(2),G(1)],[G(1,1),G(0,1)],[G(0,1),G(1)]]
    w = [[x*y for x in u for y in v] for u,v in zip(a,b)]
    t = [G(1,1),G(2),G(0,-1),G(1)]
    d = gram(w)
    def minor(i,j):
        return permanent([[v for s,v in enumerate(row) if s!=j] for r,row in enumerate(d) if r!=i])
    h = [dot(v,t) for v in w]
    def border(correct):
        return permanent(d)*dot(t,t) + sum(h[i].conj()*minor(j,i)*h[j] if correct else
               h[i].conj()*minor(i,j)*h[j] for i in range(3) for j in range(3))
    assert permanent(gram(w+[t])) == border(True) == G(16861)
    assert border(False) == G(18677)


def phase_obstruction():
    a = [G(int(j==0)) for j in range(6)]
    y = [[G(int(j==0 or j==i+1)) for j in range(6)] for i in range(5)]
    old = gram([v for partner in y for v in (a,partner)])
    lam = [G(1),G(-1),G(0,1),G(0,1),G(0,-2)]
    assert sum(lam) == G(0)
    d = gram([[z] for z in lam])
    inc = [[G(0) if i%2 or j%2 else d[i//2][j//2] for j in range(10)] for i in range(10)]
    f,c = zip(*(fine_coarse(add_gram(old,inc,t)) for t in range(7)))
    fc,cc = coefficients(f[:6]),coefficients(c[:6])
    assert (fc[1],cc[1]) == (0,5696)
    assert sum(v*6**j for j,v in enumerate(fc)) == f[-1]
    assert sum(v*6**j for j,v in enumerate(cc)) == c[-1]
    print("signed residual, degree-one fine/coarse",fc[1],cc[1])


def main():
    rng = Random(91733)
    def random_vectors(n, k):
        return [[G(rng.randrange(-2,3),rng.randrange(-2,3)) for _ in range(k)] for _ in range(n)]
    ratios = []
    for r in range(5,9):
        for _ in range(5):
            f,c = fine_coarse(gram(random_vectors(10,r)))
            assert f >= c > 0
            ratios.append(Fraction(f,c))
    print("20 unrestricted probes, minimum ratio",min(ratios))
    cofactor_orientation()
    print("complex border direct/correct/reversed: 16861/16861/18677")
    for m in (2,3,4,5,6):
        for _ in range(2):
            aligned_sample(random_vectors(1,3)[0],random_vectors(m,3),
                           [[G(rng.randrange(4)) for _ in range(3)] for _ in range(m)])
    print("10 aligned polynomial probes through six packets passed")
    dense_example()
    phase_obstruction()
    a = gram(random_vectors(10,5))
    incs = []
    for i in (0,2):
        d = gram(random_vectors(2,2))
        incs.append([[d[r-i][s-i] if i<=r<i+2 and i<=s<i+2 else G(0) for s in range(10)] for r in range(10)])
    grid = []
    for t in range(3):
        row = []
        for u in range(3):
            f,c = fine_coarse(add_gram(add_gram(a,incs[0],t),incs[1],u))
            row.append(f-c)
        grid.append(coefficients(row))
    terms = [x for j,col in enumerate(zip(*grid)) for i,x in enumerate(coefficients(col)) if i+j]
    assert min(terms) >= 0
    print("eight nonconstant two-block coefficients, minimum",min(terms))
    for t in range(4):
        b = [[G(int(i==j)) for j in range(10)] for i in range(10)]
        b[0][0] = b[2][2] = G(1+t)
        b[0][2] = b[2][0] = G(1-t)
        f,c = fine_coarse(b)
        assert f-c == (1-t)**2
    print("cross-packet gaps at t=0,1,2,3: 1,0,1,4")


if __name__ == "__main__":
    main()
