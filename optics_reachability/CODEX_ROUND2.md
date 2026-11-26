# Target B and inscribed quadrilaterals on a smooth cubic

**Outcome: PARTIAL RESULT.** The global infidelity of B is still only bounded between zero and the round-1 upper bound of approximately $8.75079855518\times10^{-7}$. The following subcases use the exact decimal target in `candidate_targets.json`.

| Possible source of a sequence converging to B | Round-2 finding |
|---|---|
| Singular output cubic | Already excluded uniformly in round 1, with infidelity greater than $6.78168\times10^{-6}$. |
| Smooth limit, three quadrilateral sides coincide | Excluded at B by a modular rank certificate. |
| Smooth limit, two sides coincide | Excluded at B by a compact interval cover of all three elliptic-curve types. |
| Distinct sides, occupied herald tends to zero in the common row gauge | Excluded at B by an intersection count and 54 independently interval-validated simple points. The zero-scale routed case is included. |
| Distinct sides, positive-scale routed row | Reduced to a quintic over one point on an elliptic curve. The orthogonal-pair and all-flex exceptions are excluded. The generic continuum remains open. |
| Distinct sides, ordinary physical frame | Inversion reduced to two complex parameters with three completions per generic anchor. An interval implementation excludes every branch on 81 small anchor boxes and one around the signed anchor. Positive-signature feasibility on the full parameter space remains open. |

The reduced full fidelity stationarity system has 26 complex variables. Its sparse start count is **at least 1,727,471,751,516**, above the requested $10^7$ limit. Julia/HC was used on the tractable fibres below. There is no completed enumeration of the global physical critical points and no counterexample certificate.

### Sources and scope

