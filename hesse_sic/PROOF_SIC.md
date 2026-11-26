# Theorem (sub-case: all qutrit SICs). For every qutrit SIC-POVM E, v*(E) ≥ h := (1+4cos(π/9))/6, with equality
# only for SICs equivalent to the Hesse SIC. Hence the Hesse SIC is the most nonprojective qutrit SIC.

Status: written proof + exact machine check (exact_sic_check.py, cyclotomic arithmetic) + 60-digit check
(sic_simulation.py). The construction was proposed by GPT-6.2 Astra (astra_out1.txt); every step below was
re-derived and checked here. This settles only the SIC sub-case, NOT the global conjecture over all POVMs.
The upper bound v*(Hesse) ≤ h is from Cobucci et al. (witness/SDP); our SDP gives 0.79312841477 (dual witness).

## Setup
c = cos(π/9), h = (1+4c)/6. ω = e^{2πi/3}, X|j⟩=|j+1⟩, Z|j⟩=ω^j|j⟩, D_p = X^{p0}Z^{p1}, p ∈ Z_3².
Up to unitary/antiunitary conjugation and relabelling (which leave v* invariant), every qutrit SIC is
E_θ = {E_p = (1/3) D_p|f_θ⟩⟨f_θ|D_p†}, f_θ = (|1⟩ − e^{iθ}|2⟩)/√2, θ ∈ [0, π/9] (Zhu 2010; Hughston–Salamon;
Szöllősi; as quoted in Cobucci et al. Eq. (7)). θ = 0 is the Hesse SIC.

## Step 1 (WH-covariant simulations from one basis). For an orthonormal basis (u_0,u_1,u_2) and labels p_0,p_1,p_2,
the PVMs {outcome p_j + g ↦ D_g|u_j⟩⟨u_j|D_g†}, g uniform over Z_3², average to the POVM E_p = (1/3)D_p R D_p†
with "seed" R = (1/3)Σ_j D_{p_j}†|u_j⟩⟨u_j|D_{p_j} (phases of the projective WH representation cancel).
Mixtures of such simulations give convex combinations of seeds.

## Step 2 (symmetrisation). C = diag(ω,1,1) is a Clifford unitary (diag(ω^{2j²+1})), and K∘S (complex conjugation
followed by swapping |1⟩,|2⟩) is an antiunitary normaliser of the WH group. Applying them to a simulation (and
relabelling outcomes accordingly) gives simulations with seeds CRC† and S R̄ S. Averaging over the order-6 group they
generate maps a seed R to R(a,z) = [[a,0,0],[0,(1−a)/2,z],[0,z̄,(1−a)/2]] with a = R_00, z = R_12 unchanged.
Target: Φ_v(E_θ) has seed v|f_θ⟩⟨f_θ| + (1−v)𝟙/3 = R((1−v)/3, −v e^{−iθ}/2).
So it suffices to realise, by a mixture of Step-1 seeds, R_00 = (1−h)/3 and R_12 = −h e^{−iθ}/2.

## Step 3 (ensemble 1). M′ = [f, Zf, Xf] with f = (0,1,−1); G = M′†M′ has eigenvalues μ_k = 4cos²((1+6k)π/18);
U = M′G^{−1/2} is unitary. With labels (I, Z, X) its seed has (exact, checked in Q(e^{iπ/18}))
  a_1 = (9 − 8c)/27,  z_1 = −(3 + 8c)/27.
Replacing U by T_θU, T_θ = diag(e^{2iθ},1,e^{iθ}), keeps a_1 and multiplies z_1 by e^{−iθ}. (Reason: for the
labels I, Z, X, the map u ↦ D_p†u keeps or cyclically shifts coordinates so that coordinates (1,2) of D_p†T_θu carry
phases (1, e^{iθ}) for p = I, Z [no shift] and, for p = X, coordinates (1,2) of X†T_θu are coordinates (2,0) of T_θu with
phases (e^{iθ}, e^{2iθ}); in every case the (1,2) entry of the projector gains e^{−iθ} and the (0,0) entry is unchanged.
Checked numerically at θ = 0, 0.1, π/9 (check_sic_seed.py) and covered by the exact end-to-end check below.)

