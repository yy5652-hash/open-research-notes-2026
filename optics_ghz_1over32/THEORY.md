# Theory: structure of accepted heralds (partial results)

Notation (STATEMENT.md conventions). V = first six columns of U (12×6, orthonormal columns), V = [A; B] with A the 6×6 signal block (rows = rails 1..6, qubit q = rails 2q−1, 2q) and B the 6×6 detector block. A†A + B†B = I. Photon a (= input mode a) has signal form ζ_a(x) := L_a(x) = Σ_r A_{ra} x_r.

**Heralded polynomial.** The 6-photon state is Π_a (Σ_r A_{ra} a_r† + Σ_d B_{da} b_d†)|0⟩. Projecting the detectors on a 3-photon Fock pattern n (multiset D_n of detector modes) leaves the signal state P_n(a†)|0⟩ with
  P_n(x) = Σ_{|J|=3} c_n(J) ζ_J(x),  ζ_J := Π_{a∈J} ζ_a,  c_n(J) := perm(B[D_n, J^c]) / √(n!).   (1)
Pr(n) = ‖P_n‖² (Fock norm: Σ_s |coef_s|² s!). Checked against direct 6×6 permanents (error 3e-17).

**Targets.** A variant v = (O, s): O ⊂ {1..6} contains rail 1 and one rail of each other qubit (fixing 1 ∈ O avoids double counting, since G_{E,s} = s·G_{O,s}), E = complement, s = ±1, G_v(x) = Π_{i∈O} x_i + s Π_{k∈E} x_k. The 8 variants are exactly the states P(|000⟩+|111⟩)/√2 (P local Pauli) up to phase. n is accepted iff P_n = λ_n G_v for some v and λ_n ≠ 0; then Pr(n) = 2|λ_n|².

## Lemma 0 (singular locus of G_v)
∇G_v(x) = 0 iff at most one O-coordinate and at most one E-coordinate of x is nonzero. So Sing(G_v) is the union of the 9 planes span(e_i, e_k), i ∈ O, k ∈ E (dimension 2). The six partials of G_v are linearly independent quadratic monomials. (sympy check: checks.py (3).)

## Theorem 1 (structure of the signal block)
Suppose some herald n is accepted with variant v. Then
(a) A is invertible;
(b) every column m^a of M := (A^T)^{-1} lies in Sing(G_v): it has at most one nonzero entry among the O-rails and at most one among the E-rails;
(c) c_n = λ_n g_v, where g_v(J) := perm(M[O, J]) + s·perm(M[E, J]) (20 subsets J).

*Proof.* (a) P_n depends on x only through A^T x. If A^T u = 0 with u ≠ 0 then P_n(x + tu) = P_n(x), so ∇G_v(x)·u ≡ 0; since the partials of G_v are linearly independent, u = 0.
(b) Put x = Mζ. By (1), P_n(Mζ) = Σ_J c_n(J) ζ_J is squarefree in ζ, hence so is G_v(Mζ). Its coefficient of ζ_a³ is G_v(m^a) and of ζ_a²ζ_b (b ≠ a) is ∇G_v(m^a)·m^b. Both vanish; with Euler's identity ∇G_v(m^a)·m^a = 3G_v(m^a) = 0, ∇G_v(m^a) annihilates the basis {m^b}, so ∇G_v(m^a) = 0. Apply Lemma 0.
(c) G_v(Mζ) = Π_{i∈O}(Σ_a M_{ia}ζ_a) + sΠ_{k∈E}(Σ_a M_{ka}ζ_a); its squarefree coefficients are g_v(J); compare coefficients of the independent monomials ζ_J. ∎

So, viewing columns of M as edges of a graph on the 6 rails, every accepted variant forces the graph to be bipartite between O and E (single-rail columns allowed). Columns joining the two rails of one qubit are compatible with every variant. Numerically confirmed at all accepted points found (checks.py (2): supports all of size 2, residual of (c) ≤ 8e-9).

## Theorem 2 (three photons in one detector never herald GHZ)
No pattern with all three photons in one measured mode is ever accepted, for any U.

