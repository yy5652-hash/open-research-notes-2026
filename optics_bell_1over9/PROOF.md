# Theorem (draft): every feasible U has success probability exactly 1/9

**Setting** (see STATEMENT.md): U ∈ U(5), input |11110>, herald = exactly 2 photons in mode 5, exact target |Phi> = (|1010>+|0101>)/√2 on modes 1-4.

**Theorem.** If U produces |Phi> exactly under this herald with probability p > 0, then p = 1/9. Moreover |U_{5k}|² = 1/6 for k = 1..4. Hence the maximum success probability is 1/9, attained by Fldzhyan–Saygin–Kulik.

## Proof

**Notation.** Write the first four columns of U (the only ones the input touches) as V = [W; u]. Here W is the 4×4 block of rows 1-4 and u = (u_1..u_4) is row 5, so (u_k) = (U_{5k}). The columns of V are orthonormal, so W†W + u†u = I_4. Let L_k(x) = Σ_m W_{mk} x_m.

**Step 1 (heralded state).** Expand Π_{j=1}^{4} (u_j b_5† + L_j(b†)) |0>. The terms with exactly two factors of b_5† are Σ_{i<j} u_i u_j (b_5†)² L_k L_l, where {k,l} = {1..4} \ {i,j}. Since (b_5†)²|0> = √2|2>, projecting onto <2|_5 leaves the unnormalised two-photon state √2·Q(b†)|0>, with
Q(x) = Σ_{k<l} s_{kl} L_k L_l = ½ xᵀ (W S Wᵀ) x,
where S is symmetric with zero diagonal and s_{kl} = u_i u_j (the complementary pair).
This was checked against permanents at 50 digits for random complex U, with maximum difference 7e-52 (`check_reduction.py` (a)).
The target √2·Q = e^{iθ}√(p)·|Phi> (target up to a global phase; corrected after Astra review) holds iff W S Wᵀ = c J, where J is the permutation matrix of (13)(24). In that case the amplitude on |1010> is √2·c, so p = 4|c|².

**Step 2 (phase gauge).** Replacing U by U·diag(e^{iφ_1},…,e^{iφ_4},1) multiplies the input state by a global phase only. We may therefore assume u_k ≥ 0 for all k.

**Step 3 (nondegeneracy).** p > 0 forces c ≠ 0, and then W S Wᵀ has full rank, so W and S are both invertible.
- If some u_k = 0 (say u_4), then every entry s_{kl} with k, l ≤ 3 contains the factor u_4, so it vanishes. Hence S = e_4 vᵀ + v e_4ᵀ with v = (u_2u_3, u_1u_3, u_1u_2, 0)ᵀ, and rank S ≤ 2. (This corrects an earlier draft, which wrongly omitted s_34; the error was found by Astra.) This is a contradiction, hence u_k > 0 for all k.
- Let n = |u|². Then W†W = I − uuᵀ has eigenvalue 1 − n, and n ≤ 1 because u is a row of a unitary. W invertible forces n < 1.

**Step 4 (reduction to the vector u).** Let D = (I − uuᵀ)^{1/2}, a real symmetric positive definite matrix. Polar decomposition gives W = Z D with Z ∈ U(4). The condition becomes Z T Zᵀ = c J with T := D S D, which is real symmetric.
- Necessity: T = c Z† J Z̄, so T T† = |c|² I, i.e. T² = σ² I with σ = |c|.
- (Sufficiency also holds: every symmetric unitary matrix has the form Y Yᵀ (Takagi), and so does J. It is not needed for the bound.)

Since D is invertible, T² = σ² I ⇔ S D² S = σ² D^{-2}, that is,
S(I − uuᵀ)S = σ² (I + uuᵀ/(1−n)).   (★)

**Step 5 (explicit form).** Let p_0 = u_1u_2u_3u_4, Λ = diag(u), q_k = 1/u_k², Q_s = Σ q_k, ũ = (1/u_k), c_k = u_k^{-3}. Then:
- s_{kl} = p_0/(u_k u_l) for k ≠ l, so S = p_0 Λ^{-1}(11ᵀ − I)Λ^{-1};
- Su = 3 p_0 ũ;
- S² − (Su)(Su)ᵀ = p_0²[(Q_s − 9) ũũᵀ − ũcᵀ − cũᵀ + Λ^{-4}].

