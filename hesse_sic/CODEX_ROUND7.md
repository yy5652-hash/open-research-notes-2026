# Qutrit projective simulation, round 7

**PARTIAL RESULT · 26 November 2026.** Every finite qutrit POVM has critical visibility at least **2769/4000 = 0.69225**, up from 0.67027. For five and six outcomes of arbitrary rank the respective bounds are **0.7243 and 0.71084**. Every five-ray qutrit POVM has critical visibility at least **0.747**. At **0.7932**, strictly above the Hesse value, the entire five-ray minimum-trace ranges **[0,0.23] and [0.555,0.6]** pass. There are additional certified regions between the two cutoffs. The equal-weight five-ray bound is **67975/84006 = 0.8091683927…** for every choice of rays. The middle five-ray region, arbitrary six-effect measurements at the Hesse visibility, and the global equality remain open.

Throughout, a finite POVM has effects summing to the identity on the qutrit, and its simulator randomly chooses an orthonormal basis and classically assigns each basis outcome. Write \(E_i=w_iP_i\) in a pure refinement, \(p_i=w_i/3\), \(\Phi_t(X)=tX+(1-t)\operatorname{tr}(X)I/3\), and \(h=(1+4\cos(\pi/9))/6\). The original article presents the global equality as a conjecture after Eq. (9). I rechecked the original TeX and searched the 2024–2026 literature on Hesse extremality and universal projective-simulation visibility. The dimension-independent simulation theorem and the individual-measurement hierarchy give different guarantees. I found no published resolution in the sources checked. The three-unit-trace qutrit lemma used below is due to Oszmaniec et al. No priority claim. [Cobucci et al.](https://arxiv.org/abs/2508.03652) · [Oszmaniec et al.](https://arxiv.org/abs/1609.06139) · [Kotowski and Oszmaniec](https://arxiv.org/abs/2501.09339) · [Brinster et al.](https://arxiv.org/abs/2511.04446)

Before choosing the certificates I used the original qutrit SDP on three complex Parseval frames per size, with NumPy generator seeds 7115 and 7116 and the repository's random_rank1. In draw order the five-ray estimates were 0.86544726, 0.86019249 and 0.89902807. The six-ray estimates were 0.86765950, 0.83997265 and 0.88358426. These are floating-point searches only.

## 1. Removing reciprocal binary contributions

Use the separately affine ordered three-slot kernel of CODEX_ROUND4.md. Its coefficients are \((u,v,w,d,e,f,g)\) in the order given there. Normalize \(u+v+w/9=1\), and let \(c=2d/3-2e/9+2f/9\). The unnormalized slot effects are positive of equal trace and sum to a scalar identity. The full product-weighted protocol gives \(cE_i+(1-c)p_iI\). For two different rays write \(x=\operatorname{tr}(P_iP_j)\). The binary branch of type \(ijj\) and its reciprocal \(jii\), with equal reference weights, have the following *combined* effect at label \(i\):
\[
q(x)I+b(x)(P_i-P_j),\qquad
q(x)=u+v+(2v+w)x,\quad
b(x)=\tfrac23[2d+f-e+(f-g)x].
\]
At label \(j\) the sign reverses. This follows by subtracting the two singleton formulas, or directly from the round-6 reciprocal identity. In the sum over all ordered triples, their available reciprocal weight is \(3p_ip_j\min(p_i,p_j)\).

Choose a constant \(z\le\min p_i\) on the positive labels. From each reciprocal pair subtract opposite traceless contributions \(\pm3p_ip_j z b_* (P_i-P_j)\), together with removable scalar multiples of the identity. The total traceless subtraction at label \(i\) is \(z b_*(E_i-p_iI)\) by completeness. The retained binary branch just needs two positive effects summing to a scalar identity, so it has a projective simulation in its eigenbasis. If the scalar removed at label \(i\) totals \(p_i a_i\), the retained tuple is
\[
R_i=c'E_i+(1-c'-a_i)p_iI,\qquad c'=c-zb_* .
\]
Its total mass is \(1-\sum_i p_i a_i\). All masses in this calculation refer to unnormalized simulations. The test applies to the retained binary effects themselves. It does not require implementing the subtracted traceless differences as an independent protocol.

