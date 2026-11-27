# PARTIAL RESULTS (low-rank cases) — draft, not peer reviewed

Origin: argument proposed by GPT-6.2 Astra (round 2, `astra_out2.txt`); every step re-derived and checked
here (derivations below), each inequality tested numerically (`rank_bound_check.py`), constants
tabulated in `rank_bound_table.py`. Status: complete paper proof of the statements in Theorems 1–2 below,
relying on Carlen–Lieb–Loss 2006, Lieb 1966 and Bapat–Sunder 1986 (POT for n ≤ 3) only (no preprint needed since round 4).
Hostile review by Astra (round 3, effort high, `astra_out3.txt`): Thm 1 fixable (fixes applied below), Thm 2 correct.
Hostile review aimed at refutation (round 4, effort xhigh, `astra_out4.txt`): all three statements correct, no counterexample;
it supplied the direct proof of (m,k) = (3,2),(3,3) at rank 2 (Lemma 1A below), verified exactly in `cert_m3_rank2.py`.
Not refereed by a human.

## Tools
**(T1) Gaussian/sphere representation.** For unit vectors u_1..u_N ∈ C^d with Gram matrix G (g_ij = <u_i,u_j>),
per G = E_z ∏_j |<u_j,z>|^2 for z ~ standard complex Gaussian on C^d (Wick). Writing z = r w, r^2 ~ Gamma(d,1)
independent of w uniform on the unit sphere: per G = (d)_N · E_w F(w), (d)_N = (N+d−1)!/(d−1)!, F = ∏|<u_j,w>|^2.

**(T2) Lower bound.** Let R = (1/N)Σ u_j u_j^* (tr R = 1), b = tr R^2 ∈ [1/d, 1], H_r = Σ_{j≤r} 1/j. Then
  log per G ≥ log (d)_N − N H_{d−1} + (N − d/(d+1)) (b − 1/d).
Proof. q(w) = d·w^*Rw ≥ 0 has E q = d·tr R/d = 1. Jensen (log concave) under the probability q·dw:
log E F = log E_q[F/q] ≥ E[q log F] − E[q log q]. With t_a = |w_a|^2 ~ Dirichlet(1,…,1) and u = e_1 by unitary
invariance: E[t_1 log t_1] = (1/d)(ψ(2) − ψ(d+1)) = (1 − H_d)/d and, for a ≠ 1, E[t_a log t_1] = (1/d)(ψ(1) − ψ(d+1))
= −H_d/d (size-biasing); off-diagonal terms of q vanish by phase symmetry. Hence E[q log|<u,w>|^2] = u^*Ru − H_d,
and summing, E[q log F] = N b − N H_d. Next log q ≤ q − 1 gives E[q log q] ≤ E q^2 − 1, and for uniform w,
E[(w^*Rw)^2] = ((tr R)^2 + tr R^2)/(d(d+1)), so E q^2 − 1 = (d b − 1)/(d+1). Combine and use H_d = H_{d−1} + 1/d. ∎

**(T3) Upper bound.** For M ∈ C^{s×s}: |per M| ≤ s! ((1/s^2) Σ_{ij} |M_ij|^2)^{s/2}.
Proof. Carlen–Lieb–Loss (arXiv:math/0508096): |per M| ≤ s! s^{−s/2} ∏_j ‖col_j‖; then AM–GM on ‖col_j‖^2. ∎

## Theorem 1 (Marcus per-in-per in low rank)
Let A ⪰ 0 be mk×mk with m×m blocks of size k, P = (per A_ij).
(a) If rank A ≤ 2, then per A ≥ per P, for all m, k. More precisely, for m ≥ 5, k ≥ 2:
    per A ≥ C_{m,k} · per P with C_{m,k} := 2^{m/2} (mk+1)! / (e^{mk} m! (k!)^m) ≥ C_{5,2} = 2.6696…
(b) If rank A ≤ 3, then per A ≥ per P for every (m,k) with 5 ≤ m ≤ 15, 2 ≤ k ≤ 8 not covered by Tubbenhauer's
    Thm 1A.1 (condition 2^k − 1 ≥ m(m−1)(2m−1)/(6⌊m/2⌋)), except (m,k) ∈ {(5,2),(6,2),(7,2),(8,2)}: 41 of the 45 such cases.
    Smallest log-margin 0.5461 at (9,2); the four exceptions have L(1/3) = −1.213, −0.944, −0.553, −0.0530 (bound fails, nothing claimed).
    For d = 3, m ≥ 5, k ≥ 2: L'(b) = N − 3/4 − m/(2b) ≥ m(k − 3/2) − 3/4 > 0, so min L = L(1/3) =
    ½ log[3^m ((N+2)!)^2 / ((2 m! (k!)^m)^2 e^{3N})] — a closed form whose sign is an integer comparison with 2.718 < e < 2.719
    (checked by Astra; double-precision values in `rank_bound_table.py`).

