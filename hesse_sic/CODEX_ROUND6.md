# Qutrit projective simulation, round 6

**PARTIAL RESULT · 26 November 2026.** Every finite qubit POVM with an orthogonal qutrit flag admits a projective simulation at **499/625 = 0.7984**. This covers every unequal-weight flag tetrahedron, including the flat and vanishing-weight limits. The flagged SIC from round 5 gives the upper bound 0.798452204471364… on the minimum over this entire class. Every finite qutrit POVM has **critical visibility at least 67027/100000 = 0.67027**. Every five-ray frame with smallest effect trace at most 0.15 passes at 0.7932. The unrestricted five- and six-effect problems at the Hesse value remain open.

Write \(\Phi_t(E)=tE+(1-t)\operatorname{tr}(E)I/3\) and \(h=(1+4\cos(\pi/9))/6\). The original source presents the Hesse global minimum as a conjecture and gives the flagged SIC construction. The global quantifier here is over every finite classical outcome set. The qutrit unit-trace simulation lemma is the one in the 2017 paper. The center-of-the-Bloch-sphere and large-angle argument for qubits in Hirsch et al. is relevant to the flag proof below. Their qubit threshold concerns projective measurements on the qubit. The flag has its own third-dimensional noise and marginal. [Cobucci et al., Eq. 9 and supplement](https://arxiv.org/abs/2508.03652) · [Oszmaniec et al.](https://arxiv.org/abs/1609.06139) · [Hirsch et al., Appendix D](https://arxiv.org/html/1609.06114)

I rechecked the original TeX and searched for 2024–2026 work on the Hesse minimum, arbitrary five- and six-outcome qutrit projective simulability, and flagged qubit measurements. The dimension-independent simulation and the hierarchy for individual measurements use the same notion of depolarization. I did not locate a resolution of the unrestricted problem in the sources checked. No priority claim is made. [Kotowski and Oszmaniec](https://arxiv.org/abs/2501.09339) · [Brinster et al.](https://arxiv.org/abs/2511.04446)

## 1. All weighted flag tetrahedra

Put \(t=499/625,\ \epsilon=(1-t)/3,\ \lambda=1-\epsilon,\ s=t/\lambda,\ \gamma=\epsilon/\lambda\). A qubit label has effect \(w_i(I+n_i\cdot\sigma)/2\), with \(\sum w_i=2\), \(\sum w_i n_i=0\). Refinement allows unit vectors and zero weights. Append the projector onto the third coordinate. The round-5 edge criterion uses two endpoints
\[
 [\lambda(I+U\cdot\sigma)/2]\oplus\epsilon,\qquad
 [\lambda(I+V\cdot\sigma)/2]\oplus\epsilon
\]
and their complement assigned to the flag. All three are positive of trace one if \(|U|,|V|\le1\) and \(|U+V|\le 2\gamma\). Each branch then has a projective simulation. Two endpoints may have the same output label. In edge coordinates its endpoint masses are one apiece and its two vector contributions are \(U,V\). It suffices that the convex hull of these edge tuples contains \((w_i,s w_i n_i)_i\). The qutrit flag marginal follows by completeness.

**Support reduction.** Test the edge hull against arbitrary scalar and vector scores \((a_i,b_i)\). The maximum target score over *all* normalized qubit measurements is
\[
 2K,\qquad K=\min_{B\in\mathbb R^3}\max_i\{a_i+s|b_i-B|\}.
\]
The minimum exists by coercivity. The upper inequality follows by subtracting \(B\) from every vector score and using the centered first moment. If an active index has \(b_i=B\), both its endpoints can have that label and opposite vectors, attaining \(2K\). Otherwise the subgradient condition at the minimum centers a convex combination of the active unit directions \(n_i=(b_i-B)/|b_i-B|\). Carathéodory gives at most four. Doubling the convex weights gives a qubit measurement attaining the upper inequality. The zero-radius case also attains it with both qubit outcomes given the active label.

On the active set write \(b_i=B+r_i n_i\), \(a_i=K-sr_i\). It suffices to find edge branches of positive total mass with (i) the sum of all endpoint vectors, with their masses, zero, and (ii) at each occupied label, dot product of its mean endpoint with \(n_i\) at least \(s\). After normalization the score is at least \(2K\): (i) cancels the common vector and (ii) makes each remaining term nonnegative. This argument may choose different label frequencies from the input. It works because it proves domination for **every** score. Finite-dimensional separation from the compact edge hull gives the original input with its exact prescribed weights and vector marginals.

For any two directions at angle \(\theta\), the opposite endpoints along their normalized difference give radial projections \(\sin(\theta/2)\) and zero sum. A potentially separating contact set must therefore have every pair with \(\sin(\theta/2)<s\). A centered set of two or three unit vectors has a pair with dot product at most \(-1/2\): for the largest convex weight \(p\ge1/3\), the weighted mean dot product with the other directions is \(-p/(1-p)\). Since \(s<\sqrt3/2\), this leaves exactly four contacts to cover. The same argument gives a farthest pair with dot product at most \(-1/3\) for four contacts.

**The complete five-parameter cover.** Orient the farthest pair as \((\pm 2k,0,1-k^2)/(1+k^2)\), where \(k=\tan(\theta/4)\). Its half-angle sine is \(2k/(1+k^2)\). The exact endpoint inequalities in the verifier place \(k\) in \([1/2,37/64]\). The other two directions lie on opposite closed sides of the pair's plane by centering. Order them by increasing third coordinate, reflect the second coordinate if necessary, and exchange the two farthest labels to make the first remaining horizontal coordinate nonnegative. At least one remaining third coordinate is nonpositive. The last two rays thus have the form
\[
 (2u,\ \pm(1-u^2-v^2),\ 2v)/(1+u^2+v^2),\quad u^2+v^2\le1.
\]
The first has \((u,v)\in[0,1]\times[-1,0]\), the second lies in \([-1,1]^2\). The chart includes ties and zero coordinates. Reflections preserve the edge inequalities.

The three polynomial numerators and denominator on each patch have degree at most two separately in each coordinate. Positive denominator controls make every physical direction a convex combination of normalized tensor Bernstein controls. A leaf may be discarded if it lies outside a unit disk, violates the third-coordinate order, contains only sets strictly in an open hemisphere, or forces another pair farther apart than the named pair throughout. The last test compares all control dot products with the lower bound for the named pair obtained from its upper \(k\) endpoint. The feasibility tests use strict exclusions, so shared boundaries cause no loss.

On every other accepted leaf the certificate stores six positive integer edge masses and twelve integer endpoint vectors. Each endpoint norm is bounded by its edge mass, and the norm of the sum on the edge by \(2\gamma\) times that mass. The twelve vectors add to zero. At each label its summed vector has dot product at least \(s\) times its incident mass at **each** patch control. The corresponding linear inequality hence holds for every direction in the patch. These are exact sufficient support tests for the original edge criterion.

| Leaf test | Count |
|---|---:|
| Farthest-pair condition | 113 |
| Strict open hemisphere | 57 |
| Outside disk | 4 |
| Coordinate order | 26 |
| Edge simulation | 217 |

All **417 leaves** cover the root, with 416 bisections. There are 212 distinct edge witnesses. The proposed cone solutions are rounded and one endpoint is reconstructed from the exact zero-sum equation. The independent replay uses only standard-library fractions and the stored integers. It reconstructs the tensor controls by quadratic interpolation at endpoints and midpoints, checks both children and total volume, and checks the complete edge and geometry inequalities. The upper endpoint for the flagged minimum uses the round-5 flagged-SIC witness. The remaining interval between 0.7984 and that endpoint has width less than 0.000053.

## 2. A stronger global lower bound from matching reciprocal binary branches

Use the round-4 separately affine protocol at \(c=659/1000\), and refine to pure effects \(E_i=3p_iP_i\). The round-5 constant reserve from all-equal and repeated-label triples is \(p_i a_0(p_i)\) with \(a_0(p)=0.132p+0.118p^2\). The repeated-label reserve used there was 0.044 for the repeated label per ordered pair type in reference-product units.

For \(x=\operatorname{tr}(P_iP_j)\), match equal portions of the two opposite binary branches with singleton \(i\) and singleton \(j\). For each unordered pair the matched reference weight in each direction is \(3p_i p_j\min(p_i,p_j)\), including the three possible singleton positions. The effect at either label in their sum is
\[
 q(x)I\ \pm b(x)(P_i-P_j).
\]
In terms of the round-4 coefficients,
\[
 q=u_0+u_1+(2u_1+u_2)x,\qquad
 b=\tfrac23[2d_0+d_2-d_1+(d_2-d_3)x].
\]
Subtracting the two singleton formulas cancels the symmetric product and trace terms. The spectrum of the projector difference is \(0,\pm\sqrt{1-x}\). Therefore any scalar below \(q-|b|\sqrt{1-x}\) can be removed **at each label**. The remaining positive binary measurement is projectively simulable. Unmatched mass retains its old reserve.

For each row \((A,B)\) below the scalar at both labels is at least \(0.044+A-Bx\). Exact Bernstein tests on 128 intervals verify positivity of \(q-0.044-A+Bx\) and of its square minus \(b^2(1-x)\).

| \(A\) | \(B\) |
|---:|---:|
| .00953 | 0 |
| .02967 | .04 |
| .03780 | .06 |
| .04416 | .08 |
| .04818 | .10 |

Sort the at most \(N\) probabilities in increasing order, padding by zeros. For the \(k\)-th probability \(p\), the exact frame identity gives \(\sum_{j\ne i}p_j x_{ij}=1/3-p\) for a nonzero label. The mass loss in replacing \(\min(p,p_j)\) by \(p\) is at most \((k-1)p^2/4\), since each lighter label contributes \(p_j(p-p_j)\). Thus its reserve divided by \(p\) is at least
\[
 a_k(p)=a_0(p)+3\max_{(A,B)}
 \{A[p(1-p)-(k-1)p^2/4]-Bp(1/3-p)\}.
\]
The zero label contributes nothing. One may use a different line for each receiving label: the two scalar minima constrain different positive effects in a binary branch. The constant line gives a nonnegative increment for \(N\le9\).

For clarity, after removing a chosen reserve, the retained branches at label \(i\) sum to \(cE_i+(1-c-a_i)p_iI\). At desired \(t\), set \(\ell=1-c/t\). Thin each output to retain fraction \(\min(1,(1-c-\ell)/(1-c-a_i))\), restore the lost signal using tests of the corresponding \(P_i\), and distribute the remaining outcomes in proportion to their missing scalar terms. The round-5 budget for this operation is exactly
\[
 \sum_i H(p_i,a_i)\ge0,\qquad
 H(p,a)=p(a-\ell)-3cp\,(\ell-a)_+/(1-c-a).
\]
The final pooled effect is scalar by completeness after restoring each signal. The construction is monotone in the removable reserve, which can always be reduced at will.

For each rank \(k\), the allowed interval is
\([\max(0,(1-(N-k)/3)/k),\min(1/3,1/(N-k+1))]\).
On each closed subinterval the verifier chooses one lower line and bounds both analytic pieces of \(H-mp\) by rational Bernstein coefficients. It divides the lower numerator by the upper or lower positive denominator according to sign. Adding the rank-specific lower bounds and \(m\) proves the required sum strictly positive.

| Maximum pure rays | Certified visibility | Common slope \(m\) | Subintervals per rank |
|---:|---:|---:|---:|
| 5 | .68205 | .105847 | 256 |
| 6 | .67729 | .080433 | 64 |
| 7 | .67416 | .065057 | 64 |
| 8 | .67193 | .054029 | 64 |
| 9 | **.67027** | .046805 | 64 |

The nine-ray margin exceeds \(78705\cdot10^{-9}\) in the budget inequality. A separate exact complex rational replay checks the reciprocal-branch identity for every pair on five-, six-, and nine-ray frames. The weaker uniform matched reserve alone gives 0.66871. Reoptimizing the seven coefficients with a larger reward for duplicate-label constants was also tried numerically; those solver values supply no part of the certificate.

Spectrally refine an arbitrary finite POVM and mix vertices of the polytope of weights on its fixed rays. Each vertex uses at most nine linearly independent Hermitian generators. Mixing its simulations and undoing the refinement proves the unrestricted bound. For an extremal POVM two rank-two ranges cannot intersect nontrivially, since a projector may be transferred in either direction. A full-rank effect stands alone. Thus five arbitrary-rank effects need at most six rays at an extremal point and six effects need at most seven. The corresponding unconditional bounds are **0.67729 and 0.67416**.

## 3. What five-ray contact configurations imply at general ranks

A separate dual calculation gives **147/200 = 0.735 for every qutrit POVM with at most four outcomes of arbitrary ranks**. It also rules out a five- or six-outcome separating score at that visibility whenever its optimal POVM uses at most five pure rays after refinement. This is a statement about the optimizer of the score over unrestricted POVMs; the rank of the input alone does not identify that optimizer.

For scores \(W_i\), maximize the score of \(\Phi_t(W_i)\) over all POVMs on those labels. The common optimal upper matrix gives \(Z_i=Y-\Phi_t(W_i)\succeq0\) annihilating each optimal effect, by SDP duality. If a simulable tuple \(M\) obeys
\[
 \operatorname{tr}(Z_iM_i)\le (1-t)\operatorname{tr}M_i\operatorname{tr}Z_i/3
\]
at every label, its score under \(W\) is at least \(\operatorname{tr}Y\), by applying \(\Phi_t^{-1}\). Spectrally split a mixed contact effect and copy its score. Summation restores the displayed inequality on coarse labels.

For five pure contacts \(w_iP_i\) summing to \(I\), if any trace is at most \(m=69/125\), delete it and whiten the remaining four by \(K_j=(I-w_jP_j)^{-1/2}\). These four normalized rays have a simulator at \(r=5/6\). Whitening changes a ray by squared sine at most \(\rho^2=[(1-\sqrt{1-m})/(1+\sqrt{1-m})]^2\), by the round-4 condition-number lemma. The depolarized four-ray tuple above therefore passes the score test at \(r(1-3\rho^2)>0.735\).

Otherwise every \(w_i\in[m,M]\), \(M=3-4m<1\). Mix the five whitened deletions with unnormalized probabilities
\[
 F(w_j)=w_j/d_j^2=(1-w_j)(1+\sqrt{1-w_j})^2/w_j,\qquad
 d_j=(1-w_j)^{-1/2}-1 .
\]
For label \(i\) with unit vector \(u\) and any perpendicular unit vector \(v\), write \(x_j=|\langle u,u_j\rangle|^2\), \(y_j=|\langle v,u_j\rangle|^2\). Before applying \(\Phi_r\), its transverse expectation divided by its trace in the mixture is exactly
\[
 \frac{\sum_{j\ne i}w_jx_jy_j}
 {\sum_{j\ne i}F(w_j)+\sum_{j\ne i}(1+\sqrt{1-w_j})^2x_j}.
\]
Indeed \(K_j=I+d_jP_j\); only its quadratic term survives transversely. The trace uses \(K_j^2=I+[w_j/(1-w_j)]P_j\). The numerator is bounded by \((1-w_i)/(2-w_i)\): use \(x_j+y_j\le1\), then concavity and homogeneity of \(xy/(x+y)\), with column sums \(\sum_{j\ne i}w_jx_j=1-w_i\) and \(\sum_{j\ne i}w_jy_j=1\). Zero terms follow by continuity.

The function \(F(w)=2/w-3+w+2(1-w)^{3/2}/w\) is decreasing and convex on \((0,1)\); the last factor is a product of nonnegative decreasing convex functions and the first three terms are decreasing there. Put \(z=(3-m)/4\), \(A=4F(z)\), \(B=(1+\sqrt{1-M})^2/M\). Jensen and \(w_j\le M\) bound the denominator below by \(A+B(1-w_i)\). Using downward rational square-root bounds for both constants, \(x/[(1+x)(A+Bx)]\) increases on \([0,1-m]\), as \(A>B(1-m)^2\) for those bounds. The resulting transverse ratio \(e\) satisfies \(r(1-3e)>0.735\). This verifies the score test for arbitrary PSD contact slacks by spectral decomposition. Fewer rays use the four-ray primal theorem directly. Four arbitrary-rank labels always have an extreme optimizer with at most five refined rays by the preceding rank count.

## 4. A uniform five- and six-effect region at the Hesse threshold

The flag theorem applies to every block-diagonal qutrit POVM \(Q_i\oplus z_i\): first refine to a qubit measurement and a single orthogonal flag, then send the flag to \(i\) with probability \(z_i\). It also gives a quantitative result with **no block assumption**. Any qutrit POVM with an effect of largest eigenvalue at least \(1-1/20000000\) admits simulation at \(t=1983/2500=0.7932>h\), independently of the number and ranks of the other effects. In particular this includes irreducible five- and six-effect measurements with arbitrarily small tail labels.

Let \(P\) project onto a corresponding eigenvector, \(Q=I-P\), and \(B_i=PE_iP+QE_iQ\). The pinched POVM has a simulator at \(f=499/625\). Write \(w_i=\operatorname{tr}E_i\), \(d_i=\|QE_iP\|\), \(a=t/f\), \(l=1-a\), and \(\kappa=l/(3t)\). Give the simulator mass \(a\). For labels with \(d_i\le\kappa w_i\) retain its outcomes. The missing target is
\(t(E_i-B_i)+l w_iI/3\succeq0\), of eigenvalue diameter \(2td_i\). For the remaining labels reject the simulator outcome. Their missing effect is \(\Phi_t(E_i)\), with diameter at most \(t w_i\). Each missing effect is a positive scalar plus a positive binary success operator of norm equal to that diameter. If the sum of the diameters is at most \(l\), use separate binary tests of the stated masses. The unspent mass, binary failures and rejected simulator outcomes sum to the required scalar pool by completeness. Assign its outcomes with the required scalar proportions.

The exceptional eigenlabel has \(d_i=0\). The other labels have total axial trace at most \(\delta=1/20000000\) and total planar trace at most two. Positivity gives \(d_i^2\le\operatorname{tr}(PE_i)\operatorname{tr}(QE_i)\). Thus \(\sum d_i\le\sqrt{2\delta}\); the total trace of the rejected labels is at most \(\delta/\kappa^2\). The exact scalar check is \(2t\sqrt{2\delta}+t\delta/\kappa^2<l\). The checker also verifies \(t>h\) with the triple-angle cubic and gives rational five- and six-label examples whose Hermitian commutants have dimension one.

**Four-ray cores.** A different boundary region allows the axes and all of the tail rays to vary arbitrarily. If four pure core effects in a spectral refinement carry all but \(\delta\le1/35\) of the total trace, the entire POVM has visibility at least **0.7936**, above \(h\). This enlarges the earlier \(1/384\) small-tail cutoff at the Hesse threshold. The four core rays may span the full qutrit and need no flag.

Write \(D=\sum_{\rm tail}E_j\), \(F=I-D\). Whiten the four core effects by \(F^{-1/2}\), obtaining a normalized frame whose \(\Phi_r\) image is simulable at \(r=5/6\). Refine a projective simulator branch to three rank-one basis slots \(U_k\); classical assignments can be sampled first. Put \(G_k=F^{1/2}U_k F^{1/2}\). The three \(G_k\) and the original tail form a normalized frame. Round 3, Eq. (3), simulates it at \(s=2(1-\delta)/(2+\delta)\).

For each such branch the desired **lifted** slot and tail effects at \(t=0.7936\) are
\[
 X_k=[\Phi_t(G_k)-(1-r)\Phi_t(F)/3]/r,\qquad X_j=\Phi_t(E_j).
\]
Their sum is the identity. Averaging and restoring the basis labels gives exactly the target, since the linear map for a basis slot is \(X\mapsto\Phi_t(F^{1/2}\Phi_r^{-1}(X)F^{1/2})\). This formula does not assert positivity for an arbitrary choice of parameters.

Here the lift is a classical postprocessing of the \(s\)-simulator. Put \(b=t/s\). The nonconstant coefficients for core output \(k\) are \(b/r\) from its own core slot and \((1-r)b/(3r)\) from each tail slot. Tail output \(j\) receives \(b\) from itself. Complete these rows by scalar terms, implemented by adding the same scalar coefficient in each input column. For a core row this term is
\[
 [(1-b)\operatorname{tr}G_k-(1-r)(1-(1-b)\delta/3)]/(3r).
\]
For a tail row it is \((1-b)\operatorname{tr}E_j/3\). Since \(\operatorname{tr}G_k\ge1-\delta\), it suffices that \((1-b)(1-\delta+(1-r)\delta/3)\ge1-r\) and \(b\le r\). Both inequalities hold at \(\delta=1/35\) by rationals, and improve at smaller \(\delta\). Before adding the constants every column sums to \(b/r\); by summing the row constants the rest is exactly \(1-b/r\). This gives a stochastic matrix even when some labels coincide.

## 5. Five-ray erasure with trace-dependent repair

For **every five-ray frame with all traces at least 0.467**, the visibility is at least **0.70**. The round-5 kernel erasure applied to a Parseval matrix \(V\), followed by the four-ray simulator at \(r=5/6\), gives a simulable tuple \(R_i=cE_i+b_i I\), where
\[
 L=5+2k,\quad c=rL/(L+1),\quad
 b_i=[(1-r)Lp_i+(1-w_i)/2]/(L+1),\quad p_i=w_i/3 .
\]
The proof of the erasure only needs a uniformly chosen member \(g\) of an orthonormal basis of the two-dimensional kernel with \(k|g_i|\le1\) for every member and coordinate. The next choice improves that allowance.

In a kernel basis the normalized complementary columns have qubit Bloch vectors \(m_i\), weights \(d_i=1-w_i\), and \(\sum d_i m_i=0\), \(\sum d_i=2\). Zero weights can have arbitrary directions. Choosing a basis axis \(u\) gives the two squared row amplitudes \(d_i(1\pm m_i\cdot u)/2\). There is an axis with all \(|m_i\cdot u|\le4/5\): the union of five bad double caps has normalized area at most one, and the closed good sets at slightly relaxed cutoffs have a common limiting point. Thus \(k^2(9/10)(1-w_{\min})\le1\) suffices. For another choice, order the traces and take \(u\) perpendicular to the differences of the first three complementary directions. Their common projection has magnitude at most \((2-D)/D\) with \(D=d_1+d_2+d_3>0\). One can therefore also take \(k^2\le\min(D/d_1,1/d_4)\), interpreting a zero denominator by continuity. Choose the larger guarantee before carrying out the erasure.

Set \(t=0.70\), start with simulator mass \(a=t/c\), and retain each label with fraction \(f_i=\min(1,(1-t)p_i/(a b_i))\). Binary tests of mass \(3tp_i(1-f_i)\) restore lost signal; the remaining outcomes supply the scalar pool exactly as in §2. The sufficient budget is \(\sum_i3tp_i(1-f_i)\le 1-t/c\). Increasing \(k\) raises the available budget and lowers the costs because \(b_i/c=[(1-r)p_i+(1-w_i)/(2L)]/r\).

The deficient labels form an initial segment of the sorted traces. All five cannot be deficient since \(c>t\) and \(\sum b_i=1-c\). For \(j=1,\ldots,4\) deficient labels let \(y\) be their mean trace. On that segment the cost per label is \(t w-(1-t)c w^2/[3b(w)]\), a concave function since \(b(w)>0\) is affine with positive intercept. Jensen bounds the cost by \(j\) times that expression at \(y\). Here \(y\ge\max(0.467,(3-(5-j))/j)\). For \(j=3\), also \(D=3-3y\), \(d_4\le3y-1\), using \(w_5\le1\). The script partitions each mean interval into 128 pieces and selects a safely rounded lower \(k\) there from either bound. Multiplication of the budget by \(b(y)\) gives a quadratic checked at every exact Bernstein control. Evaluating the raw concave expression at a smaller \(k\) gives an upper bound even if deficiency disappears at the actual larger \(k\). A second replay gives 0.695 under the 0.47 trace cutoff.

**Finite lift test.** For one missing ray, every possible triple of basis slots after applying the filter in §4 gives a four-ray frame with last trace \(w\). Its rank-one null projection fixes it up to a left unitary and column phases. The round-3 real chart is
\[
 V(x)=[I-2xx^T/(1+x^Tx)\mid 2x/(1+x^Tx)],\qquad
 w=4x^Tx/(1+x^Tx)^2 .
\]
When \(w<1/2\), the last coordinate of the null vector is largest. Order the other three so \(0\le x_3\le x_2\le x_1\). The code bounds this ordered region by a tetrahedron of stated side, intersected with the radial trace cutoff. Multiplying by \((1+x^Tx)^2\) leaves quartic effects; the linear formula for the lifted tuple can be applied directly to the round-3 polarized controls. Each candidate certificate checks 35 controls on its tetrahedron. A successful LP test reconstructs a nonnegative combination of rational labelled orthonormal bases and multiplies back exactly on all 19 independent coordinates. Binary assignments are included. The optional column generator uses the restricted LP's dual score to propose extra rotations, converted to exact integer quaternions; the proposal itself certifies no cell. Longest-edge bisection, a trace lower bound for excluded cells and the small-tail analytic test in §4 complete the traversal whenever the entire root closes.

At the Hesse threshold the smaller gate **did close**. Every five-ray qutrit frame with a trace at most **3/20 = 0.15** is simulable at **1983/2500**. Delete that ray, whiten the other four, simulate them at 5/6, and use the certified lift in every basis branch. A missing zero ray is already covered by the four-ray result. On the ordered tetrahedron of side 1/6 the verifier visited 83 nodes, certified 19 control leaves and one analytic leaf, and excluded 22 outside leaves. All 502 distinct successful control tests were rational. That smaller run covers traces through 0.10. Enlarging the root side to 13/64 and the trace cutoff to 3/20 closed all 74 leaves (43 outside, 28 by controls, three analytic) in 147 nodes, with 670 distinct successful rational control tests. No symmetry of the five-ray frame is needed. This is complementary to §5's bound for frames with larger minimum trace.

The wider lift at 0.70 through deleted trace 0.467 did not close. One fixed-library attempt reached a depth-31 cell and the subsequent adaptive rational-column run reached its 400-second cap. The latter reported at least 3,693 successful individual control tests. They do not cover the entire root. In particular §5 proves 0.70 under its stated lower trace hypothesis only. A separate 480-second pilot at 0.695 also did not complete. The explicit reproducer for the wide search is `codex_round6_lift.py --large`.

## 6. A remaining one-parameter problem for five pure effects

A five-ray Parseval frame has a two-row Naimark complement \(W\). Fix its normalized qubit rays \(P'_i\). The allowed complementary traces form the polytope \(d_i\ge0,\ \sum_i d_iP'_i=I_2\). At an interior point on all five coordinates there is a nonzero real null direction, since there are only four Hermitian constraints. Its coefficients sum to zero. Moving in both directions reaches endpoints at which a complementary trace vanishes. The corresponding qutrit coordinate has trace one and its effect is a sharp flag. Thus §1 settles **both endpoints of every such segment**. At a five-ray point already having a sharp flag no reduction is needed.

Explicitly, relative to any interior point with qutrit row matrix \(V\) and complementary traces \(d_i^0\), set \(D=\operatorname{diag}(\sqrt{d_i/d_i^0})\). A qutrit representative along the open segment is
\[
 (V D^{-2}V^*)^{-1/2} V D^{-1}.
\]
Its rows are orthonormal and orthogonal to the rows of \(WD\); this determines the complementary frame up to a common unitary. The endpoint Gram matrices are given directly by \(I-(WD)^*WD\). The square roots make visibility along the interior a genuine remaining question. For example the five harmonic columns \((1,\zeta^j,\zeta^{2j})/\sqrt5\) give independent effects: the five Fourier modes from \(-2\) to \(2\) recover their real coefficients. This frame is extreme and cannot be a convex mixture of its two sharp-flag endpoints, even allowing separate unitary alignments of those endpoints. Applying the invertible linear \(\Phi_t\) to such a hypothetical mixture gives the same obstruction.

The white-noise lift in §4 also has a concrete limitation. For a single deleted trace \(w\), take one of the three basis slots exactly along its ray. The slot's lifted effect on a perpendicular direction has eigenvalue
\[
 [(r-t)-(1-t)(2+r)w/3]/(3r).
\]
It is negative already at \(r=5/6,\ t=0.79\) for both \(w=3/5\) and \(w=1/2\), and decreases with \(t\) there. Thus a lift valid for *every* basis slot cannot reach \(h\) at these traces. A basis-dependent simulator or control of the interior Naimark fibre would be needed to use this approach further. Six pure qutrit rays have a three-dimensional complement, so the five-ray qubit null-direction argument does not extend automatically.

Six exploratory SDP runs, three independent complex Parseval frames each at five and six outcomes, returned 0.85467051, 0.86009173, 0.90090808 and 0.89503144, 0.85646397, 0.88025091 respectively (random seed \(607+n\), legacy vstar_fast). These are floating-point estimates and did not enter any bound. The local Astra CLI failed on initialization of its in-process app server with “Operation not permitted”. There is no separate model-referee verdict.

## Reproduction and verification

Run from this directory with assertions enabled and the supplied Python. The main flag replay needs no optimizer or third-party Python package. It recomputes all 833 tree nodes from the stored integer witnesses. The separate proposer uses CVXPY 1.9.3 and CLARABEL; floating-point values only select candidates. The inherited four-ray LP checker uses SciPy 1.18.1 to select rational columns and python-flint to solve and multiply the selected systems exactly. New files and their digests are listed in SHA256SUMS_codex.txt. [CVXPY 1.9.3 solver documentation](https://github.com/cvxpy/cvxpy/blob/v1.9.3/doc/source/tutorial/solvers/index.rst) · [SciPy 1.18.1 HiGHS interface](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog_highs.py)

~~~sh
P='python3'
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
for s in replay reserve overlap marginals deletion boundary balanced_erasure; do
  timeout 120 "$P" -B "codex_round6_$s.py" || exit 1
done
timeout 140 "$P" -B codex_round6_lift.py --cap15
# Regenerate proposals in memory and verify them:
timeout 120 "$P" -B codex_round6_flag.py
~~~

The independent marginal implementation also checks the actual unnormalized matrices on five complex rational frames (five through nine rays): on every pair it verifies positive scalar residues, totals the available reserves, restores the lost pure successes, and verifies every final labelled effect.

No numerical result was used to declare a counterexample. The unrestricted five- and six-effect Hesse-threshold claims and the global equality at \(h\) remain open.

The inherited vstar.py matches its round-2 SHA-256; the round-1 manifest records an older version of that same file. All 30 pre-round-6 entries of SHA256SUMS_codex.txt and all 18 entries of the round-2 manifest matched during this round.
