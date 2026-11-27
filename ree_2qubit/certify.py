"""50-digit computation of the CSS / REE of a rational full-rank single-coherence X state,
with two independent solvers and a generic 4x4 KKT certificate check.

rho_ex (basis |00>,|01>,|10>,|11>):
   A1 = 1/10 at |00>, A4 = 1/20 at |11>, inner block M = [[1/2, 1/4],[1/4, 7/20]] on {|01>,|10>}.

Solver A: minimise the scale-free reduced objective
   F(r1,r2,r3,y) = -A1 ln r1 - A4 ln(y^2/r1) - Tr M ln N + ln(r1 + y^2/r1 + r2 + r3),  N=[[r2,y],[y,r3]]
   (sigma = (r1|00><00| + (y^2/r1)|11><11| + N)/total), by Newton on the exact symbolic gradient (sympy -> mpmath).
Solver B: solve the inverse (Ishizaka / Miranowicz-Ishizaka / Friedland-Gour) equations
   rho = sigma - mu * (D ln sigma)^{-1}[(phi phi^T)^Gamma]
   for sigma parametrised by its 2x2 eigen-data (n1, n2, theta) and r1, r4 and mu (no objective function used).
Check C (generic, no X-structure assumed): for the final sigma (4x4), compute W = D ln sigma[rho] by divided
   differences in sigma's eigenbasis, kernel phi of sigma^Gamma, and verify W = I - mu (phi phi^T)^Gamma,
   sigma^Gamma >= 0, tr sigma = 1; compute S(rho||sigma) with full 4x4 logm.
"""
import mpmath as mp, sympy as sp, numpy as np, json, sys
mp.mp.dps = 70
DIG = 50

CASE = sys.argv[1] if len(sys.argv) > 1 else 'ex'
if CASE == 'ex':
    A1, A4 = sp.Rational(1, 10), sp.Rational(1, 20)
    M = sp.Matrix([[sp.Rational(1, 2), sp.Rational(1, 4)], [sp.Rational(1, 4), sp.Rational(7, 20)]])
elif CASE == 'chen':  # class (b) test state: equal diagonal in the coherent block
    A1, A4 = sp.Rational(1, 10), sp.Rational(1, 20)
    M = sp.Matrix([[sp.Rational(17, 40), sp.Rational(1, 4)], [sp.Rational(1, 4), sp.Rational(17, 40)]])
else:  # generalized Horodecki rho_GH, p = 1/2, P = 3/10
    p_, P_ = sp.Rational(1, 2), sp.Rational(3, 10)
    A1, A4 = 1 - p_, sp.Integer(0)
    M = p_ * sp.Matrix([[P_, sp.sqrt(P_ * (1 - P_))], [sp.sqrt(P_ * (1 - P_)), 1 - P_]])
RHO = sp.zeros(4, 4); RHO[0, 0] = A1; RHO[3, 3] = A4; RHO[1:3, 1:3] = M
rho_mp = mp.matrix([[mp.mpf(sp.N(RHO[i, j], 80)) for j in range(4)] for i in range(4)])

# ---------- Solver A ----------
r1, r2, r3, y = sp.symbols('r1 r2 r3 y', positive=True)
half_tr = (r2 + r3) / 2; vz = (r2 - r3) / 2; vx = y
vn = sp.sqrt(vz**2 + vx**2)
n1 = half_tr + vn; n2 = half_tr - vn
# ln N = a I + b (vz Z + vx X),  a = (ln n1 + ln n2)/2, b = (ln n1 - ln n2)/(2 vn)
a = (sp.log(n1) + sp.log(n2)) / 2; b = (sp.log(n1) - sp.log(n2)) / (2 * vn)
mz = (M[0, 0] - M[1, 1]) / 2; mx = M[0, 1]
TrMlnN = (M[0, 0] + M[1, 1]) * a + 2 * b * (vz * mz + vx * mx)
F = -A1 * sp.log(r1) - (A4 * sp.log(y**2 / r1) if A4 != 0 else 0) - TrMlnN + sp.log(r1 + y**2 / r1 + r2 + r3)
vars_ = [r2, r3, y]
FA = F.subs(r1, sp.Rational(1, 2))            # fix scale: F is invariant under sigma -> c sigma
grad = [sp.diff(FA, v) for v in vars_]
gfun = sp.lambdify(vars_, grad, 'mpmath'); Ffun = sp.lambdify(vars_, FA, 'mpmath')

