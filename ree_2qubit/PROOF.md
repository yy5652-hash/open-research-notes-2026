# An obstruction theorem: beyond the known classes, the closest separable state is never algebraic

Status: paper proof, checked step by step by the worker; the lemmas were tested numerically (lemma_checks.py,
classII.py, certify.py). Astra's hostile review (astra_out.txt) found Theorems 1 and 2 correct; its corrections to
Corollary 3 (the missing entanglement hypothesis and the density wording) have been applied. Not peer reviewed. This does NOT give a closed formula for
E_R. It proves that no formula of "algebraic type" for the closest separable state can exist outside the two
classes where one is already known.

Notation. Two qubits, computational basis |00>,|01>,|10>,|11>. Gamma = partial transpose on B. D = separable = PPT
states. f_rho(sigma) = -Tr rho ln sigma, so S(rho||sigma) = -S(rho) + f_rho(sigma). A CSS of rho is a minimiser of
f_rho over D. Qbar = field of algebraic numbers (complex). "sigma is algebraic" means every matrix entry of sigma
in the computational basis lies in Qbar.

## Theorem 1
Let rho be an entangled two-qubit state with algebraic entries, and let sigma be a CSS of rho that has full rank.
If sigma is algebraic, then rho, sigma and H := (phi phi^dag)^Gamma all commute with each other. Here phi spans ker sigma^Gamma.
(Remarks: "algebraic" means all entries lie in Qbar. rho may be rank-deficient here. Theorem 1 does NOT use uniqueness
of the CSS; it holds for every full-rank CSS. Uniqueness, and full rank of rho, are used only in Corollary 3.)

## Theorem 2 (what the commuting case is)
Let rho be entangled and let sigma be a full-rank CSS of rho such that [sigma, H] = 0. Then rho is locally-unitarily
equivalent to one of the following:
 (a) a Bell-diagonal state, or
 (b) a state A1|00><00| + A4|11><11| + A(|01><01| + |10><10|) + D(|01><10| + |10><01|), with D > 0 real.
     This is the class of Chen–Meng–Jiang–Li (quant-ph/0502036, case phi = pi/2), with the two blocks relabelled;
     it contains the Kim–Hwang–Jung–Park "generalized Horodecki" states (Bell state + diagonal part), but NOT the Miranowicz–Ishizaka rho_GH with P != 1/2.
Closed formulas for E_R are known in both classes (Vedral–Plenio 1998; Chen et al. 2005).

## Corollary 3 (no algebraic CSS formula)
Suppose rho is entangled, full rank, has algebraic entries, and is not LU-equivalent to a state of class (a) or (b). Then its
(unique, Friedland–Gour) CSS has at least one transcendental entry. Consequently, no explicit expression that takes
algebraic values at algebraic arguments can give the CSS at that rho. Such expressions include finitely many
+, -, x, /, radicals, real roots of polynomials with algebraic coefficients, and Wootters-type formulas (square roots of
eigenvalues of algebraic matrices).
Explicit instance (rational): rho_ex = (1/10)|00><00| + (1/20)|11><11| + M on {|01>,|10>}, M = [[1/2,1/4],[1/4,7/20]].
Density: every non-empty relatively open set of ENTANGLED states contains a full-rank algebraic input whose CSS has
a transcendental entry. The same holds in the entangled part of the six-element X family {A1, A4 diagonal,
M = [[A2,D],[D,A3]]} away from A2 = A3. (Entanglement cannot be dropped: rho_0 = rho_ex/2 + I/8 is rational, full rank and
outside (a) ∪ (b), but it is PPT, so its CSS is rho_0 itself. Astra found this.)

## Proofs

**Lemma A (KKT).** Let sigma > 0 be a CSS of rho. Then there are mu > 0 and a unit vector phi with sigma^Gamma phi = 0 such that
    W := D ln(sigma)[rho] = I - mu (phi phi^dag)^Gamma,
and ker sigma^Gamma = span{phi}. Here D ln(sigma) is the Frechet derivative of the matrix logarithm.
*Proof.* f_rho is differentiable at sigma > 0, with directional derivative -Tr(rho D ln(sigma)[X]) = -Tr(D ln(sigma)[rho] X), because
D ln(sigma) is self-adjoint for the Hilbert–Schmidt product. The problem min f_rho subject to Tr sigma = 1, sigma >= 0, sigma^Gamma >= 0
is convex, and I/4 is a Slater point. Hence the KKT conditions are necessary. The constraint sigma >= 0 is inactive, so
D ln(sigma)[rho] = kappa I - Z^Gamma, with Z >= 0 and Z sigma^Gamma = 0. Pairing with sigma and using D ln(sigma)[sigma] = I gives
1 = Tr rho = kappa - Tr(Z sigma^Gamma) = kappa.
Next, dim ker sigma^Gamma <= 1. If the kernel had dimension 2, it would contain a product vector a⊗b: the determinant of the 2x2
coefficient matrix of x v1 + y v2 is a binary quadratic form and has a non-trivial complex zero. But then
<a⊗b|sigma^Gamma|a⊗b> = <a⊗b̄|sigma|a⊗b̄> > 0, a contradiction. So Z = mu phi phi^dag with mu >= 0. If mu = 0, then
D ln(sigma)[rho] = I = D ln(sigma)[sigma], so rho = sigma would be separable, contradicting entanglement. Hence mu > 0. □

