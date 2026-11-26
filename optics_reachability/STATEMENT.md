# Target: Francalanci et al., arXiv:2606.19470, Conjecture 2 (global reachability), smallest open instance

Source: T. Francalanci, N. Spagnolo, M. Sigalotti, E. Z. Mamon, U. Chabaud, F. Sciarrino,
"Local controllability of heralded quantum linear optics", arXiv:2606.19470 (v1, 17 Jun 2026).
Local copies: `paper.pdf` (sha256 337d551f...9206b), source `src/main_v3.tex` (sha256 31fcb82a...7b14).
(In the TeX, `conj:HLO_rank` is Conjecture 1 and `conj: 3` is Conjecture 2; Table I = `tab: min-aux-results`.)

## Definitions (copied from Sec. II.B and App. E of the paper)
- Input Fock state |s'> = |s'_1..s'_{m'}>, n' photons in m' modes; interferometer U' in U(m') acting by
  a_i^dag -> sum_j U'_{ij} a_j^dag (Eq. for |Psi>, i = input mode).
- Heralding: projector Pi_h = I_D (x) |h><h|_H on k measured modes H, |h> = |r_1..r_k>, sum r_l = r.
  Data modes D: m = m'-k modes, n = n'-r photons, D = dim F_n^m = C(m+n-1, n).
- Unnormalised data state |phi(U')> = (I_D (x) <h|_H) Gamma_{n'}(U') |s'>;
  success probability p(U') = <phi|phi>; normalised |psi(U')> = |phi>/sqrt(p) (assumed p>0).
  Amplitudes: c_n = Perm(U'_{s,(n,h)}) / sqrt(prod_j n_j! prod_l r_l!).
- Real normalised HLO map  psi~ : X -> S^{2D-1} subset R^{2D},  psi~(U') = (Re psi, Im psi),
  domain X = {U' in U(m') : p(U') > 0}.
- Real Jacobian J(U') in R^{2D x M}, M = (m')^2: columns = Re/Im of
  delta_G psi = (1/||phi||)(delta_G phi - Re<psi|delta_G phi> psi),  delta_G phi = d/dt phi(e^{tG}U')|_{t=0},
  G running over a basis of u(m'). rank J <= 2D-1.
- Generic HLO rank R_HLO(s',h) = rank of J at generic U' (constant a.e. by real analyticity, App. B).

## Conjecture 2 (verbatim, `conj: 3`)
"Suppose the HLO map psi~ : X -> S^{2D-1} attains maximal rank almost everywhere on X, i.e.
R_HLO(s',h) = 2D-1. Then its image Y = psi~(X) is dense in S^{2D-1}."
(Stronger version mentioned in the text: Y = S^{2D-1}, exact preparation.)

## Instance studied (Table I, first row)
(m,n) = (3,3), (m',n') = (5,4), D = 10, reported R_HLO = 19 = 2D-1.
Input |1,1,1,1,0>, herald modes {4,5} with pattern |h> = |1,0> (Sec. III.C: k_occ = r = 1),
data modes {1,2,3}: three photons in three modes, 10-dim complex Fock space, S^19.
Question: is psi~(X) dense in S^19?

## Polynomial form (derived here, checked numerically in `model.py`)
With L_i(x) = sum_{j<=3} U'_{ij} x_j and c_i = U'_{i4} (i=1..4), the data state corresponds to the
ternary cubic f(x) = sum_i c_i prod_{l != i} L_l(x), and Fock amplitude c_n = sqrt(n!) * [x^n] f.
f depends only on V = U'[1..4, 1..4]; V is a 4x4 block of a 5x5 unitary iff its singular values are
(1,1,1,sigma), sigma in [0,1].

## Is this the smallest open instance?
Table I lists it as the smallest n>2, n<=m configuration reaching 2D-1. Smaller-dimensional settings with
maximal rank are already settled for other reasons: n=1 (any single-photon state is a passive unitary
image); passive cases r=0 without heralding loss (orbit of a compact group, image closed, so full rank
gives surjectivity); m=2 (every two-mode n-photon state is a product of n linear forms, hence exactly
preparable from n single photons with vacuum heralding when V can be an arbitrary n x 2 contraction);
n=2 (two-photon states <-> complex symmetric matrices; de Gliniasty et al. 2024 / Aralov 2026 give
explicit reachability). So among the paper's n>2 configurations, (3,3) from (5,4) is the smallest; we
did not find an n>2 configuration with D<10 and rank 2D-1 in the paper (D for n=3: m=3 gives 10;
n=3,m=2 gives D=4 but is covered by the m=2 factorisation argument).
