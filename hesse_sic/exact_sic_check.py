"""Second, independent, EXACT implementation: the projective simulation of Phi_h(E_theta) for qutrit SICs,
in the cyclotomic field Q(zeta), zeta = exp(i pi/18) (Phi_36(x) = x^12 - x^6 + 1), at theta = k pi/18, k = 0..4.
Since the residual (sum_l q_l P_{a|l}(theta) - Phi_h(E_theta)_a) is a trigonometric polynomial in theta with
frequencies in {-2,...,2} (see PROOF_SIC.md), exact vanishing at 5 distinct points of [0, 2pi) implies it vanishes
identically. Pure Python Fractions; no numerics enter any equality test (floats are used only to *search* labels)."""
from fractions import Fraction as Fr
import itertools, cmath, math

if not __debug__:
    raise RuntimeError("run without -O: the checks are assertions")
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

w = F.zpow(12)
X = mat([[0,0,1],[1,0,0],[0,1,0]]); Zm = mat([[1,0,0],[0,w,0],[0,0,w*w]])
def mp(A, k):
    R = eye()
    for _ in range(k % 3): R = mm(R, A)
    return R
LABELS = [(a, b) for a in range(3) for b in range(3)]
DD = {p: mm(mp(X, p[0]), mp(Zm, p[1])) for p in LABELS}
def diag(*d): return mat([[d[0],0,0],[0,d[1],0],[0,0,d[2]]])
c = (F.zpow(2) + F.zpow(-2))*Fr(1, 2)          # cos(pi/9)
h = (1 + 4*c)*Fr(1, 6)

# ---- basis U for ensemble 1: U = M' G^{-1/2}, M' = [f, Zf, Xf], f = (0,1,-1)
f = [F.const(0), F.const(1), F.const(-1)]
def mv(A, v): return [sum((A[i][k]*v[k] for k in range(3)), Z0) for i in range(3)]
cols = [f, mv(Zm, f), mv(X, f)]
Mp = [[cols[j][i] for j in range(3)] for i in range(3)]
G = mm(dag(Mp), Mp)
s = [F.zpow(1)+F.zpow(-1), F.zpow(7)+F.zpow(-7), -(F.zpow(13)+F.zpow(-13))]  # 2|cos((1+6k)pi/18)|
mu = [x*x for x in s]
for m_ in mu:  # each mu_k is an eigenvalue: det(G - mu I) = 0
    A = madd(G, msc(eye(), -m_))
    det = (A[0][0]*(A[1][1]*A[2][2]-A[1][2]*A[2][1]) - A[0][1]*(A[1][0]*A[2][2]-A[1][2]*A[2][0])
           + A[0][2]*(A[1][0]*A[2][1]-A[1][1]*A[2][0]))
    assert det.iszero()
Gm12 = zero()
for k in range(3):
    T = eye()
    for j in range(3):
        if j != k: T = mm(T, msc(madd(G, msc(eye(), -mu[j])), (mu[k]-mu[j]).inv()))
    Gm12 = madd(Gm12, msc(T, s[k].inv()))
U = mm(Mp, Gm12)
assert iszero(madd(mm(dag(U), U), msc(eye(), -1))), "U not unitary"
u0 = [F.const(Fr(1,3)), F.const(Fr(-2,3)), F.const(Fr(-2,3))]
c2 = [u0, mv(X, u0), mv(X, mv(X, u0))]
U2 = [[c2[j][i] for j in range(3)] for i in range(3)]
assert iszero(madd(mm(dag(U2), U2), msc(eye(), -1)))
print("exact: U, U2 unitary; mu_k eigenvalues of G")

def seed(B, labs):
    R = zero()
    for j, p in enumerate(labs):
        R = madd(R, mm(mm(dag(DD[p]), outer(colv(B, j))), DD[p]))
    return msc(R, Fr(1, 3))
R1 = seed(U, [(0,0),(0,1),(1,0)])
assert (R1[0][0] - (9-8*c)*Fr(1,27)).iszero() and (R1[1][2] + (3+8*c)*Fr(1,27)).iszero()
print("exact: a1 = (9-8c)/27, z1 = -(3+8c)/27")

def wh_avg(q, B, labs):
    out = []
    for g in LABELS:
        P = {}
        for j, p in enumerate(labs):
            lab = ((p[0]+g[0]) % 3, (p[1]+g[1]) % 3)
            v = mv(DD[g], colv(B, j))
            P[lab] = madd(P.get(lab, zero()), outer(v))
        out.append((q*Fr(1, 9), P))
    return out