**Divided differences.** Write sigma = V diag(s_1..s_4) V^dag, and X' = V^dag X V. Then
(D ln(sigma)[X])'_{ij} = X'_{ij} g(s_i, s_j), where g(x,x) = 1/x and g(x,y) = (ln x - ln y)/(x - y) for x != y.
(This is standard: the Daleckii–Krein formula.)

**Proof of Theorem 1.** sigma is algebraic, so its eigenvalues s_i are algebraic (and positive), and V can be chosen with algebraic
entries. sigma^Gamma is algebraic, so phi can be chosen algebraic, and H = (phi phi^dag)^Gamma is algebraic. rho' = V^dag rho V and H' = V^dag H V
are algebraic. Diagonal entries of Lemma A: rho'_ii / s_i = 1 - mu H'_ii. Since Tr H = 1, some H'_ii != 0, so mu is algebraic.
Off-diagonal entries (i != j): rho'_ij g(s_i,s_j) = -mu H'_ij. Suppose s_i != s_j and rho'_ij != 0. Then
ln(s_i/s_j) = -mu H'_ij (s_i - s_j) / rho'_ij is algebraic and non-zero. But exp(ln(s_i/s_j)) = s_i/s_j is algebraic, which contradicts the
Hermite–Lindemann theorem (exp(beta) is transcendental for every algebraic beta != 0). Hence rho'_ij = 0 whenever s_i != s_j, and
then mu H'_ij = 0, so H'_ij = 0 (mu > 0). So rho' and H' are block diagonal with respect to the eigenspaces of sigma, that is,
[rho, sigma] = [H, sigma] = 0. Then rho = D ln(sigma)^{-1}[I - mu H] = sigma (I - mu H) commutes with H. □

**Proof of Theorem 2.** Local unitaries W = U⊗V act covariantly: (W X W^dag)^Gamma = (U⊗V̄) X^Gamma (U⊗V̄)^dag, and separability and S are invariant.
So we may assume phi = a|00> + b|11> with a >= b >= 0 and a^2 + b^2 = 1. We have b > 0: otherwise phi is a product vector in
ker sigma^Gamma, which is impossible for sigma > 0 (as in Lemma A). Now
    H = a^2|00><00| + b^2|11><11| + ab(|psi+><psi+| - |psi-><psi-|).
