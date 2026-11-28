PARTIAL RESULT
The unrestricted maximum is strictly below 3/5. Every circuit with a reciprocal pair obeys 7/12, including arbitrary complex mixing. At full support the phase of the rail overlaps rules out a further class of nonreciprocal circuits.
The attainable value is 7/12. Its optimality remains open for nonreciprocal circuits on four or five supported ports.

## Setting and inputs from the referee

Use the five-mode experiment in STATEMENT.md. A double \(iij\) means two photons at port \(i\) and one at \(j\). An edge is reciprocal if both orientations are positive-probability Bell outcomes. Order the ports by decreasing ancilla intensity \(x_i=|c_i|^2\). Write \(A_i,B_i\) for their two rail vectors, \(a_i,b_i\) for their squared norms, and \(\delta_i=a_i-b_i\). Then \(a_i+b_i=1-x_i,\ \sum\delta_i=0\). Put \(L=\sum|\delta_i|\), so each \(|\delta_i|\le L/2\).

The Round 7 review accepted all claims. We use its corrected \(223/384\) bound for unequal reciprocal pairs at support four or five, and its one-click bound \(P\le2/3-L/12\). Its assessment of public priority remains qualified. The methodological precursor for the one-click argument is Calsamiglia. [Detector-resolved POVMs](https://arxiv.org/abs/quant-ph/0108108)

For \(G=A,B\) put \(m^G_{ij}=|\det(G_i,G_j)|^2,\ q=(m^A+m^B)/2,\ w=\sqrt{m^Am^B},\ r=m^A-m^B\), with edge indices suppressed. The degrees of \(m^A,m^B,q,r\) are \(a_i,b_i,(1-x_i)/2,\delta_i\), respectively. Each of \(m^A,m^B,q\) sums to one on unordered edges. A positive Bell double has
\[
p_{iij}=x_i w_{ij}=x_i(b_i/a_i)m^A_{ij}=x_i(a_i/b_i)m^B_{ij}.
\]
Triples fail. The probability of three distinct ports is \(D_0+E\), where
\[
D_0=3/8-\sum_i x_i^2(5-6x_i)/8,\qquad E=\sum_i(1-6x_i)\delta_i^2/8 .
\]
Write \(c=x_3,d=x_4,e=x_5\) when these letters denote intensities. Define
\[
F=D_0+[x_1(1-x_1)+x_2(1-x_2)+c(x_1+x_2)]/2.
\]
Round 7 proves \(F\le7/12\), strictly at support four or five. In the nonreciprocal case its initial accounting counts every distinct record and allocates \(x_iq_{ij}\) to each edge \(i<j\). The sum is \(F+E-(x_2-c)q_{12}-(c-d)q_{45}\). Any overestimate on an individual edge or failed distinct record can still be deducted.

## Two losses in the nonreciprocal bound

Let \(T\) be the total success on doubles. The unused edge allocation is nonnegative on every edge. On edges other than 45 it is at least \(c(q-w)\). On edge 45 the allocation plus the available term \((c-d)q_{45}\) pays at least \(c(q-w)\) as well. Cauchy–Schwarz at each port gives \(\sum_{j\ne i}w_{ij}\le\sqrt{a_i b_i}\). Consequently
\[
1-\sum w\ \ge\ \frac14\sum_i [(1-x_i)-\sqrt{(1-x_i)^2-\delta_i^2}]
\ \ge\ \sum_i\delta_i^2/8 .
\]
Here \(v-\sqrt{v^2-h^2}\ge h^2/(2v)\) for \(0<v\le1\), and a zero \(v\) contributes zero. Thus
\[
P\le F+E-c\sum_i\delta_i^2/8. \tag{1}
\]

There is a second loss for edges between the top three and bottom two. If the top orientation succeeds, the double identity gives \(r=4\eta_i q/(1+\eta_i^2)\), with \(\eta_i=\delta_i/(1-x_i)\). Such edges contribute at most \(2\sum_{\rm top}|\delta_i|\) to the sum of \(|r|\), by the degree formula. On all remaining cross edges the allocation exceeds actual success by at least \((c-d)q\ge(c-d)|r|/2\), even when the bottom orientation succeeds. Subtract the degree equations at ports 4 and 5. Their common edge cancels, so the sum of \(|r|\) on cross edges is at least \(|\delta_4-\delta_5|\).

For \(L>0\) put \(t=\sum_{\rm top}|\delta_i|/L\). If \(t<1/3\), the bottom imbalances have opposite signs since their total absolute value exceeds the total at the top. This gives
\[
P\le F+E-(c-d)L(1-3t)_+/2. \tag{2}
\]
We take the better of (1) and (2). Adding the two losses would count some of the same edges twice.

### Exact \(3/5\) certificate

For \(L>4/5\) the one-click bound suffices. For \(0<L\le4/5\) normalize the imbalances by \(L\). Their bottom square sum is at most
\[
B(t)=\begin{cases}1/4+(1/2-t)^2,&t\le1/2,\\(1-t)^2,&t\ge1/2.\end{cases}
\]
Indeed their absolute sum is \(1-t\) and each is at most \(1/2\). The top square sum \(h\) lies in \([t^2/3,\min(t^2,t/2)]\). After removing \(F\) and dividing by \(L^2/8\), (1) and (2) give, respectively, upper bounds
\[
(1-c)B(t)+(1-7c)h,\qquad
B(t)+(1-6c)h-5(c-d)(1-3t)_+ .
\]
The factor 5 uses \(4/L\ge5\). A nonpositive bound already gives \(P\le F\). For a positive one we can use \(L^2/8\le2/25\).

The companion script checks these scalar inequalities with fractions. Divide \(t\) into 32 closed intervals \([l,u]\). Use \(B(l)\), \(h\in[l^2/3,\min(u^2,u/2)]\), and \((1-3u)_+\). For each of the two endpoint values of \(h\), each upper polynomial is a cubic \(F\) plus an affine function of \(x\). The sorted intensity simplex has vertices \(V_k=(1,\ldots,1,0,\ldots,0)/k\) with \(k\) ones. Use the symmetric triaffine polarization of \(F\) from Round 7, averaging each affine addition over the three arguments. A cubic on a simplex is a convex combination of these 35 polarized vertex coefficients, by expanding the three copies of its barycentric coordinates. One bound must pass on the **whole** cell at both \(h\) endpoints. An unresolved cell is split at the midpoint of its longest edge into two covering simplices. All 47 leaves pass strictly below \(3/5\), at depth at most seven. If \(L=0\), \(P\le F\) directly. These checks prove the strict pointwise bound on the nonreciprocal branch.

## Closing the complex reciprocal branch

Only a balanced reciprocal pair at support four or five needs work. Use the reviewed Round 7 normal form, with \(x_1=x_2=a_1=b_1=a_2=b_2=1/3\). Let \(p,r_0\ge0,\ p^2+r_0^2=1,\ g=pr_0\), and \(\omega^3=1,\omega\ne1\). Top rails are \(A_i=(p\omega^i,r_0\omega^{-i})/\sqrt3,\ B_i=(r_0\omega^i,p\omega^{-i})/\sqrt3\), with positive ancilla amplitudes. A tail port has unitary coordinates \((T,U,V)\), ancilla \(T/\sqrt3\), and rails
\[
A_k=T(p,r_0)/\sqrt3-(r_0U,pV),\qquad
B_k=T(r_0,p)/\sqrt3+(pU,r_0V).
\]
Write \(x=|T|^2/3,\ y=|\delta_k|\). With \(\alpha_i=A_i^\dagger A_k,\ \beta_i=B_i^\dagger B_k\), one has \(\alpha_i+\beta_i=-T/3\) and \(\sum_{i=1,2}(\alpha_i-\beta_i)=2g(U+V)/\sqrt3\) by \(1+\omega+\omega^2=0\). Therefore
\[
S_k=r_{1k}+r_{2k}=2\delta_k/3+2g\,\Re(\bar T(U+V))/(3\sqrt3).
\]
Since \(|U+V|^2\le2(1-3x)\), it follows that \(|S_k|\ge(2/3)(y-b)_+\) for \(b=g\sqrt{2x(1-3x)}\). The offset \(b\) matters at nonreal Gram.

On an edge from top \(i\) to tail \(k\), a successful top orientation has \(r_{ik}=0\). Otherwise its charge \(q_{ik}/3\) exceeds success by at least \((1/3-x)|r_{ik}|/2\). The unique reciprocal edge is 12. The Round 7 upper bound, including the extra charge on 12, was \(F+E+cq_{12}-(c-d)q_{45}\). We can subtract \(\sum_k(1/3-x)(y-b)_+/3\) from it.

For \(L\le1\), \(y\le1/2\) and \(b\le1/4\). If \(x<1/6\), then
\[
(1-6x)y^2/8-(1/3-x)(y-b)_+/3\le (1-6x)b^2/8.
\]
For \(y>b\) factor \(y^2-b^2\) and use \((1-6x)(1/2+b)/8\le(1/3-x)/3\), since \(1/3-x\ge(1-6x)/3\). For \(x\ge1/6\) the left side is nonpositive. Thus the residual above \(F+cq_{12}-(c-d)q_{45}\) is at most \(g^2\sum_{\rm tail}x(1-3x)(1-6x)_+/4\).

Put \(s=d+e=1/3-c>0\). Round 7 proved \(F\le7/12-s/6-3s^2/16,\ q_{12}=g^2/3,\ q_{45}\ge3cg^2/2-(1-4g^2)s/2\). The resulting upper bound is affine in \(g^2\in[0,1/4]\). At zero the edge correction is at most \((c-d)s/2\le s/6\). At \(1/4\) the edge correction is \(c/12-3c(c-d)/8\). If \(c\ge1/6\), the residual is at most \(s/16\); 48 times the remaining margin above \(s/16\) in \(s/6-c/12+3c(c-d)/8\) is at least \(5s-4c+18c(c-s)=2/3-9s+36s^2>0\). If \(c<1/6\), then \(c\ge1/9,\ c<s\), and the residual is at most \((s+c/3)/16\le s/12\), covered by \(s/6-c/12\). Both endpoints keep the strict slack \(3s^2/16\). For \(L>1\) the one-click bound gives strict \(P<7/12\).

Together with the unequal-pair and low-support results this proves \(P\le7/12\) whenever a reciprocal pair exists, strictly at support four or five. The maximum over all circuits is attained by upper semicontinuity on compact \(U(5)\) as in Round 7. Consequently \(7/12\le P_{\max}<3/5\), an interval of width \(1/60\).

## A change of method: the imaginary parts of the rail overlaps

For a successful double the minor identity implies \(p_{iij}\le x_i\min(b_i a_j,a_i b_j)\). Indeed \(m^A_{ij}\le a_i a_j\) and \(m^B_{ij}\le b_i b_j\). Alternatively write \(m^A_{ij}/a_i^2=m^B_{ij}/b_i^2=v\); then \(v(a_i+b_i)\le a_j+b_j\). Hence \(p_{iij}=x_i a_i b_i v\le z_i(1-x_j)/4\), where \(z_i=x_i(1-x_i)\). Summing the minor identity at a fixed repeated port gives at most \(x_i\min(a_i,b_i)\le z_i/2\). The \(z_i\) are sorted because \(z_i-z_j=(x_i-x_j)(1-x_i-x_j)\).

Suppose \(L\le1\). With at most four successful doubles, their mass is at most \((z_1+z_2)/2\): each adds at most \(z_i/4\) and no source contributes more than two such units. The same bound holds with any number of doubles from at most two sources. Since \(E\le L^2/16\) (the two signs each sum in absolute value to \(L/2\)), it suffices to bound \(D_0+1/16+(z_1+z_2)/2\). Its 35 vertex coefficients are at most \(23/40<7/12\). If the success edges form a nonreciprocal five-cycle \(C\), their mass instead is at most \(\sum_{ij\in C,\,i<j}x_i(1-x_i)(1-x_j)/4\), allowing either orientation. Adding \(D_0+1/16\) gives a cubic. The exact checker verifies it strictly below \(7/12\) for each of the 12 labeled undirected cycles on the sorted ports (136 leaves in all, maximum depth 11). For \(L>1\) use the one-click bound in both cases.

At full support rephase the ancilla column to a real positive vector \(C\). Put \(J=\Im(P_A)\) entrywise, where \(P_A\) is the output projector onto the first two signal columns. This real skew matrix satisfies \(JC=0\), since \(P_A C=0\). Define a phase edge by \(J_{ij}\ne0\). Any vertex incident to a phase edge has phase degree at least two: a single nonzero summand in \((JC)_i\) cannot cancel.

For a successful \(iij\), put \(\alpha=A_i^\dagger A_j,\ \beta=B_i^\dagger B_j,\ k=c_ic_j>0\). Orthogonality gives \(\alpha+\beta=-k\). In bases aligned with the repeated-port rails the bottom-right reference entry vanishes. Its top-left entry must also vanish for a Bell outcome; the permanent gives \(b_i\alpha+a_i\beta=-a_i b_i k/x_i\). A positive double requires both rail weights positive. If \(a_i=b_i\), these equations imply \(a_i=x_i=1/3\). Otherwise their real coefficients are invertible, so both overlaps are real and \(J_{ij}=0\).

It follows that **a full-support violation requires either a port with \(a_i=b_i=x_i=1/3\), or a row of \(J\) that vanishes identically**. Indeed in the absence of both conditions all five vertices have phase degree at least two and every success edge avoids the phase edges. Reciprocity has already been settled. If there are five or more distinct success edges, at most five of the ten edges remain for the phase graph. Every phase degree must then equal two. A simple two-regular graph on five vertices is a five-cycle, and its complement is another five-cycle. The cycle bound excludes that possibility; the four-double bound excludes the rest. This implication also explains why a generic complex phase search misses the remaining branch. Real circuits have \(J=0\).

The remaining nonzero \(J\) without a balanced one-third port has a short list of possible graphs. With a zero row, exactly three or four vertices can be incident to phase edges, since their minimum phase degree is two. On four active vertices each has at most one missing edge to the others, so the success graph lies in a four-edge star plus a matching on its leaves. On three active vertices every internal edge is a phase edge; every success edge must meet one of the two zero rows. In both cases \(J\) has rank two: its kernel contains \(C\) and a coordinate vector, and its nonzero rank is even.

## Two further exclusions involving the lowest-intensity ports

* **Three largest ports rail-balanced.** The bottom imbalances are opposites of magnitude \(y\le1/2\) when \(L\le1\). For nonreciprocal cross edges with a successful top orientation, \(r=0\). On the other cross edges the unused allocation is at least \((c-d)q+d(q-w)\). On those edges \(\sum |r|\ge2y\) by the degree difference, so \(\sum q\ge y\). Also \(q-w\ge r^2/(8q)\) for \(q>0\); Cauchy–Schwarz and \(\sum q\le1\) give \(\sum(q-w)\ge y^2/2\). Thus \(P\le F+(1-3d-3e-2d)y^2/4-(c-d)y\). For a nonpositive quadratic coefficient the extra term is nonpositive; otherwise its maximum is at \(y=0\) or \(1/2\). The latter endpoint gives \(F+(1-5d-3e)/16-(c-d)/2<7/12\) by six exact simplex leaves. This proves strict \(P<7/12\) at support four or five in this class.
* **A zero-ancilla port carries maximal absolute imbalance.** At such a port \(i\), write \(y=|\delta_i|\), \(a_i+b_i=1\). The probability of exactly one detection there is \(1/2-a_i b_i\): the mean is \(1/2\), the two-count probability is \(a_i b_i/2\), and triples are impossible. In the reference basis perpendicular to the \(A_i\) rail the population in this sector is \(b_i/4\), because only the \(B\) photon can reach \(i\); conditioning the \(A\) reference on that basis vector has probability \(1/2\). The exchanged population is \(a_i/4\). Bell successes spend half their weight in each such population, so the failed mass in this sector is at least \((y^2+y)/4\). For each \(j\ne i\), the raw record has \(p_{jji}-x_jq_{ij}=-x_j\delta_i\delta_j/2\). In fact its reference matrix is \(c_j(A_i B_j^T+A_j B_i^T)/\sqrt2\), and the overlap cross term cancels against the two minor terms since \(A_i^\dagger A_j=-B_i^\dagger B_j\). Replacing the allocation on these edges and incident distinct records by their actual successes therefore saves at least \((y^2+y)/4+\delta_i\sum_j x_j\delta_j/2\); no positive record repeats \(i\). If \(y=\max|\delta_j|\), this is at least \((y-y^2)/4\ge y/8\) for \(L\le1\). But \(E\le yL/8\le y/8\). Hence \(P\le F<7/12\) at support four in the nonreciprocal case. The other branches follow from the preceding bounds.

## Checks, novelty and the remaining problem

Run the project Python with -B on verify_codex_round8.py. It uses only standard-library integer and rational arithmetic. Besides recomputing the simplex certificates, it sums all six labeled permanent terms for each of the 35 occupations in five unitary fixtures, checks normalization and tests the exact two-reference Gram equations. They include the referee's \(7/12\) control and its directed \(1/36\) record, a full-support circuit with phase degree at least two everywhere, and a support-four circuit with a maximally imbalanced zero port relative to its other ports. A new nonreal balanced reciprocal fixture has \(E>0,\ L<1\) and exactly four Bell doubles, each of weight \(16/625\). Two repeat different top ports with the same imbalanced tail singleton, where \(S_k=0\) despite \(\delta_k=-1008/12025\). This checks the need for the offset in the reciprocal proof. The exact inequalities, rather than the fixtures, give the uniform bounds. Round 8 has no independent referee verdict yet.

Novelty re-check, 2026-11-27. Bartolucci et al. exhibit \(7/12\); Schmidt and van Loock give numerical evidence for its optimality. The recent auxiliary-Schmidt-rank theorem addresses Bell-label readout in a different resource model, and the recent encoded-fusion theorem concerns measurement rounds. Indexed searches combined “generalized fusion”, “five modes”, “one ancillary photon”, “7/12”, “3/5”, “upper bound”, and “reciprocal”, including arXiv, Zenodo, GitHub, OpenReview, Preprints.org, Hexagon, ResearchGate and Scholar; the authors' companion repo was also checked. This short search found no prior proof of this cap or the reciprocal and phase-graph exclusions. Public priority is undetermined. [Construction, §VII.3](https://arxiv.org/html/2106.13825#S7.SS3) · [Optimization, §III.1](https://arxiv.org/html/2410.20261v1#S3.SS1) · [Companion repository](https://github.com/schmidtfrk/GeneralizedFusions) · [Auxiliary Schmidt rank](https://arxiv.org/abs/2606.24591) · [Encoded measurement rounds](https://arxiv.org/abs/2611.22412)

A violation needs at least five nonreciprocal successful doubles from at least three repeated ports, with \(E>0\). At full support, start with a port whose entire rail-overlap row is real after ancilla rephasing. When its two rail weights are positive, align both local rail bases there. The two aligned signal columns and the ancilla column are then real, leaving two columns in the complexification of a real two-plane. This gives a lower-dimensional parameterization for testing the remaining Bell equations on the listed graphs, with \(J=0\) as a separate real case. Full-support balanced one-third ports without a real-overlap row and the remaining support-four circuits also need a converse.
