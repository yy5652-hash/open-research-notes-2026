# Target B, round 3

**PARTIAL RESULT.** The certified global infidelity interval remains `[0, 8.7508e-7]`. The upper endpoint rounds the value of the strict one-sided minimum outwards. This round excludes two entire special classes, gives quantitative restrictions near the minimum, and excludes all slopes over several small sets of opposite vertices. The generic ordinary and routed configurations remain open.

## Statement, target and literature

The normalized heralded map is defined on unitaries of positive success probability. Conjecture 2 asks for density under its dimension hypothesis. Infimum zero at B is equivalent to membership in the projective closure. Exact preparation additionally requires a positive-success witness. A positive global infidelity at B would refute density in this instance. The complete statement, optical convention, basis and archived original source are in `STATEMENT.md` and `src/main_v3.tex`. I checked the original, the existing novelty review, and searched for the original identifier and follow-up work on density and heralded preparation. I found no resolution of this instance. Parellada derives a Riemannian gradient for numerical optimization and cites the conjecture as a potential application. [Original paper](https://arxiv.org/abs/2606.19470), [related preprint](https://arxiv.org/abs/2609.07890).

The main reading is the exact decimal data in `candidate_targets.json`. Bounds use its actual squared norm. The alternate nearest-binary64 reading can be selected with `CODEX_B_STORAGE=binary64`. Round 1 certified a limiting infidelity of 8.75079855518005043109706932466883411492809765137223e-7 on the decimal reading. Round 2 excluded coincident sides and the zero-common-herald sheet at B. All claims below specify their domain.

## A global bound for the projectively real cubics

In the normalized three-photon Fock basis the cubic is F(x)=Σ Bₙ xⁿ/√(n!). Identify it with a symmetric tensor t, with entries tᵢⱼₖ=Bₙ√(n!)/6 for occupation n. A *projectively real* cubic is one that becomes real after a complex invertible linear coordinate change and a common nonzero scalar. For every ray in the closure of this class the infidelity to B is greater than 1.52587e-5.

Here is a polynomial and interval proof. Form S by contracting four copies of t with four alternating tensors, each meeting the three copies other than its opposite copy. The slot convention and all integer coefficients are generated in `codex3_real_modulus.py`. Let H(t) be the tensor of the cubic 6 det(Σₖ tᵢⱼₖ xₖ), and set T(t)=DS(t)[H(t)]. For F(Cx), S acquires the factor det(C)⁴. The Hessian covariance adds a factor det(C)² to H in addition to the coordinate change, so T acquires det(C)⁶. Their degrees in F are respectively four and six. Thus R=S³/T² is invariant under both transformations wherever defined. The polynomial Im(S³ conjugate(T)²) vanishes throughout the closure of the projectively real locus. This argument requires only the determinant transformation law. The expanded S,T have 25 and 103 monomials. A Weierstrass calibration and an independent cubic-root cross-ratio computation of j(B) give matching nonreal enclosures, with imaginary part near −14687.3238117472. [T. Fisher, The Hessian of a genus one curve](https://arxiv.org/abs/math/0610403).

Take r=1/256 in the complex Euclidean norm of the ten Fock coordinates. For g=S,T, the code computes the center gradient and a Frobenius upper bound H_g on the Hessian throughout the ball by interval evaluation of every monomial. Along a real line segment in the complex ball, Taylor's formula gives a modulus floor L_g=|g(B)|−r‖∇g(B)‖−r²H_g/2. Both floors are positive. A bound for the Hessian of log g is H_g/L_g+((‖∇g(B)‖+r H_g)/L_g)². Applying this to 3 log S−2 log T, using the *combined* first derivative, bounds the argument variation by 0.074755083 radians. Initially |arg R|>0.08758454 and the entire range stays below π in absolute value. The closed ball therefore misses the real locus and its closure. The nearest complex multiple of any nonzero output at infidelity ε has distance ‖B‖√ε from B. This proves a floor of r²/‖B‖², which is 1.52587890625000000263355725223036022791874350001348604e-5 on the decimal reading (rounding radius below 4.4e-59).

**All singular outputs obey this stronger floor.** For an irreducible singular cubic, move the singularity to (0,0,1) so the equation is zQ₂(x,y)+C₃(x,y). With distinct tangent lines put Q₂=xy and shift z to remove the two mixed cubic terms. Both pure cubes have nonzero coefficients by irreducibility, so diagonal scaling gives xyz+x³+y³. With a double tangent take Q₂=x². Modulo x² times a linear form the cubic part is cxy²+dy³, with d≠0. Shifting y by a multiple of x eliminates xy², shifting z absorbs all multiples of x², and scaling gives x²z+y³. A zero quadratic part gives three lines. The reducible cases have real forms as described below. Thus every singular ternary cubic over the complex numbers belongs to the projectively real class. The bound above improves the round-1 floor 6.78168e-6 for the entire singular locus.

**Optical consequence.** Write occupied rows as (Lᵢ,cᵢ,vᵢ), with occupied herald in column four. If the unused fifth input row has U₅₄=0, column orthogonality gives Σᵢ conjugate(cᵢ)Lᵢ=0. If all cᵢ≠0 and the data rows have rank three, three independent mᵢ=Lᵢ/cᵢ form a coordinate basis. The fourth is a real combination since Σ|cᵢ|²mᵢ=0. The output is proportional to e₃(m₁,m₂,m₃,m₄), hence is projectively real. If exactly one cᵢ vanishes the cubic has a line factor, and with more vanishing herald entries it still has a line factor or vanishes (use the undivided herald polynomial). A ternary cubic with a line factor is projectively real: a smooth conic can be sent to the standard real conic, and its automorphism group acts transitively on ordered pairs of distinct points and on single points, covering secant and tangent lines. For a split conic any arrangement of at most three lines has a real projective normal form. Rank at most two gives a binary cubic, likewise equivalent to a product of real lines. This proves the bound for the whole U₅₄=0 class and its nonzero projective limits. A real Gram matrix of the mᵢ also suffices, as expressing the fourth row in an independent triple then uses real coefficients.

More generally, for a rank-three data matrix with all four cᵢ nonzero, a left relation of the four mᵢ has coefficients proportional to λᵢ=cᵢ conjugate(cᵢv₅−vᵢc₅), where v is the vacuum column. Indeed the alternating maximal minors of the four data rows give their unique relation. The complementary-minor identity for a unitary expresses each such minor as its common determinant times the conjugate of the two-column minor in rows i,5. Passing to mᵢ multiplies the relation coefficients by cᵢ. Any λ that is real up to a common phase therefore satisfies the same global floor. This criterion uses only the last two columns and includes U₅₄=0.

There is a quantitative extension to every physical unitary. Let a=|U₅₄|, P be its success probability, ε its infidelity, and δ=r²/‖B‖². Then

    √δ ≤ √ε + √(2(1−√(1−a²)))/√P,       P>0.

Rotate the fifth input row against the normalized linear combination of the other four that carries their fourth-column component. An angle θ=arcsin(a) zeros U₅₄. Relative phases can be absorbed in that two-mode rotation. In the initial Fock state the fifth input is empty, and the expected number N in the selected superposition of the four occupied input modes is one (its one-particle density matrix is the identity on these four modes). The overlap with the rotated input state is E[(cos θ)ᴺ], obtained by projecting the empty mode back onto vacuum for each fixed N. Since 1−cᴺ≤N(1−c) for 0≤c≤1, the norm change of the complete state is at most √(2(1−cos θ)). Unitary propagation and herald projection are contractions. If A is the original projected Fock vector and A' the rotated one, project B/‖B‖ onto the line of A. Its coefficient has modulus at most 1/√P. The triangle inequality and the distance of B/‖B‖ from the real cone yield the displayed inequality, also if A'=0. At a=1 the combination can be chosen arbitrarily. In particular, for ε≤8.7508e-7 one needs a>0.00297√P (squaring and inverting the displayed monotone function). This estimate weakens as P tends to zero.

## Direct dual bound near the numerical minimizer

Fix two visible rows (Lᵢ,cᵢ),(Lⱼ,cⱼ) in the local row gauge used in round 1. Put P=Lᵢ×Lⱼ, M=cᵢLⱼ+cⱼLᵢ and W=M×conjugate(P). Every completion cubic obeys F(P)=∂_W F(P)=0. At P the only first-derivative contribution is a multiple of M(W). The two Fock evaluation covectors are orthogonal since W·conjugate(P)=0, and their squared norms are ‖P‖⁶/6 and ‖P‖⁴‖W‖²/2. Orthogonal projection onto these two normals gives the exact dual sum-of-squares lower bound

    [6|B(P)|²/‖P‖⁶ + 2|∂_W B(P)|²/(‖P‖⁴‖W‖²)] / ‖B‖².

Take the two indicated rows from the dyadic routed center in `CODEX_ROUND.md` and vary each real and imaginary entry independently by at most 2⁻²⁰. Vary the two remaining rows arbitrarily. Conservative infidelity floors obtained with outward rounding are

| Rows | 1,2 | 1,3 | 1,4 | 2,3 | 2,4 | 3,4 |
|---|---:|---:|---:|---:|---:|---:|
| Floor | 1.12784e-8 | 3.87444e-7 | 5.0780e-8 | 5.37486e-7 | 2.36009e-7 | 6.74360e-7 |

These are six separate sufficient conditions. They also apply to limiting lifts in the indicated row boxes by continuity. As a second check, the script evaluates all ten symmetric basis completions with independently coded permanents and checks both annihilators and their Gram matrix.

There is also a statement independent of row gauges and of both herald entries. For a normalized projective vertex direction P let η²=6|B(P)|²/(‖B‖²‖P‖⁶). The normalized cubic evaluation vector is the third symmetric tensor power of the unit direction (up to conjugation). Its squared overlap with the analogous vector at V is cos⁶ d(P,V), where d is Fubini–Study distance. If B(V)=0, orthogonal projection gives cos⁶ d(P,V)≤1−η². For rows 12,13,14,23,24,34 respectively, every zero V of B therefore has sin d(Pᵢⱼ,V) greater than 0.0000614457, 0.000152633, 0.0000904107, 0.000289473, 0.0000943020, 0.000504226. Here Pᵢⱼ denotes the exact dyadic center vertex. Each exclusion uses only the span of the two data rows.

## Noncollision inverse in the opposite-vertex chart

Use the round-2 elliptic model of the smooth target, with the three nonidentity two-torsion translations. An opposite pair is P,Q=P+T₂. In one ordinary chart set D=P×Q, A=polar(F,P,P), B'=polar(F,Q,Q), each normalized by a nonzero pivot, and write the four side rows as D+(p±H)A and D+(q±J)B'. The round-2 polarization identities give 2(cₐp+cᵦq)=m_D, H²=p²−m_A/cₐ, J²=q²−m_B/cᵦ, and heralds cᵢ=(−cᵦ/(2H),cᵦ/(2H),−cₐ/(2J),cₐ/(2J)). With mᵢ=Lᵢ/cᵢ and hᵢⱼ=〈mᵢ,mⱼ〉, ordinary feasibility requires hᵢⱼ+s=−αᵢ conjugate(αⱼ) for i≠j with s>0. The inner product is linear in its first argument. A routed limit has hᵢⱼ=−s on the three surviving rows. All three complementary off-diagonal minors of h+s therefore vanish in either case. In the routed case each corresponding 2×2 matrix contains a zero row or column. All triangle products are real and nonpositive.

**Every perpendicular opposite pair is excluded.** For the partition 12|34 the face is a+s b=0, where a is the cross determinant of h and b=h₁₃+h₂₄−h₁₄−h₂₃. At P⊥Q, the cross-product identity gives a=0. For s>0 this forces 〈D+pA,D+qB'〉=0. The Gram matrix between (D,A) and (D,B') has determinant zero, and d=‖D‖²>0. Thus this inner product factors as (d+p〈A,D〉)(d+conjugate(q)〈D,B'〉)/d. The two factors give at most two unordered slope pairs for each oriented vertex pair. The 18 isolated intersection points per torsion type exhaust the complexified perpendicular locus by the round-2 intersection count; 6,2,6 respectively survive the conjugacy filter. All pivots required here are separated from zero on these boxes. For 12,4,12 slope candidates the script tests the eliminant a₁b₂−a₂b₁ of two faces, retaining the strongest obstruction. Its conservative normalized modulus floors by type are 0.00086850, 0.00359166 and 0.18783684 after a harmless common row scaling. It independently compares ten evaluations of the reconstructed cubic against B. Both decimal and binary64 runs exclude the whole subcase. In particular two equal vacuum entries αᵢ in the common-herald gauge make the corresponding two rows of the cross matrix −s−αᵢ conjugate(αⱼ) identical. Its determinant vanishes, which forces perpendicular opposite vertices. Round 2 covered the routed perpendicular exception.

**Whole slope fibres away from perpendicularity.** Rescale all cubic coefficients so cₐ=1. Put U=D+pA, V=D+qB', G=〈U,V〉 and K=〈D×A,D×B'〉. Expanding the 12|34 face using the alternating signs of the four heralds gives

    cᵦ G s = −4 H² conjugate(J)² K.

For K≠0 and a noncollision candidate this requires G≠0 and real nonpositive H² conjugate(J)² K conjugate(cᵦ G). Eliminate s using its required absolute value. Define v=(−cᵦJ,cᵦJ,−H,H). The edge matrix with entries |cᵦG|〈Lᵢ,Lⱼ〉+|K|vᵢ conjugate(vⱼ) is a positive multiple of 〈Lᵢ,Lⱼ〉+s cᵢ conjugate(cⱼ). It must pass every complementary minor and every triangle test. The Pfaffian of Im(h) must also vanish: in the ordinary case it is the alternating area matrix of the real and imaginary parts of a single vacuum column. In the routed case the surviving triple contributes three zero entries, forcing the same Pfaffian to vanish. The verifier evaluates it after a real pair-sum and pair-difference change of basis. All conditions survive swapping the square-root signs, which merely permutes rows.

A second test avoids both slope square-root choices and greatly reduces subdivision. Here are its formulas in the inner chart. For X₀=−2H²A/cᵦ, X₁=−2HU/cᵦ and Y₀=−2J²B', Y₁=−2JV, the two pairs are the half-sums and half-differences of the m rows. The same real transformation sends the vacuum entries to β₀,β₁ and γ₀,γ₁. The diagonal matrix of squared row norms becomes two real symmetric 2×2 blocks with equal diagonal entries in each block. Its off-block entries give β₀/β₁=H〈A,V〉/G and γ₀/γ₁=J〈B',U〉/conjugate(G). Put X=|β₁|²|cᵦ|²/(4|H|²), Y=|γ₁|²/(4|J|²). The diff-diff equation gives XY=|G|². If G≠0 both are positive. Write g=|G|, h=|H²|, j=|J²|, c=|cᵦ|, k=|K|. Equality of diagonal entries gives

    D₁ = h|〈A,V〉|²−g²,                 N₁ = (‖U‖²−h‖A‖²)g−jck,
    D₂ = j|〈B',U〉|²−g²,                N₂ = (‖V‖²−j‖B'‖²)g−hk/c,
    XD₁ = gN₁,                         YD₂ = gN₂.

Thus N₁N₂=D₁D₂ and NᵢDᵢ≥0, including zero-denominator cases by the undivided equations. Where D₁≠0, reality of the first within-pair off-diagonal entry requires H²(〈A,U〉+X〈A,V〉/G)² to be real and nonnegative. The second pair has the analogous identity with J, B', V, U, Y and conjugate(G). These tests also apply to routed limits: round 2 constructs physical approximants with convergent normalized rows; the cleared equalities and weak signs pass to the limit, and any division used on a particular box has a nonzero limiting denominator. Changing the target along this approximating sequence is allowed since the necessary identities are independent of the target. In the reciprocal chart use U=tD+pA, V=tD+qB' with p=1 and include |t|² in the two terms involving k. This follows by multiplying every common-herald-gauge row by t². At t=0 the verifier uses the continuous chart extensions as necessary tests for nearby noncollision solutions.

Square boxes in p and 1/p of component half-width 1 cover the slope sphere. The verifier rationalizes the small slope via (p+H)(p−H)=m_A. A change of chart that cannot divide safely returns unresolved. A box is discarded only when a necessary equality misses zero or a sign is wrong. A routed positive control and an ordinary positive control survive in both charts. For the x enclosures, the final runs expand the unnormalized forms and coefficient numerators exactly as polynomials in x,y modulo the elliptic equation. The verified order-16 Taylor model from round 2 bounds the square-root error and polynomial tails before division. Fixed nonzero scalings of the three line forms are allowed. Each x half-width below applies to both real components; every listed slope cover finished with zero unresolved boxes.

| Center of x | Half-width | Torsion type | Sheets | Maximum subdivision depths in (p, 1/p) for + then − |
|---|---:|---|---|---|
| 5/16 + 7i/32 | 2⁻²² | 0 | both | (6,12), (6,11) |
| same | 2⁻²² | 1 | both | (8,11), (7,11) |
| same | 2⁻²² | 2 | both | (8,9), (11,8) |
| 0.04468630332041457 − 0.08225366158737263i (binary64 center) | 2⁻²² | 0 | both | (9,9), (5,11) |
| projections of all six round-1 boundary vertices | 2⁻²⁶ | all three | both | 72 slope charts, maximum depth 15 |

The signed x center encloses the first interval-certified signed inverse below. For the last row, take Pᵢⱼ=Lᵢ×Lⱼ from the certified round-1 boundary box and take the ratio of its first and third coordinates in each of the three target elliptic models. The script computes these intervals, takes their specified midpoints, and verifies containment in the covered squares. The projections use the true boundary vertex enclosure, without assuming the boundary output equals B. For any target vertex in any of the listed squares the exclusion is uniform over every slope and both sheets. These squares still cover a small portion of the base curve. A trial at the first center with width 2⁻¹⁷ retained an unresolved slope box. No exclusion at that width is claimed.

## Signed inverses near numerical candidates

For a complementary face with nonzero linear coefficient solve s=(h₁₄h₂₃−h₁₃h₂₄)/(h₁₃+h₂₄−h₁₄−h₂₃). Set kᵢⱼ=hᵢⱼ+Re(s), u=−conjugate(k₁₂)k₁₃/k₂₃. The four real equations are Im(s)=Im(u)=0 and the real and imaginary parts of Re(u)k₃₄+conjugate(k₁₃)k₁₄=0. In this chart k₂₃≠0 and u≠0. At a root these equations give a signed rank-one off-diagonal completion: choose α₁=√|u| and αⱼ=−sign(u)conjugate(k₁ⱼ)/α₁. The first face recovers the remaining edge. A physical completion requires s>0 and u>0. Chart singularities are never excluded by this test alone.

The table below gives starting approximations (torsion type, sqrt sheet, Re x, Im x, Re p, Im p). The verifier reconstructs the elliptic chart at 512 bits, isolates its flex and three roots, refines each seed, and checks a strict real Krawczyk inclusion and contraction on a box of component radius 1e-72. It checks all six reconstructed Gram edges and all ten permanent amplitudes at the certified enclosure. The multiple chart representatives of the round-1 signed fit do not count distinct physical solutions.

<!-- ordinary inverse seeds -->
~~~
0 -1 0.04468630332041457 -0.08225366158737263 -0.5367074517819829 0.6922070129258009
0 -1 -0.540271824742895 0.7769037585593705 1.785345910426255 1.681573249890758
0 1 0.1298098096211256 0.08995296985296163 0.1027043659940768 -0.1407115483823776
0 1 -1.117829133257702 0.568673409760219 0.9818597446994302 0.1852367520188509
0 -1 0.09521729742331611 0.1864012426764738 -4.703422887961246 5.331098351703378
0 1 -0.7499239998430959 -1.9786075731637511 -0.15996850349264427 -0.43663241716946105
0 1 -0.2803585511080006 -0.8534017554792608 -0.369569728485878 -1.172215829150635
1 1 -0.6529646843930185 0.007856295123232623 -0.2338530370509064 -0.2792184625125868
0 -1 0.09646429675227473 -0.1982822949495755 0.133717839580579 0.8130944071123013
0 1 -0.2184148368844607 2.224955377162142 -0.5266729542466765 -0.01759554531150696
~~~

The ten boxes above have signatures (s,u) respectively (+,−) for the first six and (−,+), (−,−), (−,+), (+,−) for the last four. The Krawczyk contraction factor is below 2.32e-58 in every box on the decimal reading. For example the seventh has s=−65.829429977476860235854530664205303715370593560830266 and u=1088.0726129406590002460938939717005105715675001658429, with rounding radii below 1.3e-52. Its herald sign rejects it independently of the vacuum signature that rejected the nearby round-1 solution. These are certificates about specified inverse coordinates. No global count follows.

## A column test with bounded nonnegative weights

For an ordinary candidate with c₅=U₅₄≠0 choose row phases so the four physical data rows are √tᵢ mᵢ and their herald entries are k√tᵢ with k>0. Write z for the fifth data row and choose the fifth row phase so c₅>0. Column orthogonality forces z=−(k/c₅)v, v=Σtᵢ mᵢ. Hence a necessary identity in the physical data metric is

    I₃ = Σ tᵢ mᵢ* mᵢ + τ v* v,      τ=k²/|c₅|²>0.

It is sufficient for strictly positive tᵢ: set k²=1/(Σtᵢ+1/τ), c₅=k/√τ and z=−√τ v. The three data columns and the herald column are then orthonormal, and a fifth column completes a unitary. The cubic is a nonzero multiple of e₃(m) whenever the chart represents B. If exactly one tᵢ=0 this reconstructs the corresponding routed limit whenever the other weights are positive: the three surviving visible rows are orthonormal in four modes, and round 2 supplies the limiting lift for the fourth direction. At c₅=0, data–herald column orthogonality forces v=0, also for a finite positive-scale routed limit by continuity after fixing the limiting gauge. For any nonnegative weights not all zero, v=0 gives a nonzero real relation among the four mᵢ. Either the rows have rank at most two or solving the relation for a row with nonzero coefficient expresses it as a real combination of the other three. In either case the cubic is projectively real or zero. This excludes v=0 at B on both sheets.

More quantitatively, for each j with tⱼ>0, form new rows by subtracting v/tⱼ from mⱼ alone. Their weighted sum is zero, so their cubic F′ is projectively real or zero. Multilinearity gives F−F′=(v/tⱼ)e₂(mᵢ : i≠j) as a product of forms for F=e₃(m). Multiplication by a linear form v on the degree-two Fock space has norm √3‖v‖, as seen by rotating v to the first coordinate and acting on normalized monomials. The real-cone separation δ proved above gives dist(F,real cone)≥√δ‖F‖ for F proportional to B. Consequently

    √3 ‖v‖ ‖e₂(mᵢ : i≠j)‖ ≥ √δ tⱼ ‖e₃(m)‖.

The norms of the two polynomials are their respective degree-two and degree-three Fock norms. This estimate is valid for arbitrary nonnegative weights, including a vanishing routed weight. It requires no division by the possibly small quadratic norm.

For v≠0 set aᵢ=tᵢ‖mᵢ‖² and b=τ‖v‖². Each lies in [0,1] because its rank-one term is bounded by I. Their sum is three. The fifth row of the four orthonormal columns has squared norm b+c₅²≤1, so 0<b<1. Hence 2<Σaᵢ<3. Recover the tᵢ from aᵢ and set τ=(3−Σaᵢ)/‖v‖². This yields a compact box for the four extra weights and a traceless Hermitian residual (eight independent real equations). The numerical column solver uses positive simplex proportions and a total in (2,3). Its search interval and finite iterations give no exhaustive boundary claim.

## Discovery runs and replay

The four-real-equation Newton search used 288 starts including lifts near the boundary fit and signed inverse. A second search deforming the physical data metric used 108 starts, followed by 420 more with another random seed. For each initial rank-three matrix M of four common-herald-gauge rows, choose q≠0 in ker M*, set dᵢ=‖mᵢ‖², s₀=1/(4Σdᵢ⁻¹) and A=diag(d)−s₀11*. Then H=A−(Aq)(Aq)*/(q*Aq) is positive semidefinite of rank three with kernel q. Thus H=MG₀M* for a positive definite 3×3 data metric, and the off-diagonal equations are physically signed at that metric. The search numerically corrects along (1−t)G₀+tI. At identity the two runs produced, by torsion type, 1,3,0 and 6,4,0 numerical endpoints. Some approached degeneracy and failed interval certification. Only the ten boxes explicitly listed above count as certified.

### Real linear vacuum test and small-residual candidates

Set A=Im(h). In the ordinary case rank(A)≤2. Rank zero would make the Gram matrix real, already excluded at B by the cubic invariant. For rank two choose p,q with d=Aₚq≠0. Set xᵢ=Aᵢq/d, yᵢ=Aₚᵢ/d. Then Aᵢⱼ=d(xᵢyⱼ−yᵢxⱼ). The necessary and sufficient ordinary physical test is a real system with only four auxiliary unknowns U,V,W,s:

    xᵢxⱼ U + (xᵢyⱼ+yᵢxⱼ)V + yᵢyⱼ W + s = −Re hᵢⱼ    (i<j),
    UW−V²=d²,                U>0, s>0.

Indeed αₚ=√U and αq=(V+i d)/√U give αᵢ=xᵢαₚ+yᵢαq; they satisfy −Im(αᵢ conjugate(αⱼ))=Aᵢⱼ and the linear equations reproduce the real edges. Conversely a physical vacuum gives precisely this positive Gram matrix. After row normalization and unitary completion the common-herald rows reproduce the given cubic ray. At full coefficient rank four solve four linear equations. Four real conditions remain when testing a generic frame: the two unused linear equations, the determinant equation and the Pfaffian equation for rank(A)≤2. At a rank drop one must test the entire affine solution set against the determinant and signs. The interval verifier independently recovers both signs of the ten roots above by this real linear test. No nonzero vacuum-entry assumption enters the characterization.

The following seven floating centers had small real-plane residuals in the native search. The columns give the torsion type, sheet, Re x, Im x, Re p, Im p.

<!-- small plane residuals -->
~~~
0 -1 0.8562119754336073 -0.187159629881511 9.947713024612703 239.1824000163618
1 1 -0.7007383829260496 -2.320423089125325 -337.6089574503224 230.587051176738
1 -1 -0.1554859654498698 1.399625270109455 -23.33471536824888 -58.77654399207971
2 1 0.5702732586639389 0.1190720549993186 202.8348265476633 -165.4398932375785
2 1 1.383285338462316 -2.497602183452848 85.84953325388436 -161.2262466295517
2 1 1.362628033870253 -2.495271735546393 -132.8268277416064 -61.80962969223718
2 1 1.383619820511899 -2.497815962183058 74.21784477478555 -139.4911230948372
~~~

The three native searches used distinct residuals. The edge equations used 12,000 and 24,000 starts and the column equations used 9,000. Neither produced a squared numerical residual below 1e-12. Of 13,500 real-plane starts, seven crossed that threshold (one, two, four by torsion type). The least squared residual was 1.9751e-15. These are residuals of scaled auxiliary equations, **not infidelities**. A further Newton/Krawczyk pass on the 36 best separated centers from the 24,000-start edge run, 36 from the column run and 43 including the seven from the plane run certified no physical inverse. The column shortlist recovered a negative-vacuum-signature solution already present above. An independent positive five-mode Fourier control passes all three native residuals and gives the expected s=1.

All seven small-residual candidates are rigorously excluded. Direct interval tests reject both sheets on boxes with x component radius 2⁻ᵏ and p component radius 2⁻ᵏ(1+|p₀|); k was 26,28,29,33,32,32,32 respectively. The final Taylor replay additionally covers the **entire slope sphere** at x component half-width 2⁻²⁹ around each listed center, both sheets. All 28 slope charts finished with maximum depth 17. These seven covers, the 18 boundary projections, the three torsion types at the rational center and the one signed-anchor cover give 116 slope charts over 29 base boxes. Every cover completed for both input conventions. Thus the small residuals do not indicate a physical zero at, or over these neighborhoods of, the seven vertex coordinates.

### Replay

From the target folder, the following commands use the project Python and one compute process at a time. All long commands have a local timeout. The checks use python-flint 0.9.0 for Arb/Acb enclosures. The discovery code uses SciPy 1.18.1 and the system C++ compiler. [python-flint Arb API](https://python-flint.readthedocs.io/en/latest/arb.html), [SciPy optimization documentation at the installed tag](https://github.com/scipy/scipy/blob/v1.18.1/doc/source/tutorial/optimize.rst).

~~~sh
set -e
set -o pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
py=python3
for mode in decimal binary64; do
  export CODEX_B_STORAGE=$mode
  for f in codex3_real_modulus.py codex3_pair_gap.py codex3_perpendicular.py codex3_inverse.py; do
    timeout 100 "$py" -B "$f"
  done
  timeout 120 "$py" -B codex3_fibres.py --taylor --width-power 22
  timeout 120 "$py" -B codex3_fibres.py --type 0 --x .04468630332041457 -.08225366158737263 --taylor --width-power 22
  timeout 180 "$py" -B codex3_fibres.py --boundary --taylor --width-power 26
  timeout 120 "$py" -B codex3_fibres.py --candidates
  timeout 120 "$py" -B codex3_fibres.py --candidate-fibres --taylor --width-power 29
done
export CODEX_B_STORAGE=decimal
~~~

The exploratory runs are separate from the interval certificates. The native driver's fourth argument chooses its residual; the default uses the edge equations.

~~~sh
timeout 240 "$py" -B codex3_inverse.py --search
timeout 240 "$py" -B codex3_inverse.py --metrics
timeout 420 "$py" -B codex3_inverse.py --metrics --metric-starts 140 --metric-seed 329135
exe=$(mktemp .codex3-run.XXXXXX)
trap 'rm -f "$exe"' EXIT
clang++ -Wall -O3 -std=c++17 codex3_physical.cpp -o "$exe"
for spec in '4000 263191 edges' '8000 547931 edges' '3000 47063 columns' '4500 39802 plane'; do
  read -r n seed method <<< "$spec"
  "$py" -B codex3_inverse.py --native-data | timeout 320 "./$exe" "$n" "$seed" "$method" | timeout 350 "$py" -B codex3_inverse.py --shortlist
done
~~~

**Remaining global gate.** For an ordinary solution the real-plane linear constraints, Pfaffian and determinant need a certified exhaustive test over the three two-complex-dimensional inverse components, retaining rank-deficient linear systems. For positive-scale routed limits the three surviving edges must equal −s; those occur even when the ordinary finite vacuum variables escape to infinity. The bounded column weights give a second route to handle this boundary, with changes of chart where the weighted mean tends to zero. The finite exclusions transfer to opposite vertices by the involution Q=P+T₂, but they leave most of each elliptic curve uncovered. The local positive floor does not decide the sign of the global infimum.
