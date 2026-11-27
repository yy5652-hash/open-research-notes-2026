"""Lemma D check: for rank-3 sigma with kernel e and rho supported on e^perp, the one-sided derivative of
f(t) = -Tr rho ln(sigma + t(omega - sigma)) at t=0+ equals -Tr(rho_S Dln(sigma_S)[(omega-sigma)_SS]).
Also checks the Theorem-4 conclusion on the Horodecki state (P=1/2), whose CSS has rank 3 with entangled kernel psi-."""
import mpmath as mp, random
mp.mp.dps = 40; random.seed(3)
def rnd_state(n, rank):
    G = mp.matrix(n, rank)
    for i in range(n):
        for j in range(rank): G[i, j] = mp.mpf(random.gauss(0, 1))
    X = G * G.T; return X / sum(X[i, i] for i in range(n))
def logm(X):
    E, Q = mp.eigsy(X); return Q * mp.diag([mp.log(e) for e in E]) * Q.T
for trial in range(3):
    # S = span of first 3 basis vectors after a random rotation
    Rm = mp.matrix(4, 4)
    for i in range(4):
        for j in range(4): Rm[i, j] = mp.mpf(random.gauss(0, 1))
    Qr, _ = mp.qr(Rm)
    sS = rnd_state(3, 3); rS = rnd_state(3, 3)
    emb = lambda A: Qr[:, 0:3] * A * Qr[:, 0:3].T
    sig, rho = emb(sS), emb(rS); om = rnd_state(4, 4)
    f = lambda t: -mp.fsum((rho * logm(sig + t * (om - sig)))[i, i] for i in range(4))
    # formula
    D = Qr[:, 0:3].T * (om - sig) * Qr[:, 0:3]
    E, V = mp.eigsy(sS); Dp = V.T * D * V; Rp = V.T * rS * V
    der = 0
    for i in range(3):
        for j in range(3):
            g = 1 / E[i] if i == j else (mp.log(E[i]) - mp.log(E[j])) / (E[i] - E[j])
            der += Rp[i, j] * g * Dp[j, i]
    der = -der
    f0 = -mp.fsum((rS * logm(sS))[i, i] for i in range(3))
    for h in [mp.mpf('1e-6'), mp.mpf('1e-9'), mp.mpf('1e-12')]:
        print('trial', trial, 'h', mp.nstr(h, 2), 'finite-diff', mp.nstr((f(h) - f0) / h, 12), 'formula', mp.nstr(der, 12))
# Horodecki state P=1/2, p=0.6: CSS (MI eq. 32) sigma = q'^2|00> + 2p'q'|psi+> + p'^2|11>, kernel psi- entangled
p = mp.mpf('0.6'); pp = p / 2; qq = 1 - pp
s2 = mp.sqrt(2)
psip = mp.matrix([0, 1, 1, 0]) / s2
sig = mp.zeros(4, 4); sig[0, 0] = qq**2; sig[3, 3] = pp**2; sig += 2 * pp * qq * psip * psip.T
rho = mp.zeros(4, 4); rho[0, 0] = 1 - p; rho += p * psip * psip.T
C = rho * sig - sig * rho
print('Horodecki: ||[rho,sigma]|| =', mp.nstr(mp.norm(C), 5), ' rank sigma = 3, kernel psi- (entangled)')
