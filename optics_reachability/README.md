# Partial reachability certificates for three photons in five-mode heralded linear optics

Yi Yu (New York University)

## Abstract

We study Conjecture 2 of Francalanci et al. for four single photons in five modes, heralding one photon and vacuum.  
An exact rational Jacobian calculation confirms the previously reported maximal generic rank of 19.  
For an explicit smooth target $B$, we certify a positive-success circuit with infidelity below $8.7508\times10^{-7}$ and a one-sided local minimum on a routed boundary chart.  
A Fock-metric certificate separates $B$ from the closed projectively real locus, including all singular cubics, by infidelity greater than $1.52587\times10^{-5}$.  
We exclude coincident sides and zero common herald scale at $B$, and give algebraic tests and finite interval exclusions for the remaining quadrilateral configurations.  
The ordinary and positive-scale routed cases still leave parts of the closure unresolved. The certified global infidelity interval is $[0,8.7508\times10^{-7}]$.

## Problem and target

Francalanci, Spagnolo, Sigalotti, Mamon, Chabaud and Sciarrino formulate the following implication in Conjecture 2 of *Local controllability of heralded quantum linear optics*, arXiv:2606.19470v1. Let $\mathbf s'$ be an input Fock occupation of $n'$ photons in $m'$ modes. Let $\mathbf h$ be the postselected occupation of $r$ photons in $k$ measured modes, leaving $n=n'-r$ photons in $m=m'-k$ data modes. Write $D=\binom{m+n-1}{n}$, $\Phi(U)=(I_D\otimes\langle\mathbf h|)\Gamma_{n'}(U)|\mathbf s'\rangle$, and $P(U)=\|\Phi(U)\|^2$, where $\Gamma_{n'}$ is the passive interferometer action on the $n'$-photon sector. On $X=\{U\in U(m'):P(U)>0\}$, let $\tilde\psi(U)\in S^{2D-1}$ be the real and imaginary coordinates of $\Phi(U)/\sqrt{P(U)}$. The conjecture is

$$
\operatorname{rank}_{\mathbb R}D\tilde\psi(U)=2D-1\quad\text{for almost all }U\in X
\quad\Longrightarrow\quad
\overline{\tilde\psi(X)}=S^{2D-1}.
$$

The source also asks about the stronger equality $\tilde\psi(X)=S^{2D-1}$. We study its Table I instance $\mathbf s'=(1,1,1,1,0)$, with data modes 1–3 and herald occupation $(1,0)$ in modes 4–5. Here $D=10$, so the rank premise is 19. A phase on any occupied input row supplies any common output phase. Thus sphere density is equivalent to density of the output rays. [Original statement and Table I](https://arxiv.org/html/2606.19470v1) · [Local statement record](STATEMENT.md)

With input rows and output columns, let $L_i(x)=\sum_{j=1}^3U_{ij}x_j$ and $c_i=U_{i4}$ for $i=1,\ldots,4$. Extracting one creation operator in mode 4 and zero in mode 5 gives $F_U=\sum_i c_i\prod_{j\ne i}L_j$. Its normalized-basis Fock coefficients before herald normalization are $\sqrt{\nu!}[x^\nu]F_U$, with $\nu!=\prod_j \nu_j!$. For a nonzero output vector $A$, write $\epsilon(A,B)=1-|A^* B|^2/(\|A\|^2\|B\|^2)$. The infimum over $U$ with $P(U)>0$ is zero exactly when $[B]$ is in the projective closure.

The target cubic is $F_B=\sum_\nu B_\nu x^\nu/\sqrt{\nu!}$. The table gives exact decimal rationals. The alternate convention rounds each component once to nearest binary64, then treats it as exact. Certificates below use the actual norm in each convention. The same data are in [candidate_targets.json](candidate_targets.json).