def label_map(C, anti):
    sig = {}
    for a in LABELS:
        A = mm(mm(C, cj(DD[a]) if anti else DD[a]), dag(C)); Av = mval(A)
        for b in LABELS:
            Bv = mval(DD[b]); lam = sum(Bv[i][j].conjugate()*Av[i][j] for i in range(3) for j in range(3))/3
            if abs(abs(lam)-1) < 1e-9 and max(abs(Av[i][j]-lam*Bv[i][j]) for i in range(3) for j in range(3)) < 1e-9:
                sig[a] = b; break
    return sig
def transform(sim, C, anti):
    sig = label_map(C, anti)
    return [(q, {sig[a]: mm(mm(C, cj(M) if anti else M), dag(C)) for a, M in P.items()}) for q, P in sim]

def real_part(z): return (z + z.conj())*Fr(1, 2)
def imag_part(z): return (z - z.conj())/(F.zpow(9)*2)
def det3(A):
    return (A[0][0]*(A[1][1]*A[2][2]-A[1][2]*A[2][1]) - A[0][1]*(A[1][0]*A[2][2]-A[1][2]*A[2][0])
            + A[0][2]*(A[1][0]*A[2][1]-A[1][1]*A[2][0]))

def check(k):
    eth = F.zpow(k)                                   # e^{i theta}, theta = k pi/18
    T = diag(eth*eth, 1, eth)
    sim = wh_avg(Fr(3, 4), mm(T, U), [(0,0),(0,1),(1,0)])
    target = -(4*c*Fr(1, 9))*eth.conj()
    V = [F.zpow(4*kk)*Fr(4, 9) for kk in (3, 4, 5)]      # (4/9) e^{2 pi i kk/9}, e^{2pi i/9} = zeta^4
    A = [[real_part(v) for v in V], [imag_part(v) for v in V], [O1, O1, O1]]
    b = [real_part(target), imag_part(target), O1]
    dA = det3(A); lam = []
    for col_ in range(3):
        Ac = [[(b[i] if j == col_ else A[i][j]) for j in range(3)] for i in range(3)]
        lam.append(det3(Ac)/dA)
    for l in lam: assert (l - l.conj()).iszero() and (k > 2 or l.val().real > -1e-12)
    for kk, l in zip((3, 4, 5), lam):
        found = None
        for sft in range(3):
            B = mm(diag(1, F.zpow(4*sft), F.zpow(8*sft)), U2); Bv = mval(B)
            for labs in itertools.product(LABELS, repeat=3):
                R = seed(B, labs) if False else None
                # numeric pre-screen of the two seed entries, exact check afterwards
                tot00 = 0; tot12 = 0
                for j, p in enumerate(labs):
                    Dv = mval(DD[p]); u = [Bv[i][j] for i in range(3)]
                    y = [sum(Dv[r][i].conjugate()*u[r] for r in range(3)) for i in range(3)]
                    tot00 += abs(y[0])**2/3; tot12 += y[1]*y[2].conjugate()/3
                if abs(tot00-1/9) < 1e-9 and abs(tot12 - 4/9*cmath.exp(2j*math.pi*kk/9)) < 1e-9:
                    R = seed(B, labs)
                    assert (R[0][0] - Fr(1, 9)).iszero() and (R[1][2] - F.zpow(4*kk)*Fr(4, 9)).iszero()
                    found = (B, labs); break
            if found: break
        assert found
        sim += wh_avg(l*Fr(1, 4), found[0], found[1])
    Cd = diag(w, 1, 1); Sw = mat([[1,0,0],[0,0,1],[0,1,0]])
    sims = []
    for r in range(3):
        s1 = transform(sim, mp(Cd, r), False)
        sims += [(q*Fr(1, 6), P) for q, P in s1]
        sims += [(q*Fr(1, 6), P) for q, P in transform(s1, Sw, True)]
    # each P is a PVM: built from orthonormal bases (unitaries U,U2 times unitary diag/Clifford/WH matrices);
    # check completeness exactly anyway
    for q, P in sims:
        S = zero()
        for M in P.values(): S = madd(S, M)
        assert iszero(madd(S, msc(eye(), -1)))
    fv = [F.const(0), F.const(1), -eth]
    for a in LABELS:
        Ea = msc(mm(mm(DD[a], outer(fv)), dag(DD[a])), Fr(1, 6))
        tgt = madd(msc(Ea, h), msc(eye(), (1-h)*Fr(1, 9)))
        got = zero()
        for q, P in sims:
            if a in P: got = madd(got, msc(P[a], q))
        assert iszero(madd(got, msc(tgt, -1))), (k, a)
    return len(sims), [round(l.val().real, 6) for l in lam]

for k in range(5):
    print("theta = %d pi/18: exact identity holds;" % k, check(k), flush=True)
print("ALL EXACT CHECKS PASSED")
