"""Checks for Theorem 8 (rank-2 CSS).
(A) maximally correlated rho (support in span{|00>,|11>}): CSS = dephased rho, E_R = S(diag rho) - S(rho).
(B) rank-2 entangled rho supported on span{u, v}, u, v product but NOT biorthogonal: the CSS has rank >= 3 (no rank-2 CSS)."""
import numpy as np, warnings
warnings.filterwarnings('ignore')
from explore import ree_cvx
rng = np.random.default_rng(11)
def H(w): w = w[w > 1e-12]; return -np.sum(w * np.log(w))
def real_state_on(B):
    # random real rank-2 state on the column span of B (4x2, orthonormalised)
    Q, _ = np.linalg.qr(B); G = rng.normal(size=(2, 2)); T = G @ G.T; T /= np.trace(T); return Q @ T @ Q.T
print('(A) maximally correlated')
for _ in range(3):
    B = np.zeros((4, 2)); B[0, 0] = 1; B[3, 1] = 1
    R = real_state_on(B)
    val, S = ree_cvx(R)
    print('  E_R cvx %.8f  S(diag)-S(rho) %.8f  ||sigma - diag rho|| %.1e' % (val, H(np.diag(R)) - H(np.linalg.eigvalsh(R)), np.linalg.norm(S - np.diag(np.diag(R)))))
print('(B) non-biorthogonal product pair support')
n = 0
while n < 4:
    a = rng.normal(size=2); b = rng.normal(size=2); a2 = rng.normal(size=2); b2 = rng.normal(size=2)
    u = np.kron(a, b) / np.linalg.norm(a) / np.linalg.norm(b); v = np.kron(a2, b2) / np.linalg.norm(a2) / np.linalg.norm(b2)
    R = real_state_on(np.stack([u, v], 1))
    # entangled? (PPT test)
    RT = R.reshape(2, 2, 2, 2).transpose(0, 3, 2, 1).reshape(4, 4)
    if np.linalg.eigvalsh(RT).min() > -1e-3: continue
    n += 1
    val, S = ree_cvx(R); w = np.sort(np.linalg.eigvalsh(S))
    print('  E_R %.6f  eigenvalues of CSS %s  |<u|v>| = %.3f' % (val, np.array2string(w, precision=5), abs(u @ v)))
