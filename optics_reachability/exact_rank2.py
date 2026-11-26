"""Second, independent exact certificate (pure Python Fractions, Gaussian rationals, permanent formula).
Rational unitary = product of rational Givens rotations and rational phases (exactly unitary, checked)."""
from fractions import Fraction as F
import itertools, math, json

class G:
    __slots__ = ("r", "i")
    def __init__(s, r, i=F(0)): s.r = F(r); s.i = F(i)
    def __add__(s, o): o = o if isinstance(o, G) else G(o); return G(s.r + o.r, s.i + o.i)
    __radd__ = __add__
    def __sub__(s, o): o = o if isinstance(o, G) else G(o); return G(s.r - o.r, s.i - o.i)
    def __neg__(s): return G(-s.r, -s.i)
    def __mul__(s, o): o = o if isinstance(o, G) else G(o); return G(s.r * o.r - s.i * o.i, s.r * o.i + s.i * o.r)
    __rmul__ = __mul__
    def conj(s): return G(s.r, -s.i)
    def iszero(s): return s.r == 0 and s.i == 0

def matmul(A, B):
    n, m, p = len(A), len(B), len(B[0])
    return [[sum((A[i][k] * B[k][j] for k in range(m)), G(0)) for j in range(p)] for i in range(n)]
def eye(n): return [[G(1) if i == j else G(0) for j in range(n)] for i in range(n)]
def givens(n, a, b, p, q, r, s, d):
    M = eye(n); al = G(F(p, d), F(q, d)); be = G(F(r, d), F(s, d))
    M[a][a] = al; M[a][b] = -be.conj(); M[b][a] = be; M[b][b] = al.conj(); return M
def phase(n, a, p, q, d):
    M = eye(n); M[a][a] = G(F(p, d), F(q, d)); return M

QUADS = [(1, 2, 2, 4, 5), (2, 3, 6, 0, 7), (1, 2, 4, 10, 11), (2, 4, 5, 6, 9), (4, 2, 2, 1, 5), (6, 2, 3, 0, 7)]
U = eye(5); k = 0
for a, b in [(0, 1), (1, 2), (2, 3), (3, 4), (0, 2), (1, 3), (2, 4), (0, 3), (1, 4), (0, 4), (0, 1), (2, 3), (1, 2), (3, 4)]:
    p, q, r, s, d = QUADS[k % len(QUADS)]; k += 1
    U = matmul(givens(5, a, b, p, q, r, s, d), U)
    U = matmul(phase(5, k % 5, 3, 4, 5) if k % 2 else phase(5, k % 5, 5, 12, 13), U)
UU = matmul(U, [[U[j][i].conj() for j in range(5)] for i in range(5)])
assert all((UU[i][j] - (G(1) if i == j else G(0))).iszero() for i in range(5) for j in range(5)), "not unitary"

BASIS = sorted([n for n in itertools.product(range(4), repeat=3) if sum(n) == 3], reverse=True)
NF = [math.prod(math.factorial(x) for x in n) for n in BASIS]
def perm(A):
    tot = G(0)
    for sgm in itertools.permutations(range(4)):
        pr = G(1)
        for i in range(4): pr = pr * A[i][sgm[i]]
        tot = tot + pr
    return tot
def coeffs(M):   # M: 4 x 5 (rows = input 1..4); returns Perm/n! = [x^n] f  (amplitude = sqrt(n!) * this)
    out = []
    for n, nf in zip(BASIS, NF):
        cols = [j for j in range(3) for _ in range(n[j])] + [3]
        A = [[M[i][c] for c in cols] for i in range(4)]
        pv = perm(A); out.append(G(pv.r / nf, pv.i / nf))
    return out
def dcoeffs(M, W):   # directional derivative: permanent is multilinear in rows
    tot = [G(0)] * 10
    for k in range(4):
        Mk = [row[:] for row in M]; Mk[k] = W[k][:]
        tot = [a + b for a, b in zip(tot, coeffs(Mk))]
    return tot

f = coeffs(U[:4])
ff = sum((F(nf) * (c.r * c.r + c.i * c.i) for c, nf in zip(f, NF)), F(0))
cols = []
for a in range(5):
    for b in range(5):
        Gm = [[G(0)] * 5 for _ in range(5)]
        if a == b: Gm[a][a] = G(0, 1)
        elif a < b: Gm[a][b] = G(1); Gm[b][a] = G(-1)
        else: Gm[a][b] = G(0, 1); Gm[b][a] = G(0, 1)
        W = matmul(Gm, U)[:4]
        df = dcoeffs(U[:4], W)
        ip = sum((F(nf) * (c.r * d.r + c.i * d.i) for c, d, nf in zip(f, df, NF)), F(0))  # Re<f,df>_w
        lam = ip / ff
        d = [dd - c * G(lam) for dd, c in zip(df, f)]
        cols.append([x.r for x in d] + [x.i for x in d])
J = [[cols[c][r] for c in range(25)] for r in range(20)]

def rank_and_pivots(A):
    A = [row[:] for row in A]; m, n = len(A), len(A[0]); piv = []; r = 0
    for c in range(n):
        p = next((i for i in range(r, m) if A[i][c] != 0), None)
        if p is None: continue
        A[r], A[p] = A[p], A[r]
        for i in range(m):
            if i != r and A[i][c] != 0:
                fct = A[i][c] / A[r][c]; A[i] = [x - fct * y for x, y in zip(A[i], A[r])]
        piv.append(c); r += 1
    return r, piv
def det(A):
    A = [row[:] for row in A]; n = len(A); d = F(1)
    for c in range(n):
        p = next((i for i in range(c, n) if A[i][c] != 0), None)
        if p is None: return F(0)
        if p != c: A[c], A[p] = A[p], A[c]; d = -d
        d *= A[c][c]
        for i in range(c + 1, n):
            fct = A[i][c] / A[c][c]; A[i] = [x - fct * y for x, y in zip(A[i], A[c])]
    return d

rk, colpiv = rank_and_pivots(J)
JT = [[J[r][c] for r in range(20)] for c in range(25)]
_, rowpiv = rank_and_pivots(JT)
minor = [[J[r][c] for c in colpiv] for r in rowpiv]
dm = det(minor)
print("exact rank", rk, "rows", rowpiv, "cols", colpiv)
print("det(19x19 minor) =", dm, " nonzero:", dm != 0)
json.dump({"U": [[[str(z.r), str(z.i)] for z in row] for row in U], "rank": rk, "rows": rowpiv, "cols": colpiv,
           "minor_det": str(dm),
           "note": "J_rat rows: 0-9 Re, 10-19 Im of [x^n](df - Re<f,df>_w/<f,f>_w f), w = n!; true J = diag(sqrt(n!)) J_rat/||phi||;"
                   " columns: generator index a*5+b, G = iE_aa (a=b), E_ab-E_ba (a<b), i(E_ab+E_ba) (a>b), delta U = G U"},
          open("exact_rank_certificate2.json", "w"), indent=0)
