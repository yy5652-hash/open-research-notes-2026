# THEORY notes (exact statements are marked PROVED with proof; everything else is heuristic/numerical)

## T1. Amplitude formula (PROVED, elementary; checked numerically by scripts/check_N.py and two implementations)
Rows of U: A = rows 1,2 (2x5), B = rows 3,4, τ = row 5; column j gives a_j, b_j ∈ C^2, t_j ∈ C.
Labels ↔ real 2x2 matrices K: Phi+ ↔ I, Phi- ↔ Z, Psi+ ↔ X, Psi- ↔ [[0,1],[-1,0]] (pairwise orthogonal, <K,K'>=2δ).
Output polynomial for label K: f_K(c) = ((Ac)^T K (Bc)) (τ·c)/√2.
For a pattern e = {j,k,l} (multiset) put
  N(e) = t_l(a_j b_k^T + a_k b_j^T) + t_k(a_j b_l^T + a_l b_j^T) + t_j(a_k b_l^T + a_l b_k^T)   (= sum over all 3! orderings (p,q,m) of t_m a_p b_q^T; no division by 2).
Then p(e|K) = |<K, N(e)>|^2 / (2 e!).   (Verified to 1e-16.)
Proof: coefficient of c^e in f_K is the sum over the ordered assignments of the three detected photons to (A-rail, B-rail, ancilla), each assignment contributing a^T K b t; the sum over all 3! orderings counts each distinct assignment e! times.

## T2. Conclusiveness criterion (PROVED)
Since {I,Z,X,iY-real} is an orthogonal basis of 2x2 matrices, e is conclusive for K iff N(e) is a nonzero multiple of K. In particular N(e) must be a nonzero multiple of a unitary.
Corollary: any pattern with rank N(e) ≤ 1 is inconclusive. Always the case for e = {j,j,j} (N = 6 t_j a_j b_j^T).

## T3. Normalisation identity (PROVED)
Σ_e e!·coef_e coef_e^† = I_4 (Bombieri norm is U(5)-invariant and the four f_K are Bombieri-orthonormal).
Hence P_succ = 1 − W_inc/4, W_inc = Σ_{e inconclusive} Σ_K p(e|K). Target: W_inc ≥ 2.

## T4. Induced two-photon POVM (PROVED)
φ_e := P a_5 U^†|e> (as a polynomial: the derivative below divided by √(e!), conjugations per the U^† convention)  (P = projector onto 0 photons in input mode 5). Then Σ_e |φ_e><φ_e| = P(1+n_5)P = I on Sym^2(C^4) (10-dim),
and p(e|β) = |<b_β|φ_e>|^2. As quadrics, φ_e = ∂_5(L_j L_k L_l)|_{x5=0} with L_j the linear form of column j
= t_j λ_k λ_l + t_k λ_j λ_l + t_l λ_j λ_k (λ = restriction to x1..x4). So every φ_e is a quadric of rank ≤ 3 (det φ_e = 0);
patterns {j,j,k} give rank ≤ 2, {j,j,j} rank ≤ 1. (Without ancilla, CL case: rank ≤ 2, i.e. products.)

## T5. Single-pattern / relaxation obstruction (NUMERICAL, scripts/relax_minn.py, relax_joint.py)
- Max Bell fraction |<b_β|φ>|^2/||φ||^2 of a conclusive *rank ≤ 3* quadric φ = 2/3 (numerical min of ||n||^2 = 1/2 over n ⊥ Bell span with det(b_β+n)=0); for products (rank ≤ 2) it is 1/2.
- Four such vectors with mutually orthogonal non-Bell parts exist (relax_joint.py: max ||n_β||^2 = 0.5000000), so the relaxation
  "rank-one POVM on Sym^2(C^4) with degenerate-quadric elements" admits P_succ ≥ 2/3 and the 6-dim remainder DOES have an orthonormal basis of degenerate quadrics (scripts/relax_complete.py: POVM sum = I to 2e-10, all dets < 1e-10). So the relaxation value is ≥ 2/3 (numerical, 1e-10 level; not certified exactly). Whether such POVMs are realisable by linear optics with one ancilla photon (with extra vacuum modes) is not known; at n = 5 they are not available in the numerics so far.
- Consequence (heuristic): no proof can work pattern-by-pattern (a dual X with ⟨φ|X|φ⟩ ≥ |⟨b_β|φ⟩|^2 on all degenerate conclusive φ and ≥ 0 on all degenerate φ bounds the relaxation too, so it cannot certify less than the relaxation value, ≥ 2/3 if the completion exists). A proof of 1/2 must use the joint constraint that the 35 φ_e come from one unitary U (columns orthonormal), as CL's proof does through the sequential-click structure.

## T6. Trivial sub-case (PROVED)
If τ has a single nonzero entry (ancilla routed deterministically to one detector m), then column m = e_5 up to phase, v_m = 0, the other four columns restricted to modes 1-4 form a 4x4 unitary and P_succ ≤ 1/2 by Calsamiglia–Lütkenhaus. Polarisation-preserving U: P_succ ≤ 1/2 by Olivo–Grosshans eq. (4).

## Symmetries (used to cut the search)
Left: U -> diag(W, e^{iθ}) U with W ∈ U(4) mapping the Bell ray set to itself (finite local-Clifford group ⊗ global phase, plus qubit swap 1↔3,2↔4). Right: column permutations S_5 and column phases T^5. Effective real dimension 25 − 5 − 2 = 18.

## T7. Ancilla row supported on at most two outputs (PROVED; any number of extra vacuum modes as well)
Claim: if τ = row 5 of U has at most two nonzero entries, then P_succ(U) ≤ 1/2.
Proof. Say supp τ ⊆ {1,2}. Put g = t_1 c_1 + t_2 c_2 (so a_5^† = g^†) and h = −t̄_2 c_1 + t̄_1 c_2 (unit, ⟂ g). Rows 1–4 of U are orthogonal to row 5, and row 5 vanishes outside {1,2}, so each a_i^† (i ≤ 4) has zero component along g^†: a_i^† ∈ span{h^†, c_3^†, c_4^†, c_5^†}. Hence U = (2-mode unitary G: (h,g) → (c_1,c_2)) ∘ (W ⊕ 1), with W ∈ U(4) mapping modes 1–4 to (h, c_3, c_4, c_5).
Write W|B_β> = Σ_{n=0}^{2} |n>_h ⊗ |χ_{β,n}>_{345}. For an output pattern e, let r = its restriction to modes 3,4,5 and n = 2 − |r|. Then <e| U |B_β, 1_5> = <r|χ_{β,n}> · <e_{12}| G |n>_h|1>_g, and the second factor does not depend on β. So p(e|β) = p^W(r, n_h = n | β) · q(e_{12}|n) with Σ_{e12} q = 1, where p^W is the outcome distribution of the ancilla-free 4-mode network W followed by PNR on (h,3,4,5). For every pattern e with q(e_12|n) > 0, e is conclusive for β iff (r,n) is conclusive for β in the network W (patterns with q = 0 have zero probability and contribute nothing), and summing q over e_12 gives P_succ(U) = P_succ^{CL}(W) ≤ 1/2 by Calsamiglia–Lütkenhaus. The same argument works with any number of vacuum modes (W then acts on more modes). ∎
Numerical check: scripts/check_s2.py (β-profile identical within each rest-group to 4e-15).
Remark: in general the Bell rows restricted to supp τ = S lie in τ_S^⟂, so the Bell photons see a (|S|−1)-dim "ancilla-interfering" subspace D; the argument above works exactly when dim D ≤ 1, i.e. |S| ≤ 2. For |S| ≥ 3, conditional on n_D = 2 the measurement on D ⊗ (ancilla) is a genuine 3-photon interference measurement and the reduction fails.
