"""Shared exact objects (copied from exact_second_order.py, C1 part): field helpers, Hesse vectors PSI, Cobucci 72-basis simulation sim."""
import itertools, sys, time, json
from fractions import Fraction as Fr
import numpy as np, mpmath
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cyclo import F, N as NDEG
T0 = time.time()
def log(*a): print("[%6.1fs]" % (time.time()-T0), *a, flush=True)

Z0, O1 = F.const(0), F.const(1)
def mat(rows): return [[x if isinstance(x, F) else F.const(x) for x in r] for r in rows]
def mm(A, B): return [[sum((A[i][k]*B[k][j] for k in range(3)), Z0) for j in range(3)] for i in range(3)]
def madd(A, B): return [[A[i][j]+B[i][j] for j in range(3)] for i in range(3)]
def msub(A, B): return [[A[i][j]-B[i][j] for j in range(3)] for i in range(3)]
def msc(A, s): return [[A[i][j]*s for j in range(3)] for i in range(3)]
def dag(A): return [[A[j][i].conj() for j in range(3)] for i in range(3)]
def eye(): return mat([[1,0,0],[0,1,0],[0,0,1]])
def zero(): return mat([[0]*3]*3)
def iszero(A): return all(A[i][j].iszero() for i in range(3) for j in range(3))
def outer(u, v=None):
    v = u if v is None else v
    return [[u[i]*v[j].conj() for j in range(3)] for i in range(3)]
def mv(A, v): return [sum((A[i][k]*v[k] for k in range(3)), Z0) for i in range(3)]
def tr(A): return A[0][0]+A[1][1]+A[2][2]
def comm(A, B): return msub(mm(A, B), mm(B, A))
def fval(A): return np.array([[A[i][j].val() for j in range(3)] for i in range(3)])
def vval(v): return np.array([x.val() for x in v])

w = F.zpow(12); I_ = F.zpow(9)
X = mat([[0,0,1],[1,0,0],[0,1,0]]); Zm = mat([[1,0,0],[0,w,0],[0,0,w*w]])
def mpw(A, k):
    R = eye()
    for _ in range(k % 3): R = mm(R, A)
    return R
LAB = [(a, b) for a in range(3) for b in range(3)]
DD = {p: mm(mpw(X, p[0]), mpw(Zm, p[1])) for p in LAB}
c = (F.zpow(2)+F.zpow(-2))*Fr(1, 2); h = (1+4*c)*Fr(1, 6)

# ---------- Hesse POVM: psi_a = D_a (0,1,-1), E_a = psi psi^dag / 6 ----------
phi0 = [Z0, O1, F.const(-1)]
PSI = [mv(DD[a], phi0) for a in LAB]
HES = [msc(outer(p), Fr(1, 6)) for p in PSI]
def Phi(Es, v=h): return [madd(msc(E, v), msc(eye(), (1-v)*tr(E)*Fr(1, 3))) for E in Es]

# ---------- C1: Clifford-orbit simulation ----------
V = mat([[w,0,0],[0,1,0],[0,0,1]])
nn = mat([[1, w.conj(), w.conj()],[w, 1, 1],[w, 1, 1]])          # 3 nu nu^dag
W = madd(eye(), msc(nn, (w-1)*Fr(1, 3)))
def key(M):
    a = fval(M).ravel(); k = int(np.argmax(np.abs(a) > 1e-9)); ph = a[k]/abs(a[k])
    return tuple(np.round(a/ph, 7))
grp = {key(eye()): eye()}; fr = [eye()]
while fr:
    new = []
    for A in fr:
        for g in (V, W):
            B = mm(g, A); k = key(B)
            if k not in grp: grp[k] = B; new.append(B)
    fr = new
SL = list(grp.values()); assert len(SL) == 24, len(SL)
def try_xi(sgn):
    xi = [F.const(Fr(1, 3)), F.zpow(-10*sgn)*Fr(2, 3), F.zpow(10*sgn)*Fr(2, 3)]
    vecs = [(a, mv(DD[a], mv(s, xi))) for a in LAB for s in SL]
    num = np.array([vval(v) for _, v in vecs])
    G = np.abs(num.conj() @ num.T); orth = G < 1e-9
    n = len(vecs); used = [False]*n; bases = []
    def solve():
        try: i = used.index(False)
        except ValueError: return True
        cand = [j for j in range(i+1, n) if not used[j] and orth[i, j]]
        for j, k in itertools.combinations(cand, 2):
            if orth[j, k] and not used[k]:
                for t in (i, j, k): used[t] = True
                bases.append((i, j, k))
                if solve(): return True
                bases.pop()
                for t in (i, j, k): used[t] = False
        return False
    assert solve()
    sim = []
    for b in bases:
        P = {a: zero() for a in LAB}
        for t in b: P[vecs[t][0]] = madd(P[vecs[t][0]], outer(vecs[t][1]))
        sim.append(([vecs[t][1] for t in b], [P[a] for a in LAB]))
    tot = [zero() for _ in LAB]
    for _, Pl in sim:
        for i in range(9): tot[i] = madd(tot[i], msc(Pl[i], Fr(1, 72)))
    tgt = Phi(HES)
    return sim, all(iszero(msub(tot[i], tgt[i])) for i in range(9))
sim, ok = try_xi(1)
if not ok: sim, ok = try_xi(-1)
assert ok, "C1 failed"
for vs, _ in sim:            # orthonormality exactly
    for i in range(3):
        for j in range(3):
            ip = sum((vs[i][k].conj()*vs[j][k] for k in range(3)), Z0)
            assert (ip - (1 if i == j else 0)).iszero()
log("C1 exact: 72 orthonormal bases, sum/72 = Phi_h(Hesse)")

def det3(A):
    return (A[0][0]*(A[1][1]*A[2][2]-A[1][2]*A[2][1]) - A[0][1]*(A[1][0]*A[2][2]-A[1][2]*A[2][0])
            + A[0][2]*(A[1][0]*A[2][1]-A[1][1]*A[2][0]))
