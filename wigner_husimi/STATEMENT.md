# Statement (source: C. N. Gagatsos, arXiv:2611.30969 v1, 23 Nov 2026, quant-ph)

Title: "Wigner negativity costs phase-space area: A conjectured refinement of the Lieb–Solovej inequality at Rényi order one half".
(Read from the arXiv HTML version on 2026-11-26. The fetch tool would not give a verbatim copy, so the formulas below are a faithful transcription of the stated content, not a character-exact copy.)

## Conventions (Sec. II)
- ħ = 1, [x̂, p̂] = i, α = (x + i p)/√2, r = (x, p), d²r = dx dp.
- Wigner function W(r) = (1/π) Tr[ρ D(r) Π D(r)†], Π = (−1)^n̂. ∫W d²r = 1.
- Husimi function Q(r) = (1/2π) ⟨α|ρ|α⟩, ∫Q d²r = 1.
- ‖W‖₁ = ∫|W| d²r;  Rényi-1/2 entropy h_{1/2}(Q) = 2 ln ∫ √Q d²r  (Eq. 5).

## Conjecture 1 (Eq. 7)
For every single-mode state ρ,

  ∫ |W_ρ(r)| d²r ≤ (1/(8π)) ( ∫ √Q_ρ(r) d²r )²,  equivalently  ln‖W‖₁ ≤ h_{1/2}(Q) − ln(8π),

with equality only for coherent states. (RHS is displacement- and rotation-invariant, not squeeze-invariant.)

## Proved in the paper
- Prop. 1: pure states suffice (triangle inequality for ‖W‖₁; M(ρ)² ≥ Σ p_k M(ρ_k)² for M = ∫√Q). If only coherent states give equality among pure states, mixed states are strict.
- Prop. 2 (Eq. 12): ‖W‖₁ ≤ (1/(4π)) (∫√Q)², from the pointwise bound (Eq. 14) |W(r)| ≤ (1/π) ∫ √(Q(r+s) Q(r−s)) d²s (phase dropped, Cauchy–Schwarz). The gap to the conjecture is the factor 2 (ln 2).
- Wigner-positive states: reduces to Lieb–Solovej (∫Q^{1/2} minimised by coherent states).
- Squeezed vacuum: strict (stated in a remark).
- Sec. VI: the conjecture is not a majorization statement; example |0⟩ + 0.2|3√2⟩ (normalised): ‖W‖₁ ≈ 1.227; the Wehrl (α=1) and the tested higher orders (α = 2, ∞) fail for it; the extension to all α > 1/2 is heuristic in the paper.
- App. D: Lemma 4 ‖Φ‖_{L¹} ≤ π^{n/4} N(Φ) for generic n-mode functions, approached by squeezed vacua; the paper states that a two-mode analogue at the conjectured constant fails for ψ_s⊗ψ_s, s>1, so generic-function arguments cannot give the sharp constant. Exact scope of that two-mode statement (generic wavefunction inequality vs. two-mode Wigner–Husimi conjecture, which Sec. VII lists as open) 待确认 — the fetch summary and the Astra reader differ.

## Numerical evidence in the paper (Sec. IV)
10,000 Haar-random pure states in span{|0⟩..|M−1⟩}, M = 2, 4, 6, 8, and 10,000 states (|0⟩+|ψ⟩)/N; no violation; smallest observed difference −0.00005.

## Open questions listed (Sec. VII)
Coherent states as local maximisers of ‖W‖₁/(∫√Q)²; stationary-phase route to the sharp constant; multimode version with (8π)^{-n}; Rényi orders below 1/2.

## The slice ψ_t = √(1−t)|0⟩ + √t|1⟩ is covered in the paper only by random numerical sampling (Fig. 1, M = 2); no analytic treatment or full-parameter proof is given.

## Our own normalisation check (wq.py selftest)
- ∫W = ∫Q = 1 and 2π∫W² = 1 to 1e−14 for a random 5-level state; Q = W ∗ (1/π)e^{−r²} checked pointwise to 1e−15.
- Coherent state β = 1.1+0.6i (cutoff 25): ‖W‖₁ = 1.000000000001, (∫√Q)²/(8π) = 1.000000000002 (equality).
- By hand: coherent state ∫√Q = √(8π); Fock |1⟩: ‖W‖₁ = 2·(2e^{−1/2} − 1) + 1 = 1.42612..., (∫√Q)²/(8π) = π/2.

## Literature search for follow-ups (2026-11-26)
arXiv API: au:Gagatsos (latest is this paper), all:"Lieb-Solovej", abs:"Wigner logarithmic negativity", abs:"Wigner negativity" AND Husimi, all:2611.30969, plus a web search. No follow-up, citation, or solution claim found (paper is 3 days old).
