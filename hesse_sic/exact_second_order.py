"""Exact / interval certificate for the second-order (fold) condition at the Hesse SIC.  See ROUND2.md for the theorem.
Arithmetic: Q(zeta), zeta = e^{i pi/18} (cyclo.py, exact), F_p reductions (rank lower bound), mpmath.iv (PD check).
Floats are used only to *find* objects (partition into bases, pivots, an approximate optimiser); every property used in
the proof is re-checked exactly or in interval arithmetic.

Certified items:
 C1  the 72 bases are orthonormal and (1/72) sum = Phi_h(Hesse)                         [exact]
 C2  Y_a = -psi_a psi_a^dag annihilates the image of J (weights and rotations)              [exact]
 C3  rank_R J >= 71 (a 71x71 minor is nonzero mod p)  => image J = Y^perp in the 72-dim space  [exact, mod p]
 C4  stationarity: <Y, Phi_h(dE[X])> = 0 for every tangent X                                [exact]
 C5  exact feasible z_i with J z_i = Phi_h(dE[X_i]) for a slice basis X_1..X_28, and an exact
     kernel vector zeta with Q-value D > 0                                                   [exact + iv]
 C6  S = A - Z^T Hf Z is positive definite (interval Cholesky)                               [iv]
"""
if not __debug__:
    raise RuntimeError("run without -O")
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
L = len(sim); q = Fr(1, 72)

# ---------- C2: Y annihilates image J ----------
Y = [msc(outer(p), -1) for p in PSI]           # = -2 * (normalised projector)
def ip(Ys, Es): return sum((tr(mm(Ys[a], Es[a])) for a in range(9)), Z0)
g0 = ip(Y, sim[0][1])
for _, Pl in sim:
    assert (ip(Y, Pl) - g0).iszero()
    Sm = zero()
    for a in range(9): Sm = madd(Sm, comm(Pl[a], Y[a]))
    assert iszero(Sm)
log("C2 exact: <Y,P_l> equal for all l, sum_a [P_a,Y_a] = 0 for all l")
Nn = ip(Y, [msub(E, msc(eye(), tr(E)*Fr(1, 3))) for E in HES]); assert (Nn + 4).iszero(); log("N = -4 exactly")

# ---------- coordinates ----------
KB = []
for i in range(3):
    M = zero(); M[i][i] = O1; KB.append(M)
for i, j in [(0,1),(0,2),(1,2)]:
    M = zero(); M[i][j] = O1; M[j][i] = O1; KB.append(M)
    M = zero(); M[i][j] = I_; M[j][i] = -I_; KB.append(M)        # Hermitian: i(E_ji - E_ij)... (Herm.)
for M in KB: assert iszero(msub(M, dag(M)))
def coords(Es):   # 9 Hermitian -> 81 real field elements
    out = []
    for E in Es:
        out += [E[0][0], E[1][1], E[2][2]]
        for i, j in [(0,1),(0,2),(1,2)]:
            z = E[i][j]; out += [(z+z.conj())*Fr(1, 2), (z-z.conj())/(I_*2)]
    return out
cols, colinfo = [], []
for l, (_, Pl) in enumerate(sim):
    if l > 0: cols.append(coords([msub(Pl[a], sim[0][1][a]) for a in range(9)])); colinfo.append(("w", l))
for l, (_, Pl) in enumerate(sim):
    for b, K in enumerate(KB):
        cols.append(coords([msc(comm(K, Pl[a]), I_*q) for a in range(9)])); colinfo.append(("K", l, b))
ncol = len(cols); log("J built:", 81, "x", ncol)