Proof. Write A as the Gram matrix of v_1..v_N ∈ C^d (N = mk, d = rank bound). Replacing v_t by λ_t v_t multiplies
per A and per P by the same factor |λ_t|^2 (in per P, block i occurs once as a row and once as a column index in each
term; with a_st = v_s^* v_t, per A_ij is conjugate-linear in each row vector v_s and linear in each column vector v_t). If some v_t = 0 both sides
vanish (A and P have a zero row). (With a_st = v_s^* v_t, P_ij ↦ conj(Λ_i) Λ_j P_ij, Λ_i = ∏_{t∈i} λ_t.)
per P > 0 when all u_t ≠ 0: P_ij = <x_i, x_j> with x_i = √(k!) Sym(⊗_{t∈i} u_t) ≠ 0, so P is a Gram matrix of nonzero vectors
and (T1) gives per P > 0; this also justifies per P = |per P|. So WLOG all v_t are unit vectors u_t. Let R_i = (1/k)Σ_{t∈block i} u_t u_t^*, h_ij = tr(R_i R_j) ∈ [0,1].
Then (1/k^2)Σ|(A_ij)_{ab}|^2 = h_ij, so by (T3) |P_ij| ≤ k! h_ij^{k/2} ≤ k! h_ij^{1/2}; by (T3) again
per P = |per P| ≤ m! ((1/m^2) Σ_ij |P_ij|^2)^{m/2} ≤ m! (k!)^m ((1/m^2) Σ_ij h_ij)^{m/2} = m! (k!)^m b^{m/2},
with b = tr R^2, R = (1/m)Σ R_i the average over all N vectors. Combine with (T2):
log(per A/per P) ≥ L(b) := log (d)_N − N H_{d−1} + (N − d/(d+1))(b − 1/d) − log m! − m log k! − (m/2) log b.
(a) d = 2: write b = 1/2 + h, h ∈ [0,1/2]; (m/2) log b ≤ −(m/2) log 2 + m h. Since N − 2/3 − m ≥ m − 2/3 > 0 for k ≥ 2,
L(b) ≥ log C_{m,k}. C_{m+1,2}/C_{m,2} = √2(2m+3)/e^2 > 1 (m ≥ 2), and
C_{m,k+1}/C_{m,k} = ∏_{i=2}^{m+1}(mk+i) / (e(k+1))^m ≥ ((mk+2)/(e(k+1)))^m > 1 for m ≥ 5, k ≥ 1.
So C_{m,k} ≥ C_{5,2} > 1 for m ≥ 5, k ≥ 2. (For the tails at m = 4, 3: (mk+2)/(k+1) = m − (m−2)/(k+1) increases in k and is
10/3 > e at (4,2), 14/5 > e at (3,4), so log C_{4,k} ≥ log C_{4,2} ≈ 0.23748 and log C_{3,k} ≥ log C_{3,4} ≈ 0.26596 for all larger k.) The remaining cases: k = 1 (P = A, equality); m = 2 (Lieb 1966);
m = 1 trivial; m = 4, k ≥ 2 and m = 3, k ≥ 4 follow from C_{m,k} > 1 as just shown;
m = 3, k ∈ {2,3}: the chain above gives log-bounds −0.306, −0.023 (fails), so these use Lemma 1A.

**Lemma 1A (rank 2, m = 3, k ∈ {2,3}).** Let H = (h_ij), s = 3√(2b−1) ∈ [0,3]. (i) |P_ij| ≤ k! h_ij^{k/2} ≤ k! h_ij (T3, h ≤ 1),
so per P ≤ (k!)^3 per H. (ii) Row sums: Σ_j h_ij = 3 tr(R_i R) ≤ 3 λ_max(R) = (3+s)/2 =: c (R is 2×2, trace 1, purity b), and
0 ≤ h_ij ≤ 1. per is multilinear with nonnegative coefficients, so its max over H with rows in {x ∈ [0,1]^3 : Σx ≤ c} is at a
vertex in every row: permutations of (1, a, 0), a = (1+s)/2, when c ≤ 2, and of (1, 1, t), t = (s−1)/2, when c ≥ 2 (other vertices
are entrywise dominated). Exact enumeration of all 216 + 27 choices (sympy) gives per H ≤ U(s) = 1 + (1+s)^2/4 (s ≤ 1),
2 + 3t + t^3 (s ≥ 1). (iii) k = 2: (T2) with d = 2, N = 6, b − 1/2 = s^2/18: per A/8 ≥ D(s) = 630 exp(−6 + 8s^2/27). D, U are
nondecreasing, and D(s_0) − U(s_1) > 0.0775 on all 30000 cells [s_0,s_1] of [0,3] (mpmath interval arithmetic), so per A ≥ 8 D ≥ 8 U ≥ per P.
(iv) k = 3: (T2) with N = 9 gives per A/216 ≥ (10!/216) exp(−9 + 25s^2/54) = D(s) · (16800/630) e^{−3} e^{s^2/6} ≥ 1.327 D(s) ≥ U(s) ≥ per P/216. ∎
(b) min over b ∈ [1/d,1] of L(b) computed on a grid of 20001 points; L is convex in b (linear minus (m/2)log b),
so grid error ≤ max|L'|·Δb ≈ (N + m d/2)·3.4e-5 < 0.01 < every reported margin. ∎

