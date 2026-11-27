# Statements (copied from the sources; per = permanent, PSD = Hermitian positive semidefinite)

Primary source available for all three: F. Zhang, "An update on a few permanent conjectures",
Special Matrices 4 (2016), arXiv:1608.02844 (text in `zhang.txt`). Original sources:
Marcus–Minc, Amer. Math. Monthly 72 (1965) [32]; Zhang–Liang–So, "Two conjectures on permanents",
report (1992) [59] (not available online); Drury, private communication 2016 [16].
The original 1965 Monthly text and the 1992 report were not obtained; statements below are
verbatim from the survey (which is also what Tubbenhauer 2026 quotes for Marcus).

## 1. Marcus per-in-per conjecture (1965)
"Let A be a positive semidefinite mn×mn matrix partitioned as A = (A_ij) in which each A_ij is
n×n. Let P be the m×m matrix whose (i,j) entry is per A_ij. Then per A ≥ per P.
If A is positive definite, then equality occurs if and only if all A_ij = 0, i ≠ j."
(m = number of block rows, n = block size.)

Status (2026-11-26):
- m = 2: Lieb 1966, Djoković 1969. Pate 1982: true for n large (each m).
- Tubbenhauer, arXiv:2611.22058 (17 Nov 2026, not peer-reviewed, Lean formalisation with cited
  literature as axioms), Thm 1A.1: true for m ≤ 4 and every n; m = 5 and n ≥ 3; any m when
  2^n − 1 ≥ m(m−1)(2m−1)/(6⌊m/2⌋).
- STILL OPEN: m = 5, n = 2 (10×10); m = 6, n ∈ {2,3,4}; m = 7, n ∈ {2,3,4}; m = 8, n ∈ {2..5} (condition is 2^n − 1 ≥ …, corrected); etc. (m=5,n=1 and n=1 generally are trivial equalities)

## 2a. Liang–So–Zhang per-tensor product conjecture (1992)
"Let A and B be n×n and m×m positive semidefinite matrices, respectively. Then
(per A)^m (per B)^n ≤ per(A⊗B)."
Known: nonnegative entries (Brualdi 1966); special case B = J_k is Pate's 1984 conjecture
(k!)^m (per M)^k ≤ per(J_k ⊗ M), known for k = 2 (Pate) and m = 2 [59]; a claimed full proof of
Pate's conjecture: Aouichaoui–Zhang, preprints.org 202609.2464 (29 Sep 2026, not peer-reviewed).
That is only the special case B = J_k; the general conjecture is not claimed.

## 2b. Liang–So–Zhang Hadamard–Kronecker conjecture (1992)
"Let A and B be n×n positive semidefinite matrices. Then (per(A∘B))^n ≤ per(A⊗B)."
Known: B with constant diagonal and constant off-diagonal (above diagonal) [59, Thm 2].

## 3. Drury permanent conjecture (2016)
"Let A be an n×n positive semidefinite matrix and B be the submatrix of A obtained by deleting
the first row and column of A. Let B_jk be the submatrix of B obtained by deleting the jth row and
kth column of B. Then
(a_11 per B)^2 + ( Σ_{k=2}^n |a_1k|^2 per(B_kk) )^2 ≤ (per A)^2      (20)"
Consequence (21): Σ_{k=2}^n |a_1k|^2 per(B_kk) ≤ per A — "(21) itself is an interesting open problem."
(Here B_kk means: delete from A rows/columns 1 and k.)

Status: (20) is DISPROVED — G. Hutchinson, "A counterexample to the Drury permanent conjecture",
Special Matrices 5 (2017) 301–302 (4×4 complex correlation matrix); a real counterexample is also
reported in a Nova Southeastern (Zhang et al.) paper. So only (21) is a candidate open question.

UPDATE 2026-11-26: (21) is also DISPROVED: Y. Lavi, "Complex and real counterexamples to an inequality arising
from Drury's conjecture", hexagon:2611.00198v1 (19 Oct 2026, preprint; copy in lit/lavi_drury21.pdf): complex order 12
rank 2, real order 21 rank 3. Lavi also cites Chalmers for a real order-8 counterexample to (20).
=> All Drury forms are settled. Work on Drury stopped.
