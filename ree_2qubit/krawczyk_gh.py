"""Rigorous interval (Krawczyk) proof that rho_GH (p=1/2, P=3/10) has a FULL-RANK closest separable state.

rho_GH = (1/2)|00><00| + (1/2)|psi><psi|, psi = sqrt(3/10)|01> + sqrt(7/10)|10>.

Unknowns x = (R1, N1, N2, th, mu).  sigma = R1|00><00| + R4|11><11| + U(th) diag(N1,N2) U(th)^T on {01,10},
y = (N1-N2) sin th cos th,  R4 = y^2/R1  (so y^2 = R1 R4 exactly: sigma^Gamma has kernel phi = (sqrt R4, 0, 0, -sqrt R1)).
H = (phi phi^T)^Gamma = [R4|00><00| + R1|11><11| - y X_in]/(R1+R4).
K = (D ln sigma)^{-1}[H]  (Daleckii-Krein, explicit in sigma's eigenbasis):
   K_00 = K_11 = R1 R4/(R1+R4);  K_in = U ( [[N1 hs, Lam hc],[Lam hc, -N2 hs]] ) U^T * (-y/(R1+R4)),
   with U^T X U = [[s,c],[c,-s]], s = sin 2th, c = cos 2th, Lam = (N1-N2)/(ln N1 - ln N2).
Equations F(x) = 0:  (sigma - mu K) matches rho_GH in entries 00, 11, (01,01), (01,10), and Tr sigma = 1.
(Trace of sigma - mu K equals Tr sigma automatically, so the (10,10) entry follows.)

If the Krawczyk operator maps the box X strictly inside itself, F has a unique zero x* in X (Krawczyk 1969 / Moore).
At x*: sigma* > 0 (eigenvalues R1, R4, N1, N2 enclosed in positive intervals), sigma*^Gamma = [[R1,y],[y,R4]] (+) diag(N_11,N_22) >= 0,
mu* > 0, and D ln sigma*[rho] = I - mu* H exactly. KKT sufficiency (PROOF.md, Lemma C) then shows sigma* is a CSS.
"""
import mpmath as mp, sympy as sp, json, sys
mp.mp.dps = 80
iv = mp.iv; iv.dps = 80

R1, N1, N2, th, mu = sp.symbols('R1 N1 N2 th mu', real=True)
p = sp.Rational(1, 2); P = sp.Rational(3, 10)
t00, tin00, tin01 = sp.symbols('t00 tin00 tin01', real=True); t11 = sp.Integer(0)  # passed as exact intervals
y = (N1 - N2) * sp.sin(th) * sp.cos(th); R4 = y**2 / R1
cs, sn = sp.cos(th), sp.sin(th)
U = sp.Matrix([[cs, -sn], [sn, cs]])
s2, c2 = sp.sin(2 * th), sp.cos(2 * th)
Lam = (N1 - N2) / (sp.log(N1) - sp.log(N2))
Kin = U * sp.Matrix([[N1 * s2, Lam * c2], [Lam * c2, -N2 * s2]]) * U.T * (-y / (R1 + R4))
K00 = R1 * R4 / (R1 + R4)
Nmat = U * sp.diag(N1, N2) * U.T
rho_in = Nmat - mu * Kin
F = sp.Matrix([R1 - mu * K00 - t00,
               R4 - mu * K00 - t11,
               rho_in[0, 0] - tin00,
               rho_in[0, 1] - tin01,
               R1 + R4 + N1 + N2 - 1])
X = [R1, N1, N2, th, mu]
J = F.jacobian(X)
ivmods = [{'log': iv.log, 'sin': iv.sin, 'cos': iv.cos, 'sqrt': iv.sqrt}, 'mpmath']
PAR = [t00, tin00, tin01]
_Fp = sp.lambdify(X + PAR, F, 'mpmath'); _Jp = sp.lambdify(X + PAR, J, 'mpmath')
_Fi = sp.lambdify(X + PAR, list(F), modules=ivmods); _Ji = sp.lambdify(X + PAR, J.tolist(), modules=ivmods)
PMP = [mp.mpf(1) / 2, mp.mpf(3) / 20, mp.sqrt(21) / 20]
PIV = [iv.mpf(1) / 2, iv.mpf(3) / 20, iv.sqrt(iv.mpf(21)) / 20]   # exact values enclosed
Fp = lambda *a: _Fp(*a, *PMP); Jp = lambda *a: _Jp(*a, *PMP)
Fi = lambda *a: _Fi(*a, *PIV); Ji = lambda *a: _Ji(*a, *PIV)

