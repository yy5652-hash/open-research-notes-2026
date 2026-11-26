# Round 4 · Wigner negativity and Husimi Rényi entropy

**PARTIAL RESULT.** The sharp inequality holds on every vacuum–number subspace, with no upper limit on photon number. An infinite-rank corollary allows arbitrary simultaneous vacuum coherences. Arbitrary coherences are also allowed on entire infinite-dimensional subspaces of sufficiently separated excited levels. For any fixed bandwidth, the worst ratio on levels N through N+K tends to 8Γ(3/4)²/π^(5/2) as N grows. The span of two coherent states is covered for every separation at least 3, uniformly in their weights and phases. Around every coherent state the exponential weight in the mixed-state neighborhood can be reduced from 32 to 8 while increasing the radius. The local second-order expansion has a sharp threshold for uniformity. The general conjecture remains open.

All comparisons below are homogeneous in the vector. Put G(ψ)=(∫√Qψ)/√(8π), L(ψ)=‖Wψ‖₁ and D=G²−L. Strictness means D>0 for a nonzero, noncoherent vector. The original source, the two public repositories, dates, and the four requested claim-by-claim overlap decisions are in [the audit](NOVELTY_round3.md). The public number-state estimate is an essential input in Section 1. The new part there is a reduction of every higher two-level interference problem to one exponential random variable with a fixed cubic polynomial.

## 1. Arbitrarily high photon number coupled to the vacuum

**Theorem.** Every density operator supported on span{|0⟩,|n⟩}, for every integer n≥1, satisfies L≤G². Equality requires vacuum. More generally the conclusion holds for any one-mode density matrix with ρᵢⱼ=0 for distinct i,j≥1, whenever its right side is finite. The inequality also holds in the extended sense. The whole statement is invariant under simultaneous displacement of the basis.