def solverA(x0):
    sol = mp.findroot(lambda *x: gfun(*x), x0, tol=mp.mpf(10)**(-65), maxsteps=200)
    x = [sol[i] for i in range(3)]
    R1 = mp.mpf(1) / 2; R2, R3, Y = x; R4 = Y**2 / R1; T = R1 + R4 + R2 + R3
    sig = mp.matrix(4, 4); sig[0, 0] = R1 / T; sig[3, 3] = R4 / T
    sig[1, 1] = R2 / T; sig[2, 2] = R3 / T; sig[1, 2] = sig[2, 1] = Y / T
    return sig

# ---------- generic helpers ----------
def PT(X):
    Y = mp.matrix(4, 4)
    for a_ in range(2):
        for b_ in range(2):
            for c_ in range(2):
                for d_ in range(2):
                    Y[2 * a_ + b_, 2 * c_ + d_] = X[2 * a_ + d_, 2 * c_ + b_]
    return Y

def eigsym(X):
    E, Q = mp.eigsy(X); return E, Q

def dlog(sig, X):
    """Frechet derivative of log at sig applied to X (sig symmetric pos def)."""
    E, Q = eigsym(sig); Xp = Q.T * X * Q; n = sig.rows; Y = mp.matrix(n, n)
    for i in range(n):
        for j in range(n):
            if abs(E[i] - E[j]) < mp.mpf(10)**(-40): g = 1 / E[i]
            else: g = (mp.log(E[i]) - mp.log(E[j])) / (E[i] - E[j])
            Y[i, j] = Xp[i, j] * g
    return Q * Y * Q.T

def dlog_inv(sig, X):
    E, Q = eigsym(sig); Xp = Q.T * X * Q; n = sig.rows; Y = mp.matrix(n, n)
    for i in range(n):
        for j in range(n):
            if abs(E[i] - E[j]) < mp.mpf(10)**(-40): g = E[i]
            else: g = (E[i] - E[j]) / (mp.log(E[i]) - mp.log(E[j]))
            Y[i, j] = Xp[i, j] * g
    return Q * Y * Q.T

def logm_sym(X):
    E, Q = eigsym(X); return Q * mp.diag([mp.log(e) for e in E]) * Q.T

def relent(rho, sig):
    Er = eigsym(rho)[0]
    negS = mp.fsum(e * mp.log(e) for e in Er if e > mp.mpf(10)**(-60))
    return negS - mp.fsum((rho * logm_sym(sig))[i, i] for i in range(4))

def certificate(rho, sig):
    out = {}
    out['trace_sigma_minus_1'] = mp.nstr(sum(sig[i, i] for i in range(4)) - 1, 5)
    St = PT(sig); E, Q = eigsym(St)
    out['eig_sigmaGamma'] = [mp.nstr(e, 20) for e in E]
    k = min(range(4), key=lambda i: abs(E[i])); phi = Q[:, k]
    H = PT(phi * phi.T)
    W = dlog(sig, rho)
    # mu from least squares on W = I - mu H
    num = mp.fsum(((mp.eye(4) - W)[i, j]) * H[i, j] for i in range(4) for j in range(4))
    den = mp.fsum(H[i, j]**2 for i in range(4) for j in range(4)); mu = num / den
    R = W - (mp.eye(4) - mu * H)
    out['mu'] = mp.nstr(mu, 30)
    out['KKT_residual_max'] = mp.nstr(max(abs(R[i, j]) for i in range(4) for j in range(4)), 5)
    Es = eigsym(sig)[0]; out['eig_sigma'] = [mp.nstr(e, 30) for e in Es]
    C = rho * sig - sig * rho
    out['commutator_norm'] = mp.nstr(mp.sqrt(mp.fsum(C[i, j]**2 for i in range(4) for j in range(4))), 20)
    out['REE'] = mp.nstr(relent(rho, sig), DIG + 5)
    return out, mu