The commutation gives rho = sigma(I - mu H) (from Theorem 1's last line, which only used [sigma,H]=0 and Lemma A).
* Case a != b. The eigenvalues a^2, b^2, ab, -ab are distinct, so sigma, and hence rho = sigma(I - mu H), is diagonal in the basis
  {|00>,|11>,|psi+>,|psi->}. This is class (b) with A = (rho_{psi+} + rho_{psi-})/2 and D = (rho_{psi+} - rho_{psi-})/2. D can be made
  >= 0 by Z on one qubit; D != 0 since rho is entangled.
* Case a = b. Here H = SWAP/2. sigma commutes with SWAP, so sigma = sigma_s ⊕ s P_-, where sigma_s is supported on the symmetric subspace.
  Tr(sigma H) = Tr(sigma^Gamma phi phi^dag) = 0 gives Tr sigma_s = s, so s = 1/2 and sigma = (tau + P_-)/2 with tau a state on the symmetric
  subspace. Kernel condition: sigma^Gamma Phi+ = 0, and P_-^Gamma = I/2 - |Phi+><Phi+|, so this is tau^Gamma Phi+ = Phi+/2.
  Write tau in the magic triplet basis {Phi+, iPhi-, ipsi+} as tau = S + iA (S real symmetric, A real antisymmetric with entries v0,v1,v2).
  Then tau^Gamma Phi+ - Phi+/2 = (sqrt2/2)(v0, v1+iv2, v1-iv2, -v0) (exact sympy computation, classII.py), so A = 0.
  The diagonal group {U⊗U : U in SU(2)} fixes psi- and acts on the magic triplet {Phi+, iPhi-, ipsi+} by real orthogonal matrices, filling out all of SO(3) (spin-1 representation). (Independent check by Astra: tau^Gamma Phi+ = vec(Tr_B tau)/sqrt2, so the kernel condition is Tr_B tau = I/2.) So it diagonalises S,
  and then tau, sigma and rho = (1 - mu/2) sigma_s ⊕ (1 + mu/2)(1/2) P_- are Bell-diagonal. This is class (a). □

**Proof of Corollary 3.** rho > 0 forces supp sigma ⊇ supp rho, so sigma > 0, and the CSS is unique (Friedland–Gour). If sigma were
algebraic, Theorems 1 and 2 would put rho in (a) ∪ (b). For rho_ex: it is entangled (the {00,11} block of rho_ex^Gamma has determinant (1/10)(1/20) - (1/4)^2 = -23/400 < 0); its eigenvalues 1/10, 1/20, (17 ± sqrt(109))/40 are distinct,
and its eigenvectors are |00>, |11> and two vectors cos t|01> + sin t|10> with t != pi/4 (because M_11 != M_22 and M_12 != 0), which are
neither product nor maximally entangled. A nondegenerate state LU-equivalent to a class-(a) state has all four eigenvectors
maximally entangled. One LU-equivalent to a class-(b) state has two product eigenvectors and two maximally entangled ones
(nondegenerate: then the eigenvectors are fixed up to phase, and LU preserves Schmidt coefficients). So rho_ex is in neither
class. For density: (a) ∪ (b) is a finite union of images of real-algebraic sets of dimension <= 3 + 6 and <= 3 + 6 under the
6-dimensional LU group, so it is nowhere dense in the 15-dimensional state space; algebraic points are dense. Within the
six-element X family the same eigenvector argument applies at every nondegenerate point with A2 != A3 and D != 0. □

## Numerical certificate for rho_ex (certify.py, certificate_rho_ex.json; mpmath, 70 working digits)
Two independent solvers: A minimises the reduced objective (Newton on the exact sympy gradient); B solves the inverse
(Ishizaka / Miranowicz–Ishizaka / Friedland–Gour) equations without any objective. They agree to 9e-72 in every entry of sigma. A generic 4x4 check (no
structural assumption) gives a KKT residual |W - (I - mu H)| <= 3e-71, sigma^Gamma >= 0 with a 1-dimensional kernel, and
||[rho,sigma]|| = 0.0272 != 0, consistent with Theorem 1.
    E_R(rho_ex) = 0.06625903762671683094040307268688429674284602050267680273 (nats)
cvxpy/Clarabel on the full 4x4 PPT set, with no symmetry assumed, gives 0.066259037678 (agreement to 5e-11).
The same pipeline for the generalized Horodecki state rho_GH (p = 1/2, P = 3/10; certificate_rho_gh.json) finds a
full-rank KKT point (min eigenvalue 1.15e-4), so the CSS is full rank there numerically. If so, Theorem 1 makes it transcendental; rho_GH is outside (a) ∪ (b) for 0<P<1, P != 1/2, because its range contains no maximally entangled vector (Astra's argument), while every rank-2 state in (a) or (b) has one. Value:
E_R(rho_GH) = 0.07402813559682498520037577612867245640173775294210863093. That this full-rank CSS exists rests on the
numerical certificate in round 1. [Round 2: superseded. Full rank is now proved by an interval Krawczyk enclosure; see Corollary 5. The 50-digit E_R value itself is still a non-interval numerical value.]

## What this does and does not show
* Shows (round 1): necessity only. An algebraic full-rank CSS of an entangled algebraic state can occur ONLY in the two known classes. [Round 2: Theorem 3 adds the converse for FULL-RANK rho, giving: CSS algebraic iff rho is separable or LU-equivalent to class (a)/(b). For rank-deficient rho with a full-rank CSS, only necessity is proved.] This explains rigorously why
  Miranowicz–Ishizaka found the inverse equations "seemingly" non-invertible.
* Does not show: that E_R has no closed formula. E_R = -S(rho) - Tr rho ln sigma could still be an elementary
  (log/exp) expression. Ruling that out would need a differential-algebra (Liouville/Risch-type) argument for the implicit
  equations ln(s_i/s_j) = algebraic, as is done for Lambert W.
* Does not cover a rank-deficient CSS (e.g. the Horodecki state P = 1/2, whose CSS has rank 3).

---------------------------------------------------------------------------------------------------------------
# Round 2 (2026-11-26): converse, a rigorous rho_GH example, and rank 3

**Lemma C (KKT sufficiency).** Let sigma > 0 be a PPT state with sigma^Gamma phi = 0. Suppose D ln(sigma)[rho] = I - mu (phi phi^dag)^Gamma
for some mu >= 0. Then sigma is a CSS of rho.
*Proof.* Take any PPT state omega. The directional derivative of f_rho at sigma towards omega is
-Tr(D ln(sigma)[rho](omega - sigma)) = -Tr(omega - sigma) + mu Tr((phi phi^dag)^Gamma (omega - sigma)) = mu(<phi|omega^Gamma|phi> - <phi|sigma^Gamma|phi>) = mu <phi|omega^Gamma|phi> >= 0.
f_rho is convex on the convex PPT set, so sigma is a minimiser. Uniqueness is not claimed. □

## Theorem 3 (converse). Main Theorem = Theorems 1 + 2 + 3
Let rho be a FULL-RANK two-qubit state with algebraic entries. Its (unique) CSS is algebraic **if and only if**
rho is separable, or rho is LU-equivalent to a state of class (a) or class (b).
(The "only if" direction for entangled rho is Theorems 1 + 2. For separable rho the CSS is rho itself.)

*Proof of "if".* Let rho be entangled and rho = W rho_f W^dag with W = U⊗V local and rho_f in class (a) or (b).
Step 1: the CSS commutes with rho.
* Class (a): let G be the group of conjugations by {1⊗1, X⊗X, Y⊗Y, Z⊗Z} (a group up to phases). Bell-diagonal states are G-invariant. The four Bell states have distinct joint
  eigenvalues under (X⊗X, Z⊗Z), so the G-invariant operators are exactly the Bell-diagonal ones.
* Class (b): let G be generated by {u_t⊗u_t : u_t = diag(1, e^{it})} and SWAP. The charges are 0, 1, 1, 2 on |00>, |01>, |10>, |11>,
  so G-invariant operators are block diagonal: |00>, the {01,10} block, |11>. SWAP-invariance makes the middle block a span of I and X.
  So G-invariant operators are exactly those diagonal in {|00>, |11>, psi+, psi-}, and rho_f (D real) is one of them.
* In both cases G preserves the separable set (SWAP does too, although it is not local) and S is unitarily invariant.
  Twirling sigma_f -> sigma_bar = average over G of g sigma_f g^dag keeps sigma_bar separable, and convexity of S(rho_f || .) gives
  S(rho_f || sigma_bar) <= S(rho_f || sigma_f). So sigma_bar is a CSS of rho_f. Uniqueness (rho_f > 0) gives sigma_f = sigma_bar, which is
  G-invariant and hence diagonal in the same basis as rho_f. Transporting back, the CSS sigma = W sigma_f W^dag satisfies [sigma, rho] = 0.
Step 2: the commuting first-order characterisation. For sigma > 0 with [sigma, rho] = 0, the Daleckii–Krein formula gives
  D ln(sigma)[rho] = sigma^{-1} rho, since rho' is block diagonal in sigma's eigenspaces and g = 1/s there.
  So a feasible commuting sigma > 0 is a CSS iff Tr(sigma^{-1} rho (omega - sigma)) <= 0 for every PPT state omega.
  (Necessity: directional derivative. Sufficiency: convexity, as in Lemma C.)
Step 3: real-closed-field transfer. Encode Hermitian 4x4 matrices by their 16 real coordinates. Let Phi(sigma, T) be the
  first-order formula, in the language of ordered fields with parameters Re/Im of the entries of rho (real algebraic numbers):
  "sigma Hermitian, Tr sigma = 1, for all x != 0: x^dag sigma x > 0; sigma T = I; for all x: x^dag sigma^Gamma x >= 0; sigma rho = rho sigma;
  for all omega (omega >= 0 and omega^Gamma >= 0 and Tr omega = 1 implies Re Tr(T rho (omega - sigma)) <= 0)".
  By Steps 1 and 2, R satisfies "exists sigma, T: Phi". The real algebraic numbers R_alg form a real closed field, and R_alg ⊂ R is an
  elementary extension (Tarski: RCF admits quantifier elimination, so it is model complete). Hence there is a pair
  (sigma_0, T_0) over R_alg with R_alg satisfying Phi(sigma_0, T_0), and by elementarity R does too. By Step 2, sigma_0 is a CSS. By uniqueness
  sigma_0 = sigma, so sigma has algebraic real and imaginary parts, i.e. algebraic entries. Note W itself may be transcendental; it is
  never used in Phi. □
(Remark: the conclusion is that the real and imaginary parts of every entry of the CSS are real algebraic numbers. The LU change of frame W is used only in Step 1, to prove that a commuting CSS exists over R; W does not occur in Phi or in the transfer step.)
Evidence test (findpoly_test.py). For the rational class-(b) state A1 = 1/10, A4 = 1/20, A = 17/40, D = 1/4 (certify_out_chen.json),
mpmath.findpoly returns CANDIDATE degree-2 integer relations, e.g. 42900 x^2 - 9160 x + 441 for sigma_00. These are not verified exactly; Theorem 3 proves algebraicity but not this particular polynomial.
For rho_ex the search returned no relation of degree <= 6 with coefficients up to 10^6. This is a numerical search, not a proof of non-existence; Corollary 3 is the proof.

## Corollary 5 (rho_GH, now rigorous)
Let rho_GH = (1/2)|00><00| + (1/2)|psi><psi|, psi = sqrt(3/10)|01> + sqrt(7/10)|10>, entries algebraic. Then:
(i) rho_GH has a FULL-RANK CSS sigma*;
(ii) every full-rank CSS of rho_GH has a transcendental entry.
*Proof.* (i) krawczyk_gh.py writes the inverse (KKT) equations (sigma - mu K)(x) = rho_GH, K = (D ln sigma)^{-1}[(phi phi^T)^Gamma], in
closed form for x = (R1, N1, N2, theta, mu). The constraint y^2 = R1 R4 is built in, so sigma^Gamma = [[R1, y],[y, R4]] ⊕ diag(N_11, N_22) is
exactly PSD with kernel phi. The omitted (10,10) entry follows exactly from Tr K = Tr(sigma H) = <phi|sigma^Gamma|phi> = 0, and all other entries vanish by the matrix form, so the zero gives the FULL KKT equation. In 80-digit interval arithmetic, with the exact constants enclosed, the Krawczyk operator maps the box
(radius 1e-40) strictly into its interior, so a unique exact zero x* lies in the box (Krawczyk/Moore). Over the box:
  - R1, R4, N1, N2 > 0, with 0.00011516 < N2 < 0.00011517 (these are the eigenvalues of sigma; exact enclosures of width 2e-40 are in krawczyk_gh_out.json);
  - 1.10022 < mu < 1.10024;
  - y > 0.
So sigma* > 0 satisfies the KKT equations exactly, and by Lemma C it is a CSS. The closed-form K was checked against the generic
eigen-based code (check_kformula.py, residual 8e-51 at the rounded midpoint).
(ii) Over the box, 0.00248861 < ([rho_GH, sigma*])_{01,10} < 0.00248862, so it is non-zero, so sigma* does not commute with
rho_GH. More generally, if any full-rank CSS were algebraic, Theorems 1 and 2 would make rho_GH LU-equivalent to a (rank-2) state of
class (a) or (b). The proof of Theorem 2 does not use full rank of rho. But the range of every rank-2 state of class (a) or (b)
contains a maximally entangled vector: two Bell states, or psi±, or Phi+ ∈ span{|00>, |11>}. The range span{|00>, psi} of rho_GH
contains none: alpha|00> + beta psi has concurrence 2|beta|^2 sqrt(21)/10 < 1. LU preserves this property. □

## Theorem 4 (rank-3 CSS; repaired after Astra round-2 review)
Let rho be an entangled two-qubit state with algebraic entries, and let sigma be a CSS of rho of rank 3 that is algebraic. Then:
(i) the kernel vector e of sigma (ker sigma = span{e}) is entangled, and ker sigma^Gamma = span{phi} with phi entangled;
(ii) rho, sigma and H = (phi phi^dag)^Gamma pairwise commute, and H e = h e with h < 1.
No further hypotheses are needed. (Part (i) does not need algebraicity.)

*Lemma D (first order at a rank-3 point).* Since f_rho(I/4) < ∞, a CSS satisfies supp rho ⊆ S := e^perp. For a state omega and
sigma_t = sigma + t(omega - sigma):
  f_rho(sigma_t) = f_rho(sigma) - t Tr(rho_S D ln(sigma_S)[(omega - sigma)_SS]) + O(t^2 log(1/t)),  t -> 0+.
*Proof.* Use ln X = ∫_0^∞ [(1+s)^{-1} I - (X+s)^{-1}] ds and the Schur complement: [(sigma_t + s)^{-1}]_SS = (A_t + s - E_t(s))^{-1}, where
A_t = sigma_S + t(omega - sigma)_SS, E_t(s) = t^2 B (t d + s)^{-1} B^dag, B = omega_SE and d = omega_EE >= 0. If d = 0, then B = 0 because omega >= 0,
and the logarithm acts on the support. Otherwise ||E_t(s)|| <= t||B||^2/d is uniformly small, and A_t + s >= a/2 + s with a = lambda_min(sigma_S).
The resolvent identity gives ||(A_t + s - E)^{-1} - (A_t + s)^{-1}|| <= C t^2/((t d + s)(a/2 + s)^2), which integrates to O(t^2 log(1/t)).
Finally ln A_t = ln sigma_S + t D ln(sigma_S)[(omega - sigma)_SS] + O(t^2), because ln is real-analytic near sigma_S > 0. □
(Numerical check: lemmaD_check.py; the finite differences converge to the formula with error ~ h log(1/h).)

*KKT at rank 3.* Set W~ = D ln(sigma_S)[rho_S] ⊕ 0 on S ⊕ span{e}. By Lemma D and convexity, sigma is optimal iff Tr(W~ omega) <= 1 = Tr(W~ sigma)
for every PPT state omega, i.e. I - W~ lies in the dual of the PPT cone. That dual is PSD + PSD^Gamma; the sum is closed because
PSD ∩ (-PSD^Gamma) = {0}. So I - W~ = P + Q^Gamma with P, Q >= 0. Pairing with sigma gives Tr(P sigma) = Tr(Q sigma^Gamma) = 0, so P = p e e^dag and
supp Q ⊆ ker sigma^Gamma. Also Q != 0: if Q = 0, the S-block gives D ln(sigma_S)[rho_S] = I_S, so rho = sigma would be separable. Hence ker sigma^Gamma != {0}.

*Proof of (i).* Suppose e were a product vector; by local unitaries take e = |00>. Then sigma has zero first row. Since
(sigma^Gamma)_{00,00} = 0 and sigma^Gamma >= 0, the first row of sigma^Gamma vanishes too, which forces sigma_{01,10} = 0. On {|01>,|10>,|11>}, sigma_S and (sigma^Gamma)_S then differ
only by conjugating the (10,11) entry, so they have the same characteristic polynomial (checked numerically: productkernel_check.py).
So ker sigma^Gamma = span{|00>}, Q = mu|00><00| = mu H with H = |00><00|, and P_S H P_S = 0. The S-block gives D ln(sigma_S)[rho_S] = I_S, so rho = sigma,
a contradiction. Hence e is entangled. A product vector a⊗c ∈ ker sigma^Gamma would give a⊗c̄ ∈ ker sigma = span{e}, so ker sigma^Gamma contains
no product vector. It is therefore 1-dimensional (two dimensions always contain a product vector), spanned by an entangled phi with
Schmidt coefficients a >= b > 0. □
*Proof of (ii).* Q = mu phi phi^dag with mu > 0. The blocks of I - W~ = p e e^dag + mu H give:
  (S×S) D ln(sigma_S)[rho_S] = I_S - mu H_S, with H_S := P_S H P_S|_S;   (S×e) mu P_S H e = 0, so H e = h e;   (e×e) p = 1 - mu h.
h <= lambda_max(H) = a^2 < 1, so Tr H_S = 1 - h > 0. Choose an algebraic orthonormal eigenbasis of sigma_S (eigenvalues s_1, s_2, s_3 > 0) and an
algebraic unit phi. Some diagonal entry (H_S)'_ii != 0, so mu is algebraic. As in Theorem 1, Hermite–Lindemann forces rho'_ij = 0 and
(H_S)'_ij = 0 whenever s_i != s_j, so [sigma_S, rho_S] = [sigma_S, H_S] = 0. Inverting the compressed derivative gives the exact identity
rho_S = sigma_S(I_S - mu H_S), hence [rho_S, H_S] = 0 as well. Together with H e = h e and rho e = sigma e = 0, all three operators are block
diagonal on S ⊕ span{e} and pairwise commute. □
**Limits of the method.** (1) No classification of the commuting rank-3 case was done, so there is no rank-3 analogue of Theorems 2 and 3.
(2) Rank <= 2 CSS (pure states, VP) is not treated. Such cases can be algebraic outside classes (a) and (b): the pure state
sqrt(1/3)|00> + sqrt(2/3)|11> has the algebraic CSS diag(1/3, 0, 0, 2/3). So the full-rank qualifier in the headline is essential.
Consistency check: the Horodecki state (P = 1/2) has a rank-3 CSS with entangled kernel psi-, and it commutes with rho (lemmaD_check.py).


---------------------------------------------------------------------------------------------------------------
# Round 3 (2026-11-26): certified E_R(rho_GH) and the rank-3 classification

## Corollary 7 (interval-certified value)
E_R(rho_GH) for p = 1/2, P = 3/10 lies in
  [0.0740281355968249852003757761286724564009622, 0.0740281355968249852003757761286724564025133]
(width 1.6e-39; ree_interval_gh.py, ree_interval_gh_out.json).
*Proof.* Corollary 5 gives a CSS sigma*, whose parameters lie in the Krawczyk box (radius 1e-40; the box is enlarged to 2e-40 to absorb the
50-digit rounding of the saved centres). Then E_R = S(rho||sigma*) = -ln 2 - (1/2) ln R1 - (1/2)[ln N1 <psi|u1>^2 + ln N2 <psi|u2>^2],
using S(rho_GH) = ln 2 (spectrum {1/2, 1/2}) and the eigen-decomposition of sigma*. This was evaluated in 80-digit interval arithmetic
over the box, with the exact constants enclosed. □ The result agrees with the non-interval 50-digit value 0.07402813559682498520037577612867245640173775...

## Theorem 6 (which entangled algebraic rho have an algebraic rank-3 CSS)
Let rho be an entangled two-qubit state with algebraic entries. Then rho has a rank-3 CSS with algebraic entries **iff** rho is
LU-equivalent to
 (a') a Bell-diagonal state of rank exactly 3, or
 (b') rho_b' = A1|00><00| + A4|11><11| + lam|psi+><psi+|, with lam > 0 and A1, A4 >= 0 (entangled iff lam^2 > 4 A1 A4).
(b') is class (b) with D = A, i.e. one Bell weight of the coherent block vanishes. It contains the Horodecki states and the
Kim et al. "generalized Horodecki" states (normalisation A1 + A4 + lam = 1). In the displayed frame, (b') admits a rank-3 CSS with zero weight on psi-.
(CSSs need not be unique: the pure Bell state also has a rank-2 CSS with weight 1/2 on psi-.)

*Proof of "only if".* Let sigma be an algebraic rank-3 CSS. By Theorem 4, e (ker sigma = span e) and phi (ker sigma^Gamma = span phi) are entangled,
rho, sigma and H pairwise commute, H e = h e, rho_S = sigma_S(I_S - mu H_S) and rho e = 0. Bring phi to a|00> + b|11>, a >= b > 0, by a local unitary
(covariance as in Theorem 2). H has eigenvectors |00>, |11>, psi+, psi- with eigenvalues a^2, b^2, ab, -ab.
* a != b: the eigenvalues are distinct. e is an entangled eigenvector of H, so e is psi+ or psi-. sigma and rho are diagonal in
  {|00>, |11>, psi+, psi-} with zero weight on e. Applying Z on one qubit if e = psi+ makes e = psi-, which gives (b').
* a = b: H = SWAP/2, with eigenspaces Sym (eigenvalue 1/2) and C psi- (eigenvalue -1/2). e is an eigenvector. If e = psi-, sigma is supported on Sym and
  Tr(sigma H) = Tr sigma/2 = 1/2 != 0. But Tr(sigma H) = <phi|sigma^Gamma|phi> = 0, a contradiction. So e ∈ Sym and sigma = sigma_s ⊕ s P_-. As in Theorem 2,
  Tr(sigma H) = 0 gives s = 1/2, and sigma^Gamma Phi+ = 0 gives Tr_B tau = I/2 for tau = 2 sigma_s, so tau is real symmetric in the magic triplet basis. A U⊗U
  rotation diagonalises tau in the Bell basis, so sigma and rho = sigma(1 - mu H) are Bell-diagonal, with rho e = 0 and rank sigma = 3.
  rho has rank <= 3. It cannot have rank 2 (next paragraph). If it has rank 1, it is a Bell state, which is LU-equivalent to (b') with A1 = A4 = 0. Otherwise it has rank 3, which is (a').
*Rank-2 Bell-diagonal rho have no rank-3 CSS.* Let rho = lam B1 + (1-lam) B2 (B_i Bell projectors, 1/2 < lam < 1). Twirling with the Bell group
maps any CSS to a Bell-diagonal CSS of rank >= its rank (the twirl is an average of unitary conjugates, so the rank does not decrease).
A Bell-diagonal separable sigma = sum w_i B_i has all w_i <= 1/2. The objective -lam ln w1 - (1-lam) ln w2 under w1, w2 <= 1/2 has the
unique minimiser w1 = w2 = 1/2, i.e. sigma = (B1 + B2)/2, which has rank 2. So no CSS of rank 3 exists. □
*Proof of "if".* Step 1: a commuting rank-3 CSS exists over R.
* (a'), rho = sum lam_i B_i with lam_4 = 0 and lam_1 = max > 1/2: sigma = B1/2 + sum_{i=2,3} lam_i B_i/(2(1-lam_1)) is the CSS (Vedral–Plenio).
  It is rational in lam and has rank 3.
* (b'): twirling over the group G of Theorem 3 (class b) shows that some CSS is diagonal: sigma = s1|00><00| + s4|11><11| + s+ psi+ + s- psi-, with
  separability ⟺ (s+ - s-)^2 <= 4 s1 s4 (the inner block of sigma^Gamma, diag((s+ + s-)/2), is automatically >= 0). Consider the problem P0, with s- = 0
  imposed: minimise -A1 ln s1 - A4 ln s4 - lam ln s+ subject to s1 + s4 + s+ = 1 and s+^2 <= 4 s1 s4. It is convex (a rotated second-order cone),
  Slater holds, and the minimiser has s1, s4, s+ > 0 (lam > 0 and s+^2 <= 4 s1 s4). KKT with multipliers kappa, nu >= 0 gives
  A1/s1 = kappa - 4 nu s4, A4/s4 = kappa - 4 nu s1, lam/s+ = kappa + 2 nu s+. Summing s_i * (stationarity) and using s+^2 = 4 s1 s4 when nu > 0
  gives kappa = 1. Hence 0 <= 4 nu s4 = 1 - A1/s1 <= 1 and 0 <= 4 nu s1 = 1 - A4/s4 <= 1, so
     (lam/s+ - 1)^2 = 4 nu^2 s+^2 = 16 nu^2 s1 s4 = (1 - A1/s1)(1 - A4/s4) <= 1,   i.e.   lam/s+ <= 2.
  (If nu = 0, then lam/s+ = 1.) In the full diagonal problem P, with s- >= 0 free, the KKT conditions at (P0-optimum, s- = 0) need only the extra
  inequality ∂L/∂s- |_{s-=0} = kappa - 2 nu s+ >= 0, for the minimisation Lagrangian and the feasible direction s- ↑ (corrected sign, Astra round 3). This is lam/s+ - 1 <= 1, which holds. Rigorous form: write the full feasible set as s_i >= 0, Tr = 1, [[2 s1, s+ - s-],[s+ - s-, 2 s4]] ⪰ 0. This set is convex, and at the candidate the active constraint is h = s+ - s- - 2 sqrt(s1 s4) <= 0, whose gradient is (2 s+)^{-1} times that of the quadratic constraint, so the multipliers rescale. Hence KKT sufficiency applies.
  Explicit witness, for comparison: (b') is Kim–Hwang–Jung–Park arXiv:1002.4695 Eq. (5.1) up to a local flip. Their Eq. (5.8) gives the CSS weights (s1, s4, s+, s-) = (p^2, q^2, 2pq, 0) with p = A1 + lam/2 and q = A4 + lam/2, which is rational in the entries. P is convex, so the P0 optimum
  is optimal for P, hence a CSS, of rank 3 (s1, s4, s+ > 0) and commuting with rho_b'.
Step 2 (transfer). Let sigma > 0 on S be commuting with rho, with supp rho ⊆ S. By Lemma D (rank 3, i.e. a one-dimensional kernel, which is all Theorem 6 needs), the
directional derivative is -Tr(sigma^+ rho (omega - sigma)), where sigma^+ is the Moore–Penrose inverse. So such a sigma is a CSS iff
Tr(sigma^+ rho (omega - sigma)) <= 0 for all PPT states omega (necessity from Lemma D, sufficiency from convexity). Let Phi(sigma, T) be the first-order formula
over the real-algebraic parameters of rho:
  "sigma is a PPT state; T is the Moore–Penrose inverse of sigma (sigma T sigma = sigma, T sigma T = T, sigma T and T sigma Hermitian); rank sigma = 3
  (det sigma = 0 and some 3x3 minor != 0); sigma T rho = rho; sigma rho = rho sigma; for all PPT states omega: Re Tr(T rho (omega - sigma)) <= 0".
R satisfies "exists sigma, T: Phi" by Step 1 (transported back by the LU frame change, which preserves every clause). By Tarski transfer
(R_alg ≺ R) there is a witness with real-algebraic coordinates, and Phi holds for it in R. So it is an algebraic rank-3 CSS. □
Note that uniqueness is not needed anywhere. Non-uniqueness does occur: the Bell state psi+ (A1 = A4 = 0 in (b')) has the rank-3 CSS
(|00><00| + |11><11|)/4 + psi+/2 and also the rank-2 CSS (|01><01| + |10><10|)/2; compare Miranowicz–Ishizaka Sec. VII.
Numerical checks (rank3_class_check.py): for random (b') states, the general 4x4 cvxpy CSS (no symmetry assumed) has <psi-|sigma|psi-> < 1e-6,
the P0 value agrees with cvxpy to about 2e-7, and lam/s+ ∈ [1.07, 1.70] <= 2. The A4 = 0 case reproduces the Horodecki formula.

## Liouville/Risch non-elementarity of E_R (item 4)
Not attempted in this round. The obstacle is that one would need a differential-algebraic model of the implicit system:
ln(N1/N2) = (algebraic in N1, N2, theta, R1), together with the algebraic constraints. One would then show that its solution branch is not
in any Liouvillian extension of C(rho entries). This is the standard approach for Lambert W, but here the system has several unknowns. Caution (Astra): non-Liouvillian optimal PARAMETERS would not by themselves make the optimal VALUE E_R non-elementary, because cancellations could occur. One would need to treat the value function directly, or recover the parameters from E_R and its derivatives (envelope theorem: the gradient of E_R in rho gives ln sigma).
