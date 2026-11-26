# ROUND 2 (2026-11-26): local optimality certificate, Weyl–Heisenberg dual condition, basin hopping

Notation as in STATEMENT.md / PROOF_SIC.md: h = (1+4cos(π/9))/6, c = cos(π/9), Hesse POVM H_a = ψ_aψ_a†/6,
ψ_a = D_a(0,1,−1), a ∈ Z_3². 𝒫 = projectively simulable POVMs. Exact arithmetic is in Q(ζ), ζ = e^{iπ/18}.

---------------------------------------------------------------------------------------------------------------
## 1. Theorem A (strict local minimality of the Hesse SIC)

**Theorem A.** (i) v*(H) = h exactly. (ii) Let d(E) = min_{σ,U} max_a ‖E_{σ(a)} − U H_a U†‖ (σ a relabelling,
U unitary). There are ρ > 0 and κ′ > 0 such that every qutrit POVM E with at most 9 rank-1 effects and d(E) < ρ satisfies
  v*(E) ≥ h + κ′ · d(E)².
Hence the Hesse SIC is a strict local minimiser of v* over POVMs with ≤ 9 rank-1 effects, modulo unitary conjugation
and relabelling (both leave v* invariant). [Corrected after hostile review: the first draft measured the distance to
the unitary orbit only, which is false — swapping two Hesse labels is not unitarily implementable.]

Status: proof below; every finite fact it uses is certified exactly (cyclotomic arithmetic / reduction mod p) or by
interval arithmetic (mpmath.iv): exact_second_order.py (C1–C6), validity_check.py (v*(H) ≤ h).
Not a numerical claim. Explicit ρ, κ are not computed (the argument is the implicit-function theorem + compactness).

### 1.1 Finite certified facts
- **C1** (exact). The 216 vectors D_a s ξ, s ∈ SL(2,3) = ⟨diag(ω,1,1), 𝟙+(ω−1)|ν⟩⟨ν|⟩, ξ = (1, 2ζ^{−10}, 2ζ^{10})/3
  (Cobucci et al. App. D), with vector D_a s ξ assigned to outcome a, split into 72 orthonormal bases, and
  (1/72)Σ_l P_{·|l} = Φ_h(H) exactly. So v*(H) ≥ h.
