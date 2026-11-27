# Round 3 (2026-11-26)
## 1. Journal version of Liu–He–Zhao (Acta Math. Sci. Ser. B 46 (2026) 62–68, doi 10.1007/s10473-026-0104-7)
Springer page is behind a JS challenge (src/lhz_journal/page.html); Crossref has no abstract. The Semantic Scholar
API record (fetched 2026-11-26) carries the publisher abstract, which states: for t in [0,1/4] U [3/4,1],
||x^t y^{1-t} + y^t x^{1-t}||_{E(M)} <= 2^{2t-3/2} ||x+y||_{E(M)}.
So the **published claim is the corrected one** (constant 2^{2t-3/2} > 1 on (3/4,1]), not the flawed v1 claim
of constant 1. **The abstract as printed is false at x=y=I on [0,1/4]:** there C_t = 2I and ||x+y|| = ||2I||, so it would
require 1 <= 2^{2t-3/2} < 1. This is likely a typo for 2^{1/2-2t} (the constant forced by C_{1-t} = C_t^*).
This is based on the abstract only (Semantic Scholar record); the full journal text is unread.

## 2. Attempts on LHZ Thm 3.2 for Ky Fan 2 (n=3) — no proof
- Tested two strengthenings, each of which would have given an easy route via Weyl-type domination:
  (a) lambda_j(f_s) <= lambda_j(x+y) for every j;  (b) s_j(C_t) <= lambda_j(A+B) for every j.
  A small Gram-parametrised search (`test_lhz_eigwise.py`) found no violation, but the log-spectrum search
  (`search_sv_entrywise.py`) refutes both. 50-digit checks by two independent routes (`hp_check_sv.py`,
  `hp_check_sv_f.py`: SVD / eigen of C^H C; mp.eigh / characteristic-polynomial roots) agree:
  (b) j=2, t=0.47365: s_2(C_t)=8.705e-8 > lambda_2(H)=1.926e-15; (a) j=2: lambda_2(f_s)=1.320e-7 > 4.849e-15.
  The KF2 ratios there are about 1e-8, so these are not counterexamples to the target. Data: sv_entry_*_j*.npy.
  Lesson: entrywise domination fails in the strongly rank-deficient regime (A has one huge eigenvalue, B is tiny).
- Astra (xhigh) was asked for a proof strategy for LHZ Thm 3.2 KF2 (astra_lhz_prompt.txt); its answer had not
  arrived when this round was closed, so the round-3 Astra hostile review is NOT done.
- KF2 version of the R_p bound: not attempted this round.

## Status
Target still open. No proof of LHZ Thm 3.2 (KF2) or of the KF2 R_p bound.

## Corrections after Astra hostile review 3 (astra_review3_out.txt)
- §1 wording: "the published claim is the corrected one" is too strong. Precisely: the published abstract states
  2^{2t-3/2} on both intervals; that is literally false on [0,1/4] (already for 1x1, x=y=1). The upper-interval
  constant matches what the v1 argument supports; 2^{1/2-2t} on [0,1/4] follows by adjoint symmetry *if* the
  upper bound holds. Its optimality and the journal's full-text statement are unverified. "forced" is withdrawn.
- §2 parameters: the saved f_s example has s numerically rounded to 1/4, and the C_t example has t=0.47365,
  outside the target interval (0,1/4). Astra recomputed both saved matrices at 120 digits with strictly interior
  s=t=1/8: the entrywise inequalities still fail, by factors 3061.84 (f_s) and 56.03 (C_t). (Astra's computation,
  not re-run by me because of machine load.)
- "Two independent routes" means two independent final spectral computations on a shared matrix construction;
  no rigorous error certificate.
- Rank description, per example: in the C_t, j=2 example A and B are both positive definite but extremely
  ill-conditioned; in the f_s, j=2 example it is B that carries the eigenvalue ~148.
- The ROUND3.md hash in SHA256SUMS_round3.txt is superseded (file edited); see SHA256SUMS_round4b.txt.
