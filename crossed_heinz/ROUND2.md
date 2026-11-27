# Round 2 (2026-11-26): clipping lemma, uniform t0, R_p check, Liu–He–Zhao audit
PROOF.md is unchanged (hash in STATUS.md). All numerics below are evidence unless marked "50 digits".

## 1. Astra clipping lemma — FALSE (50 digits, two implementations)
Claim: with P the top eigenprojection of H=A+B, K=I+(sqrt(h2/h1)-1)P, C0=C_t(KAK,KBK):
sum_i (s_i(C_t)-s_i(C0))_+ <= h1-h2.
Counterexample: `clip_counterexample_data.json` (exact decimal X, Y; A=XX*, B=YY*; t=0.12235563).
numpy (`test_clip.py`): normalised excess 0.0021 (0.00197 for the rationalised sample; all three singular-value
differences 943.61, 151.01, 86.41 are positive, Astra review 2 recomputed it with interval arithmetic); mpmath 50 digits (`hp_check_clip.py`): LHS=1181.02875..., h1-h2=1165.37338...,
excess 15.6553722425... Bourin KF2 itself holds there with a wide margin (4754.99 vs 7931.61). The route is dead;
Bourin is not affected.

## 2. Astra's R_p ratio 1.0004 — REAL (50 digits), but NO conflict with Tian–Xu
The 1.0004 is ||R_p||_op/||A+B||_op for the Sylvester solution R_p = X_p(A,B)+X_p(B,A), (1-p)AX+pXB=AB,
p=1.27e-7, A near-singular (eig 4.9e-8, 0.0546, 0.4069). It is NOT a value of ||C_t||. Two 50-digit implementations
(Kronecker solve; eigen-multiplier formula) agree: 1.000423951408557611128241839 (`hp_check_Rp.py`).
For the same A,B, ||C_t||/||A+B|| = 0.99999989 (t=1e-7), 0.99886 (t=1e-3), 0.98890 (0.01), 0.90987 (0.1).
So the operator-norm analogue of Astra's "Lemma 2" (||R_p|| <= ||A+B|| for every p) is false. CORRECTION (Astra
review 2): Lemma 2 as proposed was for **Ky Fan 2**; for this pair KF2(R_p)/KF2(A+B)=0.98101, and the KF2 search
(`test_lemma2.py`) found max 1+5e-13. So the KF2 version of the R_p route is still open (and would suffice); C_t is a beta-average of R_p and stays below 1. Tian–Xu's theorem is untouched.

## 3. Uniform t0 — reduced to a limit inequality; no proof
Taking t->0 along A = U diag(c_i e^{-lam_i/t}) U* (lam_i >= 0), and likewise B, gives A^t -> M_A, A^{1-t} -> A0 with
A0 = lim A (PSD) and M_A = P_{A0} + N_A, 0 <= N_A <= I on ker A0, commuting with A0. Hence a t0 that works
uniformly in (A,B) (indeed Bourin itself near t=0) forces the **limit inequality**
  KF_k(M_A B0 + M_B A0) <= KF_k(A0 + B0),  equivalently  KF_k(H - (M_A-M_B)(A0-B0)) <= KF_k(H).
`search_limit_family.py` (k=2, all rank patterns, 40 starts each): largest ratio found 1+1e-14.
**The limit inequality is true (proof, from Astra review 2, checked):** since M_A A0 = A0 and M_B B0 = B0,
M_A B0 + M_B A0 = (M_A+M_B-I)(A0+B0) (`check_limit_identity.py`, error 1e-16), and -I <= M_A+M_B-I <= I, so
s_j(M_A B0+M_B A0) <= s_j(H) for every j: all UI norms. Hence this necessary condition gives no obstruction;
a uniform t0 still needs control of the finite-t error near the equality cases. No proof of a uniform t0. The uniform-t0 question is not easier
than the original near t=0: the family above realises every intermediate regime t|log eps| ~ const.

## 4. Literature finding: Liu–He–Zhao arXiv:2404.09250v1 claims the outer intervals; the proof has a gap
Abstract and Thm 3.3 claim |||x^t y^{1-t}+y^t x^{1-t}||| <= |||x+y||| for t in [0,1/4] U [3/4,1], all UI norms
(which with Kittaneh–Ricard would settle Bourin's question). Source TeX in src/lhz_2404.09250/x/revised.tex.
- Cor. 3.1 (||b_t|| <= ||x+y||^{1/2}||f_t||^{1/2}, block-matrix Cauchy–Schwarz): correct.
- Thm 3.2 (||f_t|| <= ||x+y||, t in (3/4,1), f_t = y^{1-t}x^{2t-1}y^{1-t}+x^{1-t}y^{2t-1}x^{1-t}): the proof ends
  with ||f_t|| <= 2^{1-1/m}||x+y|| where m = 1/(2(1-r)), r=2t-1, and then says "By the arbitrariness of m".
  But m is fixed by t (1-1/m = 4t-3 > 0), so the proof only gives the constant 2^{4t-3} > 1, i.e.
  ||b_t|| <= 2^{2t-3/2}||x+y||. That is exactly the constant 2^{max(2|t-1/2|-1/2,0)} of Zhang arXiv:2602.00358.
- Later papers do not accept the claim: Sababheh–Bourin cite [LHZ] only as "related extensions"; Tian–Xu and
  SB both state the outer intervals are open for n>=3; the OpenProblemsInNLA catalogue (MI-02) lists PARTIAL.
- The *statement* of Thm 3.2 survives our tests: KF1/2/3 random search (`test_lhz_thm32.py`) and a log-spectrum
  KF2 search at t in {0.76,0.8,0.9,0.97,0.995} (`test_lhz_log.py`): sup ratio 1+2e-15. So "Thm 3.2 for Ky Fan 2,
  n=3" is an unproved sufficient condition for our target (via Cor. 3.1 and t <-> 1-t).
Published version (Acta Math. Sci. Ser. B 46 (2026) 62–68, Springer doi 10.1007/s10473-026-0104-7): per Astra
review 2, which read the journal abstract only, the constant on the upper interval is 2^{2t-3/2}, i.e. the claim
was corrected to the constant the argument supports (the abstract prints the same formula for the lower interval,
where by adjoint symmetry it should be 2^{1/2-2t}). I did not open the journal text myself.

## Status of the target
Still open; no counterexample; no proof. Outcome of this round: clipping lemma false (50 digits); R_p route false for the operator norm, KF2 version
open; LHZ v1 gap located (corrected in the journal version); t->0 limit inequality proved (so no obstruction
there), uniform t0 open. Open sufficient conditions for the target that survive testing: KF2 of R_p for all p;
LHZ Thm 3.2 statement (KF2(f_t) <= KF2(x+y), t in [3/4,1]). "sup" in this file means largest value found by search.