# ---------- Solver B (inverse equations) ----------
def sigma_from_params(R1, R4, N1, N2, th):
    c, s = mp.cos(th), mp.sin(th); U = mp.matrix([[c, -s], [s, c]])
    N = U * mp.diag([N1, N2]) * U.T
    sig = mp.matrix(4, 4); sig[0, 0] = R1; sig[3, 3] = R4
    sig[1, 1] = N[0, 0]; sig[2, 2] = N[1, 1]; sig[1, 2] = sig[2, 1] = N[0, 1]
    return sig

def rho_from_sigma(R1, R4, N1, N2, th, mu):
    sig = sigma_from_params(R1, R4, N1, N2, th)
    yv = sig[1, 2]
    # kernel of sigma^Gamma outer block [[r1, y],[y, r4]] (assumes y^2 = r1 r4): phi = (sqrt r4, -sign(y) sqrt r1)/norm
    phi = mp.matrix([mp.sqrt(R4), 0, 0, -mp.sign(yv) * mp.sqrt(R1)]) / mp.sqrt(R1 + R4)
    H = PT(phi * phi.T)
    return sig, sig - mu * dlog_inv(sig, H)

def solverB(x0):
    # unknowns: R1, N1, N2, th, mu ; R4 fixed by y^2 = R1 R4, i.e. R4 = y^2/R1 with y = (N1-N2) sin th cos th
    def eqs(R1, N1, N2, th, mu):
        yv = (N1 - N2) * mp.sin(th) * mp.cos(th); R4 = yv**2 / R1
        sig, rr = rho_from_sigma(R1, R4, N1, N2, th, mu)
        return [rr[0, 0] - rho_mp[0, 0], rr[3, 3] - rho_mp[3, 3], rr[1, 1] - rho_mp[1, 1], rr[1, 2] - rho_mp[1, 2],
                R1 + R4 + N1 + N2 - 1]
    sol = mp.findroot(eqs, x0, tol=mp.mpf(10)**(-65), maxsteps=200)
    R1, N1, N2, th, mu = [sol[i] for i in range(5)]
    yv = (N1 - N2) * mp.sin(th) * mp.cos(th); R4 = yv**2 / R1
    return sigma_from_params(R1, R4, N1, N2, th), mu

if __name__ == '__main__':
    # float starting point from scipy (explore.py reduced solver)
    sys.path.insert(0, '.')
    from explore import ree_reduced
    Mf = np.array(M.evalf(), dtype=float)
    e, x = ree_reduced(float(A1), float(A4), Mf, starts=6)
    l1, a_, b_, c_ = x; R1f = np.exp(l1); L = np.array([[np.exp(a_), 0], [c_, np.exp(b_)]]); Nf = L @ L.T
    sc = 0.5 / R1f
    sigA = solverA([mp.mpf(Nf[0, 0] * sc), mp.mpf(Nf[1, 1] * sc), mp.mpf(Nf[0, 1] * sc)])
    # start for B from float sigma
    tot = R1f + Nf[0, 1]**2 / R1f + np.trace(Nf)
    w, V = np.linalg.eigh(Nf / tot); th0 = np.arctan2(V[1, 1], V[0, 1])
    sigB, muB = solverB([mp.mpf(R1f / tot), mp.mpf(w[1]), mp.mpf(w[0]), mp.mpf(th0), mp.mpf(1.0)])
    diff = max(abs(sigA[i, j] - sigB[i, j]) for i in range(4) for j in range(4))
    cA, muA = certificate(rho_mp, sigA); cB, _ = certificate(rho_mp, sigB)
    res = dict(float_REE=e, max_entry_diff_A_vs_B=mp.nstr(diff, 5), certificate_A=cA, certificate_B=cB,
               muB=mp.nstr(muB, 30),
               sigmaA=[[mp.nstr(sigA[i, j], DIG + 5) for j in range(4)] for i in range(4)])
    print(json.dumps(res, indent=1))
    json.dump(res, open('certify_out_%s.json' % CASE, 'w'), indent=1)  # never overwrite the recorded certificate_rho_*.json
