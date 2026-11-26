# Theorem (qubit sector). Conjecture 1 of arXiv:2611.30969 holds for every density operator supported on span{|0⟩,|1⟩}, with equality only for the vacuum.

Status: proof draft. Steps 1–5 are elementary and written out; Step 6 (middle range) is a computer-assisted ball-arithmetic certificate (`cert_slice.py`, python-flint/Arb, 200-bit). Not refereed.

Conventions as in STATEMENT.md. Write M(ρ) = ∫√Q_ρ dx dp; the claim is ‖W_ρ‖₁ ≤ M(ρ)²/(8π).

## Step 0. Reduction to the slice ψ_t (task 3b)
Every pure state in span{|0⟩,|1⟩} is, up to a global phase, e^{iφ n̂} ψ_t with ψ_t = √(1−t)|0⟩ + √t|1⟩, t∈[0,1].
U = e^{iφn̂} acts on phase space by the rotation R_φ: W_{UρU†}(r) = W_ρ(R_{−φ} r) and U|α⟩ = |e^{iφ}α⟩, so Q_{UρU†}(r) = Q_ρ(R_{−φ}r) (up to the sign convention of φ). Rotations preserve d²r, so ‖W‖₁ and M are unchanged. (Exact; wq.py on a 1500×1024 grid reproduces the invariance to its grid error ~1e−8.)
Mixed states supported on the span: write ρ = Σ p_k |ψ_k⟩⟨ψ_k| with ψ_k in the span. Then ‖W_ρ‖₁ ≤ Σ p_k ‖W_k‖₁ (triangle inequality) and M(ρ) = ∫ ‖(√p_k √Q_k)_k‖_{ℓ²} ≥ ‖(√p_k M_k)_k‖_{ℓ²} (Minkowski's integral inequality), so M(ρ)² ≥ Σ p_k M_k². Hence the pure case implies the mixed case; and if some ψ_k is not the vacuum the inequality for it is strict, so ρ ≠ |0⟩⟨0| gives strict inequality. (The vacuum is the only coherent state in the span.)

## Step 1. The Wigner function of ψ_t
With W_{00} = e^{−r²}/π, W_{11} = −(1/π)e^{−r²}(1 − 2r²), and the cross term, for real coefficients a=√(1−t), b=√t:
 W_t(x,p) = (1/π) e^{−r²} [1 − 2t + 2t r² + 2√(2t(1−t)) x]  (orientation of x irrelevant).
Completing the square: the bracket equals 2t(|r − r_c|² − 1/2), r_c = (−c, 0), c² = y := (1−t)/(2t).
So W_t < 0 exactly on the disc |r − r_c| < 1/√2. Since ∫W = 1, ‖W‖₁ = 1 + 2∫W_−, and with u = r − r_c, polar coordinates and ∫₀^{2π} e^{−2sc cos φ}dφ = 2π I₀(2sc):
 ‖W_t‖₁ = 1 + 8t e^{−y} ∫₀^{1/√2} (1/2 − s²) s e^{−s²} I₀(2sc) ds = 1 + (4/(1+2y)) e^{−y} S(y),
 S(y) = Σ_{k≥0} y^k j_k/(k!)²,  j_k = ∫₀^{1/2}(1/2 − u)u^k e^{−u} du ∈ (0, 2^{−k} j₀],  j₀ = e^{−1/2} − 1/2,
using t = 1/(1+2y), the series of I₀, u = s². (Checked against the polar-grid code wq.py with nr=3000, nth=2048 to ~1e−8 at t = 0.3, 0.7, and against an independent mpmath evaluation of the series and of the Bessel integral, which agree to all 50 printed digits at y = 2; t = 1 gives 4e^{−1/2} − 1 exactly.)

## Step 2. The Husimi side
⟨α|ψ_t⟩ = e^{−|α|²/2}(a + bᾱ) = a e^{−|α|²/2}(1 + βᾱ), β = b/a = √(t/(1−t)), β² = 1/(2y). With dx dp = 2 d²α and ρ = |α|:
 M = √(8π) a G(β),  G(β) = ∫₀^∞ ρ e^{−ρ²/2} A(βρ) dρ,  A(r) = (1/2π)∫₀^{2π}|1 + r e^{iφ}| dφ.
Hence M²/(8π) = G²/(1+β²) = G² · 2y/(1+2y).
Lemma A. A(r) = Σ_{n≥0} a_n r^{2n} for 0≤r≤1, a_n = binom(1/2,n)² > 0 (a₀=1, a₁=1/4, a₂=1/64); and A(r) = r A(1/r) for r ≥ 1.
Proof: |1+z| = |(1+z)^{1/2}|², Parseval on the circle for the power series of (1+z)^{1/2} (r<1); at r=1 by monotone convergence of the series and dominated convergence (|1+re^{iφ}| ≤ 2) of the integral; for r>1 factor out r. ∎ (Checked numerically against (2/π)(1+r)E(4r/(1+r)²).)
Corollary (Tonelli): G = Σ_n a_n [ y^{−n} γ(n+1, y) + y^{n−1/2} Γ(3/2 − n, y) ], every term ≥ 0, so every truncation G_K is a lower bound.

## Step 3. Endpoints
t = 0 is the vacuum (equality). t = 1 is |1⟩: ‖W‖₁ = 1.42612..., M²/(8π) = π/2.

## Step 4. Region I, y ∈ (0, 1/100] (t ≥ 0.98)
Keep only the n=0 tail term: G ≥ y^{−1/2}Γ(3/2,y), so M²/(8π) ≥ 2Γ(3/2,y)²/(1+2y) ≥ 2Γ(3/2,y₀)²/(1+2y₀) ≥ 1.5376 (both factors decrease in y).
And ‖W‖₁ ≤ 1 + 4S(y) ≤ 1 + 4S(y₀) ≤ 1.4268 (S increasing). Arb-verified in cert_slice.py.

## Step 5. Region III, y ≥ 10 (t ≤ 1/21), analytic
Lower bound: on r ≤ 1, A(r) ≥ P(r) = 1 + r²/4 + r⁴/64 (Lemma A); A ≥ 0 elsewhere. So G ≥ G₀ − T with
 G₀ = ∫₀^∞ ρe^{−ρ²/2}P(βρ) = 1 + β²/2 + β⁴/8,  T = ∫_{1/β}^∞ ρe^{−ρ²/2}P(βρ) = e^{−y}[1 + (y+1)/(4y) + (y²+2y+2)/(64y²)] ≤ 1.3 e^{−y}.
Since G₀² = 1 + β² + β⁴/2 + β⁶/8 + β⁸/64 and (G₀−T)² ≥ G₀² − 2G₀T, with G₀ ≤ 1.03:
 M²/(8π) − 1 ≥ β⁴/(2(1+β²)) − 2G₀T ≥ 1/(8y² + 4y) − 2.678 e^{−y}.
Upper bound: S(y) ≤ j₀ Σ (y/2)^k/(k!)² = j₀ I₀(√(2y)) ≤ j₀ e^{√(2y)}, so ‖W‖₁ − 1 ≤ 4j₀ e^{−y+√(2y)}/(1+2y), 4j₀ ≤ 0.4262.
Sufficient: h(y) := (8y²+4y)e^{−y}[2.678 + 0.4262 e^{√(2y)}/(1+2y)] < 1. Exactly, h = 2.678(8y²+4y)e^{−y} + 1.7048·y e^{−y+√(2y)} (since (8y²+4y)/(1+2y) = 4y). Log-derivatives of the two terms: (16y+4)/(8y²+4y) − 1 < 0 and 1/y − 1 + 1/√(2y) < 0 for y ≥ 10, so h decreases on [10,∞), and h(10) = 0.16988… < 1 (Arb enclosure in cert_slice.out). ∎ This also shows the deficit is ≥ (1/2)t²(1+O(t)) near the vacuum while ‖W‖₁ − 1 = O(e^{−1/(2t)+…}).

## Step 6. Region II, y ∈ [1/100, 10] (computer-assisted)
Monotonicity facts used: (i) A(r) is nondecreasing in r (circle means of the subharmonic function |1+z| increase with the radius), so G(β) is nondecreasing in β, i.e. G is nonincreasing in y; (ii) 2y/(1+2y) increases; (iii) S(y) increases (positive coefficients); (iv) e^{−y}/(1+2y) decreases. Hence for y ∈ [l, h]:
 M²/(8π) ≥ G(h)² · 2l/(1+2l) ≥ G_K(h)² · 2l/(1+2l),   ‖W‖₁ ≤ 1 + 4 e^{−l} S(h)/(1+2l).
cert_slice.py splits [1/100, 10] into 2000 rational intervals (bisecting on failure; 2017 leaves were needed), evaluates these two endpoint expressions in Arb (200 bits; the rationals are enclosed in balls), and checks lower(L) > upper(R). Details:
 - G_K with K = 30; the lower-gamma part y^{−n}γ(n+1,y) = y e^{−y} Σ_k y^k/((n+1)⋯(n+1+k)) is truncated at 60 terms (positive terms, so a lower bound; Arb's own gamma_lower lost all precision on wide balls, so it is not used); the upper-gamma part uses Arb's gamma_upper at a point ball.
 - S(h) = Σ_{k≤60} h^k j_k/(k!)² + tail, j_k = (1/2)γ(k+1,1/2) − γ(k+2,1/2) in Arb, tail ≤ j₀ (h/2)^{61}/(61!)² /(1 − (h/2)/62²) from j_k ≤ 2^{−k}j₀.
Result (cert_slice.out): all intervals certified, smallest certified margin 9.3e−5 (near y = 10, where the true margin is ≈ 1.2e−3 shrinking like 1/(8y²)).
Numerical sanity checks of (i): A and G evaluated with mpmath (slice.py) are monotone on test grids.

## Conclusion
Steps 0–6 give ‖W_ρ‖₁ < M(ρ)²/(8π) for every ρ ≠ |0⟩⟨0| supported on span{|0⟩,|1⟩}. This is the first non-trivial truncation; the conjecture in general (cutoff ≥ 3) remains open.
