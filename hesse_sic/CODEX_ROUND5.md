# Qutrit projective simulation, round 5

**PARTIAL RESULT · 26 November 2026.** Every finite-outcome qutrit POVM has
\[
 v^*(E)\ \ge\ \frac{13351}{20000}=0.66755>\frac23 .
\]
All five-outcome cyclically covariant qutrit POVMs have visibility at least \(43/50\), and all six-outcome cyclically covariant ones have visibility at least \(41/50\). These guarantees include mixed effects. The flagged qubit family with one pole and one regular latitude ring has visibility at least \(399/500=0.798\) throughout, including the five- and six-effect cases. Among flags of four equal-weight pure qubit effects, the exact minimum is 0.798452204471364…, attained only at the flagged SIC. All these family bounds exceed \(h=(1+4\cos(\pi/9))/6\). The unrestricted five- and six-effect problems at \(h\) remain open.

Of the **4,795** boxes in the reviewed frontier, **1,283** remain. Of the **5,053** pieces in the more finely divided round-4 frontier, **1,499** remain. The counts record whole boxes removed on each input partition. The updated partition retains the previously certified Hesse cell and nine-ray extremal box. The spectral bound also tightens every surviving box to the chart-coordinate cube of radius \(17/40\), rounded outward.

## Problem, sources and provenance