- **Validity** (exact, validity_check.py). For every ONB and labels, Σ_i ⟨e_i|ρ_{a_i}|e_i⟩ ≤ (4/3)(1+c), ρ_a = ψ_aψ_a†/2:
  repeated labels give ≤ 2; the 72 "triangle" triples have the exact KKT certificate Z = M = Σ_i ρ_{a_i}P_i from the
  matching Cobucci basis (M Hermitian, tr M = (4/3)(1+c), M − ρ_{a_i} ⪰ 0 by exact principal minors); the 12
  collinear triples (exact det = 0) have the certificate Z = projector onto their 2-dim span (Z ⪰ ρ_{a_i}, tr Z = 2).
  Signs of nonzero exact minors are read from rigorous interval enclosures (mpmath.iv); routing is by exact det. Hence the witness
  Y′_a = (β/3)𝟙 − ρ_a/3, β = (4/9)(1+c), is valid, and Σ_a tr(Y′_a Φ_v(H)_a) = β − (2v+1)/3 ≥ 0 forces v ≤ h.
  **So v*(H) = h** (this reproves Cobucci et al.'s value with an exact certificate on both sides).
- **C2** (exact). Y_a := −ψ_aψ_a† satisfies ⟨Y, P_{·|l}⟩ = const and Σ_a [P_{a|l}, Y_a] = 0 for all 72 bases, i.e. ℓ := ⟨Y,·⟩
  annihilates the image of J := DΨ(0) (weights and rotations; Ψ defined in 1.2).
- **C3** (exact, mod p = 1073741833 ≡ 1 mod 36). rank J ≥ 71. Since im J ⊂ ℓ^⊥ ∩ 𝒲 (𝒲 = {Σ_a X_a = 0}, dim 72) and
  ℓ is not constant on 𝒲, im J = ℓ^⊥ ∩ 𝒲 exactly (rank 71).
- **C4** (exact). Stationarity: the gradient of V ↦ ℓ(Φ_h(E(V))) at V_0 = Ψ/√6 lies in the normal space {MV_0 : M = M†}.
- **Transversality** (mod p). The 17 gauge directions (iKV_0, K Hermitian; column phases) and 28 exact tangent vectors
  X_1..X_28 (tangent projections of coordinate directions, scaled by 1/√6) span the 45-dim tangent space.
- **C5** (exact). Exact z_1..z_28 ∈ R^{719} with J z_i = T_1(X_i) := Φ_h(DE[X_i]) on all 81 real coordinates, and an exact
  ζ ∈ ker J (one rotation column plus a pivot correction).
- **C6** (interval). With Q the quadratic part of Ψ, ℓ(Q(z)) = zᵀH_f z (H_f block diagonal over the 72 bases; the
  weight–rotation cross terms vanish by C2), the 28×28 matrix S = A − ZᵀH_f Z, A_ij = ℓ(Φ_h(E_2[X_i,X_j])), is positive
  definite (interval Cholesky, smallest pivot ∈ [0.009442004926872, 0.009442004926873]); D := ζᵀH_f ζ ∈ [0.49682, 0.49683] > 0.
  Here E_2 is the second-order term of the polar retraction V(t) = V_0 + tX − (t²/2)XX†V_0 + O(t³) (X tangent).
- ℓ(∂_vΦ_v(H)) = N = −4 (exact).

### 1.2 Proof of (ii)
Let Ψ(dq, K) = Σ_l (q_l + dq_l) e^{iK_l} P_{·|l} e^{−iK_l}, q_l = 1/72, dq_1 = −Σ_{l≥2} dq_l, K_l Hermitian; Ψ is real-analytic,
Ψ(0) = Φ_h(H), and whenever all q_l + dq_l ≥ 0 the value is a mixture of PVMs, hence in 𝒫.
Chart: V(s) = polar(V_0 + Σ s_i X_i), E(s)_a = v_a(s)v_a(s)†, s ∈ R^28. Target T(s,v) = Φ_v(E(s)); both Ψ and T take
values in {Σ_a X_a = 𝟙}, so differences lie in 𝒲.

Fix κ with 0 < 4κ < λ_min(S) (Euclidean norm on R^28). Write s = tu, |u| = 1, v = h + κt², and look for
  z = t(Mu + μζ) + t²y,  Mu := Σ u_i z_i,  μ ∈ R,  y ∈ 𝒴 := (ker J)^⊥.
Expanding (Ψ, T analytic): Ψ(z) − T(tu, h+κt²) = t(JMu − T_1u) + t²G(t; u, μ, y), where JMu = T_1u by C5 and
  G(0; u, μ, y) = Jy + Q(Mu + μζ) − T_2(u,u) − κ∂_vΦ_v(H),
with G real-analytic in (t, u, μ, y) including t = 0 (the remainder after removing the t and t² terms is t³·(analytic)).
Apply ℓ at t = 0 (ℓJ = 0, ℓ(T_1·) = 0 by C4, ℓ(Q(z)) = zᵀH_f z):
  ℓ(G(0)) = Dμ² + 2C(u)μ + B(u) − A(u) − κN,  B(u) = (Mu)ᵀH_f(Mu), C(u) = (Mu)ᵀH_fζ, A(u) = uᵀAu.
Since N = −4 and A − B = S: the discriminant C² + D(uᵀSu − 4κ) > 0, so μ_0(u) = (−C + √(C² + D(uᵀSu − 4κ)))/D is a
root, with ∂_μℓ(G) = 2√(C² + D(uᵀSu − 4κ)) > 0. With μ = μ_0, b := G(0; u, μ_0, 0) has ℓ(b) = 0 and lies in 𝒲, and
G(0; u, μ_0, y) = Jy + b, so by C3 there is a unique y_0 ∈ 𝒴 with Jy_0 = −b. The derivative of G(0) in (μ, y) ∈ R × 𝒴 → 𝒲 is (2Q(Mu+μ_0ζ, ζ), J): J maps 𝒴 onto
ℓ^⊥∩𝒲 bijectively and ℓ of the first column is ≠ 0, so the derivative is invertible (72 × 72).
By the implicit-function theorem there are, for each u_0 ∈ S^27, a neighbourhood U and t_0 > 0 with analytic solutions
(μ(t,u), y(t,u)) of G = 0 for |t| < t_0, u ∈ U; by compactness of S^27 one t_0 works for all u. Then
Ψ(z(t,u)) = T(tu, h+κt²) with dq = O(t) uniformly, so all weights stay ≥ 1/72 − O(t) > 0 for small t.
Hence Φ_{h+κ|s|²}(E(s)) ∈ 𝒫, i.e. v*(E(s)) ≥ h + κ|s|² for |s| < t_0 (by L1 of LEMMAS.md the same then holds for all
smaller visibilities). (Base point of the IFT: y_0 = −(J|_𝒴)^{−1} G(0; u, μ_0, 0).)

Slice step: the map (U, phases, s) ↦ U·V(s)·diag(e^{iφ}) from ((U(3)×T^9)/T)×R^28 (common phase removed; locally an
SU(3)-representative) to {VV† = 𝟙} has injective differential at (𝟙, 1, 0) by Transversality (17 + 28 = 45 = dim), so it
is a local diffeomorphism. A POVM with ≤ 9 rank-1
effects close to H (after relabelling) has 9 nonzero effects w_aw_a† with Σ w_aw_a† = 𝟙; choosing phases with w_a near
v_a gives W near V_0, hence W = U·V(s)·diag(e^{iφ}) with s small, and E(W) = U E(s) U†, v*(E(W)) = v*(E(s)). Finally
d(E(W)) ≤ C|s| on the chart (smooth dependence, d(E(0)) = 0), so v*(E) ≥ h + (κ/C²)·d(E)². ∎

Remarks. (1) Using a fixed finite support makes the bound one-sided (a lower bound on v*), which is all we need.
(2) Consistency check: the predicted curvature (A − B*)(u)/|N| (u = orthogonal-slice projection of the test direction,
B* the optimal-support QP value) agrees with the SDP-measured (v*(H + tδ) − h)/t² along all 16 random directions of
local_hesse.py to within 0.5 % relative at t = 0.02 (validate_so.py). (3) In an orthonormal slice the
optimal-support curvature form (A − B*)/|N| (second_order.py; not the matrix S of C6, which uses the exactly corrected
z_i and is not divided by |N|) has exactly two eigenvalues, 0.099141051732 (multiplicity 8) and 0.396564206929 (multiplicity 20),
i.e. h/8 and h/2 to 15 digits (second_order.py; identification numerical, not proved). symmetry_blocks.py: the order-216 Clifford group fixing H acts orthogonally on the slice, commutes with (A − B*)/|N|
(error 1e-15), and the two eigenspaces are invariant: the 8-dim block is real-irreducible (⟨χ,χ⟩ = 1), the 20-dim block
has ⟨χ,χ⟩ = 4. So in symmetry-adapted coordinates (A − B*)/|N| is diag((h/8)·𝟙_8, (h/2)·𝟙_20) numerically; the rigorous PD check
(C6) does not rely on this and is done on the full matrix.
(4) Theorem A says nothing about POVMs far from H. (5) The "generalised eigenvalues" printed at the end of
exact_second_order.py use the Gram matrix of a non-orthogonal slice; they are not used anywhere.

---------------------------------------------------------------------------------------------------------------
## 2. Weyl–Heisenberg family through the dual condition

Seeds: a WH-covariant POVM E_p = D_pRD_p†/3 (R ⪰ 0, tr R = 1). Let 𝒮 = {R : E ∈ 𝒫} (convex, Clifford-invariant;
computed exactly by the d = 3 SDP). F(K) = max_{R∈𝒮} tr(KR).
**Lemma W.** min_{|φ⟩} v*(E_φ) = min_{K traceless, K≠0} F(K)/λ_max(K).
Proof. v*(E_φ) = max{v : 𝟙/3 + v(φφ† − 𝟙/3) ∈ 𝒮}. If v_0 = min_φ v*(E_φ) then B_{v_0} := {𝟙/3 + v_0(ρ − 𝟙/3)} ⊆ 𝒮
(convexity), so F(K) ≥ v_0λ_max(K) for traceless K. Conversely at a minimiser φ the point p = 𝟙/3 + v_0(φφ† − 𝟙/3) is on
∂𝒮; for a supporting K (taken traceless, since tr R = 1 is fixed), F(K) = tr(Kp) = v_0⟨φ|K|φ⟩ ≤ v_0λ_max(K). ∎
So the conjecture restricted to the WH family is exactly: F(K) ≥ h·λ_max(K) for all traceless K.
Local part: implied by Theorem A (WH POVMs near the Hesse fiducial are 9-effect rank-1 POVMs near H).
Global part: numerical only — see results below (wh_dual.py, L-BFGS on F/λ_max with SDP gradient R*(K)).

RESULTS_WH: 16 L-BFGS starts (≤40 iterations each), min F/λ_max = 0.793531975 (h = 0.793128414); best K spectrum/λ_max = [-0.507, -0.493, 1.0] (Hesse K* has (−1/2, −1/2, 1)); all values: [0.793532, 0.793881, 0.793911, 0.793934, 0.794066, 0.794216, 0.794426, 0.795075, 0.795378, 0.796522, 0.797296, 0.797735, 0.797812, 0.798376, 0.800502, 0.801325]. No value below h; runs stop at the iteration cap while still approaching the Hesse direction.

---------------------------------------------------------------------------------------------------------------
## 3. Basin hopping (bh.py)
Local Riemannian descent (exact SDP inside) + random kicks of size 0.15/0.3/0.6 + Metropolis (T = 0.004).

RESULTS_BH: 64 local descents in 8 chains; best v* = 0.793128415; 12 descents ended at the Hesse value, 46 at the flagged qubit SIC 0.7984522, the rest higher; none below h (min − h = 1.13e-09).