I checked the source statement and previous literature review before the computation, and searched for work resolving this heralded reachability instance. I found no resolution in the sources checked. The original paper states density of the normalized conditional output, where normalization is defined at positive success probability. Its proposed implication uses maximal generic rank. The follow-up on Riemannian optimization gives numerical methods. The classical inscribed-quadrilateral construction uses the three nonzero points of order two on a smooth plane cubic. No priority claim is made here. [Original paper, Conjecture 2](https://arxiv.org/abs/2606.19470) · [Follow-up](https://arxiv.org/abs/2609.07890) · [Dolgachev, Classical Algebraic Geometry, Ch. 3](https://dept.math.lsa.umich.edu/~idolga/CAG-1.pdf)

### What the box counts certify

Each row below is one torsion type and one coordinate chart in the double-side proof. Every pending-box dictionary is empty. “root chart” means a box is entirely inside a disk covered separately by a listed square-root chart. Both sheets of every square root are checked.

```text
torsion 0 x {'excluded': 583615, 'root chart': 123} pending {}
torsion 0 root0 {'excluded': 742} pending {}
torsion 0 root1 {'excluded': 1180} pending {}
torsion 0 root2 {'excluded': 70} pending {}
torsion 0 infty {'excluded': 7132} pending {}
torsion 1 x {'excluded': 273456, 'root chart': 115} pending {}
torsion 1 root0 {'excluded': 286} pending {}
torsion 1 root1 {'excluded': 1276} pending {}
torsion 1 root2 {'excluded': 64} pending {}
torsion 1 infty {'excluded': 3196} pending {}
torsion 2 x {'excluded': 152603, 'root chart': 215} pending {}
torsion 2 root0 {'excluded': 16} pending {}
torsion 2 root1 {'excluded': 4114} pending {}
torsion 2 root2 {'excluded': 4066} pending {}
torsion 2 infty {'excluded': 7780} pending {}
covered charts 15 of 15 global tangent complete True
```

## Inverting the cubic at a fixed nondegenerate side

Write \(F=F_B=\sum b_n X^n/\sqrt{n!}\). The physical formula is \(F\sim\sum_i c_i\prod_{j\ne i}L_j\), where \(L_i\) is a data covector and \(c_i\) the occupied-herald coefficient. A smooth nondegenerate output has four distinct sides in general position, all \(c_i\ne0\), and six distinct vertices. Conversely the cubics through these six vertices are spanned by the four products of three sides. Restriction to each side gives its coefficient.

Choose an anchor side \(z=0\), perform a coordinate change, scale the cubic, and write \(F(x,y,0)=\prod_i m_i\) with \(m_i=y-r_i x\). The three distinct intersection points determine the linear-in-\(z\) part uniquely: there are unique \(k_i\) for which
\[
 N_i=m_i+k_i z,\qquad \prod N_i-F=z^2(R_x x+R_y y+R_z z).
\]
Indeed the three quadratics \(\prod_{j\ne i}m_j\) form a basis. Write \(L_i=N_i-c_i z\), \(L_4=z\), \(c_4=1\). Expansion gives
\[
 \prod N_i-F=z^2\sum_i p_i N_i-2h z^3,\quad
 p_i=c_jc_k,\quad h=c_1c_2c_3 .
\]
The equations \(-\sum r_i p_i=R_x,\ \sum p_i=R_y\) cut out an affine line. Parameterize it by \(p_3=t\), put \(h=(\sum k_i p_i-R_z)/2\), and solve the **single cubic** \(\prod p_i=h^2\). Recover \(c_i=h/p_i\). The highest-degree term comes from the product of three nonconstant affine factors since the \(r_i\) are distinct. Change coordinate pivots if necessary. A zero \(c_i\) gives a factored output and cannot be a nondegenerate representation of a smooth cubic. A side of an ordinary quadrilateral meets the cubic in exactly its three distinct vertices. The numerical Julia driver requires simple roots in both cubics and reports a failed assertion at a nongeneric tracking input. The polynomial identities and the full row completion test remain available at such a specialization.

This leaves the anchor in the dual projective plane, **two complex parameters**, and a finite choice. The Julia implementation tracks all three roots of the section and all three roots of the resolvent. Checks evaluate the reconstructed cubic at ten independent interpolation points and then evaluate the Gram equations in the **original physical coordinates**. The following are numerical controls.

| Input and anchor | Maximum coefficient-interpolation error | Recovered signature |
|---|---:|---|
| B, generic anchor | \(3.76\,10^{-15}\) | No signature inferred |
| B, round-1 signed anchor | \(8.12\,10^{-14}\) | \(s\simeq0.18405,\ u\simeq-0.07151\) |
| Independent QR unitary control | \(<9\,10^{-15}\) | \(s\simeq25.83,\ u\simeq354.91\), both positive |

Here \(s,u\) are the row-gauge Gram quantities defined below. They have different normalizations from the signed radius in round 1.

A second implementation uses interval cubic isolation over four-real-dimensional boxes in the two complex anchor coordinates. It checks every completion against the six face equations, the signature, and all four routed triples. The decimal run excludes all three completions throughout each of 81 dyadic boxes (half-widths from $2^{-52}$ to $2^{-30}$), plus a box of half-width $2^{-44}$ around the fourth-row anchor reconstructed from the round-1 signed dyadic center. The script specifies every center. These boxes occupy a small portion of the dual plane.

## Why these are the smooth limit sheets

Choose a flex origin on \(E=\{F=0\}\). Three collinear points have sum zero, counted with multiplicity. For a nondegenerate quadrilateral, label its three opposite pairs \(P_i,Q_i\), with the \(P_i\) collinear. Subtracting the four side-sum equations gives \(Q_i=P_i+T\) for a single \(T\ne0\) with \(2T=0\). Conversely three distinct opposite orbits whose representatives sum to zero give the four sides by choosing an even number of translates. Their images under \(E\to E/\langle T\rangle\) form a degree-three divisor. For a smooth limiting cubic a nearby flex and its torsion points continue locally (simple flexes and unramified 2-torsion in characteristic zero). After subsequence and relabeling the same description applies to limits. Positive-probability circuits can be perturbed to the generic locus before taking each limit, by continuity and density of that locus. The three possible multiplicity partitions on the quotient are \(1+1+1,\ 2+1,\ 3\).

* For \(2+1\), take the repeated orbit \(P,Q=P+T\). Put \(D=PQ,\ A=T_PE,\ B'=T_QE\). Both tangents pass through \(R=-2P=-2Q\). The four side limits are \(D,D,A,B'\). The remaining quotient point differs from the repeated one, so these three lines are independent. In this section \(B'\) denotes a line.
* For \(3\), either \(P\) or \(Q\) is a flex by the limiting side-sum equations. At a flex \(P\) one side becomes its tangent \(A\), and the other three become the line \(D=PQ\), tangent at \(Q=P+T\). The same description holds with the two points exchanged. Tangent directions at a collision follow from convergence of secants within a smooth family, or from intersection multiplicities.
* For distinct orbits the four distinct sides and their coefficients vary continuously, up to row scaling and a common scalar. Set \(m_i=L_i/c_i\), so the cubic ray is \(e_3(m)\). With a common rescaling of the data representatives, a physical frame is exactly an orthogonal completion by rows
\[
                 (m_i,\sqrt{s},\alpha_i),\qquad
                 h_{ij}+s+\alpha_i\bar\alpha_j=0,\quad h_{ij}=m_i m_j^*,\quad s>0.
\]
Row normalization and a fifth orthogonal row give a unitary. Choose a common scale so \(m_i\) stay bounded with nonzero, finite limits. Then \(s\) stays bounded: if \(s\to\infty\), multiplying the three pair equations around a triangle would make a squared magnitude, divided by \(s^3\), tend to \(-1\). All \(\alpha_i\bar\alpha_j\) for \(i\ne j\) stay bounded. Either all \(\alpha_i\) stay bounded, giving the displayed system at \(s\ge0\), or exactly one diverges and the other three tend to zero. In the latter case the triple complementary to the routed row obeys \(h_{ij}=-s\) for all three pairs, including reality and sign. This classification requires no choice of nonzero Gram pivot.

These are also closure tests on the distinct-side locus. At bounded \(\alpha\) and \(s=0\), insert a common small herald component and orthogonalize the four rows. The Gram correction is \(I+O(\epsilon^2)\) after row scaling, so relative herald coefficients and the resulting projective cubic have the required limits. For a routed row choose its vacuum entry \(R\to\infty\). For the other three visible rows \(q_i=(m_i,\sqrt{s+\epsilon})\), orthogonalize in the metric \(I+q_4^*q_4/R^2\) and set their vacuum entries to \(-q_i q_4^*/R\) after the correction. Their limiting orthogonalization acts diagonally up to terms tending to zero, and the herald entries divided by \(\sqrt{s+\epsilon}\) tend to the corresponding row factors, also when \(s=0\). The nondegenerate cubic is nonzero.

## Triple-side collision

The three limiting physical rows with data direction \(D\) or zero lie in the three-dimensional space \(\mathbb C D\oplus\mathbb C^2_{\rm hidden}\). They are orthonormal and span it. The fourth row must therefore have nonzero data along \(A\) orthogonal to \(D\). A necessary condition is that a flex tangent be Hermitian-perpendicular to a tangent through a flex. We even allow the flexes in these two tests to be chosen independently.

The verifier constructs two homogeneous elimination minors. For a cubic \(f\), use rows spanning the degree-six multiples of \(f,\det(\mathrm{Hess}\,f)\), and multiples of one additional quadric linear in a test vector \(u\). At the chosen reduction there are 19 independent fixed rows. Complete these with nine rows chosen using the test quadric \(z^2\). The resulting \(28\times28\) determinant is a degree-nine form in \(u\), and must vanish if the three homogeneous equations have a projective common zero. Interpolation on 55 points computes its coefficients modulo 97. Use \(\nabla F\cdot u\) for the flex-normal condition and \(z(X\cdot u)\) on \(\bar F\) for a tangent containing a flex. The extra \(z\) only enlarges the necessary locus. Substitute \(\nabla\bar F\) into the two forms, and take the degree-37 multiples of those degree-18 forms and \(\bar F\). The resulting matrix has **1050 rows, 741 columns and rank 741 modulo 97**, at \(i=22,\sqrt2=14,\sqrt6=43\). A common projective point in characteristic zero would annihilate all these multiples. The nonzero maximal minor lifts after clearing denominators, contradicting such a point. The same rank was checked with decimal strings rounded to binary64 before their exact rational conversion. An independent interval check in the flex enumeration evaluates the physical inner products directly at all 27 compatible flex/torsion pairs. It separates every one from zero for both readings of the target.

## Double-side collision

Use data representatives approaching \(D,D,A,B'\), scaling each row to a unit data representative first. Denote its two scaled hidden components by \((h_i,v_i)\). The output coefficients before a common normalization are \(h_i\). Restricting to either singleton side away from its vertices shows that its coefficient in the normalized cubic tends to a finite nonzero limit (the limiting factors restricted to this side do not vanish identically). The two duplicate coefficients diverge after that same normalization with ratio tending to \(-1\). Otherwise a bounded subsequence would give a cubic divisible by \(D\), or the uncancelled leading duplicate term would dominate. In an independent covector basis the smooth target has a unique expansion
\[
           F=M A B' + D^2(c_a B'+c_b A),\qquad c_a c_b\ne0 ,
\]
up to its common projective scale. The constant factors from unit representatives are absorbed in this expansion. It also follows directly by evaluating the cubic and its first derivatives at \(P,Q,R\).

Use \(\langle X,Y\rangle=XY^*\), linear in the first slot. Write \(x=\langle D,A\rangle,\ y=\langle D,B'\rangle,\ k=\langle A,B'\rangle\). The following branches give necessary tests.

1. **Bounded hidden components.** The singleton heralds tend to zero. If both singleton vacuum components vanish, \(D,A,B'\) are mutually orthogonal. Otherwise their orthogonality with the duplicate rows forces equal duplicate vacuum components. The duplicate heralds are opposite, with common magnitude fixed by orthogonality. Up to row phases the balanced frame is \((w\pm h)/\sqrt2,\ a,b\) with \(h\) the unit occupied herald and \(w,a,b\) orthonormal in data plus vacuum. Write \(W,A_0,B_0\) for their data parts and \(U\) for the data part of \(u\in\mathbb C^4\). The normal derivative, up to common scale, is
\[
 2(U+\langle w,u\rangle W)A_0B_0+
 W^2(\langle a,u\rangle B_0+\langle b,u\rangle A_0).
\]
Mix the herald with \(u\) by an infinitesimal unitary to obtain this formula. The zero family from right \(U(4)\times U(1)\) and row phases has dimension \(17+5-4=18\) in \(U(5)\): the two balanced rows share one stabilizing phase, the other three have separate phases. The displayed map has real kernel precisely \(u=i t w,\ t\in\mathbb R\). Indeed its five cubic coefficients force \(U\parallel W,\ \langle a,u\rangle=\langle b,u\rangle=0\). At least one singleton has nonzero vacuum component, forcing \(u\parallel w\), and the first term fixes its real component. Thus the seven normal directions inject. In smooth coordinates transverse to the zero orbit, Taylor's formula gives a uniform linear lower bound on output norm and an \(O(\|n\|^2)\) remainder. Every limiting ray belongs to the displayed projective derivative image, even along higher-order arcs.

2. **One divergent scaled hidden row.** If a duplicate remains bounded, the ratio of duplicate heralds bounds all four heralds and the two singleton heralds tend to zero. A diverging hidden row must then tend projectively to pure vacuum. The other three vacuum entries tend to zero by orthogonality. If the diverging row is a duplicate, the surviving data directions are mutually orthogonal. If it is the singleton \(A\), then \(D\perp B'\) and the limiting visible frame consists of a balanced pair on \(D,h\) and the remaining singleton on \(B'\). For unit \(D,B'\) the normal derivative is
\[
        2(U+\langle D,u\rangle D)A B' +
        D^2(\langle B',u\rangle A+\eta B'),\quad u\in\mathbb C^3,\quad\eta\in\mathbb C .
\]
Here \(\eta\) varies the small anchor's herald after dividing the raw output by its visible radius. To see normal completeness, in the round-1 routed chart write the other visible rows as \(p_i(I+\rho\,a^*a)^{-1/2}\) with orthonormal \(p_i\), anchor \(a\), and \(\rho\ge0\). At zero anchor herald, this positive correction preserves the data/herald splitting. For arbitrary data anchor and \(\rho\), the balanced pair and singleton rotated by right \(U(3)\times U(1)\) and row phases still give zero. In the real 15-dimensional Stiefel manifold of three rows in \(\mathbb C^4\) their orbit has dimension \(10+3-3=10\) (two stabilizing row phases and the unused data direction). Vanishing of the complex anchor herald adds two normal directions. The displayed derivative at \(\rho=0\) has rank seven: zero requires \(u=i t D,\ \eta=0\). The same normal-coordinate Taylor argument applies up to the boundary. A necessary homogeneous consequence is
\[
          y=0,\qquad |\langle B',M\rangle|=2\|D\|^2 |c_b|.
\]
Exchange singletons for the other choice.

3. **Two divergent scaled hidden rows.** Pairwise off-diagonal hidden products are bounded. Two divergent rows have asymptotically orthogonal hidden unit directions, so all other hidden rows tend to zero. If either duplicate stays bounded all heralds are bounded as above, so two independent diverging hidden directions are impossible. The two divergent rows are therefore the duplicates, and \(A\perp B'\). In raw unitary rows write \(L_1,L_2\to0\) for their data and \(m=\max(|h_3|,|h_4|)\to0\) for the singleton herald scale, now using raw herald entries. Restriction to a singleton side gives output norm \(O(\|L_1\|\|L_2\|m)\). Subtract the singleton terms and divide by the product of the two converging singleton forms. Multiplication by that product is uniformly bounded below on linear forms, hence
\[
         \|h_1L_2+h_2L_1\|=O(\|L_1\|\|L_2\|m).
\]
The duplicate \(2\times2\) hidden block tends to a unitary, so some duplicate herald is bounded below. Orthogonality expresses \(h_j=-\langle L_j,V\rangle\) for \(j=3,4\), with \(V\) a bounded-coefficient linear combination of \(L_1,L_2\). The last estimate eliminates one of these vectors and gives \(V=\lambda D_n+o(m)\), with \(D_n\to D\) after phases. Unless both singleton overlaps vanish, projecting onto one nonzero overlap gives \(\lambda=O(m)\). Taking the ratio of limiting singleton coefficients, in arbitrary row representatives the resulting condition is
\[
             k=0,\qquad c_a\,\bar y=c_b\,\bar x .
\]
The completely orthogonal triple is retained by the tests. Passing to subsequences covers alternating choices of the diverging rows.

### The finite-lift scalar tests and interval proof

All the double-side branches require \(xk\bar y\) real and nonpositive. For the finite branch write \(t=|d_{\rm vac}|^2\) using a lift of the actual data representative \(D\). If \(t>0\), choose \(d=\sqrt t,\ R=\|D\|^2+t\). Orthogonal lifts are \(w=(D,d)/\sqrt R,\ a=(A,-\bar x/d),\ b=(B',-\bar y/d)\), allowing independent row scalings of \(a,b\). Then \(kt=-\bar x y\). For \(t=0\) one has \(x=y=0\), and the tests below retain this possibility. Put \(H_A=\langle A,M\rangle,\ H_B=\langle B',M\rangle,\ H_D=\langle D,M\rangle\) and
\[
 U_*=c_a\bar y-c_b\bar x,\qquad J=2R U_*,\qquad K=H_A\bar y-H_B\bar x .
\]
For projective derivative scale \(\gamma\ne0\) and \(u=(U,\xi)\), set \(\zeta=\langle w,u\rangle/\sqrt R\). The derivative equations imply \(U=\gamma M/2-\zeta D\) and \(\langle a,u\rangle=\gamma R c_a,\ \langle b,u\rangle=\gamma R c_b\). Eliminating the vacuum coordinate gives \(\gamma J=\bar\gamma K\). When \(x\ne0\), substitution in the equation for \(\zeta\) gives
\[
 2R(\zeta+\bar\zeta)=\bar\gamma(H_D+tH_A/\bar x)-2\gamma tR c_a/\bar x .
\]
Its reality implies \(\gamma\bar L=\bar\gamma L\), for \(L=H_D+tH_A/\bar x+\overline{2tR c_a/\bar x}\). Thus \(JL=K\bar L\). The verifier first tests the cleared necessary identity
\[
 |2(\|D\|^2 k-\bar x y)U_*|=|kK|.
\]
This holds also at \(k=0\) by direct multiplication. The second identity is used only for separated nonzero pivots. The union with the two routed-singleton cases and the two-divergent case is tested before discarding any box. The completely orthogonal case survives these algebraic filters.

For numerical controls an independent script constructs physical first derivatives, recovers their projective rays, checks both cleared scalar identities and the two real ranks \(7,7\), and follows a two-divergent-row unitary arc. A separate algebra review re-derived the conjugations in the last equation, the routed-singleton coefficient indexing, and the zero-pivot behavior. Sample flags alone played no role in the exclusion.

The interval implementation finds a flex of the exact decimal cubic with strict Krawczyk inclusion. It completes the square in the flex-tangent coordinates, isolates the three distinct roots of a monic cubic, and transforms covectors back to the physical inner product. Shifting one torsion root to the origin puts the curve in the form
\[
 y^2=x(x^2+a x+b),\qquad P+T=(b/x,-b y/x^2).
\]
The two tangents and their joining line are polynomial pairs \(p(x)+yq(x)\) up to chart scales. With \(r=A\times B',u=B'\times D,w=D\times A\), the homogeneous coefficients are obtained by polarizing \(F\): the components of \(M\) in \((D,A,B')\) are \(6F(r,u,w),3F(u,u,w),3F(u,w,w)\). The other two are \(c_a=3F(w,r,r),c_b=3F(u,r,r)\). All have the same cubic-reconstruction factor \(\det(D,A,B')^3\). At its zeros these formulas only weaken the test. The flex collision itself was treated separately.

Use the inner square \(|\Re x|,|\Im x|\le4\), three root charts \(x=r+z^2\) with component half-width \(1/8\), and an outer chart \(1/x=z^2\) with half-width \(1/2\). Every inner box redirected to a root chart lies in \(|x-r|<1/64\). Points outside the inner square have \(|x|>4\). Each chart encloses both signs, including all branch points. At a dyadic center the code constructs a degree-15 approximate square root \(y_0\) and validates it on a complex disk containing the box. If \(\inf|y_0|=l>0\) and \(\sup|g-y_0^2|=e<l^2/2\), one branch differs from \(y_0\) by at most \(e/l\), from the square root near 1 of \(g/y_0^2\). Polynomial tails and the two resulting signs are bounded separately with outward-rounded Arb arithmetic at 192 bits. Certificates use interval inclusions or inequalities separated from zero. The counts above are from the full run with depth cap 24: 1,039,596 excluded leaves and 453 root-chart redirects. An entire second run with the nearest-binary64 target produced the same 15 individual chart counts and zero pending boxes. Crossing either time or depth would have registered pending boxes.

## Distinct sides with zero common herald scale

For bounded vacuum entries and \(s=0\), the four unit rows span data plus vacuum, so their \(4\times3\) normalized data matrix is an isometry from the data space. At a pair \(P,Q=P+T\) of opposite vertices, the two vectors of four side evaluations have disjoint supports. Therefore \(P\perp Q\) in the **physical** Hermitian metric. For the routed \(s=0\) case the three surviving data rows already form an orthogonal basis and give exactly the same conclusion. All three opposite pairs must satisfy this test, and three of the six vertices must be collinear.

Complexify by using independent \(P\in E,\ Z\in\bar E\). The equations are \(P\cdot(Z+\bar T)=0,\ (P+T)\cdot Z=0\) in physical coordinates, where addition denotes translation on the corresponding curve. Each defines a divisor of numerical multidegree \((3,3)\) on the product: translation changes the line bundle by a degree-zero twist. Their intersection number is \(3\cdot3+3\cdot3=18\). Eighteen distinct transverse points exhaust the compact product, even if one initially allows common components. Indeed if \(C\ne0\) were the common divisor, the residual intersection number would be \(18-2L\cdot C+C^2<18\), for the common ample numerical class \(L\). Here \(L\cdot C>0\) and \((L-C)\cdot C\ge0\) since effective divisors on an abelian surface can be translated to intersect properly. Simple transverse points are outside any common component.

For discovery, substitute \(P=C(x,y,1)\), \(P+T=C(bx,-by,x^2)\) and use the conjugate model for \(Z\). Track the four cubics with Julia/HC, **81 paths for each type**. Raw output had 25 candidate endpoints per type including affine-chart base points. A separate implementation evaluates the original equations and their analytic Jacobian with certified coefficients. It Newton-refines candidates and verifies disjoint four-complex-coordinate Krawczyk boxes of component radius \(10^{-20}\), with strict inclusion and a contraction bound below one. Each box used for the intersection count has \(xz\ne0\). Completeness comes from the intersection number; no assumption about untracked affine or infinite endpoints is needed.

| Torsion type | Distinct certified simple points | Possible physical vertices after conjugacy | Distinct triples tested | Conservative lower bound for \(|\det|\) in the chosen coordinates |
|---|---:|---:|---:|---:|
| 0 | 18 | 6 | 20 | 0.24446 |
| 1 | 18 | 2 | 0 | No triple |
| 2 | 18 | 6 | 20 | 1.13265 |

The compact orbit representatives at the end of this report replayed all 54 checks for both the exact-decimal and nearest-binary64 targets. The conjugacy filter keeps every box intersecting the real condition. It can overcount physical vertices. Every triple of retained points fails collinearity, excluding the entire noncollision zero-scale sheet at B.

## Distinct sides with one positive-scale routed row

Here there is a further reduction to **one complex elliptic-curve parameter and at most five candidates**. Choose an opposite pair \(P,Q\) with \(D,A,B'\) independent as above and put \(M=m_D D+m_A A+m_B B'\). The two sides through \(P\) are \(D+(p\pm H)A\), and those through \(Q\) are \(D+(q\pm J_0)B'\). The coefficient of \(D\) can be normalized to one: a tangent at \(P\) or \(Q\) cannot be an ordinary side with three distinct intersections. No ordinary side equals \(D\), which contains both opposite vertices. Thus
\[
       2(c_a p+c_b q)=m_D,\quad p^2-H^2=m_A/c_a,\quad q^2-J_0^2=m_B/c_b .
\]
Indeed \(F=c_a B'L_1L_2+c_b A L_3L_4\). Equivalently its four herald coefficients are \((-c_b/(2H),c_b/(2H),-c_a/(2J_0),c_a/(2J_0))\). For an ordinary quadrilateral all four slopes, \(H,J_0\), and \(m_A m_B c_a c_b\) are nonzero.

Relabel the routed side fourth. Put \(v=q+J_0,\ v'=m_B/(c_b v)\), \(p(v)=(m_D-c_b(v+v'))/(2c_a)\). Then \(h_{13}=h_{23}\) implies
\[
 \langle D+p(v)A,D+vB'\rangle=0,\qquad
 \bar v=R(v)=-\frac{\|D\|^2+p(v)\langle A,D\rangle}
                    {\langle D,B'\rangle+p(v)\langle A,B'\rangle}.
\]
For \(P\not\perp Q\) the \(2\times2\) Gram matrix between \((D,A)\) and \((D,B')\) is invertible by the cross-product identity. The rational map \(R\) then has degree two. The degree-four rational self-map \(\bar R\circ R\) has five fixed points on the projective line with multiplicity, where \(\bar R\) conjugates coefficients. Retain only genuinely anti-fixed roots, then impose \(h_{12}=h_{13}=h_{23}=-s,\ s\ge0\). Swapping the two sides through \(P\) does not affect these conditions. A physical control independently constructed from three unitary rows recovers \(s=0.08040527\) in the reconstruction gauge with residual below \(4\,10^{-15}\). For 18 numerical flags at B the 90 quintic roots yielded 34 anti-fixed candidates and no witness. This sample does not exhaust the elliptic parameter.

Two exceptional sets admit finite interval checks.

* At \(P\perp Q\), set \(d=\|D\|^2,\ g=\langle A,D\rangle,\ h=\langle D,B'\rangle\). The first equation factors as \((d+gp)(d+h\bar v)=0\). The zero-herald intersection calculation already contains every such opposite pair for B, independently of the other two pairs. In the retained boxes \(D,A,B'\) are independent and all needed divisors are nonzero. The quadratic for \(p=-d/g\) and the value \(v=\overline{-d/h}\) give \(18,6,18\) interval candidates across the three types. All fail the remaining Gram test, as verified by the zero-herald checker.
* A pair chart degenerates if \(P\) or \(Q\) is a flex. One may choose any of the three opposite pairs and label the routed row fourth. If all three orbits contain a flex, use the flex representative of each orbit. Collinearity of one lift implies the three flexes themselves are collinear since they lie in \(E[3]\) and \(T\notin E[3]\). The 3-division polynomial \(3x^4+4ax^3+6bx^2-b^2\), both \(y\)-values and the origin give all nine flexes. Outward-rounded determinants leave 12 collinear triples per torsion type. Build their four even-parity lines, evaluate the cubic on each line to recover \(c_i\), and test all Gram face pairs and all four possible routed rows. All **36 quadrilaterals** fail both ordinary and routed feasibility. This handles the all-flex case without assuming a conditioning bound at a flex.

The routed verifier also uses outward-rounded arithmetic on 27 dyadic squares in the elliptic parameter, each on both sheets. In the shifted Weierstrass coordinate the centers are $x=(k/4+1/16)+\mathrm{i}(l/4+1/32)$ for $k,l\in\{-1,0,1\}$. The checked half-widths range from 2⁻¹⁸ to 2⁻¹⁴. For each square the tests cover the entire slope sphere using the two charts v and 1/v, first imposing orthogonality and then the reality, sign and equality of the Gram entries. These small certified neighborhoods leave most of the parameter space open.

The remaining routed question is whether any point on one of the three curves outside these exceptions has an anti-fixed candidate passing all the Gram tests. The round-1 local minimum on this sheet does not answer that question. A concrete global route is to eliminate the remaining real Gram tests on the quintic and certify zeros on \(E\times\bar E\), or cover the elliptic parameter and both compact slope charts with intervals.

## Fidelity critical-point enumeration and the path gate

The inverse quadrilateral surface just constructed fixes \(F\). Differentiating fidelity on that surface alone gives a constant. To count critical points for **varying** outputs, use the same generic quadrilateral row gauge jointly with the Gram elimination. Let \(n_i\) be the independent complexified conjugate of \(m_i\), with \(m_{43}=n_{43}=1\) in a projective chart, and set \(h_{ij}=m_i n_j^{\mathsf T}\), \(K_{ij}=h_{ij}+s\) off the diagonal. A physical completion needs \(K_{ij}=-\alpha_i\bar\alpha_j\). For rows \(i,j\) and the complementary columns \(k,l\), each minor is
\[
 a_e+s b_e=0,\quad a_e=h_{ik}h_{jl}-h_{il}h_{jk},\quad
 b_e=h_{ik}+h_{jl}-h_{il}-h_{jk}.
\]
On the torus with no zero off-diagonal entries the bipartite incidence graph is the cube (four row and four column vertices, twelve edges). The six face binomials enforce rank-one factorization on its edges. Five faces generate its integral cycle lattice, since deleting one face leaves a planar disk and oriented face boundaries generate all cycle boundaries. On \(b_0\ne0\), eliminate \(s=-a_0/b_0\); the remaining four equations are \(C_e=b_0a_e-a_0b_e=0\). On the Hermitian slice also require \(s\) real positive and negative-signature factors for \(K\). For example a pivot test is \(u=-K_{21}K_{13}/K_{23}>0\) and \(uK_{ij}+K_{i1}K_{1j}=0\) for distinct \(i,j\ne1\). If all \(\alpha_i=0\), or some Gram edge or denominator vanishes, use the original completion equations directly. The generic chart's path lower bound already exceeds the gate.

Let \(A(m)\) be the Fock amplitudes of \(e_3(m)\). Put \(Z=A(m)\cdot\bar B,\ W=A(n)\cdot B,\ N=A(m)\cdot A(n)\). On \(N\ne0\), fidelity is proportional to \(ZW/N\). The reduced Lagrange system comprises the four \(C_e\) and the 22 coordinate equations
\[
             N\,\partial(ZW)-ZW\,\partial N+\sum_{e=1}^4\lambda_e\,\partial C_e=0 .
\]
The factor \(N^2\) is absorbed into the multipliers. This necessary stationarity system applies on the smooth complete-intersection locus. Critical outputs on chart boundaries, rank-deficient constraint loci and the smooth sheets above need separate treatment in an actual exhaustive calculation. No list of isolated ordinary roots alone could settle density.

For the 26 polynomial supports the verifier computes all constraint monomials and a subset of objective monomials modulo 97, using the actual target and Fock weights. Restricting unused coordinates to zero can only delete monomials. A nonzero coefficient in this specialization proves support in characteristic zero. Multiplier-tagged terms cannot cancel objective-only terms. One segment from each support gives an integer \(26\times26\) difference matrix with absolute determinant **1,727,471,751,516**. Its segment mixed volume is a lower bound for the mixed volume of the full Newton polytopes. The selected endpoint indices are embedded in the script. Replaying the bound requires only modular support arithmetic and an integer determinant. Therefore the standard polyhedral start system for this reduced KKT problem still exceeds the tracking gate by more than five orders of magnitude. This is formulation-dependent. It gives no lower bound on the number of physical critical points, nor on a future fibered or saturated solver. For the nearest-binary64 target, replaying the same indices in its own sorted modular supports yields a second exact lower bound of **126,434,522,311**. The finite Julia tracking reported here is confined to systems with three or 81 paths at a time.

### Reproduction

Run from this directory. The target verifier defaults to exact decimal strings. The flex verifier also provides the independent binary64 input conversion using its flag. The Python scripts use the existing research environment (python-flint 0.9.0). The local package sources pinned the Julia and Python versions. The available documentation index did not supply a matching NumPy 2.5.5 snapshot, so the numerical control uses its installed polynomial implementation and the public NumPy polynomial documentation. The Julia scripts use the local Julia 1.13.4 and HomotopyContinuation 2.24.1 environment. Julia supplies approximate discovery starts, and the zero-herald proof uses an interval implementation of the unsimplified Jacobian independently of Julia. [HomotopyContinuation documentation](https://www.juliahomotopycontinuation.org/) · [python-flint documentation](https://python-flint.readthedocs.io/) · [NumPy polynomial roots](https://numpy.org/doc/stable/reference/generated/numpy.polynomial.polynomial.Polynomial.roots.html)

~~~sh
export JULIAUP_DEPOT_PATH="$PWD/jl/juliaup_depot"
export JULIA_DEPOT_PATH="$PWD/jl/julia_depot"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
export CODEX_B_STORAGE=decimal
py='python3'
timeout 480 jl/juliaup/bin/julia -t1 --heap-size-hint=1400M --project=jl/hcenv codex2_quadrilateral.jl
timeout 120 "$py" codex2_critical.py
timeout 120 "$py" codex2_flex.py
timeout 120 "$py" codex2_flex.py --binary64
timeout 120 "$py" codex2_limits.py
timeout 2450 "$py" -u codex2_tangent_cover.py --seconds 2380
timeout 535 "$py" -u codex2_zero_herald.py
timeout 60 "$py" codex2_zero_herald.py --from-report
timeout 120 "$py" codex2_special_flags.py
timeout 120 "$py" codex2_anchor_boxes.py
timeout 120 "$py" codex2_routed.py
timeout 150 "$py" codex2_routed.py --interval
shasum -a 256 -c SHA256SUMS_codex.txt
~~~

The modular exclusion, interval cover, and intersection-number argument address exact membership in specific closed limiting configurations at B. They assign no common numerical infidelity floor to all smooth circuits. To settle B, the generic positive-scale routed test and the ordinary four-real-dimensional inverse test must both be exhausted, including zero Gram pivots, or a positive physical inverse must be validated. A certified exclusion from the entire projective closure would imply a positive gap by compactness. Round 1 remains the source of the sharpest verified upper bound.

### Compact root seeds for independent replay

These 17 approximate orbit representatives give all 54 opposite-pair intersection points after simultaneous torsion translation and interchange of the conjugate factors. Each line gives the type followed by real and imaginary parts of x,y,z,w. The interval verifier refines the numbers before testing strict inclusion. Run `codex2_zero_herald.py --from-report` to reproduce the point, collinearity and routed-exception certificates without a Julia solve.

<!-- vertex orbit seeds -->
~~~
0 0.14722293609 -0.12895447813 0.051987292739 -0.24451870093 -0.0062145625013 -0.037980402189 0.061033513621 0.056168717157
0 0.12356015353 0.071278938782 -0.041865807457 0.047753813365 1.0829598649 -0.5581998394 1.508363712 -0.74776990584
0 0.19494031417 0.079054241041 -0.13984278882 0.012121467989 -0.21008193099 0.28399762241 0.41385552844 -0.22713556307
0 -0.037158026138 0.082058088711 0.096332537985 -0.091835790315 -0.037158026138 -0.082058088711 0.096332537985 0.091835790315
0 0.20958098208 -0.12162417382 0.12701172546 -0.25763409546 0.20958098208 0.12162417382 0.12701172546 0.25763409546
0 0.15882659785 0.035577166402 -0.096190648227 0.070848305196 0.15882659785 -0.035577166402 -0.096190648227 -0.070848305196
1 0.0079128010214 -0.028999620338 -0.062935180012 0.046318730746 -0.14457589868 0.032542853406 0.075286750725 0.07289668428
1 -0.11579472137 -0.36804789685 -0.17043846236 -0.3486228342 -0.14594985805 0.096209081907 0.060545148804 -0.010627512864
1 -0.30188761161 0.08265649518 -0.20791748321 0.18739825542 -0.11264920073 0.06284400705 0.038542757341 0.062345670715
1 -0.24213836609 -0.047873774167 0.17373550154 -0.060469754501 -0.40390240236 -0.12144761379 0.2833389763 0.23083477437
1 0.25993014923 -0.20961795264 0.36069457922 -0.30672251495 0.25993014923 0.20961795264 0.36069457922 0.30672251495
2 -1.484240561 3.6576199584 -9.8581800019 0.27436521422 1.069230629 0.38532384842 -0.088671836034 -0.1916029338
2 -0.086561726232 -0.44365641056 -0.48937174249 0.69290898694 1.0856205216 0.50836443726 0.082641385392 0.083588231518
2 1.3429906529 -0.51934794959 -0.19275458715 0.038494251161 1.3429906529 0.51934794959 -0.19275458715 -0.038494251161
2 1.2527892616 -0.87802798993 -0.025942081303 -0.44328065576 1.2527892616 0.87802798993 -0.025942081303 0.44328065576
2 -0.065236650514 -0.25634034081 -0.276530082 0.59105069684 -0.065236650514 0.25634034081 -0.276530082 -0.59105069684
2 1.4540819854 -0.85881200799 0.24453018006 -0.51188417901 0.94924397458 0.50753209224 0.21166478584 0.096801164207
~~~