def start():
    d = json.load(open('certificate_rho_gh.json'))
    S = [[mp.mpf(v) for v in row] for row in d['sigmaA']]
    Nin = mp.matrix([[S[1][1], S[1][2]], [S[2][1], S[2][2]]])
    E, Q = mp.eigsy(Nin)            # ascending
    n2, n1 = E[0], E[1]; v = Q[:, 1]
    t = mp.atan2(v[1], v[0])
    return [S[0][0], n1, n2, t, mp.mpf(d['certificate_A']['mu'])]

def main():
    x0 = start()
    # sign convention: need y > 0
    sol = mp.findroot(lambda *a: [Fp(*a)[i] for i in range(5)], x0, tol=mp.mpf(10)**(-75), maxsteps=100)
    xm = [sol[i] for i in range(5)]
    res_float = max(abs(v) for v in Fp(*xm))
    rad = mp.mpf(10)**(-40)
    Xbox = [iv.mpf([v - rad, v + rad]) for v in xm]
    xt = [iv.mpf(v) for v in xm]
    Fx = Fi(*xt); JX = Ji(*Xbox)
    Jm = mp.matrix(Jp(*xm)); Y = Jm**-1
    Yi = iv.matrix(5, 5)
    for i in range(5):
        for j in range(5): Yi[i, j] = iv.mpf(Y[i, j])
    Fxv = iv.matrix(5, 1); JXm = iv.matrix(5, 5)
    for i in range(5):
        Fxv[i] = Fx[i]
        for j in range(5): JXm[i, j] = JX[i][j]
    I5 = iv.matrix(5, 5)
    for i in range(5): I5[i, i] = iv.mpf(1)
    D = iv.matrix(5, 1)
    for i in range(5): D[i] = Xbox[i] - xt[i]
    Kr = iv.matrix(5, 1)
    YF = Yi * Fxv; M_ = (I5 - Yi * JXm) * D
    inside = True; out = {}
    names = ['R1', 'N1', 'N2', 'theta', 'mu']
    for i in range(5):
        Kr[i] = xt[i] - YF[i] + M_[i]
        lo, hi = Kr[i].a, Kr[i].b
        ok = (lo > Xbox[i].a) and (hi < Xbox[i].b)
        inside &= bool(ok)
        out[names[i]] = dict(mid=mp.nstr(xm[i], 50), K_lo_minus_box_lo=mp.nstr(lo - Xbox[i].a, 5), box_hi_minus_K_hi=mp.nstr(Xbox[i].b - hi, 5))
    # enclosures of derived quantities over the whole box (valid for x*)
    R1i, N1i, N2i, thi, mui = Xbox
    yi = (N1i - N2i) * iv.sin(thi) * iv.cos(thi); R4i = yi**2 / R1i
    Nin11 = N1i * iv.cos(thi)**2 + N2i * iv.sin(thi)**2; Nin22 = N1i * iv.sin(thi)**2 + N2i * iv.cos(thi)**2
    # [rho, sigma] inner commutator entry: rho_in = p psi psi^T,  sigma_in = Nin
    psi = [iv.sqrt(iv.mpf(3) / 10), iv.sqrt(iv.mpf(7) / 10)]
    Nin12 = (N1i - N2i) * iv.sin(thi) * iv.cos(thi)
    # (rho N - N rho)_{01} = p[psi0(psi0 N12 + psi1 N22) - (N11 psi0 + N12 psi1) psi1]
    comm01 = iv.mpf(1) / 2 * (psi[0] * (psi[0] * Nin12 + psi[1] * Nin22) - (Nin11 * psi[0] + Nin12 * psi[1]) * psi[1])
    checks = dict(krawczyk_contained=inside,
                  float_residual=mp.nstr(res_float, 5),
                  eig_sigma_R1=str(R1i), eig_sigma_R4=str(R4i), eig_sigma_N1=str(N1i), eig_sigma_N2_min=str(N2i),
                  y=str(yi), sigmaGamma_inner_diag=[str(Nin11), str(Nin22)], mu=str(mui), commutator_rho_sigma_01=str(comm01),
                  all_positive=bool(R1i.a > 0 and R4i.a > 0 and N1i.a > 0 and N2i.a > 0 and yi.a > 0 and mui.a > 0
                                    and Nin11.a > 0 and Nin22.a > 0),
                  commutator_nonzero=bool(comm01.b < 0 or comm01.a > 0))
    print(json.dumps(dict(components=out, checks=checks), indent=1))
    json.dump(dict(components=out, checks=checks), open('krawczyk_gh_out.json', 'w'), indent=1)

if __name__ == '__main__':
    main()
