# PROOF (draft) — c_2^sym(m,2) = sqrt(y*), y* = largest root of y^3+16y^2-8y-10 = 1.03611733730651...

**Priority note.** The same value (in the form sqrt((1+r^2)/(r+sqrt(r^2+(1-r)^2))), r^3-3r^2-r+1=0)
was already claimed by "Carptopus", Zenodo 10.5281/zenodo.23395582 (v0.1-beta, 15 Oct 2026),
Corollary 1.2, for every m >= 2. The argument below was found independently in this session
(before that record was located) and is a different, shorter route to the p = 2 case. It is not new as a result.

Notation: S(X) = (|X|+|X^*|)/2, ||.|| = Frobenius, A_1..A_m in M_2(C), T = sum A_k, D = sum S(A_k).
c* := sqrt(y*) = 1.0178984906691398705130915736170631972054588907587...

## Theorem
For all m >= 2 and A_k in M_2(C): ||S(T)|| <= c* ||D||, and c* is attained (m = 2, two real rank-one matrices).

## Upper bound
**L1.** For W >= 0 and X in M_2: tr(S(X) W) >= ||W^{1/2} X W^{1/2}||_1.
Proof: X = |X^*|^{1/2} V |X|^{1/2} (V polar partial isometry). For any unitary U, by Cauchy-Schwarz,
|tr(U W^{1/2} X W^{1/2})| <= ||W^{1/2}|X^*|^{1/2}||_F ||V|X|^{1/2}W^{1/2}||_F <= sqrt(tr W|X^*| * tr W|X|)
<= tr(W S(X)); take U the polar unitary of W^{1/2}XW^{1/2}.
Hence, for W >= 0 with ||W|| = 1: ||D|| >= tr(DW) >= sum_k ||W^{1/2}A_kW^{1/2}||_1 >= ||W^{1/2}TW^{1/2}||_1.

**L2 (2x2 identity).** ||M||_1^2 = ||M||_F^2 + 2|det M| for M in M_2, so with
Phi_T(W) := (TWT^* + T^*WT)/2 + |det T| (tr(W) I - W):  ||W^{1/2}TW^{1/2}||_1^2 = <W, Phi_T(W)>.

**L3.** Phi_T is a positive map (tr(W)I - W >= 0 for 2x2 W >= 0) and self-adjoint for the trace inner product.
For Hermitian W = W_+ - W_- (Jordan decomposition), <W,Phi W> <= <|W|, Phi |W|> since <W_+, Phi W_-> >= 0,
and || |W| || = ||W||. So every Rayleigh quotient of Phi_T on Hermitian matrices is <= ||D||^2.

**L4 (Gram matrix).** Conjugate unitarily so that H := T^*T + TT^* is diagonal (all quantities are unitarily
covariant). Write tau = ||T||_1, Delta = |t11|^2 - |t22|^2, D2 = |t11|^2 + |t22|^2, d = |det T|.
On the orthonormal pair {I/sqrt2, E = diag(1,-1)/sqrt2}, the Gram matrix of Phi_T is
G = [[tau^2/2, |Delta|/2], [|Delta|/2, D2 - tau^2/2]]
(uses tr H = 2||T||_F^2, tau^2 = ||T||_F^2 + 2d, H_11 - H_22 = 2Delta).
**L5.** S(T) = (H + 2d I)/(2 tau), so ||S(T)||^2 = tau^2/2 + Delta^2/(2tau^2), and P := |Delta|/tau^2 equals
(l1-l2)/(l1+l2) for the eigenvalues of S(T); 0 <= P <= D2/tau^2 <= 1.

**Combination.** Normalise tau = 1. By L3, ||D||^2 >= lambda_max(G). Since D2 >= |Delta| = P and lambda_max is
monotone in the (2,2) entry, lambda_max(2G) >= lambda_max([[1,P],[P,2P-1]]) = P + sqrt((1-P)^2+P^2).
With 2||S(T)||^2 = 1 + P^2:
  ||S(T)||^2/||D||^2 <= R(P) := (1+P^2)/(P + sqrt(1-2P+2P^2)).
(P = 0 case: ratio <= 1 from G_11 alone.)

**L6 (one-variable bound).** R(P) <= y* on [0,1]. Since y*^2 < 4, 1+P^2-y*P > 0, so R(P) <= y* iff
f(P) := y*^2(1-2P+2P^2) - (1+P^2-y*P)^2 >= 0. disc_P f = -128 y^4 (y-1)^2 (y^3+16y^2-8y-10) and, exactly
(sympy minimal polynomials, scripts/exact_R.py), f(p*) = f'(p*) = 0 at p* = root of p^3-3p^2-p+1 in (0,1)
(p* = 0.46081112718911...). So f = -(P-p*)^2 q(P), q monic quadratic with q(0) = (1-y*^2)/p*^2 < 0 and
q(1) = 1 + 2p* - 2y* + (1-y*^2)/p*^2 = -0.497... < 0; q convex => q < 0 on [0,1] => f >= 0. Done.

## Lower bound (exact extremiser)
p = p*, a = sqrt p, b = sqrt(1-p)/2, r = sqrt(p^2+(1-p)^2), gamma = b^2/sqrt r, beta = (b^2 + a gamma)/(2b),
alpha = beta^2/gamma (alpha - a = 0.00792... > 0).
A = [[alpha, beta], [-beta, -gamma]],  B = [[a - alpha, b - beta], [beta - b, gamma]],  A + B = T = [[a, b], [-b, 0]].
Both are rank one of the form s R v v^T (R = diag(1,-1)), hence S(A) = diag(alpha, gamma),
S(B) = diag(alpha - a, gamma), D = diag(2alpha - a, 2gamma); S(T) has eigenvalues (1 +- p)/2.
Algebra: 2alpha - a = (b^4 + p gamma^2)/(2 b^2 gamma); with u = gamma^2 = b^4/r,
||D||^2 = (b^4+pu)^2/(4b^4u) + 4u = (r+p)/2, so ratio^2 = ((1+p^2)/2)/((r+p)/2) = R(p*) = y* exactly
(minimal polynomial of R(p*) - y* is x). Independently re-checked at 130-digit working precision with an
eigendecomposition-based S (scripts/exact_extremiser.py): ratio = 1.0178984906691398705130915736170631972054588907587...

## Checks
scripts/verify_lemmas.py: 20,000 random trials of L1-L5 and of the final chain for m = 2..4 (half rank-one);
worst violations: L1 -1.3e-6, L2 5.7e-14 (rounding), L3 -5e-3, L4 1.1e-15, L5 2.1e-14, chain -9.6e-4, final -1.2e-2.
Unconstrained multistart search (scripts/search.py, rank1.py, refine_mp.py): best 1.01789849066913987051309157361706...
(50-digit Newton, matches c*). SDP relaxation (sdp_relax.py) over T: 1.01789848 (solver tolerance).
Not done: external hostile review (see STATUS.md), Lean formalisation.