# ---------- C3: rank lower bound mod p ----------
import sympy
p = next(x for x in range(2**30, 2**30+100000) if x % 36 == 1 and sympy.isprime(x))
g = sympy.primitive_root(p); r = pow(g, (p-1)//36, p)
assert (pow(r, 12, p) - pow(r, 6, p) + 1) % p == 0 and all(pow(r, 36//d, p) != 1 for d in (2, 3))
rp = [pow(r, k, p) for k in range(NDEG)]
def red(x): return sum((cf.numerator % p)*pow(cf.denominator % p, p-2, p)*rp[k] for k, cf in enumerate(x.c)) % p
Jp = [[red(cols[j][i]) for j in range(ncol)] for i in range(81)]
A_ = [row[:] for row in Jp]; piv_r, piv_c = [], []
rowsleft = list(range(81))
for col in range(ncol):
    pr = next((i for i in rowsleft if A_[i][col] % p), None)
    if pr is None: continue
    piv_r.append(pr); piv_c.append(col); rowsleft.remove(pr)
    inv = pow(A_[pr][col], p-2, p)
    for i in rowsleft:
        if A_[i][col]:
            f = A_[i][col]*inv % p
            A_[i] = [(x - f*y) % p for x, y in zip(A_[i], A_[pr])]
rank = len(piv_r); log("C3: rank of J mod p =", rank, "(p=%d)" % p)
assert rank >= 71

# ---------- C4: stationarity ----------
# functional X -> <Y, Phi_h(dE[X])>, dE_a = x psi^dag + psi x^dag (x = column of X/... scale irrelevant)
Gcols = [mv(madd(msc(Y[a], h), msc(eye(), (1-h)*tr(Y[a])*Fr(1, 3))), PSI[a]) for a in range(9)]
Gm = [[Gcols[a][i] for a in range(9)] for i in range(3)]          # 3 x 9
PsiM = [[PSI[a][i] for a in range(9)] for i in range(3)]
def m39_dag_mul(A, B):  # A (3x9) * B^dag (9x3)
    return [[sum((A[i][k]*B[j][k].conj() for k in range(9)), Z0) for j in range(3)] for i in range(3)]
M_ = msc(m39_dag_mul(Gm, PsiM), Fr(1, 6))     # Psi Psi^dag = 6 I
assert iszero(msub(M_, dag(M_)))
MPsi = [[sum((M_[i][k]*PsiM[k][a] for k in range(3)), Z0) for a in range(9)] for i in range(3)]
assert all((MPsi[i][a] - Gm[i][a]).iszero() for i in range(3) for a in range(9))
log("C4 exact: gradient lies in the normal space {M Psi : M Hermitian}; Hesse is stationary")

# ---------- slice basis (exact tangent vectors) ----------
def tproj(Ym):   # Y - 1/2 (Y Psi^dag + Psi Y^dag) Psi / 6
    S1 = m39_dag_mul(Ym, PsiM); S2 = m39_dag_mul(PsiM, Ym); Sx = msc(madd(S1, S2), Fr(1, 12))
    return [[Ym[i][a] - sum((Sx[i][k]*PsiM[k][a] for k in range(3)), Z0) for a in range(9)] for i in range(3)]
def rv(Ym): a = np.array([[Ym[i][k].val() for k in range(9)] for i in range(3)]); return np.concatenate([a.real.ravel(), a.imag.ravel()])
gauge = [[[sum((K[i][k]*PsiM[k][a] for k in range(3)), Z0)*I_ for a in range(9)] for i in range(3)] for K in KB]
gauge += [[[PsiM[i][a]*I_ if a == b else Z0 for a in range(9)] for i in range(3)] for b in range(9)]
cands = []
for i in range(3):
    for a in range(9):
        for u in (O1, I_):
            Ym = [[(u if (ii == i and aa == a) else Z0) for aa in range(9)] for ii in range(3)]
            cands.append(tproj(Ym))
basis = []; Mnum = np.array([rv(gv) for gv in gauge]).T
gr = np.linalg.matrix_rank(Mnum, 1e-9)
cur = Mnum
for cnd in cands:
    t = np.hstack([cur, rv(cnd)[:, None]])
    if np.linalg.matrix_rank(t, 1e-9) > np.linalg.matrix_rank(cur, 1e-9):
        cur = t; basis.append(cnd)
    if len(basis) == 28: break
log("gauge rank", gr, "slice basis size", len(basis), "total", np.linalg.matrix_rank(cur, 1e-9))
assert gr == 17 and len(basis) == 28
# transversality, certified mod p: rank(gauge) = 17 and rank(gauge + slice) = 45 = dim tangent
def rcoords(Ym): return [Ym[i][a] for i in range(3) for a in range(9)]
def rankp(vectors):
    rows = []
    for Ym in vectors:
        v = []
        for z in rcoords(Ym): v += [red((z+z.conj())*Fr(1, 2)), red((z-z.conj())/(I_*2))]
        rows.append(v)
    rk = 0; A = [r[:] for r in rows]; ncols = len(A[0])
    for col in range(ncols):
        pr_ = next((i for i in range(rk, len(A)) if A[i][col] % p), None)
        if pr_ is None: continue
        A[rk], A[pr_] = A[pr_], A[rk]; inv = pow(A[rk][col], p-2, p)
        for i in range(len(A)):
            if i != rk and A[i][col]:
                f_ = A[i][col]*inv % p; A[i] = [(x - f_*y) % p for x, y in zip(A[i], A[rk])]
        rk += 1
    return rk
assert rankp(gauge) == 17 and rankp(gauge + basis) == 45
log("transversality mod p: rank gauge = 17, rank gauge+slice = 45")

def E1(Ym):  # derivative of E_a for V = (Psi + t Y)/sqrt6 :  (y psi^dag + psi y^dag)/6
    return [msc(madd(outer([Ym[i][a] for i in range(3)], PSI[a]), outer(PSI[a], [Ym[i][a] for i in range(3)])), Fr(1, 6)) for a in range(9)]
def E2(Ya, Yb):  # symmetric bilinear second-order term of the polar retraction
    out = []
    YYb = [[sum((Ya[i][k]*Yb[j][k].conj() for k in range(9)), Z0) for j in range(3)] for i in range(3)]
    YYs = msc(madd(YYb, dag(YYb)), Fr(1, 2))          # sym part of Ya Yb^dag
    for a in range(9):
        ya = [Ya[i][a] for i in range(3)]; yb = [Yb[i][a] for i in range(3)]
        xx = msc(madd(outer(ya, yb), outer(yb, ya)), Fr(1, 12))     # (ya yb^dag + yb ya^dag)/2 /6
        wv = mv(YYs, PSI[a])
        corr = msc(madd(outer(wv, PSI[a]), outer(PSI[a], wv)), Fr(1, 72))   # 1/2 * (1/36)
        out.append(msub(xx, corr))
    return out
T1c = [coords(Phi(E1(Ym))) for Ym in basis]
for tv in T1c: assert ip(Y, Phi(E1(basis[0]))) is not None
assert all(ip(Y, Phi(E1(Ym))).iszero() for Ym in basis)
log("C4' exact: <Y, T1(X_i)> = 0 for the slice basis")

# ---------- numerical optimiser for z_i (floats) ----------
Jn = np.array([[cols[j][i].val().real for j in range(ncol)] for i in range(81)])
T1n = np.array([[x.val().real for x in tv] for tv in T1c]).T
# Q blocks per PVM (exact), H_l[b,b'] = -1/2 q <Y, sym [K_b,[K_b',P]]>
Hblk = []
for l, (_, Pl) in enumerate(sim):
    Hl = [[None]*9 for _ in range(9)]
    for b in range(9):
        for bb in range(b, 9):
            s_ = Z0
            for a in range(9):
                t1 = comm(KB[b], comm(KB[bb], Pl[a])); t2 = comm(KB[bb], comm(KB[b], Pl[a]))
                s_ = s_ + tr(mm(Y[a], madd(t1, t2)))
            val = s_*(-q*Fr(1, 4))
            Hl[b][bb] = Hl[bb][b] = val
    Hblk.append(Hl)
log("Q blocks exact")
nW = L-1; nz = ncol
Hf = np.zeros((nz, nz))
for l in range(L):
    for b in range(9):
        for bb in range(9):
            Hf[nW+9*l+b, nW+9*l+bb] = Hblk[l][b][bb].val().real
KKT = np.block([[2*Hf, Jn.T], [Jn, np.zeros((81, 81))]])
sol = np.linalg.lstsq(KKT, np.vstack([np.zeros((nz, 28)), T1n]), rcond=1e-12)[0][:nz]
log("float feasibility residual", np.abs(Jn @ sol - T1n).max())

# ---------- C5: exact correction on the pivot minor ----------
pr, pc = piv_r[:71], piv_c[:71]
Msq = [[cols[j][i] for j in pc] for i in pr]
def solve_exact(Mx, rhs_list):
    n = len(Mx); A = [row[:] + [r[i] for r in rhs_list] for i, row in enumerate(Mx)]
    m = len(rhs_list)
    for i in range(n):
        piv = next(k for k in range(i, n) if not A[k][i].iszero()); A[i], A[piv] = A[piv], A[i]
        inv = A[i][i].inv(); A[i] = [x*inv for x in A[i]]
        for k in range(n):
            if k != i and not A[k][i].iszero():
                f = A[k][i]; A[k] = [x - f*y for x, y in zip(A[k], A[i])]
        if i % 10 == 0: log("  elimination row", i)
    return [[A[i][n+j] for i in range(n)] for j in range(m)]
Zrat = [[Fr(float(sol[k, i])) for k in range(nz)] for i in range(28)]
def Jtimes(zv, rows):
    return [sum((cols[j][i]*zv[j] for j in range(nz) if (zv[j] != 0 if isinstance(zv[j], Fr) else not zv[j].iszero())), Z0) for i in rows]
rhs = []
for i in range(28):
    Jz = Jtimes(Zrat[i], pr)
    rhs.append([T1c[i][r_] - Jz[k] for k, r_ in enumerate(pr)])
# kernel direction: a rotation column outside the pivots with the largest Q-diagonal
best = max((k for k in range(nW, nz) if k not in pc), key=lambda k: Hf[k, k])
rhs.append([-cols[best][r_] for r_ in pr])
log("exact solve: 71x71 with", len(rhs), "right-hand sides")
dels = solve_exact(Msq, rhs)
Zex = []
for i in range(28):
    zv = [F.const(x) for x in Zrat[i]]
    for k, cidx in enumerate(pc): zv[cidx] = zv[cidx] + dels[i][k]
    Zex.append(zv)
zeta = [Z0]*nz; zeta[best] = O1
for k, cidx in enumerate(pc): zeta[cidx] = zeta[cidx] + dels[28][k]
# full exact verification on all 81 rows
for i in range(28):
    Jz = [sum((cols[j][r_]*Zex[i][j] for j in range(nz) if not Zex[i][j].iszero()), Z0) for r_ in range(81)]
    assert all((Jz[r_] - T1c[i][r_]).iszero() for r_ in range(81)), i
Jzeta = [sum((cols[j][r_]*zeta[j] for j in range(nz) if not zeta[j].iszero()), Z0) for r_ in range(81)]
assert all(x.iszero() for x in Jzeta)
log("C5 exact: J z_i = T1(X_i) for all 28 slice vectors, J zeta = 0")

# ---------- C6: interval PD check ----------
iv = mpmath.iv; iv.dps = 40
zr = [iv.mpf(1)]  # interval powers of zeta
ze = iv.exp(iv.mpc(0, 1)*iv.pi/18)
pw = [iv.mpc(1)]
for k in range(1, NDEG): pw.append(pw[-1]*ze)
def ivv(x): return sum((iv.mpf(cf.numerator)/cf.denominator*pw[k] for k, cf in enumerate(x.c) if cf), iv.mpc(0)).real
def ivc(x): return sum((iv.mpf(cf.numerator)/cf.denominator*pw[k] for k, cf in enumerate(x.c) if cf), iv.mpc(0))
Aex = [[None]*28 for _ in range(28)]
for i in range(28):
    for j in range(i, 28):
        Aex[i][j] = Aex[j][i] = ip(Y, Phi(E2(basis[i], basis[j])))
log("A exact")
Ziv = [[ivv(x) for x in zv] for zv in Zex]; ziv = [ivv(x) for x in zeta]
Hiv = [[[ivv(Hblk[l][b][bb]) for bb in range(9)] for b in range(9)] for l in range(L)]
def Qform(u, v):
    s_ = iv.mpf(0)
    for l in range(L):
        o = nW+9*l
        for b in range(9):
            if u[o+b] == 0: continue
            for bb in range(9):
                s_ += u[o+b]*Hiv[l][b][bb]*v[o+bb]
    return s_
S = [[None]*28 for _ in range(28)]
for i in range(28):
    for j in range(i, 28):
        S[i][j] = S[j][i] = ivv(Aex[i][j]) - Qform(Ziv[i], Ziv[j])
Dq = Qform(ziv, ziv)
log("D = zeta^T Q zeta in", Dq)
assert Dq.a > 0
# interval Cholesky
Lc = [[iv.mpf(0)]*28 for _ in range(28)]; minpiv = None
for i in range(28):
    for j in range(i+1):
        s_ = S[i][j] - sum((Lc[i][k]*Lc[j][k] for k in range(j)), iv.mpf(0))
        if i == j:
            assert s_.a > 0, ("not PD at", i, s_)
            minpiv = s_ if minpiv is None or s_.a < minpiv.a else minpiv
            Lc[i][i] = iv.sqrt(s_)
        else:
            Lc[i][j] = s_/Lc[j][j]
log("C6 interval Cholesky succeeded; smallest pivot", minpiv)
Sm = np.array([[float(mpmath.mpf(S[i][j].mid)) for j in range(28)] for i in range(28)])
Gram = np.array([[np.dot(rv(basis[i]), rv(basis[j]))/6 for j in range(28)] for i in range(28)])   # metric of X = Y/sqrt6
ev = np.linalg.eigvalsh(np.linalg.solve(np.linalg.cholesky(Gram), np.linalg.solve(np.linalg.cholesky(Gram), Sm).T))
log("generalised eigenvalues of S w.r.t. slice metric (curvature x |N|):", np.round(np.sort(ev), 6), " |N| =", abs(Nn.val()))
json.dump(dict(p=p, rank=rank, D=str(Dq), minpivot=str(minpiv), eig_over_N=list(np.sort(ev)/abs(Nn.val().real))),
          open("logs/exact_second_order.json", "w"))
log("ALL SECOND-ORDER CHECKS PASSED")
