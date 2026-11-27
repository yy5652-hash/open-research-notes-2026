"""Independent exact (Fraction) implementation: permanent by Laplace expansion with memo over column subsets."""
from fractions import Fraction as F
from functools import lru_cache
import sys

def perm_exact(M):
    n = len(M)
    if n == 0:
        return F(1)
    @lru_cache(None)
    def rec(i, used):
        if i == n:
            return F(1)
        s = F(0)
        for j in range(n):
            if not used >> j & 1 and M[i][j] != 0:
                s += M[i][j] * rec(i + 1, used | 1 << j)
        return s
    return rec(0, 0)

def sub(M, keep):
    return [[M[i][j] for j in keep] for i in keep]

def drury_versions(A):
    n = len(A)
    pa = perm_exact(A)
    pb = perm_exact(sub(A, range(1, n)))
    sZ = sum(abs(A[0][k])**2 * perm_exact(sub(A, [i for i in range(1, n) if i != k])) for k in range(1, n))  # Zhang survey: B_kk
    sP = sum(abs(A[0][k])**2 * perm_exact(sub(A, [i for i in range(n) if i != k])) for k in range(1, n))     # Paksoy: A_kk
    return pa, pb, sZ, sP


class GQ:
    """Exact Gaussian rational a + b i with Fraction parts."""
    __slots__ = ('a', 'b')
    def __init__(self, a, b=0):
        self.a = F(a); self.b = F(b)
    def __add__(s, o):
        o = o if isinstance(o, GQ) else GQ(o); return GQ(s.a + o.a, s.b + o.b)
    __radd__ = __add__
    def __sub__(s, o):
        o = o if isinstance(o, GQ) else GQ(o); return GQ(s.a - o.a, s.b - o.b)
    def __mul__(s, o):
        o = o if isinstance(o, GQ) else GQ(o); return GQ(s.a*o.a - s.b*o.b, s.a*o.b + s.b*o.a)
    __rmul__ = __mul__
    def conj(s): return GQ(s.a, -s.b)
    def abs2(s): return s.a*s.a + s.b*s.b
    def __ne__(s, o): return not (isinstance(o, (int, F)) and s.a == o and s.b == 0)
    def __abs__(s): raise TypeError('use abs2')


def perm_gq(M):
    n = len(M)
    from functools import lru_cache
    @lru_cache(None)
    def rec(i, used):
        if i == n:
            return GQ(1)
        s = GQ(0)
        for j in range(n):
            if not used >> j & 1:
                s = s + M[i][j] * rec(i + 1, used | 1 << j)
        return s
    return rec(0, 0)


def gram_gq(G):
    """G: list of r rows, each list of N GQ; returns N x N matrix G^* G exactly."""
    r, N = len(G), len(G[0])
    return [[sum((G[t][i].conj() * G[t][j] for t in range(r)), GQ(0)) for j in range(N)] for i in range(N)]


def rationalize(G, den=10**6):
    import numpy as np
    G = np.asarray(G)
    return [[GQ(F(round(z.real*den), den), F(round(z.imag*den), den)) for z in row] for row in G]


def drury_gq(A):
    n = len(A)
    s_ = lambda keep: [[A[i][j] for j in keep] for i in keep]
    pa = perm_gq(A); pb = perm_gq(s_(range(1, n)))
    assert pa.b == 0 and pb.b == 0
    sZ = F(0)
    for k in range(1, n):
        p = perm_gq(s_([i for i in range(1, n) if i != k])); assert p.b == 0
        sZ += A[0][k].abs2() * p.a
    return pa.a, A[0][0].a * pb.a, sZ