| $\nu$ | $\Re B_\nu$ | $\Im B_\nu$ |
|:--:|--:|--:|
| 300 | 0.0556377256600167 | −0.01853249313342014 |
| 210 | 0.2916135548399954 | 0.06309295358412512 |
| 201 | −0.01854763714822512 | −0.02616514670317503 |
| 120 | 0.25673536491732163 | 0.39254884727408296 |
| 111 | 0.34117775215095675 | 0.24169002874392997 |
| 102 | 0.15051028902253558 | −0.23168512116367854 |
| 030 | −0.3731523376511926 | −0.1986449309180418 |
| 021 | −0.23800566026434908 | 0.1693238529108622 |
| 012 | −0.0008409916603310049 | 0.3543040844465831 |
| 003 | 0.18463885524191304 | 0.10823364823729151 |

## Prior work and reproduced results

**Maximal rank and its exact replay.** Francalanci et al. obtained rank 19 numerically for this architecture and released Jacobian code. We reproduce their rank with an exact certificate. The Gaussian-rational unitary in `exact_rank2.py` has a nonzero derivative minor with residue 102 modulo 1009. For globally defined left-invariant generators, the numerator $P\,\partial\Phi-\Phi\operatorname{Re}\langle\Phi,\partial\Phi\rangle$ is real analytic on connected $U(5)$. Dividing by $P^{3/2}$ recovers the normalized derivative on $X$. The nonzero minor therefore gives rank 19 almost everywhere. We make no novelty claim for the rank, the elementary four-line incidence formula, or the earlier fold and optimization observations. [Authors’ code](https://github.com/TommasoFrancalanci/hlo_jacobian_rank) · [Round 4](CODEX_ROUND4.md) · [Rank verifier](exact_rank2.py)

**Classical algebra.** The quartic and sextic invariants and Hessian covariance for ternary cubics are classical. We reproduce them in Fock coordinates using Fisher’s genus-one invariant framework and, in the independent interval check, the classical alternating-bracket formulas. The opposite-vertex involution of a complete quadrilateral on a smooth cubic is also classical, as in Halbeisen and Hungerbühler’s account of Schroeter’s construction. We reuse it in the optical inverse problem. The rank-one cycle consistency test belongs to established matrix completion, represented by Cossé and Demanet. Resultants, the real-analytic zero-set theorem, and Krawczyk certification are standard tools used here. [Fisher](https://arxiv.org/abs/math/0610403) · [Classical bracket formulas](https://people.dimai.unifi.it/ottaviani/tesi/tesidr_maurizio.pdf) · [Halbeisen and Hungerbühler](https://doi.org/10.1007/s13366-021-00593-0) · [Cossé and Demanet](https://math.mit.edu/icg/papers/rank-one-completion.pdf) · [Mityagin](https://arxiv.org/abs/1512.07276) · [Breiding, Rose and Timme](https://arxiv.org/abs/2011.05000)

**Related optical results.** De Gliniasty et al. give exact heralded preparation criteria for two-photon states. Aralov et al. give an exact preparation construction with a wider resource model that uses photon additions and displacements. Parellada derives a Riemannian gradient for numerical interferometer optimization and cites the reachability conjecture as a possible application. Singh et al. prove algebraic no-go certificates for other specified heralded state-generation tasks. QOptCraft is a related linear-optics software package, and the NulLA implementation accompanies the no-go certificates of Singh et al. The searches recorded in the novelty log and both reviews found no earlier certificate for this $B$ and resource instance. The novelty assessment is provisional. [de Gliniasty et al.](https://arxiv.org/abs/2405.01395) · [Aralov et al.](https://arxiv.org/abs/2507.19397) · [Parellada](https://arxiv.org/abs/2609.07890) · [Singh et al.](https://arxiv.org/abs/2602.09495) · [QOptCraft](https://zenodo.org/records/20561598) · [NulLA implementation](https://github.com/NoraTischler/infeasibility_certificates_for_state_generation) · [Novelty log](NOVELTY.md) · [Round 3 review](REVIEW_of_CODEX_ROUND3.md) · [Round 4 review](REVIEW_of_CODEX_ROUND4.md)

## Certified partial results for this architecture

### 1. Local routed minimum and a positive-success upper bound

On the routed-row chart use visible rows $q_i\in\mathbb C^4$ for $i\le3$, a fourth direction $a\in\mathbb C^4$, and a real parameter $s>0$. The orthogonal rows before normalization are $(q_i,-\sqrt{s}\,q_i a^*)$ and $(\sqrt{s}\,a,1)$, with six real constraints from the off-diagonal entries of $q_i(I+s a^*a)q_j^*$. At $s=0$ the undivided output vanishes, but division by the common $\sqrt{s}$ gives a smooth nonzero cubic in the tested patch. Fitting a free complex scale reduces Euclidean residual minimization to ray infidelity.

An independent permanent implementation at 320 bits verifies strict Krawczyk inclusion and contraction on the 31-real-variable boundary stationarity system. Interval positive definiteness on the constraint tangent space and a positive derivative into $s>0$ give a strict one-sided local minimum in the chart modulo its scale and phase gauges. The decimal value starts at $8.75079855518005043109706932466883411492809765137223\times10^{-7}$; the binary64 value starts at $8.75079855518029352236417492016129754000172288572446\times10^{-7}$. Exact feasibility at $s=10^{-12}$ is obtained by Gram–Schmidt in the chart metric. Its interval-verified infidelities are about $8.75079855529815720\times10^{-7}$ and $8.75079855529840029\times10^{-7}$, respectively, with success probability about $9.66\times10^{-14}$. This circuit gives the stated global upper endpoint. Separate interval checks bound the infidelity near the stored decimal center in a 25-coordinate box and allow the entire fourth row to vary over a smaller three-row box by projecting $B$ onto the linear span of its four permanent columns. A second Krawczyk certificate solves the exact inverse on a signed continuation, on which the distinguished row has negative norm in signature $(4,1)$. In the decimal convention the signed radius satisfies $r^2=-0.04030220548213506103347300887473723698746858854008\ldots$. [Round 1](CODEX_ROUND.md) · [Boundary verifier](codex_boundary_check.py) · [Signed inverse verifier](codex_signed_check.py) · [Mode-specific boundary replay](codex4_boundary_replay.py)

### 2. Uniform separation from real and singular cubics

A projectively real cubic becomes real after a complex invertible change of coordinates and multiplication by a nonzero scalar. If $S,T$ are the classical degree-four and degree-six invariants, their determinant weights are 4 and 6. Thus $\operatorname{Im}(S^3\overline{T}^2)$ vanishes on the projectively real locus and by continuity on its closure. The check uses the symmetric tensor with entries $B_\nu\sqrt{\nu!}/6$ and bounds the gradients and Hessians on the closed Fock ball of radius $1/256$ about $B$. Both invariants stay nonzero there and the Taylor bound on $\arg(S^3/T^2)$ stays away from 0 and $\pm\pi$. The independent review reproduces this with a sextic built directly from six alternating brackets. Projecting $B$ onto the complex line of an output turns this ball radius into an infidelity floor $(1/256)^2/\|B\|^2>1.52587\times10^{-5}$ in both conventions. Irreducible singular cubics have real nodal or cuspidal normal forms. For reducible cubics the real normal forms follow by reducing a conic and its secant or tangent, or a configuration of up to three lines. This includes all singular cubic rays and improves the earlier independent spectral bound $6.78168\times10^{-6}$, which uses rank loss of the matrix of quadratic multiples of the three derivatives. [Round 3](CODEX_ROUND3.md) · [Real-locus verifier](codex3_real_modulus.py) · [Independent bracket replay](REVIEW_of_CODEX_ROUND3.md) · [Spectral verifier](codex_singular_bound.py)

If $U_{54}=0$, column orthogonality gives $\sum_i\bar c_i L_i=0$. At full data rank with all $c_i\ne0$ this is the real relation $\sum_i |c_i|^2(L_i/c_i)=0$, which gives a real form by using an independent triple as coordinates. Lower rank gives a binary cubic. A vanishing herald coefficient gives a line factor in every nonzero output. Hence the same infidelity floor holds for this class and its projective limits. More generally, a real relation up to phase suffices, with relation coefficients proportional to $c_i\overline{c_iU_{55}-U_{i5}c_5}$, $c_5=U_{54}$, by the complementary-minor identity. Rotating the fifth input against the occupied-row superposition that carries the remaining herald column zeros this entry. The input overlap is $\mathbb E[(\cos\theta)^N]$, where $\mathbb E N=1$ and $\sin\theta=|U_{54}|$. Bounding the norm change, projecting onto the herald and applying the real-locus floor yields $|U_{54}|>0.00297\sqrt{P}$ whenever $P>0$ and $\epsilon\le8.7508\times10^{-7}$. [Derivation and verifier](CODEX_ROUND3.md) · [Real-locus verifier](codex3_real_modulus.py)

### 3. Exclusion of coincident sides and zero common herald scale

At positive success a smooth cubic has four distinct data lines in general position with nonzero herald coefficients. It vanishes at their six pairwise intersections. With a flex origin on the cubic $E$, subtracting the collinear-triple equations shows that the opposite pairs are $P_i,P_i+T$ for a common nonzero two-torsion point $T$. Limits of the degree-three divisor on $E/\langle T\rangle$ have multiplicity partitions $3$, $2+1$, or $1+1+1$. For distinct orbits use $m_i=L_i/c_i$ in a common gauge, so the output is the projective ray of $e_3(m)=\sum_i\prod_{j\ne i}m_j$. Orthogonality is expressed as $h_{ij}+s=-\alpha_i\bar\alpha_j$ for $h_{ij}=m_i m_j^*$, with $s>0$ the squared common herald entry. In the closure $s$ is bounded by the triangle-product condition. Bounded vacuum entries give the same equations at $s\ge0$. If one vacuum entry diverges, the others tend to zero, and the three surviving Gram entries all equal $-s$. This is the routed case. Adding small herald entries and orthogonalizing gives the converse limiting constructions for distinct sides. [Round 2, geometry and lifting](CODEX_ROUND2.md)

- **Triple and double collisions.** A triple collision would force a flex tangent perpendicular, in the physical Hermitian metric, to a tangent through a flex. The polynomial elimination certificate has 741 columns and full rank modulo 97, excluding even an enlarged perpendicularity locus for both readings of $B$. A double collision has limiting sides $D,D,A,C$, where $D=PQ$ and $A,C$ are the tangents at $P,Q=P+T$. The limiting cubic must be $MAC+D^2(c_aC+c_bA)$. For bounded hidden components the balanced orthonormal frame gives a normal derivative of real rank seven. Orthogonality and its projected derivative yield cleared scalar tests; diverging hidden components give the additional routed or perpendicular cases retained in the interval union test. Fifteen compact charts cover the three elliptic curves, including square-root charts at the three finite branch points and infinity. Outward-rounded Taylor enclosures reject both sheets in every retained box, with 1,039,596 excluded leaves, 453 branch-chart redirects and zero pending boxes in each convention. [Round 2, collision proofs and chart counts](CODEX_ROUND2.md) · [Modular verifier](codex2_flex.py) · [Interval cover](codex2_tangent_cover.py)
- **Distinct sides, zero common herald scale.** The limiting data columns form an isometry in the completed frame, including the routed case with three surviving rows. Opposite vertices have disjoint supports under that isometry, hence are Hermitian-perpendicular. Complexifying with independent $P\in E$ and $Z\in\bar E$ gives $P\cdot(Z+\bar T)=(P+T)\cdot Z=0$. The two divisors on $E\times\bar E$ have intersection number 18. The 18 disjoint transverse Krawczyk boxes per torsion type exhaust the intersection. A common effective component would strictly lower the residual intersection count, since the common numerical class is ample and effective divisors have nonnegative pairwise intersection on the abelian surface. Filtering by conjugacy leaves at most 6, 2 and 6 possible physical vertices. None of the resulting 40 distinct triples is collinear. The seed list replays the 54 boxes in both conventions. [Round 2, intersection proof and seed orbits](CODEX_ROUND2.md) · [Zero-scale verifier](codex2_zero_herald.py)

### 4. Ordinary weight elimination and finite inverse exclusions

For a regular quadrilateral at $B$, set $v=\sum t_i m_i$. Four ordinary rows can be lifted exactly when positive $t_i$ and $\tau>0$ satisfy $I_3=\sum_i t_i m_i^*m_i+\tau v^*v$. The fifth row with data component $-\sqrt\tau v$ and a positive herald entry makes the four visible columns orthonormal, and a fifth column completes the unitary. One zero weight models the routed limit. The real-locus bound rules out $v=0$ for nonzero nonnegative weights and also rules out the $U_{54}=0$ exception. In fact subtracting $v/t_j$ from one row with $t_j>0$ yields a projectively real cubic or zero. The difference of cubics is $(v/t_j)e_2(m_i:i\ne j)$, so its Fock norm bounds the distance to that locus using the multiplication operator norm $\sqrt3\|v/t_j\|$. For fixed regular representatives, $a_i=t_i\|m_i\|^2\in[0,1]$ and the physical trace strip is $2<\sum a_i<3$. Eliminating $\tau$ by the trace and clearing $\|v\|^2$ gives a closed test on the compact cube intersected with $2\le\sum a_i\le3$. The fifth-row norm rules out the lower face, and the zero-scale certificate rules out the upper face at $B$. The closed test also works on compact charts of continuous nonvanishing regular representatives. Coverage across chart boundaries is a separate issue. [Round 3](CODEX_ROUND3.md) · [Round 4, equations (1)–(5)](CODEX_ROUND4.md) · [Weight verifier](codex4_weights.py)

To reduce the weight search, take $S$ with rows $m_1,m_2,m_3$, put $m_4=rS$, and let $J=(SS^*)^{-1}$. The off-diagonal entries $R_{ij}(t)=J_{ij}-t\bar r_i r_j$ at $t=t_4$ must come from a positive rank-one matrix. Hence $q(t)=\operatorname{Im}(R_{12}R_{23}R_{31})=0$, of degree at most two because the cubic coefficient of the product is real. When $q\not\equiv0$, there are at most two real roots in the weight interval. At a root with all edges nonzero and positive real cyclic product, their magnitudes uniquely determine the missing diagonal of the positive rank-one completion. Subtract that diagonal to recover $t_1,t_2,t_3$, and check the weight signs and that the completion is proportional to $e^*e$ for $e=(t_1,t_2,t_3)+t_4r$. Exactly two nonzero edges rule out rank one. One edge or no edges leaves diagonal support parameters subject to the same alignment test. When $q\equiv0$, use the undivided cube test or the original Gram equations. The unconditional two-candidate statement is withdrawn. The Round 4 referee gives a smooth real quadrilateral with $m_1=(1,1,1)$, $m_2=(1,-1,-1)$, $m_3=(-1,1,-1)$ and $m_4=m_1+m_2+m_3$. Here $q\equiv0$ and the weights $(1/4,1/4,1/4,(1-s)/4)$ are feasible for all $0<s<1$. In the first three row coordinates, the cubic is $xyz+(x+y+z)(xy+xz+yz)$, and its three partial derivatives have no common projective zero. A separate uniqueness argument applies to feasible ordinary frames at $B$. The perpendicular-pair certificate makes a complementary cross-Gram determinant nonzero, so its affine face equation fixes $s$. At least three vacuum entries are nonzero, since two zero entries would force a perpendicular opposite pair. The resulting pair products determine their squared moduli and thus all weights. This argument is pointwise in the quadrilateral. [Round 4](CODEX_ROUND4.md) · [Correction and exact example](REVIEW_of_CODEX_ROUND4.md) · [Weight verifier](codex4_weights.py)

The complementary Gram minors, triangle signs and rank-two imaginary Gram tests give further necessary constraints. In the rank-two case a nonzero pivot recovers the decomposable skew form, and the real linear test keeps the full affine solution space at rank drop, subject to positivity and the Gram determinant. These tests and interval isolation give the following finite exclusions in both conventions. [Round 2](CODEX_ROUND2.md) · [Round 3](CODEX_ROUND3.md) · [Round 4](CODEX_ROUND4.md)

- The fixed-anchor inverse uses the three intersections with one line, matches the first transverse coefficient, and leaves a cubic resolvent in a single product of herald coefficients. Two linear equations specify the other two pair products and the triple product is fixed by the remaining cubic coefficient. An interval checker excludes all three completions on 81 small anchor boxes and a box of half-width $2^{-44}$ about the signed anchor. [Anchor verifier](codex2_anchor_boxes.py)
- Every perpendicular opposite pair and all 36 all-flex configurations are excluded for both ordinary and routed feasibility. At perpendicularity a complementary Gram determinant vanishes. The remaining cross-Gram identity factors, leaving finite slope tests over the already certified intersection boxes. The all-flex cases use the 3-division polynomial and collinearity on $E$. [Perpendicular-pair verifier](codex3_perpendicular.py) · [Flex configurations verifier](codex2_special_flags.py)
- Two slope charts, $p$ and $1/p$, close all 116 charts over 29 base squares, including the projected boundary vertices and seven small-residual candidates. The seven Taylor cover centers are the exact Arb midpoints of the parsed decimals. The corrected boundary projection certifies the actual stationary root separately per convention and verifies strict inclusion in all 18 original squares per convention. The maximum component displacements from the stored centers are below $5.820\times10^{-30}$ and $5.720\times10^{-16}$, against half-width $2^{-26}$. The old claim that the Round 3 projection script certified the binary64 center directly is withdrawn. [Slope cover](codex3_fibres.py) · [Corrected boundary projection](codex4_boundary_replay.py)
- Ten signed inverse boxes of component radius $10^{-72}$ have strict Krawczyk inclusions. Each fails at least one necessary physical sign. The associated searches tried 36, 36 and 43 shortlist seeds and found zero certified physical roots. Any claimed exclusion of all shortlist neighborhoods is withdrawn. The seven independently interval-covered neighborhoods above have certified exclusions. For the native numerical driver the selector is `argv[3]`, the third argument after the executable. [Signed inverse verifier](codex3_inverse.py) · [Native discovery driver](codex3_physical.cpp) · [Round 3 review](REVIEW_of_CODEX_ROUND3.md)
- The quadratic weight test excludes 207 of 216 small ordinary boxes and leaves nine unresolved in each convention. Discriminants, leading coefficients and edge signs must be separated before a box can be discarded. [Weight verifier](codex4_weights.py)

There is also an infidelity bound that fixes only two visible rows. If their vertex is $P=L_i\times L_j$, define $M=c_iL_j+c_jL_i$ and $W=M\times\bar P$. Every completion has both $F(P)=0$ and $\partial_WF(P)=0$. The two Fock evaluation covectors are orthogonal and have squared norms $\|P\|^6/6$ and $\|P\|^4\|W\|^2/2$. Projection onto them gives a lower bound uniform in the remaining rows. On the six pairs of row boxes with half-width $2^{-20}$ about the stored boundary center, the six certified floors range from $1.12784\times10^{-8}$ to $6.74360\times10^{-7}$. The related vertex cap uses the squared overlap $\cos^6 d$ of normalized evaluation vectors at Fubini–Study distance $d$. [Round 3, dual bounds](CODEX_ROUND3.md) · [Two-row verifier](codex3_pair_gap.py)

### 5. A proper base obstruction for positive-scale routed limits

Fix an opposite pair $P,Q=P+T$ with $P\not\perp Q$. In the regular chart write $D=PQ$, $A=T_PE$, $C=T_QE$, and let the surviving sides be $D+(p+H)A,D+(p-H)A,L=D+vC$. Target reconstruction expresses $p$ as a degree-two rational function of $v$, with $H^2=p(v)^2-a$ and the fourth slope $b/v$, for coefficients $a,b$ read from $F_B$ in this gauge. Equality of the two Gram entries against $L$ requires $\langle D+p(v)A,L\rangle=0$, which yields $\bar v=R(v)$ for a degree-two rational map $R$. Composing it with its coefficient conjugate gives a homogeneous fixed-point quintic $f$. The additional reality conditions on the Gram entries give two polynomials $g_{12},g_{13}$ of degree at most 12 by substituting $\bar v=R(v)$, subtracting the conjugates and clearing denominators. The physical slope must be a common root of all three polynomials. Six homogeneous resultants $\operatorname{Res}(f,g_{12}+j g_{13})$ for $j=0,\dots,5$ test common complex roots, since the product over the five projective roots of $f$ is a polynomial of degree at most five in $j$. Physical conjugacy, Gram equality and signs and the cleared divisors still require checking. [Round 2, quintic](CODEX_ROUND2.md) · [Round 4, explicit eliminants](CODEX_ROUND4.md)

The verifier bounds the two individual resultants away from zero at $x=5/16+7i/32$ on both sheets of each of the three torsion charts. Five disjoint Rouché disks exhaust the roots of $f$, and interval lower bounds on each $|g_{ij}|$ over those disks give resultant modulus bounds above 0.22 and $10^{-7}$ in the specified gauge, in both conventions. On each connected punctured elliptic curve where this gauge is regular, squared resultant moduli are nontrivial real-analytic functions. The required vanishing therefore projects onto a relatively closed subset with empty interior and area zero. The finite gauge exceptions can be added for the measure statement and require their own feasibility tests where the perpendicular or all-flex checks do not apply. The common zero set may contain real curves or isolated points. Round 2 separately excludes all slopes on both sheets of 27 small base squares. The Round 4 patch replay certifies 113 individual sheets, and the depth-nine full-chart pilot left unresolved boxes in every chart. [Round 4 and replay](CODEX_ROUND4.md) · [Round 4 review](REVIEW_of_CODEX_ROUND4.md) · [Round 2 patch verifier](codex2_routed.py) · [Round 4 routed verifier](codex4_routed.py)

## Open problems

Determine whether $[B]$ belongs to the projective closure by resolving ordinary positive weights over the remaining two-complex-parameter family and checking the common routed resultant zeros and residual gauge exceptions. A positive-success physical lift would establish exact preparation for this target. A routed limit could establish closure membership at vanishing success. Exclusion from the full projective closure would give a positive global infidelity floor by compactness and a counterexample to Conjecture 2. The present interval contains zero.

Direct fidelity stationarity enumeration is also incomplete. An exact determinant of one support segment per equation lower-bounds the mixed volume of the reduced 26-variable KKT system by 1,727,471,751,516 for decimal and 126,434,522,311 for binary64. Mixed-volume monotonicity gives these lower bounds on generic sparse starts in the specified formulation. Round 1 records a larger formulation and one individually certified stationary point on the $U(3)\oplus I_2$ orbit at success probability one; to first order the rotations out of that block have no projective effect, so it is stationary in the full model. Its infidelity is about 0.4294860874365. All exploratory endpoint counts and optimization residuals are finite search observations. [Round 1](CODEX_ROUND.md) · [Round 2](CODEX_ROUND2.md) · [KKT support verifier](codex2_critical.py) · [Julia orbit and lifted KKT script](codex_critical.jl)

## Reproduction

Run from the directory containing this note. Use Python 3.12 with `python-flint==0.9.0` and NumPy 2.5.5. Optional Round 3 numerical discovery uses SciPy 1.18.1 and a C++17 compiler. The certificate scripts use exact rationals, modular arithmetic, or outward-rounded Arb/Acb intervals. Approximate roots or decimal printouts serve only as seeds or summaries. Use `python -B` and one process at a time. The rank script writes `exact_rank_certificate2.json` if invoked directly, so the command below executes the computation before its report-writing call.

```sh
set -e
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python -B - <<'PY'
from pathlib import Path

source, marker, _ = Path('exact_rank2.py').read_text().partition('\njson.dump(')
assert marker
ns = {}
exec(compile(source, 'exact_rank2.py', 'exec'), ns)
d = ns['dm']
assert ns['rk'] == 19 and d.numerator * pow(d.denominator, -1, 1009) % 1009 == 102
PY
for mode in decimal binary64; do
  export CODEX_B_STORAGE=$mode
  if [ "$mode" = binary64 ]; then
    python -B codex2_flex.py --binary64
    python -B codex2_critical.py --binary64
  else
    python -B codex2_flex.py
    python -B codex2_critical.py
  fi
  for script in codex_boundary_check.py codex_signed_check.py codex_singular_bound.py \
    codex3_real_modulus.py codex3_pair_gap.py codex2_special_flags.py \
    codex3_perpendicular.py codex2_anchor_boxes.py codex3_inverse.py \
    codex4_boundary_replay.py codex4_weights.py; do
    python -B "$script"
  done
  python -B codex2_zero_herald.py --from-report
  python -B codex2_routed.py --interval
  python -B codex4_routed.py --patches
  python -B codex3_fibres.py --taylor --width-power 22
  python -B codex3_fibres.py --type 0 --x .04468630332041457 -.08225366158737263 --taylor --width-power 22
  python -B codex3_fibres.py --boundary --taylor --width-power 26
  python -B codex3_fibres.py --candidates
  python -B codex3_fibres.py --candidate-fibres --taylor --width-power 29
done
```

For the double-collision cover, run `python -B codex2_tangent_cover.py --torsion T --chart CHART --seconds 1440 --depth 24` separately for $T=0,1,2$ and `x`, `root0`, `root1`, `root2`, `infty`, in each storage mode. Compare every chart with the Round 2 table. A time or depth limit yields pending boxes. For a per-chart run the script’s final `global tangent complete` flag is false by design; certify by checking all 15 individual results and their empty pending sets. A slower machine may need a longer per-chart budget. The `--from-report` flag in the zero-herald check uses the embedded seeds, so no Julia discovery output or logs are needed. The separate routed full-chart pilot can be reproduced with `CODEX_B_STORAGE=decimal python -B codex4_routed.py --cover --seconds 300 --depth 9`.

For optional Julia replays use Julia 1.13.4 and a project with `HomotopyContinuation` 2.24.1. Set `JULIA_PROJECT` to that project directory. The command `julia -t1 --project="$JULIA_PROJECT" codex_critical.jl orbit` checks the certified orbit example, `sparse` gives the lifted support bound, and `boundary` reproduces the independent Julia boundary check. The Julia convergence histories and long numerical searches are unnecessary for the Python certificates. The Round 3 review records that its historical priority request was denied and the replay inherited niceness 15. The commands above use the current process priority. [python-flint](https://python-flint.readthedocs.io/) · [HomotopyContinuation.jl](https://www.juliahomotopycontinuation.org/)

## AI use

This work was produced and checked with AI tools, including OpenAI Codex models gpt-6.2-astra and gpt-6.2-sol and Anthropic Claude. The included referee reports are AI-assisted checks. The work has not been reviewed by a human expert.

## References

1. T. Francalanci, N. Spagnolo, M. Sigalotti, E. Z. Mamon, U. Chabaud and F. Sciarrino, *Local controllability of heralded quantum linear optics*, 2026. [arXiv:2606.19470v1](https://arxiv.org/abs/2606.19470v1)
2. G. de Gliniasty, P. Bagourd, S. Draux and B. Bourdoncle, *Simple rules for two-photon state preparation with linear optics*, 2024. [arXiv:2405.01395](https://arxiv.org/abs/2405.01395)
3. A. Aralov, É. Gillet, V. Nguyen, A. Cosentino, M. Walschaers and M. Frigerio, *Photon catalysis for general multimode multi-photon quantum state preparation*. [arXiv:2507.19397](https://arxiv.org/abs/2507.19397)
4. P. V. Parellada, *Riemannian optimization for linear optical problems*, 2026. [arXiv:2609.07890](https://arxiv.org/abs/2609.07890)
5. D. Singh, R. J. Marshman, L. Villegas-Aguilar, J. Eisert and N. Tischler, *Rigorous no-go theorems for heralded linear-optical state generation tasks*, 2026. [arXiv:2602.09495](https://arxiv.org/abs/2602.09495)
6. T. Fisher, *The Hessian of a genus one curve*. [arXiv:math/0610403](https://arxiv.org/abs/math/0610403)
7. L. Halbeisen and N. Hungerbühler, *Constructing cubic curves with involutions*, Beiträge zur Algebra und Geometrie **63**, 921–940 (2022). [DOI](https://doi.org/10.1007/s13366-021-00593-0)
8. A. Cossé and L. Demanet, *Rank-one matrix completion is solved by the sum-of-squares relaxation of order two*. [Author-hosted paper](https://math.mit.edu/icg/papers/rank-one-completion.pdf)
9. P. Breiding, K. Rose and S. Timme, *Certifying zeros of polynomial systems using interval arithmetic*. [arXiv:2011.05000](https://arxiv.org/abs/2011.05000)
10. B. Mityagin, *The zero set of a real analytic function*. [arXiv:1512.07276](https://arxiv.org/abs/1512.07276)