*Proof.* Let b = B[d, :]. By (1), c_n(J) = κ Π_{k∉J} b_k (κ = 6/√6). Suppose P_n = λG_v; A is invertible by Theorem 1(a). If some b_k = 0 then c_n(J) = 0 unless k ∈ J, so ζ_k divides P_n; but a cubic ℓ·q has Sing ⊇ {ℓ = q = 0}, of dimension ≥ 4, contradicting Lemma 0. So all b_k ≠ 0, and P_n = κΠb · e_3(ζ_1/b_1, …, ζ_6/b_6), i.e. G_v = const · e_3 ∘ Λ with Λ invertible. Then dim Sing(G_v) = dim Sing(e_3(z_1..z_6)). But Sing(e_3) has dimension ≤ 1: ∂_i e_3 = e_2(z) − z_i e_1(z) + z_i², so every z_i is a root of t² − e_1 t + e_2; if k coordinates equal r and 6 − k equal r′ (r + r′ = e_1), then (k−1)r + (5−k)r′ = 0, a nontrivial linear condition, so each of the finitely many patterns gives a ≤1-dimensional set; the remaining case z_i = r for all i gives ∂_i e_3 = 10r², so r = 0. (Independent certificate: Gröbner bases of ∇e_3 plus a fixed hyperplane through 0 plus z_k = 1 are {1} for all six charts, checks.py (4).) Contradiction with dim Sing(G_v) = 2. ∎

Note: unitarity is not used; the statement is purely algebraic. (Contrast: for Bell pairs from 4 photons, two photons in one detector do herald, e.g. the 1/9 scheme.)