## Theorem 2 (Liang–So–Zhang Hadamard–Kronecker inequality when both factors have rank ≤ 2)
Let A, B be n×n PSD of rank ≤ 2. Then per(A∘B)^n ≤ per(A⊗B).
Proof. Both sides scale identically under A → DAD, B → EBE (diagonal), so WLOG all diagonal entries are 1 or the
matrix has a zero row (then both sides 0 — per(A⊗B) has a zero row, per(A∘B) too). A = Gram(u_i), B = Gram(v_i),
unit vectors in C^2; a = tr R_u^2, b = tr R_v^2, p = ab ∈ [1/4,1].
Upper: |b_ij| ≤ 1, so (1/n^2)Σ|a_ij b_ij|^2 ≤ min(a,b) ≤ √p; (T3): per(A∘B)^n ≤ (n!)^n p^{n^2/4}.
Lower: A⊗B is the Gram matrix of the N = n^2 unit vectors u_i⊗v_j ∈ C^4, with average R_u⊗R_v, purity p. (T2), d = 4:
log per(A⊗B) ≥ log((N+3)!/6) − (11/6)N + (N − 4/5)(p − 1/4).
With log(4p) ≤ 4p − 1: −(N/4) log p ≥ −N(p − 1/4) + (N/2) log 2, so
log[per(A⊗B)/per(A∘B)^n] ≥ f(n) := log((N+3)!/6) − n log n! − 11N/6 − 3/5 + (N/2) log 2 (using p − 1/4 ≤ 3/4).
f(4) = 0.448, f(5) = 4.392 > 0, and for n ≥ 5, f(n+1) − f(n) ≥ (2n+1)[log((n^2+4)/(n+1)) − (11/6 − (log 2)/2)] > 0
(since lgamma(n+2) ≤ (n+1) log(n+1) and (n^2+4)/(n+1) ≥ 29/6 > e^{1.487}). Hence true for n ≥ 4.
n ≤ 3: with Π(A)_{σ,τ} = ∏_i a_{σ(i),τ(i)}, per(A∘B) = (1/n!) tr(Π(A) Π(B)^T); Π(B)^T ⪰ 0 with trace n!∏b_ii, and POT
(Π(A) ⪯ per(A) I, proved for n ≤ 3 by Bapat–Sunder 1986) gives per(A∘B) ≤ per A ∏ b_ii = per A for correlation B; and per(A⊗B) ≥ (per A)^n by Lieb's
inequality applied to the n diagonal blocks b_kk A = A of A⊗B (after a permutation similarity). This part holds for all
PSD A, B of order ≤ 3, not only rank 2. ∎

## Scope / honesty
- These are low-rank special cases. They do NOT settle Marcus (5,2) or (6,2) etc. in general, nor LSZ.
- The approach fails for the LSZ per-tensor inequality even at rank 2 (bound negative for all tested 2 ≤ n ≤ 8, n ≤ m ≤ 11).
- Prior/overlapping work (from Astra round 3 + my check of Lavi's page): Lavi (yair-lavi.com, Minc list conj. 9, unrefereed) claims
  Marcus (3,2) at every rank, with a sharp rank-2 additive strengthening (14/9), forest patterns, near-diagonal, rank-one-plus-diagonal.
  A 2026 GitHub manuscript (blueberryvertigo/permanent-on-top-rank-two, not checked) claims POT for REAL rank-2 matrices of all orders,
  which would give Marcus and (one-factor) HK for real rank 2. No source found for complex rank 2 for all (m,k), nor for HK with two
  complex rank-2 factors for all n. Not exhaustive.
- Numerical tests: `rank_bound_check.py` tests (T2), (T3) and the final Marcus ratio at m = 5, 6, k = 2 only; rank-2 Marcus local search in `poly.log`.