Physics-Workbench already covers n=1,…,5, arbitrary photon-number diagonal states, and several additional *excited–excited* pairs. We use its fourth-moment bound for the diagonal Wigner term. Write Bₙ=2ⁿΓ(1+n/2)²/n! and Aₙ=‖Wₙ‖₁. Their Laguerre estimate is 1728Aₙ⁸≤π⁴Mₙ with Mₙ=70n⁴+140n³+170n²+100n+24. Their polynomial recurrence shows Bₙ⁸/Mₙ increases in steps of two. Checking n=6,7 gives Aₙ≤κBₙ for every n≥6, where κ=19/20. These two strict base comparisons are included in the verifier. [Diagonal estimate and recurrence](https://github.com/shunyaekam/Physics-Workbench/blob/a924c28f3fe9d7f3f7992ca778d1f16710070219/papers/phase-invariant-wigner.tex) · [Earlier sparse theorem](https://github.com/shunyaekam/Physics-Workbench/blob/8f454d89d9e445b5f875ee731dace7090e1b6c15/papers/sparse-fock-coherence.tex)

By rotation and scaling take |0⟩+b|n⟩, b>0. The missing pure |n⟩ endpoint follows from the diagonal estimate. Set a=n/2, X unit exponential, Rₙ=Xᵃ/Γ(1+a) and u=b√Bₙ. In the vacuum Gaussian measures for both comparisons the off-diagonal magnitude is t=uRₙ=b(2X)ᵃ/√n!, with uniform independent angular phase θ. In physical coherent coordinates α use X=|α|²/2 on the square-root Husimi side and X=2|α|² on the vacuum Wigner side. The signed Wigner polynomial is 1+2t cosθ+b²(−1)ⁿLₙ(2X), where here Lₙ denotes the Laguerre polynomial. Write angular means

    g(t) = Eθ |1+t exp(iθ)| − 1
    N(t) = Eθ (−1−2t cosθ)₊
    C(t) = g(t) − N(t).

The triangle inequality on the diagonal term alone gives L≤1+2 EN(uRₙ)+κu². Since G=1+Eg(uRₙ),

    D ≥ 2 EC(uRₙ) + (Eg(uRₙ))² − κu².                       (1)

### Convex angular lower bounds

Set T=min(t²,t). Angular Parseval on the binomial square root gives g≥t²/4 for t≤1, and g≥t−1+1/(4t) for t≥1 by reversal. N=0 for t≤1/2. For larger t, N=(√(4t²−1)−arccos(1/(2t)))/π. On [1/2,1], N/t² increases, since its derivative has the sign of 2v−tan v, v=arccos(1/(2t))∈[0,π/3]. Convexity of tan and its endpoint value give tan v≤2v. On [1,∞), the derivative of (t−1+1/(4t)−N)/t is (1−1/(2t)−v/π)/t²≥0. Thus C≥cT with c=7/12−√3/π>1/32, including both endpoints and t=0.

For t≥1 the formula for N and arcsin(y)≤πy/2 on [0,1] give N≤2t/π−1/2+1/(4t). Hence C≥(1−2/π)t−1/2. For t≤1 this linear lower bound is negative. Together these inequalities prove the following increasing, convex minorants, both zero at zero,

    g₀(t) = max(0,t−1,t/2−1/4)
    C₀(t) = max(t²/[32(1+t)], 9t/25−1/2).

For the middle line of g₀, compare t/2−1/4 with the two Parseval bounds on either side of 1. The rational function in C₀ is convex by two differentiations and t²/(1+t)≤T.

### One distribution suffices for every n≥6

All Rₙ have mean one. For n>6 the ratio Rₙ(x)/R₆(x) increases from zero to infinity on x>0. Below its unique crossing, Rₙ≤R₆≤r, and above it r≤R₆≤Rₙ, where r is the common value at the crossing. Subtract a supporting affine function at r from any convex test Φ. Its remainder decreases up to r and increases thereafter. Thus EΦ(Rₙ)≥EΦ(R₆), by equality of the means. Apply this to Φ(x)=C₀(ux) and g₀(ux) separately. Both are nonnegative, so squaring the second expectation preserves the lower bound in (1). All remaining expectations need only R=R₆=X³/6.

* For 0<u≤1/512, using 1/(1+y)≥1−y gives 2 EC₀(uR)/u²≥(ER²−uER³)/16≥(20−1680/512)/16>κ.
* For u≥32, the true angular mean gives G≥u. Taking the absolute values of the two Wigner cross terms together gives L≤1+4u/π+κu²<u². The last comparison divided by u² is weakest at 32.
* For 1/512≤u≤32, divide 0≤X≤32 into 256 cells of width 1/8. On [l,h] the exponential mass is e⁻ˡ−e⁻ʰ. The first R moment is T₃(l)−T₃(h), with T₃(x)=e⁻ˣ(1+x+x²/2+x³/6). Jensen with the conditional mean gives lower bounds g̲(v), C̲(v) for the expectations of the two minorants at each v. The discarded radial tail has nonnegative integrands. On a closed amplitude interval [v,w], convexity through the origin gives Eg₀(uR)/u≥g̲(v)/v and monotonicity gives EC₀(uR)≥C̲(v). The certificate checks (g̲(v)/v)²+2C̲(v)/w²>κ or bisects. **183 leaves** cover the full interval. The smallest certified lower bound for D/u² exceeded **0.00005272965586694323**. All decisions, radial moments, transcendental constants and scalar reductions use 256-bit Arb. A preliminary floating-point radial scan suggested positive margins and was used only to choose the minorants.

**Infinite-rank consequence.** Positivity forces ρ₀ₙ=0 when ρₙₙ=0, and Σ |ρ₀ₙ|²/ρₙₙ≤ρ₀₀ over positive diagonal entries by finite Schur complements and monotone convergence. Put vₙ=(ρ₀ₙ/√ρₙₙ)|0⟩+√ρₙₙ|n⟩. Their outer products plus the residual vacuum mass sum to ρ in trace norm, since the positive terms have summable traces and reproduce all entries. The Wigner triangle inequality and integral Minkowski for the vector of square-root Husimi densities extend the pure bound. At finite right side the Wigner terms are absolutely summable in L¹. If any excited population is present, one positive-weight strict term makes the full inequality strict. For instance Σₙ≥₁ 2⁻ⁿ |ψₙ⟩⟨ψₙ| with ψₙ=(|0⟩+|n⟩)/√2 has infinitely many vacuum coherences. Its 8-weighted moment diverges in this frame. Its G is finite by the triangle bound on the square-root densities and the polynomial growth Bₙ=O(√n).

## 2. All weights and phases for well-separated pairs of coherent states

**Theorem.** The conjecture holds throughout span{|α⟩,|β⟩} whenever d=|α−β|≥3, with equality precisely for a single coherent state. The conclusion also holds for all sufficiently small positive d with a common threshold for all coefficient ratios and phases. An explicit small-distance threshold and the intervening continuum remain open here. Round 3's sufficient large-distance bound depended on the smaller weight, and its separate fixed-d weak-amplitude result did not provide a common separation threshold.

Translate, rotate, interchange the two centers if necessary, and scale to |0⟩+b exp(iφ)|d⟩ with 0<b≤1. Let X,Y be independent real standard normals, s=exp(−d²/2), t=b exp(dX−d²/2), θ=φ+dY. In the vacuum measures the exact amplitudes give

    G = E|1+t exp(iθ)|,       F = 1+2t cosθ+s²t²,       L = E|F|.

These follow from the Bargmann exponential exp(dz−d²/2) and from the displaced vacuum Wigner Gaussian. Thus EF=1+b²+2bs cosφ. Let h=|1+t exp(iθ)|−1−t cosθ≥0. The density of θ relative to uniform measure differs from one by at most η=2s/(1−s), by its Fourier series with coefficients exp(−k²d²/2) and a geometric bound. In this section upper bounds on s and η can always be taken at d=3. At fixed t the nonnegative angular terms therefore satisfy

    Eθ(h−(−F)₊) ≥ C(t)−η(g(t)+N(t)) ≥ C(t)−2η g(t).

Here C≥0 and the positive self term in F can only reduce its negative part. Since E(t cosθ)=bs cosφ, expanding G² about 1 yields D≥2E[h−(−F)₊]−b².

For all t, the last conditional lower bound is at least T/250 for T=min(t²,t). For t≤1 use Jensen g≤√(1+t²)−1≤t²/2 and C≥cT from Section 1. For 1≤t≤2 use g/t≤√(5/4)−1/2 by the same Jensen bound and monotonicity. For t≥2 use g≤t and C/t≥R(2), where R(t)=(t−1+1/(4t)−N(t))/t increases on [1,∞). For t≥4 the stronger conditional bound (204/1000)t follows from R(4)−2η. These four scalar checks are in the verifier.

For any cutoff T₀>0, exponential tilting gives E[t 1_{t≥T₀}]=b Φ(d/2−log(T₀/b)/d), where Φ is the standard normal distribution function. For b≤1/512 the function E[min(t²,t)]/b² decreases with b, pointwise before averaging. At b=1/512 its lower bound obtained on t≥1 is 512Φ(d/2−log(512)/d). Twice this number divided by 250 exceeds one already at d=3. For b between 1/512 and 1/4 use the stronger estimate on t≥4 and the nonnegative conditional bound elsewhere. In successive intervals with endpoints (1/512,1/25,1/6,1/4), it suffices that (408/1000)Φ(3/2−log(4/l)/3)>h for each consecutive pair l,h. All three pass. The normal tail here increases with d and with b.

For 1/4≤b≤1 set m=E min(1,t). The two supporting lines |1+t exp(iθ)|≥1+t cosθ and ≥t+cosθ give G≥1+b−(1+s)m after conditioning on X. Also L≤1+b²+4b(1+η)/π by the mean absolute cosine. For b∈[l,h], m/b decreases with b. At b=l it equals Φ(−d/2+log(1/l)/d)+Φ(−d/2−log(1/l)/d)/l. Both arguments decrease with d≥3 for l≥1/4. Write m₀ for this upper bound for m/b at d=3. The three consecutive intervals with endpoints (1/4,3/8,5/8,1) satisfy 2(1+h)(1+s)m₀+4(1+η)/π<2. The lower bound for G is positive, so squaring gives D>0. All endpoints and monotonic reductions include the indicated boundary values.

At small d the normalized vector uniformly approaches the **set** of unit vectors on levels 0,1, including when the vacuum amplitude cancels. Indeed its nth amplitude for n≥1 is b exp(iφ)s dⁿ/√n!, and its norm is at least bsd. Thus the 32-weighted tail norm on levels ≥2, after normalization, is at most √(exp(32d²)−1−32d²)/d=O(d). Renormalizing the low projection costs o(1) in that norm since the low-sector norms are equivalent. The compact-neighborhood corollary in Round 3 then applies uniformly. In either proven separation range, a genuine two-term pure state is noncoherent (linear independence of exponentials with distinct exponents). A spectral ensemble gives the mixed theorem, with equality requiring proportional square-root Husimi densities, hence a common coherent center.

## 3. Weaker weights at a coherent state and a sharp uniform expansion

For Bargmann coefficients f(z)=Σ bⱼzʲ/√j! define Lₛ(f)²=Σ sʲ|bⱼ|² and U=L₂(f)². In this section Z has independent standard real and imaginary normal coordinates. Centered perturbations have f(0)=f′(0)=0. For P=1+f the norm squared of the vector is n=1+L₁(f)². The signed Wigner density relative to its vacuum is F=1+2 Re f+V_f, where V_f is the self-Wigner density of f in that measure. Then L=n+2K, K=E(−F)₊, and G=E|1+f(Z)|. All D in the expansion below are homogeneous.

**Theorem.** In every displaced Fock frame, each of the following is sufficient for the sharp inequality with equality precisely at coherent states in the region.

* Explicitly, Σⱼ≥₁ 8ʲρⱼⱼ ≤ ρ₀₀/40000.
* For every S>2e there exists δ(S)>0 such that Σⱼ≥₁ Sʲρⱼⱼ ≤ δ(S)²ρ₀₀ suffices.

For centered pure perturbations the expansion D(1+f)=U/2−L₁(f)²+o(U) is uniform as Lₛ(f)→0 for S>2e. The scale U in this assertion matters. It fails for S≤2e even along finite polynomials. The obstruction below concerns the expansion and supplies no counterexample to positivity.

**A signed parity bound.** For any s>1,

    |V_f(z)| ≤ exp(|z|²/(s+1)) Lₛ(f)².                            (2)

Here is a derivation that retains the sign cancellations in the derivative-square expression. For a polynomial, the Bargmann matrix of the quadratic form V has generator exp(uz+v z̄−uv) on two independent exponential test vectors. This also follows by expanding the alternating derivative squares. On passing to s-weighted coefficients, the sandwiched operator on ordinary Bargmann space acts on a test function h(w) as exp(zw/√s)h(−w/s+z̄/√s), up to conjugating z according to the chosen orientation. This identity can be checked on h=exp(vw), which determines all polynomial matrix elements. Put t=−1/s and v=z√s/(s+1). For the unitary displacement D(v)h(w)=exp(−|v|²/2+vw)h(w−v̄), direct composition shows that the operator is exp(|z|²/(s+1))D(v)tᴺD(v)*. Its operator norm is the exponential since |t|<1. Truncation proves (2) for Lₛ-finite f by pointwise Wigner continuity under convergence in Hilbert norm. The displaced vacuum realizes the scaled operator norm on its eigenvector. With s=5/2, (2) and the Gaussian exponential integral give

    E|V_f|^(3/2) ≤ 7 L_(5/2)(f)³ ≤ 7 U L_(125/32)(f).             (3)

The last step uses log convexity of Lₛ in log s, by Hölder on its defining sum.

**Husimi moments.** For 2<p≤3, point evaluation gives |f(z)|≤Lₚ(f) exp(|z|²/(2p)). Bound |f|^(p−2) by this estimate and integrate the remaining |f|² against the complex Gaussian of variance p. Thus

    E|f(Z)|ᵖ ≤ (p/2) Lₚ(f)ᵖ ≤ (p/2) U L_q(f)^(p−2),
    q = (pᵖ/4)^(1/(p−2)).                                         (4)

At p=3, q=27/4. As p decreases to 2, q→2e. Thus for each S>2e there is p>2 for which q<S.

For w=x+iy the absolute scalar Taylor remainder in |1+w|−1−x−y²/2 is bounded by |w|³ as in Round 3, and by |w|²/2 since both |1+w|−1−x and y²/2 belong to [0,|w|²/2]. Therefore its modulus is ≤|w|ᵖ for 2<p≤3. Angular averaging gives E f=E f²=0 and E(Im f)²=U/2. Also 0≤G−1≤U/2. The bound

    K ≤ E(2|f|−1/2)₊ + E(|V_f|−1/2)₊

together with (2x−1/2)₊≤32xᵖ and (x−1/2)₊≤x^(3/2) for x≥0 gives K=o(U) by (3)–(4), uniformly when Lₛ→0 for the indicated S. Squaring G adds at most U²/4 beyond its linear increment. This proves the uniform expansion. Since the least degree is two, L₁(f)²≤U/4 and the gap is strictly positive for sufficiently small nonzero centered perturbations.

For the explicit constant take p=3 and improve (2x−1/2)₊≤8x³, as is seen by minimizing the cubic difference. Equations (3)–(4) and G²≥2G−1 give

    D(1+f) ≥ U(1/4−41 L₇(f)).

Indeed the error terms are 18 E|f|³+2 E|V_f|^(3/2), costing at most (27+14)U L₇(f).

**Recentering and mixing.** For the explicit hypothesis on a pure vector scale P(0)=1, so L₈(P−1)≤δ=1/200. Maximize exp(−|v|²/2)|P(v)|, which is at least one and tends to zero at infinity. The latter follows by uniform approximation of normalized coherent overlaps by finite Fock sums. With x=|v|², compare to exp(−x/2)+δ to get x≤−2 log(1−δ)≤4δ. Stationarity gives P′(v)=v̄P(v). The derivative evaluation bound |P′(v)|²≤δ²(1+x/8)exp(x/8)/8 and |P(v)|≥1 give x≤δ²/4. Translate to exp(−x/2−v̄z)P(z+v), whose derivative vanishes. Its constant coefficient has modulus ≥1. For any b>a>1 the Gaussian change of variables and completing a square give the displacement norm bound

    L_a(exp(−x/2−v̄z)h(z+v))
       ≤ √(b/a) exp((a−1)(b−1)x/[2(b−a)]) L_b(h).

With a=7, b=8 the multiplier is below 11/10. The degree ≥2 projection of the displaced constant 1 has squared L₇ norm exp(−x)(exp(7x)−1−7x)≤(7x)² for 7x≤1. The centered tail after division by the constant has L₇ norm ≤11δ/10+7δ²/4. The coefficient in the explicit D bound exceeds 1/50. The same argument for general S>2e takes an intermediate a∈(2e,S) and sends δ to zero. The displacement multiplier stays bounded, |v|→0, and the projected constant has L_a norm O(|v|²). This places the recentered vector in the uniform strict region for L_a.

For mixed states use the countable ensemble construction of Round 3, Section 2, with B=S^(N/2)(I−P₀). The weighted trace assumption makes B√ρ Hilbert–Schmidt. The trace-class difference (B√ρ)*(B√ρ)−δ²√ρ P₀√ρ has nonpositive trace. Pair positive and negative eigendirections with the weights given there to obtain an ensemble all of whose members satisfy the same relative quadratic constraint. Their aggregate Lₛ² is finite, which also gives finite G by the weighted point-evaluation bound. Equality requires every ensemble member to be coherent, and Minkowski equality requires all those normalized Husimi densities to coincide. This leaves exactly a single coherent state.

**Sharpness for this expansion.** Take 2≤S≤2e and fₙ(z)=bₙ zⁿ/√n! with bₙ=S^(−n/2)/n. Here Lₛ(fₙ)=1/n, U=2ⁿ bₙ²≤1/n². Under the tilted law |fₙ(Z)|² dμ/U, the radial X=|Z|²/2 has density e⁻ˣxⁿ/n!. The angle remains uniform. Stirling's formula gives, for t=|fₙ(Z)|,

    log t = (n/2)log(2e/S)+(n/2)log(X/n)
            −(5/4)log n−(1/4)log(2π)+o(1).

For S<2e the law of large numbers sends t to infinity in tilted probability. At S=2e, X is a sum of n+1 independent unit exponentials, so log(t)/√n converges in distribution to a normal of variance 1/4 and mean zero. The tilted probability below any fixed positive t tends to 1/2 and above any fixed positive t also to 1/2. On the original law, (G−1)/U is the tilted expectation of g(t)/t², which is bounded, tends to 1/4 at zero by Parseval, and vanishes at infinity. Consequently this normalized increment tends to zero in the subcritical case and to 1/8 at the endpoint. The analogous N(t)/t² is bounded and tends to zero at both ends. The additional Wigner self term divided by U has L¹ norm Aₙ/2ⁿ→0 by the fourth-moment bound. Thus the negative part divided by U tends to zero in both cases, and (G−1)²/U→0. The exact homogeneous D/U tends to **0** for 2≤S<2e and **1/4** at S=2e. Its proposed uniform quadratic coefficient would tend to **1/2**. For any smaller S<2 the S=2 sequence also tends to zero in Lₛ. This proves failure at and below the threshold for the specified relative remainder. Section 1 gives strict positivity on every member of these sequences.

## 4. A necessary condition for an unrestricted strict violation

There is a further reduction beyond the finite-witness theorem. If the conjectured inequality fails strictly, it fails on a squeezed finite Fock polynomial whose **normalized square-root Husimi density has identity Fisher information matrix** in the real and imaginary coherent coordinates. The Wigner norm is invariant under the change of state used here. This condition removes two real parameters of Gaussian squeezing from an unrestricted witness search. It does not establish the sign of the gap at such a state.

Take a normalized finite polynomial witness using the finite-witness reduction in the [public research notebook](https://github.com/shunyaekam/Physics-Workbench/blob/8f454d89d9e445b5f875ee731dace7090e1b6c15/discovery/coherent-optimality.md) or Round 3, Section 4. Minimize G on its one-mode metaplectic orbit. By the singular-value decomposition of a real determinant-one 2×2 matrix, the orbit can be parameterized by two rotations and a squeeze of strength r≥0. Use the compressed position representation, with quadrature wavefunction e^(r/2)ψ(eʳx). Interchanging compressed and expanded axes costs a rotation. An arbitrary rotation before the squeeze changes only the phases of the finite Hermite coefficients. The supremum of the overlap with any coherent state is at most π^(−1/4)e^(−r/2)Σ |cⱼ| ‖Hermiteⱼ‖₁ by the uniform coherent-wavefunction supremum. The final rotation preserves that supremum. Coherent resolution gives ∫|⟨α|ψ⟩|² d²α=π and G=(2π)⁻¹∫|⟨α|ψ⟩| d²α. Hence G diverges uniformly as r→∞. Continuity on bounded squeezing ranges and compactness of rotation angles give an attained global minimum. Indeed squeezed Hermite wavefunctions in Bargmann form are polynomials times exp(qz²/2) with |q|<1, by squeezing the vacuum and applying finitely many conjugated creation operators. On bounded ranges all integrands have a common integrable polynomial–Gaussian majorant. Linear symplectic changes preserve the L¹ Wigner norm by covariance and unit Jacobian, so strict violation persists at this minimum.

Write h=e^(−|z|²/2)|f(z)|, p=h/∫h and a=f′/f away from zeros. The Fisher matrix is Iᵢⱼ=∫p(∂ᵢ log p)(∂ⱼ log p) on real x,y, z=x+iy. Its complex score is ℓ=∂ₓ log p−i∂ᵧ log p=a−z̄. For the squeeze generator with arbitrary complex parameter ξ the first variation of f is (ξ z²f−ξ̄ f″)/2, from the creation and annihilation operators z and ∂z. Write E for expectation in p. Integration by parts with ∂z yields E(z̄a)=E z̄² from ∂z h=h(a−z̄)/2. It likewise yields E(f″/f)=(E a²+E z̄²)/2 by differentiating ha. Therefore

    ∂ξ log G = −Re(ξ̄ E ℓ²)/4.

Differentiating the modulus is justified off the finitely many zeros, with integrable domination by the first variation in a neighborhood of the state. For the integrations by parts, at a zero of multiplicity m≥1 the boundary term from ha is O(εᵐ) on a deleted circle of radius ε. The integrands with two logarithmic derivatives are locally integrable there. At infinity the Gaussian dominates all polynomial factors. Stationarity for ξ=1,i forces Eℓ²=0, hence Iₓₓ=Iᵧᵧ and Iₓᵧ=0. Finally Δ log p=−2 off the zeros. Integrating div(p∇log p) on the excised plane, the same boundary estimate gives tr I=2. It follows that **I=identity**. For a squeezed Gaussian with q=tanh r real its entries are 1−q,1+q, and the variation gives (log G)′=q/2, agreeing with G=√cosh r. A Fock polynomial supported on one residue class modulo k≥3 has a Husimi density invariant under a 2π/k rotation. Its Fisher matrix is already scalar by symmetry, so this test alone cannot exclude that class. Excluding strict violations in this normal form would transfer the non-strict bound back to all states. Uniqueness of equality at a general infinite-support limit would still require proof.

There is also a directly measurable necessary moment condition in this minimizing frame. Write X for the real coherent coordinates distributed with density p. For any unit real v, integration by parts gives E[(v·(X−EX))(v·∇log p)]=−1. Since the second factor has second moment one, Var(v·X)≥1. A noncoherent minimizing witness has strict inequality in every direction. Indeed equality would force v·∇log p=−v·(X−EX) wherever p>0. After rotation to v=(1,0), writing p proportional to exp(−|z|²/2)|P(z)| makes Re(P′/P) constant off the zeros. Holomorphicity then makes P′/P constant, so P is a single coherent exponential. Thus Cov(p)−I is positive definite for every noncoherent witness in this normal form.

## 5. Entire infinite-dimensional subspaces with separated excited photon numbers

**Theorem.** Let Λ be any subset of the positive integers, finite or infinite. If for distinct m,n in Λ

    |√(1+n/2) − √(1+m/2)| ≥ 9/2,

then every density matrix supported in the closed span of {|n⟩ : n∈Λ} satisfies L≤c G² with c<0.995034. All coherences in that space are allowed. For example Λ={2k²−2 : k=2,7,12,…} satisfies the condition. The result includes states with arbitrarily many occupied levels and no common cutoff. It also holds on any simultaneous displacement of the entire subspace. Public pair certificates through a finite photon number and the public diagonal theorem do not address arbitrary dense superpositions on these subspaces.

**A Wigner bound usable for every support.** Write aₙ=|cₙ|√Bₙ for a pure state with normalized Fock coefficients cₙ. Diagonal terms cost at most κaₙ² for n≥1, with κ=97/100 by the two parity bases n=1,2 in the same published moment estimate used in Section 1. For 1≤m<n the real cross term in L costs at most (4/π)|cₘ cₙ| Aₘₙ. The factor is the integral mean of twice the absolute cosine of harmonic n−m. In the variable v=4|α|², its radial norm is

    Aₘₙ = (1/2) ∫₀∞ |Fₘₙ(v)| dv,
    Fₘₙ = √(m!/n!) exp(−v/2) v^((n−m)/2) Lₘ^(n−m)(v).

This is the displaced-parity Fock matrix element, with the same normalization as the diagonal norm in Section 1. The associated Laguerre orthogonality gives ∫Fₘₙ²=1. In the orthonormal Laguerre basis at fixed index difference n−m, multiplication by v sends basis element m to its neighbors with coefficients −√((m+1)(n+1)), m+n+1 and −√(mn). Thus Fₘₙ² dv has mean μ=m+n+1 and variance σ²=mn+(m+1)(n+1). Cauchy–Schwarz with weight 1+(v−μ)²/σ² gives Aₘₙ²≤πσ/2, extending the inverse-weight integral to the entire real line. The Laguerre identities are classical. The exact moment checker also derives five triples by direct polynomial integration. [Laguerre orthogonality](https://dlmf.nist.gov/18.3) · [three-term recurrence](https://dlmf.nist.gov/18.9)

The recurrence Bₙ₊₂/Bₙ=(n+2)/(n+1), with B₀=1 and B₁=π/2, gives Bₙ≥√(n+1) by induction. Hence (4/π) Aₘₙ/√(BₘBₙ)≤(4/π)√(π/√2)<1.90<2κ. For a finite superposition with no vacuum component,

    L ≤ κ (Σ aₙ)².                                                  (5)

**Recovering the Husimi amplitude on disjoint shells.** Put X=|α|²/2. In the exponential radial measure, the angular mean of the modulus of the Bargmann polynomial dominates the modulus of *any one* of its angular coefficients, by Fourier coefficient extraction. The nth contribution, integrated without the angular cancellation, is aₙ, and its normalized radial density is Gamma(k,1), k=1+n/2. For a gamma variable, the moment generating function (1−t)^(−k) gives the Chernoff exponent k(y−1−log y) at X=ky, on the appropriate side of its mean. Since y−1−log y≥(√y−1)², the window |√X−√k|<9/4 contains at least p=1−2exp(−81/16) of its mass. A negative lower endpoint gives an empty lower tail. These windows have disjoint interiors under the spacing hypothesis. Extract the corresponding coefficient on each window and sum. This proves G≥pΣ aₙ. Combining with (5) gives c=κ/p²<0.995034, certified at 256 bits.

For infinite support, coefficient extraction on each finite-radius circle holds by locally uniform convergence of the entire Bargmann series. The same disjoint windows show G≥pΣ aₙ, even if the sum diverges. When G is finite, (5) and its termwise diagonal and cross bounds yield absolute L¹ convergence of the Wigner matrix-element series. Its limit is the Wigner function of the vector by Hilbert truncation and bounded displaced parity. The pure inequality passes to density operators by countable mixing with the same constant. This gives a uniform strict gap whenever G is finite.

**A less restrictive test for two excited levels.** Set

    hₘₙ = Γ(1+(m+n)/4) / √[Γ(1+m/2) Γ(1+n/2)].

This is the integral of the geometric mean of the two normalized gamma densities. With a=aₘ, b=aₙ, coefficient extraction gives G≥∫max(a pₘ,b pₙ)≥a+b−√(ab) hₘₙ. Refine the Wigner cross bound as follows. For both parities Bⱼ²/(j+1/2) decreases to π/2 by the recurrence and Stirling's formula. Indeed the denominator in its step ratio exceeds the numerator by 1/2 after clearing the factors (j+1)²(j+5/2). Hence Bⱼ≥√(π/2)√(j+1/2). The coefficient of ab in the Wigner bound is at most (4/π)[2+1/(2(m+1/2)(n+1/2))]^(1/4)<31/20 for distinct positive indices. Set γ=31/20. Then L≤κ(a²+b²)+γab.

If hₘₙ≤1/10, square the positive lower bound for G and drop its positive final term ab hₘₙ². For ab>0 the remaining gap divided by ab is at least (1−κ)v²−2hₘₙ v+2κ−γ, v=(a+b)/√(ab). This quadratic is everywhere positive since (1−κ)(2κ−γ)>1/100. The endpoints follow from the diagonal estimate. Thus **hₘₙ≤1/10 suffices for the complete two-level mixed subspace**. A simple sufficient index test is (n−m)²≥16(n+2)log 10 for n>m≥1. In fact (log Γ)″(x)=Σⱼ≥₀(x+j)⁻²≥1/x, by comparison with the integral on [0,∞). The midpoint Jensen gap on the interval from 1+m/2 to 1+n/2 is consequently at least (n−m)²/[16(n+2)]. Its negative is log hₘₙ. In particular any still-violating excited pair would have to be within this O(√n) band. The estimate leaves many nearby excited pairs open.

**An explicit neighborhood of every excited number state.** In any displaced Fock basis let aⱼ=√(Bⱼρⱼⱼ) for a density operator. If some j≥1 satisfies Σₙ≠ⱼ aₙ≤aⱼ/53, the inequality is strict, with unrestricted support, vacuum population and coherences. For mixed inputs use the Hilbert-space-valued coherent amplitude whose coefficient vectors are √ρ|n⟩. Its pointwise norm is the square root of the coherent expectation after including the Gaussian. Angular coefficient extraction and radial integration give G≥aⱼ. In the Wigner upper bound positivity gives |ρₘₙ|≤√(ρₘₘρₙₙ). Every excited cross coefficient is ≤31/20 by the two-index estimate just proved. The vacuum cross coefficient equals 4/π because A₀ₙ=√Bₙ. Each remaining diagonal coefficient is at most one. Set R=Σₙ≠ⱼ aₙ. The full norm therefore satisfies L≤κaⱼ²+(31/20)aⱼR+R²<aⱼ², since 97/100+31/(20·53)+1/53²<1. Finite R ensures absolute convergence of the Wigner series. The radius applies uniformly in j. In the same way the spaced excited-sector estimate permits adding vacuum when its shell also satisfies the spacing and a₀≤26Σₙ≥₁ aₙ: writing H=Σₙ≥₁ aₙ, one has G≥p(a₀+H), L≤a₀²+(4/π)a₀H+κH². The difference, divided by H², is a concave quadratic in a₀/H and is positive at 0 and 26. The pure vacuum is a separate equality case.

## 6. Why the single-harmonic proof does not extend by angular averaging alone

The inequality C≥0 in Section 1 fails for general angular polynomials. On the unit circle take f(z)=z−z²/3−z³/6+z⁴/3. The uniform mean of

    |1+f| − (1+|1+2 Re f|)/2

is strictly negative. A numerical search first located the sign. In the verifier, 8192 equally spaced angular values are enclosed in 256-bit complex balls. Since |df/dθ|≤7/2, the signed integrand is 7-Lipschitz, even at its modulus cusps. Adding 7π/8192 to its sample mean gives a certified upper bound below −0.00355274307491498. This obstruction is confined to a proposed intermediate inequality on one circle. The actual Wigner density includes the self term V_f and the conjecture integrates over every radius. No negative physical gap follows from this test. A promising next comparison must retain the diagonal and excited–excited Wigner terms wherever this angular minorant fails.

## 7. Arbitrary coherences in a fixed-width band at high photon number

**Theorem.** For every fixed nonnegative integer K, take all density matrices supported on |N⟩,…,|N+K⟩. Then

    lim_{N→∞} sup_ρ L(ρ)/G(ρ)² = 8 Γ(3/4)² / π^(5/2) = 0.68672506038881789….

In particular the inequality is strict throughout this subspace for all sufficiently large N, uniformly over arbitrary coherences. The proof gives no explicit starting value of N. The single-number-state limit already follows from Theorem 1(b) of Aptekarev and Tulyakov with α=β=0, p=1/2. Their scalar Laguerre norms also apply to each fixed-index-difference dyad individually. The step needed for the whole coherent band is the joint oscillatory phase and its dependence on the occupied coefficients. [Aptekarev–Tulyakov (2015)](https://doi.org/10.1070/RM2015v070n05ABEH004968) · [Original conjecture](https://arxiv.org/abs/2611.30969)

**Husimi limit.** Let a pure unit vector have coefficients c₀,…,c_K in the translated band. Put P(u)=Σⱼ cⱼ exp(iju), h=|P|, and write μ for normalized circular integration. In the radial formula for G/√B_N the base measure for X=|α|²/2 is Gamma(1+N/2,1). The jth multiplier relative to cⱼ is (2X)^(j/2) √(N!/(N+j)!). Its first and second moments tend to 1 by the gamma moment formula and Stirling's formula for each fixed j. Thus G/√B_N→μh, uniformly on the unit coefficient sphere by the triangle inequality. Since μh²=1 and max h≤√(K+1), the denominator μh stays bounded below by 1/√(K+1).

**Wigner limit.** Use the radial dyads from Section 5 with their Wigner sign (−1)^m restored. For fixed offsets i,j put m=N+min(i,j), d=|j−i|, A=m+(d+1)/2. Write v=(4N+2)cos²θ, 0<θ<π/2. On compact interior θ intervals the oscillatory Laguerre formula gives the signed radial dyad

    [2π N sinθ cosθ]^(−1/2) sin(Φ_N(θ)−(i+j)θ) + o(N^(−1/2)),
    Φ_N(θ)=(N+1/2)(sin(2θ)−2θ)+3π/4.

Indeed Szegő's (8.22.9) uses v=4A cos²θ_A, with phase A(sin(2θ_A)−2θ_A)+3π/4 and radial amplitude (π sinθ_A)^(−1/2) v^(−1/4) m^(−1/4)(1+o(1)) after orthonormalization. Differentiating that phase in A at fixed v gives −2θ_A. The shift of A from N+1/2 is (i+j)/2, and the second derivative is O(1/N) on compact interior intervals. The sign in Szegő's formula cancels the Wigner sign. Multiplying by the angular factors and summing i,j gives the imaginary part of exp(iΦ_N)P(u−θ)overline{P(u+θ)}, times the common amplitude. A simultaneous reversal of the angular coordinate gives the other usual Fock convention. [Szegő, *Orthogonal Polynomials*, Theorem 8.22.8(a), p. 200](https://people.math.osu.edu/nevai.1/SZEGO/szego%3Dszego1975%3Dops%3DOCR.pdf) · [NIST Laguerre asymptotics](https://dlmf.nist.gov/18.15#iv)

On a compact interior interval, the fast angle in the absolute imaginary part averages to 2/π times the modulus of P(u−θ)P(u+θ). One can approximate the continuous integrand uniformly by a trigonometric polynomial in its fast angle. Every nonconstant mode vanishes upon integration by the Riemann–Lebesgue lemma in the monotone variable sin(2θ)−2θ. This argument also applies along every convergent coefficient sequence, since P then converges uniformly. No differentiability of its argument at a zero is required.

For endpoint control set f_N(y)=√N Fₘ,ₘ₊d(Ny). Its squared integral is one. The contribution of strips of total length ε about y=0,4 to ∫|f_N| is at most √ε. For M>4 and integer k≥1, Cauchy–Schwarz gives

    limsup_N ∫_{M}^∞ |f_N(y)| dy ≤ √[M/(2k−1)] (4/M)^k.

In fact the limsup of the 2kth moment of f_N² is at most 4^(2k). Apply the Laguerre recurrence from Section 5 exactly 2k times to the initial basis vector. Within these finitely many steps the absolute coefficients of v/N tend to 1,2,1, so the returning paths have total absolute weight at most (1+2+1)^(2k) in the limit. Sending k→∞ and then shrinking the endpoint strips proves uniform integrability at both ends for the finite family of offsets. This also justifies integrating the compact-interval approximation for arbitrary convergent coefficient sequences.

With J(t)=μ[h(u)h(u+t)], the radial integration measure dv/2 and B_N∼√(πN/2) now give

    lim L/G² = (8/π²) ∫₀^(π/2) √(sinθ cosθ) J(2θ) dθ / (μh)².    (6)

**Optimization.** The Fourier coefficients of J are |ĥ(ℓ)|². They are summable by Parseval, and J is real and even. In the variable t=2θ the kernel is proportional to sin^(1/2)t on [0,π]. Its odd cosine moments vanish by reflection. Let I_k=∫₀^π sin^(1/2)t cos(2kt) dt. Integrating the derivative of sin^(3/2)t cos((2k−1)t) gives I_k/I_{k−1}=(2k−5/2)/(2k+1/2). Thus I_k<0 for every k≥1. Consequently the numerator integral in (6) is at most (μh)² ∫₀^(π/2) √(sinθ cosθ) dθ = (μh)² Γ(3/4)²/√π. The number state, with h identically one, attains this limiting bound. More precisely, a fixed coefficient vector attains it exactly when h(u)+h(u+π) is constant: this is equivalent to vanishing of every nonzero even Fourier coefficient of h. For K≥2, P(u)=exp(iu)(a+b cos u) with real a>|b|>0 also attains the asymptotic bound after normalization. Compactness of the unit sphere and the convergence along convergent coefficient sequences prove the asserted limit of the pure suprema. For each N the mixed supremum equals the pure supremum by the Wigner triangle inequality and Husimi integral Minkowski.

By diagonal selection there even exists some width K(N) tending to infinity for which the same conclusion holds. Choose N_j increasing so that the width-j upper bound holds to within 1/j for every N≥N_j, then use width j up to N_{j+1}−1. This provides no rate and makes no assertion for an arbitrary prescribed growing bandwidth.

For a numerical illustration only, the three coefficients (1,0.4+0.6i,−0.8+0.1i) give 0.67356 from quadrature of (6). Independent finite-grid evaluations at N=20,60,120 give 0.73914, 0.71430, 0.70265. Neither those values nor their monotonic ordering enter the proof.

**Arbitrary infinite tails around high bands.** The same proof gives an explicit tolerance for coherences extending to all photon numbers. Fix K, take N large enough that the band ratio is at most 7/10, and write aⱼ=√(Bⱼρⱼⱼ), M=max_{N≤j≤N+K}aⱼ>0, R=Σ_{j outside the band}aⱼ. A sufficient condition for strictness is

    R ≤ 5M / [40+31(K+1)].

In fact put g=G(ΠρΠ), where Π projects onto the band. For the Hilbert-valued coherent amplitude, pointwise subtraction of the tail gives G(ρ)≥g−R, and extracting a single Fourier coefficient gives g≥M. Section 5 bounds the sum of all Wigner cross terms between the band and its complement by (31/20)(K+1)gR. This uses positivity for the matrix entries and also covers the vacuum since 4/π<31/20. Terms entirely within the complement have combined norm at most R². Hence

    G(ρ)²−L(ρ) ≥ (3/10)g² − [2+(31/20)(K+1)]gR ≥ g²/20.

The tolerance does not require finite support or a bound on the maximum photon number outside the band. Only the onset N for the fixed bandwidth is non-explicit.

## 8. Five-level continuation

Keep the Round 3 coefficients pⱼ of the ordinary Bargmann polynomial (the normalized Fock coefficient is √j! pⱼ up to a common scale), and xⱼ=ρⱼⱼ/j!. In the constant-leading chart p₀=1, after previously covered regions it suffices to consider |p₃|≤1/8, |p₄|≤1/32. Part 5 uses rotation to fix p₂≥1/8 real, a half turn and conjugation to put p₁ in the first quadrant, and slices [1/8,1] into sixteen equal closed intervals. The unchanged Round 3 verifier regenerated its rigorous spatial tables and closed indices 15 down to 3. These cover p₂≥37/128. Among the 1,625,725 nodes there were 0 / 65,701 / 741,410 positive terminal boxes at the three grid resolutions and 5,758 exterior boxes. Every closed binary tree satisfied twice its total terminal count equals its node count plus one. The minimum printed positive lower bound exceeded 7.3892·10⁻⁹. The earlier local review already covered indices 15 through 6. The additional completed indices here are 5,4,3. [Earlier review and its separate part-6 certificates](REVIEW_codex_astra_r3b.md)

| Newly closed index | Nodes | Positive leaves by grid | Exterior leaves | Certified lower bound exceeds |
|---|---:|---:|---:|---:|
| 5 | 198,013 | 0 / 7,649 / 90,194 | 1,164 | 8.6796·10⁻⁹ |
| 4 | 481,895 | 0 / 19,292 / 220,069 | 1,587 | 2.4521·10⁻⁸ |
| 3 | 845,993 | 0 / 36,309 / 384,903 | 1,785 | 7.3892·10⁻⁹ |

Combining these results with the review's |p₁|≥7/8 and Round 3's complete positive-degree charts gives strictness for **every** density matrix on levels 0–4 satisfying

    max((8/7)²x₁, (128/37)²x₂, 64x₃, 1024x₄) ≥ x₀.

For a winning comparison take its diagonal Hermitian form and an ensemble on which its expectation has the same sign in each member (diagonal equalization of the trace-subtracted form as in Round 3). Each pure member has a positive-degree winner, or one of the four now-covered regions in the constant-leading chart. Thus the conclusion holds for arbitrary coherences. Summing the four strictly reversed comparisons gives the simpler sufficient condition ρ₀₀≤8192/16793, approximately 0.48782, up from the local review's 2048/4697. The boundary is included. When |p₂|≤1/8 the review's additional |p₁|≥19/32 condition still applies. The 20-minute traversal was interrupted on index 2 after its last progress report at 750,000 nodes, with 18 boxes pending then. Its stack had not closed. Indices 2,1,0 of part 5 remain open in this run, as do the unfinished part-6 slabs. No lower bound is inferred from the partial stack.

## Reproduction and remaining gaps

From this folder use the following commands. The first three scripts check rigorous constants, using 256-bit Arb enclosures and exact rational moments as appropriate. The fourth is a double-precision illustration of the limiting theorem. For a completed chart index I use the separate one-slice command below. The inherited chart verifier uses enclosed integration tables and conservative floating-point error allowances as documented in Round 3. Its printed lower margins report certified inequalities with a limited number of displayed digits.

```sh
py=python3
"$py" -B round4_fock.py
"$py" -B round4_local_cats.py
"$py" -B round4_spacing.py
"$py" -B round4_band_probe.py
"$py" -B round3_grid.py 0 --part 5 --slices 16 --only-slice "$I" --limit 5000000
```

The analytic proofs and the signs, normalization, endpoint estimates and optimization in the band limit were checked by a separate in-session reviewer. No external Astra service was used for Round 4. The results have no Lean formalization. The installed python-flint version is 0.9.0. Context7 returned its quota limit, so the needed Arb API was cross-checked against that version's official source. [python-flint 0.9.0 Arb implementation](https://github.com/flintlib/python-flint/blob/0.9.0/src/flint/types/arb.pyx)

**Next mathematical target.** For two excited levels, Section 5 eliminates gaps much larger than √N, and Section 7 eliminates each fixed gap at sufficiently high N. A potential sequence of violating pairs escaping to high photon number would therefore require unbounded gaps along a subsequence, at most O(√N). The next analytic step is a joint Laguerre estimate uniform for d=n−m in that range, retaining its relative phases and the displacement of its two Husimi gamma profiles. Separately, the small-coefficient five-level region and the intermediate two-coherent-state separations remain open. No strict violation of the physical inequality was found, and the unrestricted conjecture and its general equality case remain open.
