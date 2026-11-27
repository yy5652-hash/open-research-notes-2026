"""Explore REE of single-coherence X states (coherence in {|01>,|10>} block).
rho = A1|00><00| + A4|11><11| + M (2x2 real psd on {01,10}).
Reduced problem: sigma = r1|00> + r4|11> + N, r4 = y^2/r1 (y = N_12), scale-free objective.
Independent check: cvxpy quantum_rel_entr over full 4x4 PPT set.
"""
import numpy as np, scipy.optimize as so, sys
from scipy.linalg import logm, eigh

def logmh(A):
    w, V = eigh(A); return (V * np.log(w)) @ V.T

def F(x, A1, A4, M):
    # x = (log r1, log n-parametrisation): N = [[e^a, y],[y, e^b]] needs y^2 < e^{a+b}; use Cholesky
    l1, a, b, c = x
    r1 = np.exp(l1)
    L = np.array([[np.exp(a), 0], [c, np.exp(b)]]); N = L @ L.T
    y = N[0, 1]; r4 = y * y / r1
    tot = r1 + r4 + np.trace(N)
    val = -np.trace(M @ logmh(N)) + np.log(tot)
    if A1 > 0: val -= A1 * np.log(r1)
    if A4 > 0: val -= A4 * np.log(r4) if r4 > 0 else -np.inf
    return val

def entropy(rho):
    w = np.linalg.eigvalsh(rho); w = w[w > 1e-15]; return -np.sum(w * np.log(w))

def ree_reduced(A1, A4, M, starts=20, seed=0):
    rng = np.random.default_rng(seed)
    S = entropy(np.block([[np.diag([A1, A4]), np.zeros((2, 2))], [np.zeros((2, 2)), M]]))
    best = None
    for _ in range(starts):
        x0 = rng.normal(size=4) * 0.7
        r = so.minimize(F, x0, args=(A1, A4, M), method='Nelder-Mead', options=dict(xatol=1e-12, fatol=1e-14, maxiter=40000))
        r = so.minimize(F, r.x, args=(A1, A4, M), method='BFGS', options=dict(gtol=1e-11))
        if best is None or r.fun < best.fun: best = r
    return best.fun - S, best.x

def ree_cvx(rho):
    import cvxpy as cp
    s = cp.Variable((4, 4), symmetric=True)
    # partial transpose on B for basis |00>,|01>,|10>,|11>
    def pt(X):
        blocks = [[X[0:2, 0:2], X[0:2, 2:4]], [X[2:4, 0:2], X[2:4, 2:4]]]
        return cp.bmat([[blocks[0][0].T, blocks[0][1].T], [blocks[1][0].T, blocks[1][1].T]])
    cons = [s >> 0, cp.trace(s) == 1, pt(s) >> 0]
    obj = cp.Minimize(cp.quantum_rel_entr(rho, s, (3, 3)))
    pr = cp.Problem(obj, cons); pr.solve(solver='CLARABEL')
    return pr.value / 1.0, s.value

def rho_full(A1, A4, M):
    R = np.zeros((4, 4)); R[0, 0] = A1; R[3, 3] = A4; R[1:3, 1:3] = M; return R

if __name__ == '__main__':
    for (p, P) in [(0.5, 0.5), (0.5, 0.3), (0.8, 0.2), (0.3, 0.7)]:
        psi = np.array([np.sqrt(P), np.sqrt(1 - P)])
        M = p * np.outer(psi, psi); A1 = 1 - p; A4 = 0.0
        e, x = ree_reduced(A1, A4, M)
        ec, sv = ree_cvx(rho_full(A1, A4, M))
        known = (p - 2) * np.log(1 - p / 2) + (1 - p) * np.log(1 - p) if P == 0.5 else float('nan')
        print(f"p={p} P={P} reduced={e:.10f} cvx={ec:.8f} knownH={known:.10f}")
        np.set_printoptions(precision=5, suppress=True); print(sv)