## Proposition 3 (relaxation bound depending only on A) — rigorous inequality
Let Γ(A)_{J,J'} := perm((I − A†A)[J^c, J'^c]) (20×20, PSD). Then
  Σ_{all 56 n} conj(c_n) c_n^T = Γ(A)   (checks.py (1), error 8e-16; it is ⟨χ_{J^c}|χ_{J'^c}⟩ for χ_K := Π_{k∈K} b†(B_k)|0⟩ since Σ_n |n⟩⟨n| = 1 on 3-photon detector states).
Let 𝒱(A) = variants admissible for A in the sense of Theorem 1(b), h_v = conj(g_v), W_v = Σ_{n accepted with v} |λ_n|². Keeping only accepted heralds in the sum and using Theorem 1(c): Σ_{v∈𝒱} W_v h_v h_v^† ⪯ Γ(A). Hence
  P_acc(U) ≤ R(A) := 2·max{ Σ_v w_v : w ≥ 0, Σ_v w_v h_v h_v^† ⪯ Γ(A) },
a bound that depends on the signal block A only (B enters only through B†B = I − A†A).

*Numerics (evidence, not proof).* At the 1/32 optimum R(A) = 1/16; at the 1/54 local optimum R(A) = 1/27 (confirmed exactly by the Astra review from an exact representative: rank Γ = 14, H†Γ⁺H = 108·I₂): the relaxation is off by exactly a factor 2 at both.

*Limitation (found by the Astra review, checked numerically).* For A = I/√2 (no variant restriction: all 8 admissible) R(A) = 1/8, while with B = I/√2 every herald gives a product monomial (P_acc = 0). So sup_A R(A) ≥ 1/8, and Proposition 3 by itself cannot give any bound below 1/8. Implementation note: for singular Γ one must use Γ⁺ on its range and require h_v ∈ ran Γ (relax.py instead scales A by 1 − 1e-12). At the 1/32 point the two variants with O = {1,3,5} have their dual detector vectors f_v (Φ^†f_v = h_v) supported entirely on (2,1)-type Fock states (weight 1/8 each), while the two realised variants have f_v supported entirely on the accepted (1,1,1) heralds (weight 1/4 each). So the slack is exactly the Fock-basis constraint on the detector side.

## Theorem 2′ (two photons in one detector never herald GHZ) — computer-assisted proof
No pattern of type (2,1) is ever accepted, for any U (unitarity not used).

*Proof (route proposed by the Astra review; re-implemented independently in verify_21.py).* Fix the variant O = {a,b,c}, E = {A,B,C} (relabel rails; signs absorbed by x → −x). By Theorem 1, M = A^{-T} is invertible with columns having ≤1 O-rail and ≤1 E-rail; a nonzero term of det M gives a perfect matching, so after permuting photons column i contains rail i and optionally one rail of the opposite side (4^6 patterns). Let b (repeated) and g be the two detector rows; rescale photons with b_i ≠ 0 so that b_i = 1 (multiplies the state by a constant and keeps the support of M); Z = {i : b_i = 0}, |Z| ≤ 4 (else all amplitudes vanish). Then c(J) ∝ μ(J^c), μ(K) = Σ_{i∈K, (K∖i)∩Z=∅} g_i, linear in g. Necessary conditions: μ(J^c) = 0 when neither permanent in g_v(J) is a nonzero polynomial (d_J = 0); μ(J^c) ≠ 0 when exactly one is (d_J = 1); g_i ≠ 0 for i ∈ Z (else ζ_i divides P_n, excluded as in Theorem 2). Of 233,472 (pattern, Z) cases, 48 pass these linear filters. For each survivor and s = ±1, the Gröbner basis of {μ(J^c) − λ g_v(J)} ∪ {t·(Π support entries)·λ·Π_{i∈Z} g_i·det M − 1} is {1} (96/96 infeasible, logs/verify_21.log). ∎
(Astra also gave a hand argument for the survivors: two families reduce to a linear factor (g_2ζ_1 + g_1ζ_2)·e_2(ζ_3..ζ_6); the 6-cycle family dies because the three complementary-pair products −(v−w)², −(u−w)², −(u−v)² cannot be equal and nonzero. Not re-derived by hand here; the Gröbner run is the proof of record.)

Earlier numerical evidence agrees (single.py, free_cubic.py: exact GHZ approached only as Pr(n) → 0).

**Corollary.** Only the 20 collision-free (1,1,1) patterns can be accepted.

## Proposition 4 (pair-wise Bessel bound; proposed by Astra, proof checked here, tested numerically)
Write B = W S with S = (I − A†A)^{1/2} ⪰ 0 and W ∈ U(6) (polar decomposition, exists for every B with B†B = S²). Let q_k ∈ C^6 be the k-th row of W read as a vector; the q_k are orthonormal and B_k = q_k^T S. For a detector pair i < j define L_{ij} ∈ C^{20×6} by (L_{ij})_{J,m} = perm of the 3×3 matrix with rows B_i, B_j, S_m on the columns J^c. Then for every k ∉ {i,j} the herald {i,j,k} has c = L_{ij} q_k (permanents are linear in each row). Let
  D_{ijv} = {q_i, q_j}^⊥ ∩ ker(P_{g_v^⊥} L_{ij}),  y_{ijv} = L_{ij}^† g_v.
**Claim.** P_acc ≤ PB := (2/3) Σ_{i<j} Σ_{v admissible} ‖Π_{D_{ijv}} y_{ijv}‖² / ‖g_v‖⁴.
*Proof.* By Theorems 2, 2′ only collision-free heralds {i,j,k} are accepted, and by Theorem 1 each has c = λ g_v with v admissible. Then P_{g_v^⊥} L_{ij} q_k = 0 and q_k ⊥ q_i, q_j, so q_k ∈ D_{ijv}; and λ = g_v^† L_{ij} q_k / ‖g_v‖² = ⟨y_{ijv}, q_k⟩/‖g_v‖², Pr = 2|λ|². For fixed (i,j,v) the vectors q_k (k accepted with v together with i,j) are orthonormal and lie in D_{ijv}, so Σ_k |⟨y, q_k⟩|² = Σ_k |⟨Π_D y, q_k⟩|² ≤ ‖Π_D y‖² (Bessel). Each accepted triple contains exactly 3 pairs, so summing over pairs and variants counts it 3 times. ∎
*Numerics (pair_bound.py, test_pair.py).* PB/P = 1.000000 at all 2 stored 1/32 points and all 24 stored 1/54 points; PB/P = 4/3 at 3 single-herald feasible points. No violation. (Numerically D is found with a relative SVD tolerance 1e-3 after zeroing entries of M below 1e-3 of the column maximum; with tighter tolerances near-feasible floating-point points spuriously give D = {0}.)
Unlike R(A), PB depends on W, and it is not continuous in (A, W), so it does not by itself give sup P ≤ 1/32; it is a certificate that is exact at the known optima.

## Rail-graph types (railtypes.py, patterns.py, pattern_screen.py)
Fixing the variant O0 = {1,3,5} (1-indexed) to be admissible (local X relabelling) and using the perfect matching of Theorem 1, the possible supports of M are 4^6 patterns; up to photon permutations, qubit permutations and the global O↔E swap there are **373 invertible types** (railtypes.json), giving 486 (type, admissible O) pairs and **84 distinct herald zero patterns** (Z = {J^c : neither permanent of g_v(J) is a nonzero polynomial}, N = {J^c : exactly one is}). Numerically every one of the 84 patterns appears realisable by some 3×6 detector matrix R alone (pattern_screen.py: scale-free residual ≤ 3.4e-16 for all 84; pattern 79 has N = ∅ and is trivial). This is numerical evidence only. So a purely combinatorial zero-pattern filter is unlikely to exclude types; exclusions must use the coupling c = λ g_v. (Astra recount: 3,946 supports up to column order, 373 orbits.)

## Lemma 5 (block types, including the type of the 1/32 optimum)
Suppose the support of M is block diagonal with three 2×2 blocks b (photons P_b, rails R_b), each R_b containing one O-rail and one E-rail of every admissible variant (type 327 in railtypes.json, the type of the 1/32 point, is of this kind: up to relabelling R = {5,6}, {1,4}, {2,3} at the stored point). Then A = ⊕ A_b, B = [B_1 B_2 B_3] with B_b†B_{b'} = δ_{bb'}(I − A_b†A_b), and for a collision-free herald {i,j,k} the signal amplitude tensor (one rail per block) is
  T_{ijk} = Σ_{σ ∈ Sym{i,j,k}} X_1 e_{σ1} ⊗ X_2 e_{σ2} ⊗ X_3 e_{σ3},  X_b := A_b σ_x B_b^T ∈ C^{2×6},
the rows of X_b and X_{b'} (b ≠ b') are orthogonal, and X_b X_b† = A_b σ_x conj(I − A_b†A_b) σ_x A_b†. (Each block sends exactly one photon to the signal in both GHZ branches, since R_b has one O- and one E-rail; the one-signal/one-detector amplitude of a block is the 2×2 permanent a_{r1}b_{d2} + a_{r2}b_{d1}.) Verified at the 1/32 point (error 3e-10, cross-block row overlaps 3e-9). Accepted heralds must in addition have zero amplitude on the non-transversal sector (two photons from one block), which the formula does not show. Proving P ≤ 1/32 within block types therefore reduces to: over 2×2 blocks A_b and an orthonormal frame of the detector space, maximise Σ_{accepted} ‖T_{ijk}‖² with T_{ijk} ∝ a block-flip GHZ state. Not solved here.

## Theorem 6 (P_acc ≤ 1/32 for all block types; proof proposed by Astra, checked line by line here)
**Class.** The rail graph (support of M) has three components, each with 2 photons P_b and 2 rails R_b, and for every variant v that is admissible for the type, each R_b contains exactly one O_v-rail and one E_v-rail. Among the 373 types these are 23 (all of shape (2,2,2); block_types.json), including the type of the 1/32 optimum.
**Claim.** Every U whose signal block has such a type has P_acc ≤ 1/32. Equality is attained (Bartolucci).

*Proof.* A is invertible and block diagonal, A = ⊕A_b, and B_b†B_c = δ_{bc}(I − A_b†A_b) (columns of V orthonormal). By Theorems 2, 2′ only collision-free triples t = {d_1,d_2,d_3} are accepted. Fix one, with variant v and P_n = λ G_v.
(i) *Transversal amplitudes.* Since each R_b has one O- and one E-rail, both GHZ branches take exactly one photon of each block into the signal, and Lemma 5 gives the rail-coordinate tensor T = Σ_{σ} ⊗_b X_b e_{σ(b)}, with X_b = A_b σ_x B_b^T. T = λ(branch₁ + s·branch₂) has flattening rank 2 across every block. The block-b flattening has column space inside A_bσ_x·col(C_b^T), where C_b := B_b[t,:] (3×2). So rank C_b = 2. Hence each B_b has rank 2, B = [B_1 B_2 B_3] is invertible (orthogonal column blocks), and the three rows of B on t are independent. With H_b := col(C_b) ⊂ C³, the three planes H_b are not all equal (else rank B[t,:] ≤ 2).
(ii) *Leakage.* Let J^c = {both photons of block b, one photon z of block c ≠ b}. Then J contains no photon of block b. Since M is block diagonal and R_b contains an O-rail and an E-rail, both permanents in g_v(J) vanish, so by Theorem 1(c) c(J) = perm B[t, J^c] = 0. Writing perm[x, y, z] = u_b^T z (x, y the columns of C_b), this says u_b ⊥ H_c (bilinear pairing) for both c ≠ b.
(iii) *Coordinate planes.* If H_c ≠ H_e for the two blocks c, e ≠ b, then H_c + H_e = C³, so u_b = 0. Then all three 2×2 permanents of C_b vanish. Pick two independent rows of C_b, say rows 1 and 2. The equations x_1y_3 + y_1x_3 = 0 and x_2y_3 + y_2x_3 = 0 have determinant ±(x_1y_2 − x_2y_1) ≠ 0, so row 3 of C_b is 0 and H_b is a coordinate plane. If all three H_b are distinct, each is therefore a coordinate plane. If exactly two coincide, say H_1 = H_2 ≠ H_3, then H_1 = H_2 = e_m^⊥ is a coordinate plane. Every σ with σ(1) = d_m or σ(2) = d_m then gives a zero term, so σ(3) = d_m in every surviving term, and the block-3 flattening has rank ≤ 1, a contradiction. So the H_b are distinct coordinate planes: the detector d_b ∈ t misses exactly block b, and the map b ↦ d_b is a bijection.
(iv) *Two terms.* The only σ with σ(b) ≠ d_b for all b are the two cyclic shifts, so T = α_1⊗α_2⊗α_3 + β_1⊗β_2⊗β_3, with α_a = X_a e_{d_{a+1}} and β_a = X_a e_{d_{a−1}}. The GHZ-type tensor λ(branch₁ + s·branch₂) has a unique rank-2 decomposition (Kruskal; or directly: the slices on blocks 2, 3 span the diagonal matrices, whose only rank-one lines are the two coordinate lines). So {α_a, β_a} are multiples of the two rail basis vectors of block a, and |α_1α_2α_3| = |β_1β_2β_3| = |λ|. Hence Pr(t) = 2|λ|² = 2 Π_a |det[α_a β_a]| = 2 M_1(d_2,d_3) M_2(d_3,d_1) M_3(d_1,d_2), where M_a(d,d′) := |det X_a[:, {d,d′}]|.
(v) *Summation.* Let G_b be the set of detectors whose row of B vanishes on block b and only there (disjoint sets). Each accepted triple is a triple (d_1,d_2,d_3) ∈ G_1×G_2×G_3, determined by t. All terms are ≥ 0, so
 P_acc ≤ 2 Σ_{d_1,d_2,d_3} M_1(d_2,d_3)M_2(d_3,d_1)M_3(d_1,d_2) = 2 tr(M_1M_2M_3) ≤ 2 Π_a ‖M_a‖_F,
with M_a viewed as a G_{a+1}×G_{a−1} matrix (Cauchy–Schwarz and ‖XY‖_F ≤ ‖X‖_F‖Y‖_F). Since G_{a+1} and G_{a−1} are disjoint, ‖M_a‖_F² is a sub-sum of the squared 2×2 minors of X_a, so by Cauchy–Binet ‖M_a‖_F² ≤ det(X_aX_a†) = |det A_a|² det(I − A_a†A_a) = s_1(1−s_1)s_2(1−s_2) ≤ 1/16, where s_1, s_2 are the eigenvalues of A_a†A_a. Therefore P_acc ≤ 2·(1/4)³ = 1/32. ∎

*Checks (block_check.py).* At the 6 stored block-type points (four at 1/32, two at 1/256) every accepted triple has one detector missing each block, Pr = 2M_1M_2M_3 holds to 3e-15, and the chain P ≤ 2tr ≤ 2ΠF ≤ 2Π√det ≤ 1/32 holds. At the 1/32 points all inequalities are equalities.
*Equality case.* Equality forces s_1 = s_2 = 1/2 in every block (A_b = U_b/√2), ‖M_a‖_F² = det(X_aX_a†), and Cauchy–Schwarz to be tight.

## Theorem 7 (P_acc = 0 for the shapes (1,1,2,2), (1,1,1,1,2), (1⁶); idea from Astra review 3, extended here)
**Class.** Rail graphs whose components are 2-photon/2-rail blocks plus at least two singleton components (a singleton is one photon on one rail): 24 of the 373 types (zero_types.json).
**Claim.** No herald is ever accepted, so P_acc = 0.
*Proof.* Fix an accepted triple with variant v. Every 2-photon component is connected, so it has a column meeting both of its rails, which Theorem 1(b) forces to be split by v. Since O_v has 3 rails, the singleton rails contain as many O_v- as E_v-rails, and they can be paired into "merged blocks" {one O-singleton, one E-singleton} (pairing chosen after v). With the 2-photon components, this gives three 2-photon blocks, each containing one O_v- and one E_v-rail, with A block diagonal. Steps (i)–(iv) of Theorem 6 use only this (B invertible comes from B_b†B_c = −A_b†A_c = 0), so they apply. For a merged block, A_b is diagonal in (photon p → rail r, photon p′ → rail r′), and X_b e_d = (a·B[d,p′], a′·B[d,p]). By (iv), α_b = X_b e_d and β_b = X_b e_{d′} are nonzero multiples of different rail vectors. Say α_b ∝ e_r and β_b ∝ e_{r′}; then B[d,p] = 0 ≠ B[d,p′] and B[d′,p′] = 0 ≠ B[d′,p]. The 2×2 permanent of C_b on rows d, d′ is then B[d,p′]B[d′,p] ≠ 0. But in (iii) the three planes are distinct, so u_b = 0, i.e. all 2×2 permanents of C_b vanish. Contradiction. (The case α_b ∝ e_{r′} is symmetric.) ∎
Together with Theorem 6, P_acc ≤ 1/32 is proved for 47 of the 373 types.

## What this reduces the conjecture to
By Theorems 1, 2 and 2′, sup P_acc is a maximum over (i) a combinatorial type: a 6-edge graph on the 6 rails whose components are unicyclic (invertibility), bipartite w.r.t. each used variant; (ii) the nonzero entries of M (≤ 12 complex numbers) with ‖A‖ ≤ 1; (iii) a detector block B = W(I − A†A)^{1/2}, W ∈ U(6), whose (1,1,1) heralds (the only acceptable ones) must satisfy c_n ∝ g_v. A proof of 1/32 would need a per-type bound in (i)–(iii). R(A) alone loses a factor 2. Theorems 6–7 settle 47 types (shapes (2,2,2), (1,1,2,2), (1,1,1,1,2), (1⁶)). 326 types remain, with component shapes (6): 92, (2,4): 69, (1,5): 58, (1,2,3): 45, (1,1,4): 30, (3,3): 24 [the shape of the 1/54 point], (1,1,1,3): 8. Astra review 3 gives the obstruction for (3,3): the branches have block occupations (2,1) and (1,2), and the leakage step (ii) fails.