For \(p_i=\operatorname{tr}E_i/3\), the target is \(\Phi_t(E_i)=tE_i+(1-t)p_iI\). A simulation randomly selects an orthonormal basis on the qutrit and classically assigns its outcomes. Random selection uses no information about the input state. The upper endpoint \(v^*(\mathrm{Hesse})=h\) and the original conjecture are recorded in STATEMENT.md. The original paper also constructs the flagged qubit SIC simulation. That example occurs at one latitude in §4 below. [Cobucci et al., paper and supplement](https://arxiv.org/abs/2508.03652)

The qutrit unit-trace lemma implements every triple of positive unit-trace operators summing to \(I\) by randomized projective measurements. Binary effects are implemented in their eigenbasis. Both facts are used below. The dimension-independent noisy simulation result and the hierarchy for individual POVMs address related bounds. A search of the primary literature for unrestricted qutrit visibility, five- and six-outcome harmonic POVMs, and the Hesse conjecture found no resolution of the general case. No priority claim is made. [Oszmaniec et al.](https://arxiv.org/abs/1609.06139) · [Kotowski and Oszmaniec](https://arxiv.org/abs/2501.09339) · [Brinster et al.](https://arxiv.org/abs/2511.04446)

REVIEW_codex_astra.md identifies CODEX_ROUND3.md as its subject. It accepts the half-visibility theorem, the \(5/6\) rank-one four-label theorem and the 4,795-box frontier. CODEX_ROUND4.md has a later \(0.66054\) bound and a subdivision with 5,053 remaining pieces. The round-5 computations replay the earlier certificate inputs they use. A fresh Astra CLI call failed during local app-server initialization with “Operation not permitted”. Round 5 has no independent referee verdict.

## 1. A four-label protocol above two thirds

**Input from round 4.** Write \(E_i=3p_iP_i\) for a rank-one frame and discard zero probabilities. Its three-slot protocol at \(c=659/1000\) samples triples against the reference product law \(p_ip_jp_k\), with a tuple-dependent scalar mass. On \((i,i,i)\) the label \(i\) is constant with mass at least \(1/4\) in those units. On each ordering of \((i,i,j)\), \(j\ne i\), the binary complement assigned to \(i\) dominates \(0.044 I\). Subtracting that much scalar effect leaves a positive binary branch. These are the coincident-ray and all-equal certificates of round 4. Thus an exactly selectable constant mass at \(i\) equals
\[
 s_i=p_i a(p_i),\qquad a(p)=0.132p+0.118p^2,\qquad S=\sum_i s_i .
\]
The surviving projective branches have total mass \(1-S\) and effects \(R_i=cE_i+b_iI\), \(b_i=(1-c)p_i-s_i>0\). Terminating decimals throughout the certificates denote rationals.

**Label-dependent repair.** Choose \(\lambda=1-c/t\) for the desired visibility \(t\). The unnormalized target is \(cE_i+(1-c-\lambda)p_iI\), of common mass \(1-\lambda\). On a surviving triple retain an output \(i\) with probability
\[
 f_i=\min\{1,(1-c-\lambda)p_i/b_i\}.
\]
On rejection use a fourth label sampled from a fixed distribution defined below. For each \(i\), add a binary branch of mass \(3c(1-f_i)p_i\). Measure \(P_i\), output \(i\) on success, and use the same default distribution on failure. It suffices that
\[
 S-\lambda\ \ge\ C_{\rm bin}:=3c\sum_i p_i
           \frac{(\lambda-a(p_i))_+}{1-c-a(p_i)}.                 \tag{1}
\]
Fill the remaining mass \(S-\lambda-C_{\rm bin}\) with a default outcome. Binary tests can be sampled from their precomputed weights.

Indeed the retained effects and binary successes give precisely \(cE_i+f_i b_i I\). The effects of *all* rejected outputs, binary failures, and unspent mass sum to \((\sum_i\beta_i)I\), where \(\beta_i=(1-c-\lambda)p_i-f_i b_i\ge0\). This follows by subtracting the retained effects from the available common mass \(1-\lambda\). In particular the signal lost from each retained label is restored by the test for the same ray. Assign the pooled outcomes with probabilities \(\beta_i/\sum_j\beta_j\), omitting this assignment if its total is zero. Divide every branch mass by \(1-\lambda\). This gives \(\Phi_t(E_i)\) exactly. Sampling the default before the measurement gives a joint branch on at most the original three labels and one further label.

**Exact scalar certificate.** Let \(N\) be the bound on the number of rays, padding with zero weights. Each \(p\) belongs to \([0,1/3]\). The contribution to the left minus the right of (1) is
\[
 H(p)=p\left[a(p)-\lambda-
             3c\,\frac{(\lambda-a(p))_+}{1-c-a(p)}\right].
\]
For each row below the verifier proves \(H(p)\ge m(p-1/N)\) on the full interval. Summing gives (1), including the zero-weight boundary.

| \(N\) | certified \(t\) | slope \(m\) |
|---:|---:|---:|
| 5 | 0.675600 | 0.07558 |
| 6 | 0.672460 | 0.06012 |
| 7 | 0.670300 | 0.04979 |
| 8 | 0.668740 | 0.04242 |
| 9 | **0.667550** | 0.03692 |

Put \(L=p(a-\lambda)-m(p-1/N)\). The two polynomials checked are \(L\) and \((1-c-a)L+3cp(a-\lambda)\). Their nonnegativity proves both smooth branches of the inequality, since the denominator stays positive. On each of 128 equal closed intervals the checker converts power coefficients to Bernstein coefficients by rational arithmetic. All coefficients are strictly positive. It separately constructs the retained effects, pure-ray successes, failure pool and final marginals on exact five-, six- and nine-ray complex frames. Each example uses nonconstant retention probabilities.

Every finite POVM can be spectrally refined. The polytope of nonnegative weights on its fixed pure rays summing to \(I\) has vertices supported on at most nine rays, by real linear independence in the Hermitian matrices. Mixing the vertex simulations and restoring labels proves the global result. For arbitrary-rank POVMs with at most five or six labels there is a better count. At an extreme point \(\sum_i\operatorname{rank}(E_i)^2\le9\) by the supported perturbation argument. Two rank-two ranges intersect and permit transfer of a projector, and a full-rank effect at an extreme point stands alone. Spectral refinement therefore needs at most six or seven pure effects respectively. The two unrestricted label-count bounds are **0.67246** and **0.67030**. For rank-one inputs the first two rows apply directly.

**Limits and cross-check.** On equal weights the prescribed scalar reserve is \(S=a(1/N)\), hence (1) requires \(t\le c/(1-S)\). Already for \(N=5,6\) this is below \(0.69\). Reoptimizing the thinning probabilities inside this fixed reserve cannot close these strata at \(h\).

The independent construction in codex_round5_joint.py first removes scalar masses and converts surplus into an extra projective test. If \(s_i\ge\ell p_i\), keep the triple residues and use \(\tfrac32(s_i-\ell p_i)\) units of binary branches with default \(i\). Draw \(d\) from \(p\), output \(d\) on the \(P_d\) outcome and \(i\) otherwise. The summed effects are
\[
 (c+g)E_i+(1-c-\ell)p_iI,\qquad g=(S-\ell)/2 .
\]
The branch mass is \(1+g-\ell\). This works for mixed densities as well by simulating the corresponding binary effect. For three distinct labels, the 65 round-4 controls remain positive after subtracting \(4\cdot10^{-6} I_9\) before normalization. Thus \(10^{-6} I\) per original slot can also be reserved while preserving the common unit-trace triple condition. Full four-slot enumeration at \(\ell=0\) verifies branches with four distinct nonzero effects and all labelled marginals. The simpler construction gives an alternative global \(0.663401\) using round-4 small-label deletion. For the replay table, \(b=3\sigma\) with \(\sigma=0.032\) for \(N\le6\) and \(0.044\) thereafter. At minimum probability \(x\), set \(\ell=bx+(1/4-b)x^2\) and \(G(x)=x\ell\). Jensen gives \(S\ge G(x)+(N-1)G((1-x)/(N-1))\). The resulting visibility is increasing in \(x\): the sign of its derivative is the sign of \((1-t)S'+(3t-1)\ell'\), and the script verifies \((3c-1)b>(1-c)G'(1/(N-1))\), with \(t\ge c\). The deletion estimates and square-root roundings are replayed at each cutoff. The \(0.66755\) proof above needs no deletion induction.

## 2. All cyclically covariant five- and six-outcome measurements

Suppose a unitary \(D\) sends each label to the next in a single cycle of length \(n=5\) or 6. We may take \(D^n=I\): \(D^n\) commutes with all effects and its spectral calculus supplies a commuting inverse \(n\)-th root. In an eigenbasis write the characters \(k_1,k_2,k_3\) modulo \(n\), with \(\zeta=e^{2\pi i/n}\). For distinct characters the basic rank-one frame has columns \(v_j=(\zeta^{jk_r})_r/\sqrt n\). Translation and multiplication of character indices by a unit, and permutation of coordinates, preserve the simulation problem. Enumeration of all triples gives one orbit \(012\) for five and three orbits \(012,013,024\) for six. The six-character triples \(012\) and \(024\) each produce a union of two orthonormal bases with weights \(1/2\), allowing repetitions.

For each remaining orbit codex_round5_cyclic.py gives a **single four-label POVM** \(F_0,\ldots,F_3\). It mixes three labelled bases at rational probabilities, with supports \(012,013,013\). Two Gaussian integer vectors per basis specify rational Gram–Schmidt projectors, with the third obtained by complementation. All four effects have positive trace. Translate this measurement uniformly by \(D^j\), translating its labels by \(j\). Its label-zero seed, multiplied by \(n\), is \(\sum_lD^{-l}F_l D^l\), with unit diagonal. Average also with the conjugated, label-reflected protocol to obtain real off-diagonal entries \(b_{12},b_{13},b_{23}\).

To reach visibility \(t\), it suffices to multiply these entries by \(r_{ij}=t/b_{ij}\). A random diagonal sign unitary does so with probabilities \((1+\sum_{i<j}\eta_{ij}r_{ij})/4\) for the four pair-sign patterns \(\eta_{12}\eta_{13}\eta_{23}=1\). The checker proves all four probabilities positive, at \(t=43/50\) for five and \(41/50\) for six. Every arithmetic comparison is rational. It brackets \(\cos(2\pi/5)\) by its quadratic and brackets the positive sine by squaring. For six the cosine is \(1/2\). A telescoping bound for powers through five keeps each real moment within \(4\cdot10^{-10}\) of its rational evaluation. Covariance now gives the target at every label.

For *mixed* seeds with distinct characters, \(C=nE_0\) is a complex correlation matrix. Each such \(3\times3\) matrix is a convex combination of phase rank-one matrices: a rank-\(r\) Gram representation admits \(r^2\) Hermitian perturbation parameters against three diagonal constraints, so an extreme point has \(r^2\le3\). Diagonal unitary rotations and mixing of the simulation above give the result for \(C\).

With a repeated character, normalization forces the corresponding diagonal block of \(nE_0\) to be the identity. A basis rotation in the multiplicity-two space leaves one inert coordinate and an equatorial qubit polygon with Bloch radius at most one. If all characters coincide the measurement is uniform. For a polygon of period \(m\ge2\), pair vertex \(j\) with \(j+\lfloor m/2\rfloor\) and measure along the normalized difference of their Bloch vectors. Average the ordered pairs uniformly, giving the two ends opposite basis outcomes. Summing the two appearances of a vertex gives planar visibility \(\sin(\pi\lfloor m/2\rfloor/m)\), at least \(\sqrt3/2\); repeated labels of the same direction can be split uniformly. Assign the inert axis uniformly in every basis. The trace per qutrit label is \(3/n\), so this produces exactly the specified qutrit white noise, with further dilution as necessary.

Every **unitarily outcome-transitive five-outcome POVM** has such a cycle. Its finite permutation image has order divisible by five, so contains a 5-cycle by Cauchy's theorem. For six, the single-cycle assumption is part of the result. Both bounds extend to noncovariant neighborhoods. If \(E^0\) is one of these normalized references, then \(v^*(E)\ge4/5\) whenever \(\max_i\|E_i-E_i^0\|\le1/150\) for five or \(1/500\) for six. In §5's all-witness bound take \(p_i=1/n\) and \(s=43/50\) or \(41/50\); in both cases the stated radius is smaller than \((1-(4/5)/s)/(2n)\).

## 3. A four-label erasure for five arbitrary rays

Let \(V=[v_i]\) have orthonormal rows, \(w_i=\|v_i\|^2>0\), and let \(g\) be a random unit vector obtained by uniform selection from an orthonormal basis of \(\ker V\). Put \(n>3\), \(L=n+2k\), where \(0\le k\le1/\sqrt{1-\min_i w_i}\). For each possible deleted label \(j\), take a unit phase \(u\) with mean \(-kg_j\), which exists since \(|g_j|^2\le1-w_j\). Weight this phase law by \(|1-u\bar g_j|^2/(L+1)\), summing over \(j\). The branch applies the unitary
\[
 I-(g-u e_j)(g-u e_j)^*/(1-u\bar g_j)
\]
on the column index, followed by deletion of column \(j\). Unitarity follows by expanding the product, using \(\|g-u e_j\|^2=2-u\bar g_j-\bar u g_j\); column \(j\) maps to a multiple of \(g\) and vanishes after applying \(V\). Every remaining branch is a normalized \((n-1)\)-ray frame. Zero-mass phases are omitted.

For \(i\ne j\) its \(i\)-th column has numerator \(v_i+u(\bar g_i v_j-\bar g_j v_i)\) over \(1-u\bar g_j\). In the sum of outer products, the constant terms give \((n-1)E_i\), the two cross terms \(2kE_i\), and the quadratic term \(E_i+|g_i|^2 I\), since \(Vg=0\). Averaging over \(g\) therefore gives
\[
 M_i=\frac{L E_i+h_i I}{L+1},\qquad h_i=(1-w_i)/(n-3).
\]
The total mass is one. For \(n=5\) simulate each four-ray branch at \(s=5/6\). Scaling the resulting tuple and adding constant-label branches realizes \(\Phi_t(E)\) for
\[
 t\le \frac{Ls}{L+\max_i(h_i/p_i)} .
\]
Indeed the remaining coefficient of \(I\) per label is nonnegative precisely under those inequalities. The scaling factor \(t(L+1)/(Ls)\) is at most one since \(\sum h_i=\sum p_i=1\). In particular **all equal-weight five-ray qutrit frames**, including the noncovariant ones, have \(v^*>0.742\) (take \(k=79/50\)). An independent rational enumeration checks mass, every normalized reduced frame and the full averaged tuple for real five- and six-ray examples. The algebra above includes complex frames. This erasure estimate leaves a gap to \(h\) even at equal weights.

## 4. A continuous flagged family through the qubit SIC

Take a qubit with a south-pole Bloch vector and \(m\ge3\) ring vectors \((\sqrt{1-a^2}\,e_j,a)\) where the \(e_j\) are a regular planar \(m\)-gon. The latitude parameter is \(0\le a\le1\). Give the pole trace \(2a/(1+a)\) and each ring label trace \(2/[m(1+a)]\); the qubit effects sum to \(I_2\). Adjoin an orthogonal qutrit flag projector as one further outcome. The trine ring has five qutrit labels, the square ring has six. The tetrahedral qubit SIC is the trine latitude \(a=1/3\).

Set \(t=399/500\), \(\epsilon=(1-t)/3\), \(\lambda=1-\epsilon\), \(s=t/\lambda\), \(\gamma=\epsilon/\lambda\). In a selected pair of qubit labels use qutrit effects
\[
 [\,\lambda(I+U\cdot\sigma)/2\,]\oplus\epsilon,\quad
 [\,\lambda(I+V\cdot\sigma)/2\,]\oplus\epsilon .
\]
Assign their complement to the flag. These are three positive trace-one effects whenever \(|U|,|V|\le1\) and \(|U+V|\le2\gamma\); the flag-axis entry of their complement is \(1-2\epsilon>0\). The unit-trace lemma implements the branch. It suffices to have the correct label inclusion probabilities (their specified traces) and conditional mean Bloch vectors \(s n_i\). The flag marginal follows by completeness.

Use a uniformly random pole–ring pair with total probability \(2a/(1+a)\); otherwise use a uniformly rotated farthest-separated ring pair, including the reflected orientation with equal probability. Each ring label has conditional pole-pair fraction \(a\) and ring-pair fraction \(1-a\).

* For a pole–ring pair at direction \(e\), use \((u e,-s)\) for the pole and \((v e,z)\) for the ring. Choose \(q\in[0,1]\), \(z=s-2\gamma q\),
\[
 v=\min\{\sqrt{1-z^2},\sqrt{1-s^2}+2\gamma\sqrt{1-q^2}\},
 \qquad u=-\min\{v,\sqrt{1-s^2}\}.
\]
These satisfy the three branch inequalities; the pole's mean horizontal component vanishes.
* For the trine ring pair, use horizontal vectors \(x b\pm y d\) along the common unit bisector and the unit difference direction, assigning the difference sign toward each label. Both vertical components equal \(z_B=2\gamma q\,a/(1-a)\). Set \(x=\sqrt{\gamma^2-z_B^2}\), \(y=\sqrt{1-\gamma^2}\). Then both norms are one and the pair sum has norm \(2\gamma\). Averaging the two partner choices gives horizontal component \((x+\sqrt3\,y)/2\) along the selected ring vector. Its averaged vertical component under both branch types is \(az+(1-a)z_B=sa\).

It remains to attain the ring's requested horizontal component. The sufficient inequality is
\[
 av+(1-a)(x+\sqrt3\,y)/2 \ \ge\ s\sqrt{1-a^2}.                 \tag{2}
\]
Scale **all horizontal components** in both branches by the same number in \([0,1]\) to get equality; the upper norm constraints persist. At \(a=1\) use \(q=z_B=0\) and omit the zero-probability ring-pair branch. At \(a=0\) omit the pole-pair branch.

The verifier selects \(q\) from \(\{0,\ldots,64\}/64\) on each interval. It uses the upper latitude for \(z_B\) and the lower latitude for the right side of (2), rounding every square root in the indicated safe direction by integer square root at denominator \(2^{72}\). A lower bound for the left side after that substitution is affine in \(a\), so testing its two endpoints suffices. **92 closed intervals cover \([0,1]\)**, with maximum bisection depth nine and strict certified slack. Numerical tuning of \(q\) has no role in the acceptance test.

For a regular \(m\)-gon, let \(\theta=2\pi\lfloor m/2\rfloor/m\). The ring-pair coefficient becomes \(x\cos(\theta/2)+y\sin(\theta/2)\). This concave function on \([\pi/3,\pi/2]\) is at least the smaller endpoint value. Here \(y\ge(x+\sqrt3 y)/2\) since \(x\le\gamma<(2-\sqrt3)\sqrt{1-\gamma^2}\). Thus the same certificate works. For diametrically opposite vertices use a perpendicular horizontal bisector with a random sign, or omit its \(x\) component. The desired mean and all upper norm bounds persist. Classical splitting of any of these outcomes also preserves the result.

### Exact minimum for every balanced four-ray qubit frame with a flag

There is a stronger conclusion for a different five-outcome family. Take **any** qubit rank-one four-effect frame with all traces \(1/2\) and adjoin the orthogonal flag. Its minimum critical visibility over all such frames is
\[
 t_0=0.798452204471364\ldots,\qquad
 (1+3\sqrt3)t_0-1=\sqrt{6+12t_0}.
\]
Only the tetrahedral qubit SIC attains it, up to unitary equivalence and labelling. The individual tetrahedral simulation and its numerical SDP comparison are in the original supplement; here the proof covers the full balanced family and supplies an analytic matching support witness for the minimizing example. [Cobucci et al., supplementary flagged-SIC construction](https://arxiv.org/abs/2508.03652)

**Lower bound and rigidity.** The four unit Bloch vectors have sum zero. The three vectors \((n_0+n_i)/2\), \(i=1,2,3\), are pairwise orthogonal: for distinct \(i,j\), square \(|n_0+n_i+n_j|=1\). Their sum is \(n_0\). Extend any zero axes to orthogonal coordinates. The four vectors are therefore the even sign changes of one vector \((a,b,c)\). This includes all degeneracies.

Use the same pair-and-flag branches as above. For each coordinate \(k\), choose uniformly one of the two label pairs obtained by flipping the other two coordinates. Given a vector \(U\) in the unit ball with \(|U_k|\le\gamma\), use for each selected label the corresponding even sign change of \(U\). The two assigned vectors sum to a vector of length \(2|U_k|\). Each label occurs with probability \(1/2\), exactly its trace. Mixing choices of \(k,U\) allows every conditional mean for label zero in
\[
 K_\gamma=\operatorname{conv}\bigcup_{k=1}^3
       \{U:\ |U|\le1,\ |U_k|\le\gamma\}.
\]
The means for the remaining labels have the required sign changes. In particular one can simulate whenever \(s n_0\in K_\gamma\).

For a unit test direction \(b\), take \(k\) minimizing \(x=|b_k|\), so \(x\le1/\sqrt3\). The support in that direction from the \(k\)-th set is one if \(x\le\gamma\), and otherwise is \(\gamma x+\sqrt{1-\gamma^2}\sqrt{1-x^2}\). The latter decreases strictly for \(x>\gamma\). For \(0<\gamma<1/\sqrt3\) the centered inradius of \(K_\gamma\) is thus
\[
 \kappa(\gamma)=\gamma/\sqrt3+\sqrt{2/3}\sqrt{1-\gamma^2}.
\]
Only directions with three equal absolute components attain this support. At the stated \(t_0\), \(s=3t_0/(2+t_0)=\kappa((1-t_0)/(2+t_0))\); multiplying through gives the displayed root equation. Every frame is covered. If the absolute components of \(n_0\) differ, \(s n_0\) is interior: equality in any supporting direction would require both \(b=n_0\) and equal absolute components of \(b\). The strict support gap on the compact unit sphere persists at a slightly larger visibility by continuity of the displayed support formula. Equality of all three absolute components gives exactly the regular tetrahedron.

**Upper witness at the tetrahedron.** Use \(\gamma=(1-t_0)/(2+t_0)\) and put
\[
 R=\sqrt{\frac{2}{3(1-\gamma^2)}},\quad
 y=1/\sqrt3-\gamma R,\quad d=-7/25,\quad c=d+y-R .
\]
Assign the four qubit labels scores \(W_i=(cI+n_i\cdot\sigma)\oplus d\) and the flag score zero. The maximum labelled-projective score is \(2y+2d\). To prove the upper inequality it suffices to inspect the possible labels of three basis outcomes.

* For two distinct qubit labels and the flag, all three projectors have trace one. Write \(n_i=e/\sqrt3+\sqrt{2/3}\,m,\ n_j=e/\sqrt3-\sqrt{2/3}\,m\) for orthonormal \(e,m\). The matrix \(Y=y(I+e\cdot\sigma)\oplus0\) is positive, and \(Y+dI_3\succeq W_i,W_j\) since \(|n_i-ye|=|n_j-ye|=R=y+d-c\). The score is at most \(\operatorname{tr}Y+2d=2y+2d\).
* With a flag and just one distinct qubit label, the score is at most the sum of the positive eigenvalues of \(W_i\), namely \(1+c<2y+2d\). The all-flag score is zero.
* Without the flag, at most three tetrahedral labels occur. Compress the PVM to the qubit plane; its positive effects sum to \(I_2\). Pick a tetrahedral label \(l\) absent from the basis. Each used \(n_i\) has distance \(\sqrt{8/9}\) from \(-n_l/3\). Subtracting the common traceless Pauli score \((-n_l/3)\cdot\sigma\) leaves a total vector part at most \(2\sqrt{8/9}\). Thus the score is at most \(2c+d+2\sqrt{8/9}<2y+2d\).

In the saturating pair-and-flag branch take \(U,V=\gamma e\pm\sqrt{1-\gamma^2}\,m\), averaging the six edges uniformly. Its two qubit effects are supported in the kernels of \(Y+dI_3-W_i\) and \(Y+dI_3-W_j\), and the flag effect is supported in \(\ker Y\). The conditional means are \(\kappa(\gamma)n_i\) by tetrahedral symmetry, or by averaging the three coordinate choices above. Hence the target at \(t_0\) attains the support bound. Its score as a function of \(t\) has slope \(2+2(c-d)/3>0\), excluding every \(t>t_0\). codex_round5_balanced.py checks the strict signs and brackets the root to width \(2\cdot10^{-15}\) with integer-square-root enclosures. The root equation, support identities and saturation are exact. A separate 85-digit enumeration of the six edge branches reconstructed all five marginals to maximum error \(10^{-85}\) and rechecked the witness score.

### A full five-parameter box of asymmetric flagged tetrahedra

The edge construction also works without equal weights or axial symmetry. For a qubit tetrahedron write \(w_i\) for its traces and \(n_i\) for its Bloch directions. For each edge \(ij\) let its mass be \(x_{ij}\), and let \(z_{ij,i},z_{ij,j}\) be the two unnormalized Bloch vectors on that branch. Sufficient conditions at \(t=159/200=0.795\) are
\[
 \sum_{j\ne i}x_{ij}=w_i,\quad \sum_{j\ne i}z_{ij,i}=s w_i n_i,\quad
 |z_{ij,i}|,|z_{ij,j}|\le x_{ij},\qquad |z_{ij,i}+z_{ij,j}|\le 2\gamma x_{ij}.
\]
These are directly the positivity and marginal conditions above. They make sense as conic tests for normalized control targets even if a control Bloch direction lies slightly outside the unit sphere.

Fix one ray at the south pole. Write the remaining three directions in stereographic coordinates \(n(u,v)=(2u,2v,1-u^2-v^2)/(1+u^2+v^2)\). Fix the first azimuth by taking its \(v=0\). The whole following product passes simultaneously:
\[
 u_1\in[.67,.75],\quad u_2\in[-.42,-.36],\ v_2\in[.55,.65],
 \quad u_3\in[-.37,-.29],\ v_3\in[-.67,-.61].
\]
The weights are the unique solution of \(\sum w_i=2,\ \sum w_i n_i=0\). All are positive throughout. This has the full five shape parameters of the flagged four-ray qubit tetrahedron modulo rotations.

To justify interpolation write ray \(i\) as \((d_i,b_i)=(1+u_i^2+v_i^2,\,2u_i,2v_i,1-u_i^2-v_i^2)\); the pole uses \(d_0=1,b_0=(0,0,-1)\). Let \(\alpha_i\) be the signed three-column cofactor of the other \(b\)'s, with a common choice of orientation. The raw trace and raw Bloch coefficients are \(d_i\alpha_i,b_i\alpha_i\), of common mass \(M=\sum_i d_i\alpha_i/2\). All these expressions are separately linear in the four ray tuples. On an interval \([l,h]\) the quadratic Bernstein controls of the coordinate and its square are \((l,(l+h)/2,h)\) and \((l^2,lh,h^2)\). The tensor controls of the raw effect tuple thus follow by substituting the ray controls in the cofactor formula, including the common flag effect of mass \(M\). Normalizing a control gives exactly the weights computed by the displayed linear solve. The verifier checks one strict determinant sign throughout the controls and their positive weights and denominators; hence \(M>0\) in the same orientation throughout. Each physical target is a convex combination of normalized simulated controls, with weights proportional to the nonnegative Bernstein weights times their masses.

**All 243 controls passed.** CVXPY 1.9.3 proposes edge masses and Bloch vectors. The verifier rounds two independent masses and the first two endpoints incident to each vertex to dyadics, reconstructs the others from the exact linear equalities, and checks each squared norm strictly over the rationals. The optimizer supplies no acceptance tolerance. This box and the continuous balanced family still leave general imbalanced flagged tetrahedra outside the proof. [Versioned CVXPY norm documentation](https://github.com/cvxpy/cvxpy/blob/v1.9.3/doc/source/tutorial/functions/index.rst)

## 5. A smaller global frontier at the Hesse threshold

**Chart exclusion.** In the maximal-minor Cayley chart of round 3 write \(K=XX^*\), \(A=(I-K)(I+K)^{-1}\), \(Z=2(I-K)^{-1}X\). Cramer's rule gives \(|Z_{ij}|\le1\). Singular values \(x\) of \(X\) and \(z\) of \(Z\) share singular vectors and obey \(z=2x/(1-x^2)\). Since \(z\le\|Z\|_F\le\sqrt{18}<40/9\), one has \(0\le x\le4/5\). On this interval
\[
 \left|x-\tfrac9{40}z\right|\le\tfrac15 .
\]
After multiplication by \(20(1-x^2)\), the two inequalities reduce to \((2x-1)^2(5x+4)\ge0\) and \((4-5x)(2x+1)^2\ge0\). Hence \(R=X-9Z/40\) has operator norm at most \(1/5\). Each entry has \(|R_{ij}|\ge(|X_{ij}|-9/40)_+\). The squared lower bounds must sum to at most \(1/25\) in each row or column, and to at most \(3/25\) in total. Integer interval distances and downward-rounded moduli exclude **3,440** whole boxes. These exclusions certify infeasibility of the chart, independently of visibility.

**Support from two large effects, including arbitrarily small tail weights.** Any qutrit frame with two rank-one traces \(w_1,w_2\ge249/250\) has \(v^*\ge4/5\). Spectrally refine the remaining effects to rays \(P_j\) of weights \(w_j\). Let \(W=3-w_1-w_2\ge1\), \(M=\min(w_1,w_2,W)\), \(t=4/5\), and \(s_j=tW/M=:s\) for the tail. Start by setting aside a constant outcome mass \((w_i-M)/3\) at core \(i\), and \((W-M)w_j/(3W)\) at tail \(j\). These constants sum to \(1-M\). The remaining branch of mass \(M\) always selects both core labels and one tail label, the latter drawn with probability \(w_j/W\). Give the tail slot the trace-one effect \(I/3+s(P_j-I/3)\). Its marginal and the constant already give the full tail target.

For core 1, project its ray onto \(P_j^\perp\) and normalize to a rank-one projector \(R_j\), with any perpendicular choice for coincident rays. Then \(\|R_j-P_1\|=\sqrt{\operatorname{tr}(P_jP_1)}\). In each branch take the other two slots as \(I/3+s(R_j-I/3)\) and \(I/3+s(I-P_j-R_j-I/3)\). To reach the desired core-1 conditional mean \(I/3+(tw_1/M)(P_1-I/3)\), add its difference from the current mean to every core-1 slot, subtracting it from every core-2 slot. This correction is traceless. Its norm is bounded by
\[
 s\sqrt{(1-w_1)/W}+\tfrac{2t}{3M}|W-w_1|<(1-s)/3 .
\]
Indeed the mean squared projector distance is \(\operatorname{tr}(P_1\sum_{\rm tail}w_jP_j)/W\le(1-w_1)/W\); the checker uses \(W\le3-2(249/250)\), \(M\ge249/250\) and \(\sqrt{1-249/250}<8/125\). The corrected slots are positive and have unit trace. Core 2 follows by completeness. This gives support domination for every witness by an explicit simulating measurement. In the chart \(A^2=I-4K(I+K)^{-2}\succeq I-4K\). Two row squared-norm upper bounds \(\le1/1000\) therefore close **72** additional whole boxes.

**All of round 4's axial pilot.** Keep its six axial entries and its distinguished real scan, and put the other 21 coordinates to zero. The reference separates a real two-dimensional plane and the third axis. In the plane, the off-diagonal entry of \(K\) has modulus at most \(e=3/512\), and each diagonal entry is at most \(D=2(3/8)^2+(1/64)^2\). Thus \(\|K\|\le D+e=:k\), also covering the third-axis block. Every core column has length at least \(L_c=(1-k)/(1+k)\). Every extra column has length at least \(1/[4(1+k)]\).

For every planar reference ray the smaller-to-larger coordinate ratio is at most \(1/5\). For the core this follows from \(2e/L_c<1/5\) by the two-by-two inverse. Purely axial extras have ratio at most \(e\). For the scanned extra, its raw secondary coordinate is at most \(1/8\) of its principal coordinate; inversion gives the upper bound \((e+(1+D)/8)/(1-e/8)<1/5\). Consequently the horizontal Bloch component has modulus at most \(2/5\).

These plane measurements are qubit-simulable at \(s_p=23/25\). The four points \(\pm(\pm5/13,0,12/13)\) from two fixed measurement axes span the rectangle containing each contracted Bloch vector: \(s_p(2/5)<5/13\) and \(s_p<12/13\). Explicitly, expand each vector as \(\alpha u+\beta v\) in the two (linearly independent) basis axes with \(|\alpha|+|\beta|\le1\). Trace-weighted coefficients sum to zero in each axis because the effects sum to \(I_2\). Positive and negative masses on each axis are therefore equal, giving an assignment of the two outcomes of that basis. The unused weight gives constant labels.

For a block measurement \(Q_i\oplus z_i\), the planar part of its qutrit \(\Phi_r\) is a mixture of planar \(\Phi_{3r/(2+r)}(Q_i)\) of weight \((2+r)/3\) and the constant distribution \(z_i\) of weight \((1-r)/3\). The flag axis carries an ordinary classical distribution and can be included in every measurement basis. Hence the whole reference is simulable at \(r=23/26\).

For completeness, let \(H(Y)\) be maximum labelled PVM score, \(p_i\) the reference trace divided by three, \(\bar Y=\sum p_iY_i\), \(B=\operatorname{tr}\bar Y\), and \(D_Y=\sum p_i\|Y_i-\bar Y\|_1\). Random binary comparison of two labels gives \(H(Y)-B\ge D_Y/2\), by the trace-norm binary optimum and convexity. Diluting a reference simulator from \(r\) to \(t\) therefore leaves support margin \((1-t/r)D_Y/2\). Normalized tuples differing by at most \(\eta p_i\) in effect operator norm differ in score by at most \(\eta D_Y\), by subtracting the common score \(\bar Y\). This is a lower bound uniform in the dual witness.

The Cayley resolvent identity gives column perturbation \(d\le2\sqrt{21}/8192\) when restoring the 21 discarded coordinates. A length-\(l\) column changes its outer product by at most \(2ld+d^2\); depolarization contracts this Hermitian operator norm. Since \(p_i=l^2/3\), the exact verifier checks \(3(2d/l+(d/l)^2)<(1-(4/5)/r)/2\) at the least allowed length and an outward bound for \(d\). This closes all **42** previously unresolved pilot pieces, the remaining \(117/128\) of the pilot's coordinate volume.

| Input partition | Previously unresolved | Chart impossible | Two-core simulation | Additional pilot simulation | Still unresolved |
|---|---:|---:|---:|---:|---:|
| Reviewed round 3 | 4,795 | 3,440 | 72 | 0 whole pieces | **1,283** |
| Subdivided round 4 | 5,053 | 3,440 | 72 | 42 | **1,499** |

Before tightening individual endpoints, the whole-box tests leave about 72.56% of the input unresolved coordinate volume. The same spectral inequality gives each real and imaginary coordinate modulus at most \(9/40+1/5=17/40\). Intersect every surviving box with that cube, rounding the new endpoints outward on the inherited dyadic grid. The remaining boxes occupy about \(1.15091\times10^{-10}\) of the incoming unresolved raw coordinate volume in either accounting. Most discarded volume violates the chart constraints. This ratio has no interpretation as a probability on physical measurements. The second residual has strictly smaller exact coordinate volume than the first. Exact tightened endpoints are available for both; the script hashes the decimal integer remaining volume measured in cells of side \(2^{-480}\). Counts use the incoming boundaries. The 42 pilot pieces are absent as whole boxes in the coarser partition.

## Reproduction and the open cases

From this directory use the supplied Python with assertions enabled. Each run below is bounded individually and uses default process priority.

~~~sh
P='python3'
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
for s in joint repair cyclic erasure flag balanced asymmetric frontier; do
  timeout 100s "$P" -B "codex_round5_$s.py" || exit 1
done
# Exact outstanding endpoints from either input partition:
# "$P" -B codex_round5_frontier.py --frontier 3
# "$P" -B codex_round5_frontier.py --frontier 4
~~~

Floating-point probes of the original rank-vector SDP returned approximately 0.87928 for the five-ray harmonic frame and 0.82862 for the nonprojective six-ray harmonic orbit. On the unequal-trace complex frames sample(5) and sample(6) from codex_round3_protocol.py they returned 0.93091 and 0.90537. These estimates played no role in certificate acceptance. Simplex proposals for the cyclic kernels used SciPy 1.18.1; the verifier reads only the resulting integer vectors and weights. [Versioned SciPy optimization tutorial](https://github.com/scipy/scipy/blob/v1.18.1/doc/source/tutorial/optimize.rst)

No counterexample or general proof at \(h\) was found. In particular neither cyclic covariance nor the pole-and-ring representation applies to a general five-ray frame. The remaining flagged target is a cover of the rest of the weighted qubit tetrahedron moduli. The edge solver already accepts arbitrary rational controls. Extending its cover needs charts or separate bounds for flat tetrahedra and vanishing weights, where the cofactor mass can vanish. The general irreducible five-ray chart and the unrestricted six-ray chart would still require separate coverage.
