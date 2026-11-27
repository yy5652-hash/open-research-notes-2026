"""Check: the closed-form X-state K used in krawczyk_gh.py equals the generic eigen-based (D ln sigma)^{-1}[H],
and sigma - mu K reproduces rho_GH, at the Krawczyk midpoint (generic 4x4 code, no X-structure assumed)."""
import json, mpmath as mp
mp.mp.dps = 60
d = json.load(open('krawczyk_gh_out.json'))['components']
R1, N1, N2, th, mu = [mp.mpf(d[k]['mid']) for k in ['R1', 'N1', 'N2', 'theta', 'mu']]
y = (N1 - N2) * mp.sin(th) * mp.cos(th); R4 = y**2 / R1
U = mp.matrix([[mp.cos(th), -mp.sin(th)], [mp.sin(th), mp.cos(th)]]); N = U * mp.diag([N1, N2]) * U.T
S = mp.zeros(4, 4); S[0, 0] = R1; S[3, 3] = R4
for i in range(2):
    for j in range(2): S[1 + i, 1 + j] = N[i, j]
def PT(X):
    Y = mp.zeros(4, 4)
    for a in range(2):
        for b in range(2):
            for c in range(2):
                for e in range(2): Y[2*a+b, 2*c+e] = X[2*a+e, 2*c+b]
    return Y
E, Q = mp.eigsy(PT(S)); k = min(range(4), key=lambda i: abs(E[i])); phi = Q[:, k]
H = PT(phi * phi.T)
E, Q = mp.eigsy(S); Hp = Q.T * H * Q; Kp = mp.zeros(4, 4)
for i in range(4):
    for j in range(4):
        g = E[i] if abs(E[i]-E[j]) < 1e-40 else (E[i]-E[j])/(mp.log(E[i])-mp.log(E[j]))
        Kp[i, j] = Hp[i, j] * g
rho = S - mu * (Q * Kp * Q.T)
t = mp.zeros(4, 4); t[0, 0] = mp.mpf(1)/2; psi = [mp.sqrt(mp.mpf(3)/10), mp.sqrt(mp.mpf(7)/10)]
for i in range(2):
    for j in range(2): t[1+i, 1+j] = psi[i]*psi[j]/2
print('max |rho(sigma) - rho_GH| (generic code):', mp.nstr(max(abs(rho[i, j]-t[i, j]) for i in range(4) for j in range(4)), 5))
print('min eig sigma^Gamma:', mp.nstr(min(mp.eigsy(PT(S))[0]), 5))
