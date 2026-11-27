# Referee report, round 3 (Sonnet 5.5)

I reviewed PROOF.md (sha 81e6559a..., matching SHA256SUMS_round3.txt). I edited no other project file. My scratch files are in /private/tmp/claude-501/ind and /private/tmp/claude-501/rerun.

## Verdicts
- **Theorem 6 (rank-3 classification): VALID.** There is 1 cosmetic suggestion, listed below. There is no mathematical error.
- **Corollary 7 (certified interval for E_R(rho_GH)): VALID.** The interval reproduces, and I obtained a consistent enclosure independently.

## Theorem 6

**Necessity.**
- It uses Theorem 4 (rank-3 CSS, e and phi entangled, pairwise commutation, H e = h e), which I validated in round 2. Local unitaries bring phi to a|00> + b|11> with a >= b > 0.
- Case a != b.
  - The eigenvalues a^2, b^2, ab, -ab of H are distinct, and e is an entangled eigenvector of H, hence e = psi+ or psi-. sigma and rho are diagonal in {00, 11, psi+, psi-} with zero weight on e.
  - A Z on one qubit maps psi+ to psi-, so the form is (b'). Entanglement is lam^2 > 4 A1 A4, since the outer block of rho^Gamma is [[A1, lam/2], [lam/2, A4]]. Correct.
- Case a = b.
  - H = SWAP/2, with eigenspaces Sym (1/2) and C psi- (-1/2). If e = psi-, sigma lives on Sym, so Tr(sigma H) = Tr(sigma)/2 = 1/2 != 0. This contradicts <phi|sigma^Gamma|phi> = 0, so e is in Sym.
  - Then sigma = sigma_s ⊕ s P_- with s = 1/2, tau has Tr_B tau = I/2, A = 0 (classII.py), and a U⊗U rotation (which preserves SWAP) makes sigma Bell-diagonal.
  - rho = sigma(I - mu H) is Bell-diagonal, with rho e = 0 = sigma e on the kernel, so the formula is global.
  - Rank <= 3. Rank 1 is a Bell state, which is (b') with A1 = A4 = 0. Rank 3 is (a'). Rank 2 is excluded by the paragraph below.

**Rank-2 Bell-diagonal states have no rank-3 CSS: correct.**
- Twirling by the Pauli group maps any CSS to a Bell-diagonal CSS, and the rank does not decrease (the twirl is a sum of PSD terms, so its support is the union of the supports).
- PPT Bell-diagonal states are exactly those with every weight <= 1/2. The objective -lam ln w1 - (1-lam) ln w2 is strictly decreasing in w1 and w2, so the unique optimum is w1 = w2 = 1/2 and w3 = w4 = 0, which has rank 2.
- Hence every CSS has a rank-2 twirl, so its rank is at most 2.

**Sufficiency.**
- Step 1, (a'): the Vedral–Plenio CSS B1/2 + sum_{i=2,3} lam_i B_i / (2(1-lam_1)) has rank 3 and is rational in the entries.
- Step 1, (b'): I checked every algebraic step.
  - The twirl group of class (b) leaves rho_b' invariant, and the PPT condition on the diagonal form is (s+ - s-)^2 <= 4 s1 s4, as stated (inner block of sigma^Gamma is diag((s+ + s-)/2) >= 0 and the (01,10) entry is sigma_{00,11} = 0).
  - The P0 KKT system is right, and summing s_i times stationarity gives kappa = 1 (also when nu = 0).
  - The inequality lam/s+ <= 2 is right: (lam/s+ - 1)^2 = (1 - A1/s1)(1 - A4/s4) <= 1, because 0 <= 1 - A_i/s_i <= 1.
  - The extension to the full problem P is correct. The Lagrangian derivative in s- is eta = kappa - nu', and it is >= 0 iff 2 nu s+ <= 1, which equals lam/s+ - 1 <= 1. This is exactly the stated inequality. h = s+ - s- - 2 sqrt(s1 s4) is convex, so KKT sufficiency applies. The multiplier rescaling nu' = 2 nu s+ is consistent with the s1 and s4 equations; I verified this.
  - I also verified the explicit weights (p^2, q^2, 2pq, 0) with p = A1 + lam/2, q = A4 + lam/2. They sum to 1, satisfy s+^2 = 4 s1 s4, and satisfy KKT with nu = (lam^2/2 - 2 A1 A4)/(8 p^2 q^2) >= 0 iff the state is entangled. They have rank 3.
- Step 2 (transfer): the formula Phi, with T the Moore–Penrose inverse, "sigma T rho = rho", the rank-3 clause, commutation and the for-all-omega condition, is first-order over real-algebraic parameters. Lemma D gives the directional derivative -Tr(sigma^+ rho (omega - sigma)), and for commuting sigma this equals the stated polynomial form. Necessity is from Lemma D and sufficiency is from convexity. LU transport preserves every clause. The Tarski step is applied correctly (R_alg is an elementary substructure of R; parameters algebraic; non-uniqueness is irrelevant).

**Kim et al. arXiv:1002.4695 citation: correct.**
- Eq. (5.1) in the paper is rho_H = lam1|beta1><beta1| + lam2|01><01| + lam3|10><10|, and Eq. (5.8) gives the CSS pi_H, with the matrix entries (lam1 + 2 lam2)^2/4, (lam1 + 2 lam3)^2/4 and (lam1 + 2 lam2)(lam1 + 2 lam3)/4 on the corners. Eq. (5.10) gives R1 = (lam1 + 2 lam2)^2/4.
- With lam_i mapped to A_i, this is p^2, q^2 and 2pq on the Bell weight, up to the local flip the proof states. The entangled condition lam1^2 > 4 lam2 lam3 in (5.11) matches too.
- The PROOF text says "Eq. (5.1) up to a local flip" and "Eq. (5.8) ... (p^2, q^2, 2pq, 0)". Both are accurate. The paper's own text contains a typo ((2q - 1) for (2q1 - 1)) that does not matter here.

Numerical check: rank3_class_check.py re-ran. For 6 random (b') states, <psi-|sigma|psi-> is below 8e-7, the P0 value matches cvxpy to about 2.5e-7, and lam/s+ lies in [1.08, 1.70], which is <= 2.

**Cosmetic suggestions (non-blocking).**
1. None needed in the a = b paragraph; the sign conventions are consistent (H = SWAP/2 has eigenvalue 1/2 on Sym and -1/2 on psi-).
2. The "corrected sign" remark in Step 1 is hard to follow. I suggest replacing it with the explicit multiplier computation eta = kappa - nu' = 1 - 2 nu s+ >= 0, which is the same inequality.

## Corollary 7

**Re-run.** ree_interval_gh.py reproduces the recorded output byte for byte (sha 63c58836...).

**Formula check.**
- E_R = -ln 2 - (1/2) ln R1 - (1/2)[ln N1 <psi|u1>^2 + ln N2 <psi|u2>^2].
- This follows from S(rho_GH) = ln 2 (spectrum {1/2, 1/2}), Tr rho ln sigma = (1/2) <00|ln sigma|00> + (1/2) <psi|ln sigma|psi>, and the eigendecomposition of the inner block. The vectors u1 = (cos th, sin th) and u2 = (-sin th, cos th) are the eigenvectors in the convention of krawczyk_gh.py.
- E_R is the same for every CSS, so using the unique zero x* of the Krawczyk box is legitimate.

**Interval safety.**
- Every function (log, sin, cos, sqrt) is mpmath iv on interval arguments. The only non-interval arithmetic is the box construction mp.mpf(centre) -/+ mp.mpf('2e-40') at 80 digits, with error of about 1e-80. This is absorbed by the slack: the Krawczyk-certified radius is 1e-40, the box used is 2e-40, and the saved centres are rounded at about 1e-50.
- No float casts are present (grep). The 43-digit endpoints quoted in PROOF.md are rounded outward (lower truncated, upper rounded up). The quoted interval [0.07402813559682498520037577612867245640096..., ...40251...] contains the old 50-digit value 0.0740281355968249852003757761286724564017377...

**Independent enclosure with python-flint arb (v0.6.0, 300 bits).**
- This is a different formulation: unknowns (R1, sigma_11, sigma_22, sigma_12, mu), with no angle and 2x2 eigen-projectors, as in the round-2 check. The Krawczyk containment margin is 1e-40 in all 5 coordinates (the box of radius 1e-40 maps strictly into itself).
- Over that box, E_R in [0.0740281355968249852003757761286724563906..., 0.0740281355968249852003757761286724564128...] (radius 1.3e-38, wider because ln N2 amplifies errors in the sigma entries).
- It contains the claimed interval, so the two computations agree. The width difference is expected from the parametrisation.

**Caveat.** The claim relies on mpmath.iv correctness for the enclosure, which the independent arb run corroborates.

## Summary (at most 8 lines)
1. Theorem 6 necessity: VALID. The Schmidt-form case analysis a != b and a = b is complete, and the a = b branch correctly excludes e = psi-.
2. Rank-2 Bell-diagonal states have no rank-3 CSS: VALID (twirl rank monotonicity plus strict monotonicity of the objective).
3. Sufficiency: the twirl, the convex reduction, the KKT with nu, kappa = 1, lam/s+ <= 2 and the s- multiplier eta = 1 - 2 nu s+ >= 0 all check out; the Tarski step is correct.
4. The Kim et al. citation (Eq. 5.1, Eq. 5.8, Eq. 5.10) matches the paper, with the weights (p^2, q^2, 2pq, 0) verified.
5. Corollary 7: re-run is byte-identical; every operation is on intervals (only an absorbed 1e-80 rounding in the box construction).
6. Independent python-flint arb enclosure in a different formulation agrees (contains the claimed interval).
7. Verdicts: Theorem 6 VALID (1 cosmetic suggestion), Corollary 7 VALID.
8. No fatal step found.