For target \(t\), put \(\ell=1-c'/t\). A sufficient budget, using any certified lower reserves with positive denominators, is
\[
\sum_i p_i\left[a_i-\ell-3c'\frac{(\ell-a_i)_+}{1-c'-a_i}\right]\ge0. \tag{1}
\]
Indeed retain each output with fraction \(f_i=\min(1,(1-c'-\ell)/(1-c'-a_i))\). Restore its lost pure signal by a binary test of mass \(3c'p_i(1-f_i)\). Rejected outcomes, the failures of these tests and any unspent mass have scalar sum by completeness after subtracting the restored signals. Assign this pool in the proportions of the missing scalar marginals. Divide by \(1-\ell\) to obtain the target. Reserves can be lowered by adding constant branches in unnormalized units. This is the round-5 repair argument with the changed signal coefficient.

### A kernel for five near-equal weights

Use the following decimals as rationals and divide the entire vector by its raw normalization \(u+v+w/9\):
\[
(2.948,-1.62118,2.85210,2.91294,2.99299,-1.00659,-1.00659).
\]
Here \(f=g\), so \(b(x)=b\) is constant. The 25 quartic Bernstein controls on six intervals have stored dyadic partial-transpose certificates. The checker reconstructs the Choi matrices from the words of the kernel and checks the positive definiteness of both summands by exact Schur complements. This gives positivity on all complex pure inputs, including coincidences. The normalized \(c\) is \(236962/369837\).

Write \(q=q_0+q_s x\), \(q_e=q(1)\). Remove all equal-label triples and the common reference amount \(3p_ip_j z\) in each reciprocal direction. The remaining triples are actual branches of the original kernel. Since \(\sum_{j\ne i} p_j x_{ij}=1/3-p_i\), the removable scalar divided by \(p_i=p\) is
\[
a(p)=q_ep^2+3z[q_0(1-p)+q_s(1/3-p)].
\]
For equal weights \(z=p=1/n\), only triples of three different labels remain. Rescaling gives the exact achievable value \((c-b/n)/(1-a(1/n))\). For five rays this is \(67975/84006\), and for six it is \(382609/493823=0.77478975\ldots\).

There is further scalar mass at the repeated label in the unmatched branches. It is at least \(\sigma+\tau x\), with \(\sigma=0.033,\tau=0.16\). To check it put \(A=2(d+f)/3,B=2(e-d)/3,K=-(e+g)/3\) and \(s=(q-A-B-2Kx)/3\). In the two-ray plane the singleton has diagonal \(s+A+(B+2K)x,\ s+B(1-x)\) and off-diagonal \((B+K)\sqrt{x(1-x)}\) after rephasing. Its third eigenvalue is \(s\). For the complement minus the proposed scalar, all three diagonals and the plane determinant are positive by rational Bernstein controls. Thus one may add
\[
3(p-z)[\sigma(1-p)+\tau(1/3-p)]
\]
to \(a(p)\). Set \(z=w_{\min}^{\rm floor}/3\). A linear lower support for each summand of (1) is \(m(p-1/n)\). On \([z,\min(1/3,1-(n-1)z)]\) both analytic pieces after subtracting the support pass rational polynomial Bernstein tests, clearing the strictly positive denominator on the second piece. Summing the support gives zero. These are sufficient bounds for the complete trace regions.

| Rays | Minimum trace floor | Certified visibility |
|---:|---:|---:|
| 5 | 0.555 | 0.7932 |
| 5 | 0.405 | 0.747 |
| 6 | 0.263 | 0.71 |
| 6 | 0.308 | 0.72 |

The simpler formula without the unmatched reserve also certifies five rays with minimum trace 0.588 at 0.80. A separate exact enumeration on complex rational frames of sizes 5, 6 and 9 reconstructs all distinct and unmatched contributions and compares every marginal to the displayed operator formula.

## 2. A rational cone certificate for restoring one deleted ray

Delete a ray of trace \(w<1\), put \(F=I-wP\), and normalize the other rays by \(F^{-1/2}\). Suppose their visibility is at least \(r\). For a labelled projective branch of this simulator let \(U_k\) be its three rank-one basis slots and \(G_k=F^{1/2}U_kF^{1/2}\). The four-outcome tuple to simulate in every such branch has core slots
\[
X_k=[\Phi_t(G_k)-(1-r)\Phi_t(F)/3]/r
\]
and tail \(\Phi_t(wP)\). The linear map on basis projectors is \(X\mapsto\Phi_t(F^{1/2}\Phi_r^{-1}(X)F^{1/2})\). Averaging and assigning each slot its prescribed output recovers exactly the original noisy core. The lifted slots require a separate positivity and simulation test.

The normalized four-ray frame \((G_1,G_2,G_3,wP)\) has a one-dimensional Naimark complement. After phases and one common unitary it is the real chart of round 3, with columns \([I-2xx^T/(1+x^Tx)\mid2x/(1+x^Tx)]\). With \(q=x^Tx\), the deleted trace is \(4q/(1+q)^2\). For a specified deleted label take the last null coordinate nonnegative and sort the other three. The inverse chart has squared radius at most one and the radial cutoff fixes the tetrahedron side. This argument also works beyond deleted trace one half; the specified last coordinate need not be largest. For the full four-ray test reorder the null vector to put its largest component last. The tetrahedron of side \(1/2\) covers this chart since \(x_i=z_i/(1+z_4)\le1/2\). Multiplying by \((1+q)^2\) gives quartic homogeneous targets. A tetrahedron is certified if all 35 polarized controls have conic decompositions. Convex Bernstein interpolation and division by positive mass prove the result throughout the cell.

The new verifier works directly with matrix branches. Use all four triples of labels and all six binary pairs. In a triple of mass \(m\) each effect has trace \(m\); the three sum to \(mI\). Positive triples have a projective simulation by the qutrit unit-trace lemma. Each positive binary with scalar sum has one by diagonalization. Normalize each control by its mass. Round the proposed triple masses and first two matrices to rationals, completing the last diagonal of each from its trace and the last matrix from the sum. Round the non-star binary branches. The three pairs \((0,3),(1,3),(2,3)\) then absorb the exact residual matrices of labels 0, 1 and 2. Their masses sum with all other masses to one. Every effect passes exact Sylvester tests, and the final complementary sum is checked. A previously accepted decomposition can serve a nearby control when its three changed star pairs pass the same rational tests. Strict positivity suffices; rejection only triggers another proposal or subdivision.

Each split bisects a longest edge into two closed tetrahedra. The verifier checks the full binary-tree counts. A lower radial bound excludes out-of-range cells; the small-tail test from round 6 covers the origin. In the conditional four-ray tests, the maximal effect corresponds to the smallest null coordinate, \(z_3=2x_3/(1+q)\). The cap \(\max w_i\le M\) requires \(4x_3^2\ge(1-M)(1+q)^2\); only strict interval violations are discarded. For the two-large-traces condition with lower cutoff M, the second-smallest null coordinate must satisfy 4x₂² ≤ (1−M)(1+q)²; a strict lower bound on the left above an upper bound on the right excludes the cell. The order check for the largest null coordinate is \(q+2x_1\le1\).

| Input or lift | Certified output | Nodes | Exact distinct controls |
|---|---|---:|---:|
| All four pure rays | 0.846 | 175 | 1,356 |
| Four rays with maximum trace at most 0.86 | 0.865 | 147 | 666 |
| Four rays with maximum trace at most 0.81 | 0.875 | 255 | 1,029 |
| Four rays with two traces at least 0.95 | 0.90 | 607 | 2,836 |
| Four rays with two traces at least 0.97 | 0.94 | 2,385 | 12,175 |
| Base 0.90, deleted trace through 0.50 | 0.7932 | 257 | 1,733 |
| Base 0.94, deleted trace through 0.60 | 0.7932 | 51 | 450 |
| Base 0.846, deleted trace through 0.23 | 0.7932 | 2,781 | 16,982 |
| Base 0.865, deleted trace through 0.30 | 0.7932 | 341 | 2,085 |
| Base 0.875, deleted trace through 0.35 | 0.7932 | 415 | 2,638 |
| Base 0.846, deleted trace through 0.405 | 0.747 | 1,217 | 7,749 |
| Base 0.80, deleted trace through 0.025 | 0.7932 | 123 | 461 |

Consequently all five pure rays pass at 0.747, by the two cases at 0.405. At 0.7932 the intermediate cutoffs in the table can be used for **any** choice of erased label. For example, erasing a trace at most 0.35 works when all four whitened traces are at most 0.81. These traces are directly testable: survivor \(i\) has trace \(w_i[1+w x_{ij}/(1-w)]\). There is also coverage all the way through the central weight interval when at least two whitened traces are at least 0.97 and the erased trace is at most 0.60. Two whitened traces at least 0.95 suffice through 0.50. The rational example in codex_round7_clusters.py has traces 127121/129600, 115361/129600, 41729/129600, 5321/14400 and 7/16. Erasing the last ray gives normalized traces 0.99, 0.99, 0.51 and 0.51. Its five effects have nonsingular Hilbert–Schmidt Gram matrix and scalar commutant by exact elimination. Both cutoff conditions have strict slack, giving an open neighborhood of irreducible, unequal-weight examples. The six-ray result includes every frame with a ray of trace at most 0.025 whose five whitened survivors have traces at least 0.588.

## 3. Six outcomes with comparable split weights

The five-ray results also give full-dimensional six-ray regions without a small sixth outcome. More generally take any finite pure refinement whose rays can be partitioned into five groups with total traces \(W_j\ge0.59\). Suppose every ray in group \(j\) has projector distance in operator norm at most \(e=1/2000\) from one representative projector \(P_j\). Then the original measurement passes at 0.7932.

For \(S=\sum W_jP_j\) we have \(\|S-I\|\le3e\). Whiten the five representatives and split each output back in proportion to its original traces. This produces a simulable-at-\(r=0.8\) frame \(G_i=w_i S^{-1/2}P_jS^{-1/2}\), since each group has whitened trace at least \(0.59/(1+3e)>0.588\). Write \(d=3e/(1-3e)\). The spectral bounds give \(|\operatorname{tr}G_i/w_i-1|\le d\) and \(\|E_i-G_i\|/w_i\le e+d\), by expanding the conjugation and using \(\|S^{-1/2}-I\|(1+\|S^{-1/2}\|)\le d\).

Set \(t=0.7932, a=t/r,s=2/3\). The residual \(H_i=\Phi_s^{-1}(\Phi_t(E_i)-a\Phi_r(G_i))/(1-a)\) sums to the identity. It is positive because \(3(t/s)(e+d)+a(r/s-1)d<1-a\), checked exactly. The inherited unconditional simulation at \(s\) implements this residual, and mixing gives the target. For example split one ray of any equal-weight five-ray frame into two halves. All six traces exceed 0.15 and both group inequalities have strict slack; sufficiently small Parseval perturbations still satisfy them. Classical merging extends every refinement result to its coarse labels.

## 4. Unrestricted effects and the global lower bound

The arbitrary-rank lower bounds are **0.7243 for five outcomes** and **0.71084 for six**. Seven outcomes pass at 0.70263. A trace-profile refinement for eight and nine outcomes is described below. The rank counts in this argument refer to an extreme *score optimizer*. A support test on one family of contacts alone does not prove primal inclusion for that same family of inputs.

**Trace-floor certificate with the original round-4 kernel.** Now take its original \(c=0.659\) and write \(q=Q+Q_sx, b=B+B_sx\), where
\[
Q=728839/900000,\quad Q_s=-55969/100000,\quad
B=322523/450000,\quad B_s=-4383/50000 .
\]
Use \(b_*=B+B_s/4\), \(Q'=Q+B_s/4\), and \(C'=Q'+Q_s\). The identity
\[
1/16-(x-1/4)^2(1-x)=x(x-3/4)^2
\]
shows that after subtracting the opposite \(b_*\) differences, at least \(Q'(1-x)+C'x\) can be removed at **each** receiving label per unit reciprocal weight. Here \(P_i-P_j\) has spectrum \(0,\pm\sqrt{1-x}\).

For the remaining reciprocal weight use the five round-6 lower lines \(D+A-B'x\), \(D=0.044\), as listed in codex_round6_overlap.py. The unmatched repeated label gives at least \(D\). Write \(p=p_i\) and \(S_i=\sum_{j\ne i}p_j\min(p,p_j)\). Start with the old reserve \(p^2/4+3Dp(1-p)\). The additional reserve is at least the best, over the five lines, of
\[
3[A S_i-B' p(1/3-p)]
 +3z[(Q'-D-A)(1-p)-(Q'-C'-B')(1/3-p)] . \tag{2}
\]
To derive this, separate the common \(z\) from \(\min(p,p_j)\), apply the new scalar line to that part and the old one to the rest. Use \(\min(p,p_j)\le p\) in the term with negative slope. The shifted value of \(b_*\) enters \(c'=c-zb_*\) in (1).

For the \(k\)-th smallest weight,
\[
 S_i=p(1-p)-\sum_{j<k}p_j(p-p_j).
\]
If every weight is at least \(z\), each loss is at most \(z(p-z)\) for \(p\le2z\) and \(p^2/4\) otherwise. The rank interval is bounded below by \(\max(z,[1-(n-k)/3]/k)\) and above by \(\min(1/3,[1-(k-1)z]/(n-k+1))\). The verifier takes a rational lower bound on each rank's summand in (1) minus \(mp\) on subintervals. It evaluates both analytic pieces by Bernstein coefficients, bounds the positive denominator in the correct direction according to the numerator sign, then adds \(m\) and the rank minima. All six rows below pass using 16 subdivisions per piece. The smallest final budget margin exceeds \(3.37\times10^{-4}\).

| Pure rays | Minimum trace | Certified primal visibility |
|---:|---:|---:|
| 6 | 0.33 | 0.7243 |
| 6 | 0.27 | 0.7137 |
| 7 | 0.2675 | 0.7110 |
| 7 | 0.22 | 0.7032 |
| 8 | 0.19 | 0.6967 |
| 9 | 0.17 | 0.6924 |

**Deleting a contact.** For arbitrary Hermitian scores \(W_i\), maximize the score of \(\Phi_t(W_i)\) on all POVMs with the specified labels. Choose an extreme optimizer. SDP duality gives a common \(Y\) and positive slacks \(Z_i=Y-\Phi_t(W_i)\) vanishing on the ranges of the optimal effects. Splitting those effects permits copies of the same score. A simulable tuple \(M\) attains at least this optimal score under \(W\) if each occupied label satisfies
\[
\operatorname{tr}(Z_iM_i)\le(1-t)\operatorname{tr}Z_i\operatorname{tr}M_i/3 .
\]
This follows by applying \(\Phi_t^{-1}\) to the slacks and summing. It proves inclusion by support separation for every score.

Delete an effect or spectral component \(D_0\) of norm at most \(d<1\). Whiten all survivors by \(K=(I-D_0)^{-1/2}\). Their traces can only increase since \(K^2\succeq I\). If the normalized survivors have a primal simulator at \(r\), the support test succeeds at
\[
rL(d),\qquad L(d)=1-3\left(\frac{1-\sqrt{1-d}}{1+\sqrt{1-d}}\right)^2 .
\]
Indeed the squared sine between any original contact vector and its whitened vector is at most the squared fraction in this formula. For eigenvalues of \(K\) in \([1,b]\), this follows from \(K^2\preceq(1+b)K-bI\) and completion of a square. The expectation of its original slack on the whitened vector is at most this sine squared times its norm squared and the slack trace. Depolarization at \(r\) supplies the remaining \((1-r)/3\) term. A deleted label may have zero output in the support test.

Two nonzero rank-two effects cannot coexist at an extreme qutrit POVM because their ranges intersect, allowing a projector to move in either direction. The supported Hermitian perturbation dimension also gives \(\sum_i\operatorname{rank}(E_i)^2\le9\). A full-rank extremal effect stands alone.

* With at most five labels there are at most six refined rays. Up to five use 0.747 directly. With six rays, delete a component of trace at most 0.33 using \(0.747L(0.33)\), or apply the six-ray 0.7243 trace-floor certificate. Both yield 0.7243.
* With six original labels, an optimum using at most six refined rays passes the preceding six-contact test. Otherwise there are five pure effects and one rank-two effect. A pure trace at most 0.27 can be deleted using the **arbitrary five-label** bound 0.7243. If the larger native eigenvalue of the rank-two effect is at most 0.40, delete that whole effect and use the **pure five-ray** 0.747. Otherwise, if its smaller eigenvalue is at most 0.135, delete just that eigencomponent. The six surviving pure rays have whitened traces at least 0.27, hence pass at 0.7137 before the angular loss. In the last case split the rank-two effect into two equally weighted pure rays. The two unnormalized vectors \((\sqrt{\lambda_1}u_1\pm\sqrt{\lambda_2}u_2)/\sqrt2\) do this exactly. Each trace exceeds \((0.40+0.135)/2=0.2675\), as do the other five traces. The seven-ray floor is 0.7110. The minimum of the four guarantees exceeds or equals **0.71084**. Using the smaller eigencomponent and the equal split in different cases is important here.
* For seven, eight or nine positive original labels every extremal effect is pure. At the three respective trace cutoffs 0.22, 0.19 and 0.17, either delete the smallest effect and apply the preceding **arbitrary-label** result, or apply (2) directly. Fewer positive labels can use the preceding result immediately. Exact rational lower square roots certify 0.70263, 0.69670 and 0.69217 in this order.
* For any finite outcome set, spectrally refine, then mix vertices of the polytope of weights on the fixed rays summing to the identity. Its vertices have at most nine nonzero effects by linear independence in the real Hermitian space. Simulate each vertex and undo the refinement by classical merging.

The final scalar refinement partitions the possible smallest probability into closed bands \([j/300,(j+1)/300]\), clipped to \([0,1/n]\). Within a band wholly covered by the previous deletion inequality no further test is needed. On the other bands use (2) with the band's lower floor, tightened by normalization and sorting. If sorted partner probabilities have known bounds \([a,b]\), the maximum loss \(x(p-x)\) is attained at \(p/2\) clamped to that interval. The rank polynomials are split at all \(2a,2b\); their linear supports and both budget pieces are checked exactly as above. To tighten coordinate bounds, upper-bound every term from rank \(j\) through \(k\) by \(p_k\) when computing a lower bound on \(p_k\); use the reverse comparison for a lower sum giving an upper bound. This is implemented in codex_round7_profile.py. Its candidate slopes may come from floating-point optimization; only rational inequalities accept a band. Nineteen non-deletion bands passed for eight labels at **0.69679** and seventeen for nine at **0.69225**. All other bands passed by deletion, and neither run required splitting the second-smallest trace. The latter value gives the unrestricted global bound **2769/4000**.

The auxiliary codex_round7_exchange.py also certifies 0.67600 directly for all nine-ray inputs, without score deletion. It permits the common exchange weight to exceed the available reciprocal mass. For clarity, write \(m_{ij}=\min(p_i,p_j)\) and use the unshifted \(B\). When \(z>m_{ij}\) the missing traceless difference costs at most \(B(z-m_{ij})\) in operator norm. A lower scalar reserve at the receiving label in units of \(3p_ip_j\) is
\[
p_iD+m_{ij}(A-B'x)+z[Q-D-A+(q(1)-|B_s|-Q+B')x]
-(z-m_{ij})_+(Q+B-D-A).
\]
This follows from the actual two binary effects and \(\sqrt{1-x}\le1\); the coefficient of \(x\) in the square brackets is nonpositive. Negative scalar removal means adding a constant to the retained branch. For \(p\ge z\), the weighted sum of shortfalls is at most \((k-1)z^2/4\); for \(p<z\) use \((z-p)(1-p)+(k-1)p^2/4\). The separate matrix replay evaluates the original branches, both retained operators of every pair, the repair cost and all final labelled marginals on five complex rational frames. The replay additionally checks every principal minor of the shifted matched residual and its exact aggregate signal and scalar terms on five-, six- and nine-ray examples.

## Limits and reproduction

The five-ray Hesse threshold is still unresolved in general when the minimum trace lies strictly between 0.23 and 0.555. The conditional deletion tests and inherited flagged, cyclic, local and other certificates cover parts of that interval. The universal numbers in §4 are lower bounds; Hesse still gives the upper endpoint \(h=0.793128413857\ldots\). The equal-weight six-ray certificate in §1 also falls short of \(h\).

There is an explicit obstruction to extending the uniform 0.846 lift alone. Put one basis slot along an erased ray of trace \(1/3\). The lifted core slot has a perpendicular eigenvalue \([(r-t)-(1-t)(2+r)/9]/(3r)<0\) at \(r=0.846,t=0.7932\). A stronger simulator of the actual four survivors can work, as the conditional covers demonstrate. A natural next test is to certify the four-survivor visibility as a function of all four normalized traces and choose the best of the five deletions, then treat the cells which fail all five tests. The six-ray balanced case needs a construction that can exploit geometry shared by different triples. The explorations in codex_round7_distinct.py, codex_round7_framekernel.py and codex_round7_tune.py did not prove a six-ray Hesse bound.

The exact cover used CVXPY 1.9.3 and CLARABEL for candidates, with python-flint 0.9.0 for the rational reconstructions. The SciPy maximizations for support-line slopes are proposals. Acceptance uses rational arithmetic. The reference data for the three-slot kernel are in codex_round7_witness.py. The local Astra review client failed at startup with “Operation not permitted”; this round has no independent external referee verdict. [CVXPY matrix inequalities, v1.9.3](https://github.com/cvxpy/cvxpy/blob/v1.9.3/doc/source/tutorial/constraints/index.rst)

Run from this directory with assertions enabled. All tasks below use one numerical worker at a time. The rational cone verifier recomputes its candidates and checks their exact decomposition; solver versions can affect the number of proposal calls.

~~~sh
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1
p='python3'
for s in weights surplus clusters exchange induct profile replay; do
  timeout 120 "$p" -Bu "codex_round7_$s.py" || exit 1
done
lift() { timeout 240 "$p" -Bu codex_round7_lift.py "$@"; }
lift 1 423/500 3/4 1/2 --max-four 1
lift 1 173/200 3/4 1/2 --max-four 43/50
lift 1 7/8 3/4 1/2 --max-four 81/100
lift 423/500 1983/2500 23/100 13/50
lift 173/200 1983/2500 3/10 5/16
lift 7/8 1983/2500 7/20 1/3
lift 423/500 747/1000 81/200 37/100
lift 4/5 1983/2500 1/40 2/25
lift 1 9/10 3/4 1/2 --max-four 1 --two-sharp 19/20
lift 9/10 1983/2500 1/2 21/50
lift 1 47/50 3/4 1/2 --max-four 1 --two-sharp 97/100
lift 47/50 1983/2500 3/5 12/25
~~~

Earlier failed proposals were kept separate from the accepted covers. In particular the older finite basis library reached its 360-second cap at deleted trace 0.20, and two exploratory four-ray trace cutoffs reached the depth limit. The table reports complete traversals using the exact matrix-cone checker.
