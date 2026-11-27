PARTIAL RESULT
For five quadratic packets, a regular pentagon of marked rays at any latitude in a complex plane guarantees fine permanent ≥ √2 times coarse permanent, for arbitrary complex partners. A separate two-moment test covers rank-one coupling with signed or complex residuals.
The unrestricted Marcus (5,2) inequality and its positive-definite equality clause remain open. Both comparisons import order-five complex Chollet from preprints; the local certificates check the additional arguments.

## 1. Comparing the five partners simultaneously

Choose one atom xᵢ from each pair and call the other yᵢ. Write X,Y for their Grams, U for the marked span (or any subspace containing it), f=∏xᵢ and g=∏yᵢ in the Fischer polynomial space. Linear forms corresponding to orthonormal coordinates have monomial squared norms α!. Then F=‖fg‖² is the ten-atom permanent and C=per G, where G is the Gram of the five quadratics xᵢyᵢ. Each Gᵢⱼ is the corresponding 2×2 block permanent. These identities follow by pairing the factors in all possible orders. Rescaling any atom multiplies F and C by the same squared modulus. A zero atom gives F=C=0.

Round 8 used separators. Round 9 changed to positive residual coefficients, and gave a signed example with a negative first gap coefficient. Here the method changes to an upper bound on the **total** coarse permanent using one-particle metrics, followed by a lower bound on multiplication by the entire marked product. No signs of residual inner products are prescribed.

Let H be the full atom space, J the tensor flip on H⊗H, and K the compression of I+J to U⊗H. On zᵢ=xᵢ⊗yᵢ the Gram for the form K is exactly G. Suppose positive metrics S on U and T on H satisfy K ≼ S⊗T. Write X_S,Y_T for the Grams after applying S^{1/2},T^{1/2}. Then G ≼ X_S∘Y_T. The permanent is monotone on the PSD cone: if B=A+D with A,D PSD, then B^{⊗5}−A^{⊗5} is a sum of PSD tensor products, and its expectation on the normalized symmetrization of e₁⊗⋯⊗e₅ is per B−per A.

Put B_X(S)=per(X_S∘conj X_S). Cauchy–Schwarz on the 5! permutation products followed by self-Chollet for Y_T gives

    C ≤ √B_X(S) · per Y_T = √B_X(S) · ‖∏ T^{1/2}yᵢ‖².                 (1)

