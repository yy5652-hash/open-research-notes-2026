"""Checks for Theorem 6 (rank-3 classification).
(b') rho = A1|00><00| + A4|11><11| + lam|psi+><psi+|: the general 4x4 CSS (cvxpy, no symmetry) has ~zero weight on psi-,
i.e. a rank-3 commuting CSS; and the reduced KKT optimum satisfies lam/s+ <= 2 (the inequality used in the proof)."""
import numpy as np, warnings, scipy.optimize as so
warnings.filterwarnings('ignore')
from explore import ree_cvx
rng = np.random.default_rng(7)
s2 = np.sqrt(2); pp = np.array([0, 1, 1, 0]) / s2; pm = np.array([0, 1, -1, 0]) / s2
for k in range(6):
    while True:
        A1, A4 = rng.uniform(0, 0.4, 2)
        if k == 0: A4 = 0.0
        lam = 1 - A1 - A4
        if lam > 0 and lam**2 > 4 * A1 * A4: break
    R = np.zeros((4, 4)); R[0, 0] = A1; R[3, 3] = A4; R += lam * np.outer(pp, pp)
    val, S = ree_cvx(R)
    # reduced problem P0 (s- = 0): max A1 ln s1 + A4 ln s4 + lam ln s+, s1+s4+s+=1, s+^2 <= 4 s1 s4
    def neg(x):
        s1, s4 = x; sp_ = min(1 - s1 - s4, 2 * np.sqrt(max(s1 * s4, 0)))
        if sp_ <= 0 or s1 <= 0 or s4 <= 0: return 1e9
        return -(A1 * np.log(s1) + A4 * np.log(s4) + lam * np.log(sp_)) - ((1 - s1 - s4) - sp_) * 0  # leftover trace wasted is allowed
    best = min((so.minimize(neg, x0, method='Nelder-Mead', options=dict(xatol=1e-13, fatol=1e-15, maxiter=20000))
                for x0 in rng.uniform(0.05, 0.45, (8, 2))), key=lambda r: r.fun)
    s1, s4 = best.x; spl = min(1 - s1 - s4, 2 * np.sqrt(s1 * s4))
    Srho = -sum(w * np.log(w) for w in [A1, A4, lam] if w > 0)
    print(f"A1={A1:.3f} A4={A4:.3f} lam={lam:.3f}  <psi-|sigma|psi->={pm @ S @ pm:.2e}  E_R(cvx)={val:.8f}  E_R(P0)={best.fun - Srho:.8f}  lam/s+={lam / spl:.4f}<=2")
