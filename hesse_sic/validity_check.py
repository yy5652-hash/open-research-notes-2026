"""Exact certificate that the Hesse witness is valid, hence v*(Hesse) <= h (together with C1: v*(Hesse) = h exactly).
Claim: for every orthonormal basis (e_1,e_2,e_3) and labels a_1,a_2,a_3 in {Hesse outcomes},
        sum_i <e_i| rho_{a_i} |e_i>  <=  3 beta := (4/3)(1 + cos(pi/9)),   rho_a = psi_a psi_a^dag / 2.
(Higher-rank PVMs reduce to rank-1 refinements with repeated labels.)  Cases:
 (i)  a repeated label:   sum <= tr((P1+P2) rho_a) + tr(P3 rho_b) <= 2 < 3 beta.
 (ii) three distinct labels: SDP over unit-trace 3-outcome POVMs (exact relaxation for d=3, extremals projective);
      dual certificate Z + mu_i I >= rho_{a_i}, value tr Z + sum mu_i.
      tight triples: exact KKT certificate built from the optimal Cobucci basis, Z = M - mu, M = sum rho_{a_i} P_i;
      collinear triples (det = 0): Z = projector onto their 2-dim span, value 2.
PSD is checked through exact principal minors (sign of nonzero exact field elements read off numerically).
"""
if not __debug__:
    raise RuntimeError("run without -O")
import os, sys, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as Fr
import numpy as np
import exact_second_order_lib as L   # shared exact objects (Hesse vectors, Cobucci bases)
from cyclo import F

Z0, O1 = F.const(0), F.const(1)
c = L.c; three_beta = (1 + c)*Fr(4, 3)
rho = [L.msc(L.outer(p), Fr(1, 2)) for p in L.PSI]
import mpmath
iv = mpmath.iv; iv.dps = 40
_ze = iv.exp(iv.mpc(0, 1)*iv.pi/18); _pw = [iv.mpc(1)]
for _k in range(1, 12): _pw.append(_pw[-1]*_ze)
def ivv(x):
    """rigorous enclosure of the (real) value of an exact field element"""
    z = sum((iv.mpf(cf.numerator)/cf.denominator*_pw[k] for k, cf in enumerate(x.c) if cf), iv.mpc(0))
    assert z.imag.a <= 0 <= z.imag.b
    return z.real
def minors_psd(A):
    """Hermitian 3x3 exact: PSD iff all principal minors >= 0."""
    ms = [A[i][i] for i in range(3)]
    for i, j in [(0,1),(0,2),(1,2)]:
        ms.append(A[i][i]*A[j][j] - A[i][j]*A[j][i])
    ms.append(L.det3(A))
    worst = 1e9
    for m in ms:
        if m.iszero(): continue
        assert (m - m.conj()).iszero()          # exactly real
        e = ivv(m)
        if not e.a > 0: return False, e   # nonzero exact value must have a strictly positive enclosure
        worst = min(worst, float(e.a))
    return True, worst

tight, slack = [], []
for tri in itertools.combinations(range(9), 3):     # exact routing: collinear (det = 0) or not
    dt = L.det3([[L.PSI[t][r] for t in tri] for r in range(3)])
    (slack if dt.iszero() else tight).append((tri, None))
print("tight triples", len(tight), "slack triples", len(slack))

# tight: exact KKT certificates from the Cobucci bases
basis_of = {}
for vs, Pl in L.sim:
    labs = tuple(sorted(a for a in range(9) if not L.iszero(Pl[a])))
    if len(labs) == 3: basis_of.setdefault(labs, []).append((vs, Pl))
nt = 0
for tri, _ in tight:
    assert tri in basis_of, tri
    vs, Pl = basis_of[tri][0]
    M = L.zero()
    for a in tri: M = L.madd(M, L.mm(rho[a], Pl[a]))
    assert L.iszero(L.msub(M, L.dag(M))), "M not Hermitian"
    assert (L.tr(M) - three_beta).iszero(), "value != 3 beta"
    for a in tri:
        ok, wv = minors_psd(L.msub(M, rho[a])); assert ok, (tri, a, wv)
    nt += 1
print("exact KKT certificates (mu_i equal) for", nt, "tight triples: Z = M, value tr M = 3 beta exactly")

# remaining triples: three distinct collinear rays -> exact projector certificate
ns = 0
gap = three_beta - 2
assert ivv(gap).a > 0
for tri, val in slack:
    i, j, k = tri
    assert L.det3([[L.PSI[t][r] for t in tri] for r in range(3)]).iszero()     # coplanar (rank 2)
    B2 = [[L.PSI[i][r], L.PSI[j][r]] for r in range(3)]
    G2 = [[sum((L.PSI[x][r].conj()*L.PSI[y][r] for r in range(3)), Z0) for y in (i, j)] for x in (i, j)]
    dG = G2[0][0]*G2[1][1] - G2[0][1]*G2[1][0]; assert not dG.iszero()
    Gi = [[G2[1][1]/dG, -G2[0][1]/dG], [-G2[1][0]/dG, G2[0][0]/dG]]
    Pi = [[sum((B2[r][x]*Gi[x][y]*B2[cc][y].conj() for x in range(2) for y in range(2)), Z0) for cc in range(3)] for r in range(3)]
    assert L.iszero(L.msub(L.mm(Pi, Pi), Pi)) and L.iszero(L.msub(Pi, L.dag(Pi))) and (L.tr(Pi) - 2).iszero()
    for t in tri:
        assert all(x.iszero() for x in [a_ - b_ for a_, b_ in zip(L.mv(Pi, L.PSI[t]), L.PSI[t])])   # psi_t in range(Pi)
        ok, wv = minors_psd(L.msub(Pi, rho[t])); assert ok, (tri, wv)       # Pi >= rho_t
    ns += 1
assert nt + ns == 84 and nt == 72 and ns == 12
print("exact projector certificates (Z = Pi_span, mu = 0, value 2 < 3 beta) for", ns, "collinear triples")
print("VALID: max_PVM (1/3) sum_a tr(rho_a P_a) = beta exactly  =>  v*(Hesse) <= (3 beta - 1)/2 = h")