The one external permanent inequality here is per(D∘conj D)≤(per D)² for complex PSD D of order five. Li–Zhao–Luo state the complex two-matrix theorem through six. Lavi gives a second route at order five, Theorems 2.1 and 4.1. These are preprint inputs. This round checked their statements and uses the order-five case; it did not independently re-prove their certificates. [Li–Zhao–Luo v1](https://www.preprints.org/manuscript/202608.2196/v1) · [Lavi v1](https://hexagonmath.org/pdf/2611.00429v1)

## 2. Any latitude, arbitrary partners

**Theorem.** Let z,w be orthonormal and ζ a primitive fifth root of unity. Up to nonzero individual scalings, a unitary change of basis and reordering, suppose the marked atoms are xᵢ=z+√u ζⁱw, i=0,…,4. For every u≥0 and any five complex partners, F≥√2 C. The limiting repeated w ray is included. No restriction is placed on the dimension of the partners, their Gram, or their overlaps with the marked plane. The factor √2 is a certified lower bound; its optimal value is unknown.

For u>1, interchange z,w, rescale the five factors separately, and reverse the five indices to use 1/u. Hence take 0≤u≤1, U=span(z,w), and f=z⁵+u^{5/2}w⁵. Use S=diag(1,h) and T=diag(2,d) on U, with T=I on U-perp. Use (h,d)=(2,4/3) on [0,1/2] and (1,2) on [1/2,1]. Both metrics work at the junction. On zz and ww, the tensor comparison in §1 requires 2≤2 and 2≤hd. On zw,wz it requires the all-ones 2×2 matrix to be bounded by diag(d,2h), equivalent to 1/d+1/(2h)≤1. On U⊗U-perp the compressed flip vanishes and S≥I. This proves the metric comparison for each choice.

Set v=hu. The entrywise squared moduli of X_S are 1+v²+v(ζ^{i−j}+ζ^{j−i}). They are a Gram of the linear forms A+ζⁱB+ζ⁻ⁱD, where A=√(1+v²)a, B=√v b, D=√v c for orthonormal a,b,c. Their product equals A⁵+B⁵+D⁵−5A³BD+5AB²D². Indeed it is the determinant of a circulant with diagonal A and the two cyclic neighbors B,D. The single-edge and two-disjoint-edge transpositions on the five-cycle give the two mixed terms. Orthogonality of the five monomials gives

    B_X(S) = B(v) = 120(1+v²)⁵ + 240v⁵ + 150(1+v²)³v² + 100(1+v²)v⁴.

At v=1 this recovers 5480/240²=137/1440 for the marked self-Chollet ratio, an already known regular-pentagon value. [Zeng–Liu–Ratnavelu](https://www.preprints.org/manuscript/202608.1346)

Decompose g according to the q factors in the marked plane, 0≤q≤5, and into normalized monomials of U-perp. These outside monomials stay orthogonal after multiplication by f. In the normalized basis zʲw^{q−j}/√(j!(q−j)!), the diagonal of the multiplication Gram is

    120 [ binom(5+j,5) + u⁵ binom(5+q−j,5) ].

The only overlap between different columns is at q=5 between j=0 and 5, of magnitude 120u^{5/2}, since just those images share z⁵w⁵. The partner metric on column j has squared-norm weight 2ʲd^{q−j}. Thus it suffices to subtract √(2B(hu)) times this diagonal metric and prove that the resulting Hermitian matrix is PSD.

For each closed cell [l,b]=[i/100,(i+1)/100], the diagonal minus the sum of the absolute off-diagonal entries *before* subtracting the target has lower bound

    L = 120 [ binom(5+j,5) + l⁵ binom(5+q−j,5) − e b² ],

where e=1 only at the two coupled endpoints. This uses u^{5/2}≤b². The polynomial B is increasing on the nonnegative axis. The checker verifies L>0 and L²/[B(hb)4ʲd^{2(q−j)}]>2 for all 100×21 rows. The smallest squared quotient on each half, with zero-based (i,q,j), is

| Cells | Minimum squared quotient | Location |
| --- | --- | --- |
| 0–49 | 2769583417200959148729 / 1370000000000000000000 | (49,1,0) |
| 50–99 | 869724632929687500000 / 396762978272602675501 | (50,5,0) |

Diagonal dominance now gives the required operator inequality on every sector, including their endpoints. Summing and applying (1) proves the theorem.

**A reduced rank-six example.** In a four-space perpendicular to z,w take five simplex vectors with Gram 5I−11*. Put xᵢ=2z+ζⁱw and yᵢ=z+ζ^{2i}w+4dᵢ. Every four simplex vectors are independent, and every four marked vectors span U. Thus every packet deletion preserves rank six. All 45 cross-atom off-diagonal entries are nonzero by the displayed vectors; the two-layer cross Gram has rank two. Direct exact arithmetic in the fifth cyclotomic field gives F=254312702241600 and C=5196682607480. The example exhibits the rank and deletion conditions. No exclusivity with earlier sufficient tests is asserted.

## 3. Rank-one coupling with arbitrary complex phases

**Theorem.** Let V=span(yᵢ). If the projection from V into U has rank one, choose unit principal vectors a in U and b in V with ⟨a,b⟩=√t, 0<t≤1. In this section take U=span(xᵢ). Decompose f=Σ aᵖfₚ with fₚ on U⊖a, and give the occupation P the probabilities p!‖fₚ‖²/‖f‖². Marcus holds if

    E P ≥ 1,                 E binom(P+5,5) ≥ 32.                        (2)

Either layer may play the role of f. A single sufficient condition is E P≥81/35. The hypotheses allow signed and genuinely complex residual Grams in both layers. Rank-zero coupling itself gives F=per X per Y and C=per(X∘Y), the order-five Chollet case.

Define Q independently by the analogous decomposition of g along b. The two residual subspaces are orthogonal to each other and to a,b. Hence products from distinct ordered (p,q) are orthogonal by their residual degrees. The normalized squared norm of aᵖbᑫ is Hₚᑫ(t)=Σₖ binom(p,k)binom(q,k)tᵏ after dividing by p!q!. Indeed a matching exchanging k atoms in each direction has p!q!binom(p,k)binom(q,k) choices. Consequently

    F/(‖f‖²‖g‖²) = E H_PQ(t).

Use S=I and T=I+projection onto U. This tensor comparison follows from the compressed flip being bounded by the identity on U⊗U and zero on U⊗U-perp. The compression of T to V is I+t bb*. Applying ordinary order-five Chollet to X∘Y_T now gives C/(‖f‖²‖g‖²)≤E(1+t)^Q.

For fixed q let J have binomial law (q,t). Vandermonde's identity and E binom(J,k)=binom(q,k)tᵏ yield Hₚᑫ(t)=E binom(p+J,J). Also E 2ᴶ=(1+t)ᑫ. Thus E binom(P+j,j)≥2ʲ for j=0,…,5 suffices. These six inequalities are precisely what is needed for this one-sided comparison uniformly over all q,t, since t=1 isolates each j. They reduce to (2). For j=2,3,4 respectively put bⱼ=10/226,40/226,105/226. Direct substitution for p=0,…,5 verifies

    binom(p+j,j) ≥ 1+jp + bⱼ[binom(p+5,5)−1−5p].

Here j−5bⱼ>0 and 1+j+26bⱼ≥2ʲ. Taking expectations proves all intermediate inequalities. For the mean-only condition, the discrete convex function binom(p+5,5) lies above 21+35(p−2) on the six integer occupations. The value 81/35 suffices and is sharp **for this uniform mean-only comparison**: on occupations 2 and 3 the affine bound is attained, and lowering the mean just below 81/35 makes the fifth test fail. Such two-point distributions are realizable by the factored binary form a²c²(αa+βc) with c orthogonal to a and suitable coefficients. Neither (2) nor its mean threshold is necessary for Marcus.

**Obstruction on the remaining ranks.** There are dense rank-eight inputs on which even the actual, angle-specific ordinary Chollet upper bounds in *both* orientations exceed F. Give the two four-dimensional layers identical real coordinate lists

    xⱼ = (2j³+1, 16, 16j, 16(j²−2)),             −2≤j≤2,

and couple only the first coordinate in each by principal cosine 1/2. Pair corresponding vectors. The four coordinate polynomials form a basis of cubics and every four evaluation points are distinct. Hence every deletion preserves rank eight; the two layers have zero intersection. With mₖ=E binom(P,k), the script checks 0<mₖ<1 for k=1,…,5. The fine factor is Σ mₖ²/4ᵏ, whereas either ordinary tilted upper factor is Σ mₖ/4ᵏ. Their strict ordering explains the obstruction without numerical tolerance. The actual F/C is 75512175461669352073090214227776680 / 7748678374085001909341493078072203. Restoring the factor √B_X(I)/per X in (1) already proves F>3C on this example: its square is 836456076758206412358013020807 / 8145686087994726568637725273928, and the checker compares the positive quantities after squaring.

The stronger estimate still has a concrete limit. Take two orthonormal five-atom layers whose normalized sums coincide and whose orthogonal complements to that shared line are mutually orthogonal. Here t=1, both self factors equal one, and mₖ=k!binom(5,k)/5ᵏ, by expanding per(I+s 11*/5) as an occupation generating function. Thus F=Σmₖ²<Σmₖ, the tilt in either orientation, since 0<mₖ<1 for k≥2. The actual C is per(I+11*/25)=Σk!binom(5,k)/25ᵏ<F. This is a rank-nine example with a known valid inequality. The next target is whether the stronger estimate, in at least one orientation, suffices on the rank-5–8 cores where deleting any packet preserves rank and the cross-layer projection has rank one.

## 4. Referee corrections, provenance and replay

* Round 1 already proves block-diagonal sufficiency and the rank-eight ceiling. Yi–Gill–Bu also credit Lavi with the rank compression. Round 2 §3 already gives the conditional whole-matrix positive-definite equality argument by the eighth diagonal-shift coefficient; round 8 repeats it. Round 9 adds the simultaneous coefficient statement, **necessity** of a block-diagonal universal PSD increment for quadratic packets, and the terminal condition that every packet deletion preserve rank. Its arbitrary-size remark extends sufficiency given smaller-count inequalities. At packet size one the gap is identically zero and necessity would fail.
* The lower end of the rank 5–8 window uses the local rank-four result in round 4; monotonicity uses the four-packet theorem. The strict-equality implication from a diagonal shift applies to positive-definite whole matrices. For the round-8 rank-seven and round-9 rank-eight examples, the referee found **all four leading minors of each of the five four-by-four round-6 comparison matrices (2)** positive at R=1. Both examples already satisfy those uniform completion tests. The dense round-9 point illustrates its structural theorem and the impossibility of any positive block-diagonal subtraction. The independent signed-example gap coefficients reported by the referee are 5894189, −5696, 587758, 239504, 349765, 155176. This round uses no coefficientwise positivity assumption.
* On 26 November 2026 the bounded novelty check used “Marcus block permanent five quadratic packets”, “regular pentagon binary quintic arbitrary partners”, “principal angles rank one coupling” and “rank two Chollet pentagon”. It included arXiv, author pages, Preprints.org, and indexed searches covering Zenodo, GitHub (including openai/math), OpenReview, Hexagon, ResearchGate and Scholar. Tubbenhauer v1 leaves five quadratic packets open. Zeng–Liu–Ratnavelu already give the equatorial pentagon's sharp *self-Chollet* value. Li–Zhao–Luo already use occupation decompositions and the permutation Cauchy–Schwarz transfer; neither is claimed here. The additional statements concern arbitrary five partners along the entire latitude family and a two-moment test for cross-layer coupling. No matching result surfaced. Direct retrieval of the two earlier Zenodo records and the original 1965 DOI failed during this check. The inherited survey statement and order-five preprint inputs were accessible. Priority is unverified. [Zhang §7](https://arxiv.org/html/1608.02844#S7) · [Tubbenhauer v1](https://arxiv.org/html/2611.22058v1) · [Zeng–Liu–Ratnavelu](https://www.preprints.org/manuscript/202608.1346) · [Li–Zhao–Luo](https://www.preprints.org/manuscript/202608.2196/v1)
* The local standard-library checker verifies the 2,100 rational inequalities, the finite moment inequalities, the rank-six example in ℤ[ζ], and the rank-eight obstruction. Direct permutation enumeration checks B(v) at eleven integer arguments, enough for this degree-ten polynomial. The exact fine occupation formula also matched direct permanents on 48 signed rank-one probes. The two-moment test passed in at least one orientation on 29. Another 24 unrestricted real Gram probes of ranks at most 5–8 gave no violation. These sample counts do not certify unsampled Grams. A separate in-session proof challenge checked the metric compression, cyclic polynomial, endpoint coupling and moment inequalities and reported a second integer replay of all 2,100 rows. External referee review of this round and Lean verification remain outstanding.

Replay from this folder with assertions enabled at ordinary priority.

    python3 -B codex_round10_check.py | tail -5
