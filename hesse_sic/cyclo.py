"""Exact arithmetic in Q(zeta), zeta = exp(i pi/18) (Phi_36 = x^12 - x^6 + 1), plus 3x3 matrix helpers.
Extracted verbatim from exact_sic_check.py (import-safe module)."""
from fractions import Fraction as Fr
import itertools, cmath, math

N = 12
class F:
    __slots__ = ("c",)
    def __init__(self, c=None):
        self.c = tuple(c) if c is not None else (Fr(0),)*N
    @staticmethod
    def const(q): return F((Fr(q),) + (Fr(0),)*(N-1))
    @staticmethod
    def zpow(k):
        k %= 36
        # zeta^k reduced using zeta^12 = zeta^6 - 1, zeta^18 = -1
        sign = 1
        if k >= 18: k -= 18; sign = -1
        c = [Fr(0)]*N
        if k < 12: c[k] = Fr(sign)
        else:  # zeta^k = zeta^(k-6) - zeta^(k-12)
            c[k-6] += sign; c[k-12] -= sign
        return F(c)
    def __add__(s, o): o = o if isinstance(o, F) else F.const(o); return F(a+b for a, b in zip(s.c, o.c))
    __radd__ = __add__
    def __neg__(s): return F(-a for a in s.c)
    def __sub__(s, o): return s + (-(o if isinstance(o, F) else F.const(o)))
    def __rsub__(s, o): return F.const(o) - s
    def __mul__(s, o):
        if not isinstance(o, F): return F(a*Fr(o) for a in s.c)
        r = [Fr(0)]*(2*N-1)
        for i, a in enumerate(s.c):
            if a:
                for j, b in enumerate(o.c):
                    if b: r[i+j] += a*b
        for k in range(2*N-2, N-1, -1):  # x^k = x^(k-6) - x^(k-12)
            if r[k]: r[k-6] += r[k]; r[k-12] -= r[k]; r[k] = Fr(0)
        return F(r[:N])
    __rmul__ = __mul__
    def conj(s):
        out = F()
        for k, a in enumerate(s.c):
            if a: out = out + F.zpow(-k)*a
        return out
    def iszero(s): return all(a == 0 for a in s.c)
    def val(s):
        z = cmath.exp(1j*math.pi/18); return sum(float(a)*z**k for k, a in enumerate(s.c))
    def inv(s):
        # solve s*t = 1 by linear algebra over Q (12x12)
        cols = []
        for k in range(N):
            cols.append((s*F.zpow(k)).c)
        A = [[cols[j][i] for j in range(N)] + [Fr(1 if i == 0 else 0)] for i in range(N)]
        for i in range(N):
            p = next(r for r in range(i, N) if A[r][i] != 0); A[i], A[p] = A[p], A[i]
            piv = A[i][i]; A[i] = [x/piv for x in A[i]]
            for r in range(N):
                if r != i and A[r][i] != 0:
                    f = A[r][i]; A[r] = [x - f*y for x, y in zip(A[r], A[i])]
        t = F([A[i][N] for i in range(N)]); assert (s*t - 1).iszero(); return t
    def __truediv__(s, o): return s*(o.inv() if isinstance(o, F) else F.const(Fr(1)/Fr(o)))

Z0, O1 = F.const(0), F.const(1)
def mat(rows): return [[x if isinstance(x, F) else F.const(x) for x in r] for r in rows]
def mm(A, B): return [[sum((A[i][k]*B[k][j] for k in range(3)), Z0) for j in range(3)] for i in range(3)]
def madd(A, B): return [[A[i][j]+B[i][j] for j in range(3)] for i in range(3)]
def msc(A, s): return [[A[i][j]*s for j in range(3)] for i in range(3)]
def dag(A): return [[A[j][i].conj() for j in range(3)] for i in range(3)]
def cj(A): return [[A[i][j].conj() for j in range(3)] for i in range(3)]
def eye(): return mat([[1,0,0],[0,1,0],[0,0,1]])
def zero(): return mat([[0]*3]*3)
def iszero(A): return all(A[i][j].iszero() for i in range(3) for j in range(3))
def colv(U, j): return [U[i][j] for i in range(3)]
def outer(u): return [[u[i]*u[j].conj() for j in range(3)] for i in range(3)]
def mval(A): return [[A[i][j].val() for j in range(3)] for i in range(3)]