These identities were verified symbolically (`proof_check.py` (1)). With s := σ²/p_0² and β := s/(1−n) > 0, (★) becomes
Λ^{-4} − s I = (9 − Q_s) ũũᵀ + ũcᵀ + cũᵀ + β uuᵀ.

- Off-diagonal entries (k ≠ l), multiplied by u_k u_l > 0:  q_k + q_l + β/(q_k q_l) = Q_s − 9.   (O_kl)
- Diagonal entries (no rescaling):  s = −q_k² + (Q_s − 9) q_k − β/q_k.   (D_k)

**Step 6 (all u_k are equal; short argument suggested by Astra and checked by hand).** Fix i ≠ j and substitute (O_ij), Q_s − 9 = q_i + q_j + β/(q_iq_j), into (D_i) and (D_j). This gives
- s = q_iq_j + β/q_j − β/q_i,
- s = q_iq_j + β/q_i − β/q_j.

Subtracting, 2β(1/q_j − 1/q_i) = 0. Since β > 0, q_i = q_j.

So u_k² = r for all k, with S = r(11ᵀ − I) and D² = I − r11ᵀ. These commute, so T = DSD has eigenvalue 3r(1−4r) on the vector 1 and −r three times on 1⊥. Step 4 requires |3r(1−4r)| = r, so r ∈ {1/6, 1/3}. Since n = 4r < 1, r = 1/6.

**Step 6′ (original case analysis, kept as a second derivation).** For distinct k, l, m, subtracting (O_km) from (O_kl) gives (q_l − q_m)(1 − β/(q_k q_l q_m)) = 0.
- *Not all q equal.* Pick q_l = a ≠ b = q_m. For both remaining indices k, q_k = β/(ab) =: γ. If γ ∉ {a, b}, apply the same rule to the pair (l, k_1) with values a ≠ γ: it gives a·γ·γ = β = abγ, so γ = b, a contradiction. Hence, up to relabelling, q = (a, b, b, b) with a ≠ b and β = ab².
  - (O) with a pair (a,b) gives a + b + b = a + 3b − 9, so b = 9.
  - (D) at index b gives s = −81 + 9(a+18) − 9a = 81. (D) at index a gives s = −a² + a(a+18) − 81 = 18a − 81. So a = 9 = b, a contradiction.
- *All q_k = q.* (O) gives β = q²(2q − 9), and (D) gives s = q². Then β = s/(1−n) with n = 4/q gives q/(q−4) = 2q − 9, i.e. q² − 9q + 18 = 0, so q ∈ {3, 6}. Since n = 4/q < 1, q = 6.

**Conclusion.** u_k² = 1/6, p_0 = 1/36, σ² = s p_0² = 36/36² = 1/36, and p = 4σ² = 1/9. ∎

**Independent confirmation of Steps 5–6.** A lex Gröbner basis of the polynomial system (O)·q_kq_l, (D)·q_k, the β relation and t·Πq_k = 1, computed over ℚ (`proof_check.py` (2)), has exactly two solutions over ℂ:
- q ≡ 3 (β = −27, infeasible since n = 4/3);
- q ≡ 6 (s = 36, β = 108).

**Attainment.** `proof_check.py` (3) constructs U exactly (u_k = 1/√6, Z = O_J·diag(1,i,1,1)·O_Tᵀ) and checks, in exact arithmetic with sympy permanents:
- U†U = I;
- the 8 other amplitudes vanish;
- the two target amplitudes are both √2/6;
- p = 1/9.

U is written to `U_optimal_exact.txt`.

## Remarks
- The feasible set is "rigid": p is constant (= 1/9) on it, not just bounded by 1/9. This matches Gubarev (arXiv:2108.09336 §5.2): his 400 runs found only P = 0 or 0.11111. It also matches our runs (`opt_u5.py`, `check_reduction.py` (b)): every feasible solution found has |U_{5k}|² = 1/6 to within 3e-8.
- The argument uses only elementary linear algebra. No SOS or branch-and-bound certificate is needed.