## Step 4 (ensemble 2, regular nonagon). u_0 = (1,−2,−2)/3, basis (u_0, Xu_0, X²u_0), labels (I, X, X²): seed has
R_00 = 1/9, R_12 = 4/9. Bases diag(1,e^{iδs},e^{2iδs})(u_0,Xu_0,X²u_0), δ = 2π/9, s ∈ {0,1,2}, with suitable labels
(found by search, checked exactly) give R_00 = 1/9 and R_12 = (4/9)e^{2πik/9} for every k = 0..8.
Mixing vertices k = 3,4,5 with barycentric weights λ_3,λ_4,λ_5 realises R_12 = t(θ) := −(4c/9)e^{−iθ} (a point of the
incircle of radius 4c/9, at angle π − θ). Positivity for θ ∈ [0, π/9]:
 – λ_3 ∝ distance of t to the side v_4v_5, which is the line Re = −4c/9; Re t = −(4c/9)cosθ ≥ −4c/9. (λ_3=0 iff θ=0.)
 – λ_5 ∝ distance to the side v_3v_4: the incircle lies inside the nonagon, touching that side only at angle 7π/9 ∉ [8π/9, π].
 – λ_4 ∝ distance to the chord v_3v_5 (normal direction 8π/9, distance (4/9)cos(2π/9)): need
   cos(π/9)cos(φ − 8π/9) ≥ cos(2π/9) for φ − 8π/9 ∈ [0, π/9]; the minimum is cos²(π/9) ≈ 0.883 > cos(2π/9) ≈ 0.766.

## Step 5 (mix 3/4 : 1/4).
  (3/4)a_1 + (1/4)(1/9) = (5 − 4c)/18 = (1 − h)/3,
  (3/4)z_1e^{−iθ} + (1/4)t(θ) = −e^{−iθ}(3 + 12c)/36 = −h e^{−iθ}/2.
After Step 2 the seed equals the target, so Φ_h(E_θ) is projectively simulable: v*(E_θ) ≥ h. The explicit simulation
uses 216 weighted PVMs (rank-1 bases).

## Exactness of the machine check
exact_sic_check.py builds the full list of 216 weighted, labelled PVMs and tests Σ_l q_l P_{a|l} = Φ_h(E_θ)_a for all 9
outcomes in exact arithmetic of Q(ζ), ζ = e^{iπ/18} (Φ_36), at θ = kπ/18, k = 0..4. Every entry of the residual is a
trigonometric polynomial in θ with frequencies in {−2,…,2} (ensemble-1 projectors: frequencies from T_θ ∈ {2,0,1};
λ_k affine in cosθ, sinθ; target frequencies ±1, 0; the symmetrisation is θ-independent), so e^{2iθ}·residual is a
polynomial of degree ≤ 4 in e^{iθ}, vanishing at 5 distinct points, hence identically. Combined with Step 4 positivity,
this proves v*(E_θ) ≥ h for all θ ∈ [0, π/9].

## Strictness for θ ∈ (0, π/9]
For θ > 0 all three λ_k are strictly positive (strict inequalities above). For v = h+ε set the ensemble-1 weight
λ′(v) = ((1−v)/3 − 1/9)/(a_1 − 1/9) (= 3/4 at v=h; note a_1 < 1/9) and the required ensemble-2 coherence
w(v) = (−v e^{−iθ}/2 − λ′ z_1 e^{−iθ})/(1 − λ′); both are continuous in v and w(h) = t(θ) lies in the open triangle
(v_3,v_4,v_5), so Φ_{h+ε}(E_θ) is simulable for small ε > 0: v*(E_θ) > h. Numerically v*(E_θ) − h ≈ 0.2975 θ² (SDP).

## Not covered
Non-SIC POVMs (the conjecture proper) — see STATUS.md for the numerical search.

## Additions after the hostile review (astra_out2.txt, verdict SOUND)
- Upper bound for equality: Cobucci et al. App. C, Table 1: Hesse witness bound β = (4/9)(1+c), and v_β = (3β−1)/2 = h.
- Step 4 explicit labels (reviewer's formula; the checker searches and exactly verifies the three vertices used, k=3,4,5):
  vertex k: s = (−k) mod 3, b = (k+s)/3, labels (0,b), (1,b−s), (2,b) (mod 3) for the basis diag(1,e^{iδs},e^{2iδs})(u_0,Xu_0,X²u_0).
- Step 2 label maps: C X C† = ω² XZ, C Z C† = Z; (SK)X(SK)^{-1} = X^{-1}, (SK)Z(SK)^{-1} = Z.
- Chord margin in Step 4: cos²(π/9) − cos(2π/9) = sin²(π/9) > 0.
- exact_sic_check.py refuses to run under python -O (assertions would be stripped).
