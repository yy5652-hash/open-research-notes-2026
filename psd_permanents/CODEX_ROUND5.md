# Marcus (5,2) above rank four · 26 November 2026

**PARTIAL RESULT.** Marcus (5,2) holds for every ten-vector complex unit-norm tight frame, with any pairing. The proof also covers non-tight frames near the rank-five and rank-six tight loci. At arbitrary rank it gives the inequality and its positive-definite equality condition when the largest eigenvalue of the normalized atom Gram matrix is at most \(5/3\). A shorter two-angle certificate applies through \(3/2\). The unrestricted non-tight case remains unresolved.

After unit normalization, any one of the conditions in a row suffices. Here \(s=\sum_{ij}|A_{ij}|^2\), \(L=\lambda_{\max}(A)\), and \(c_i\) is the internal cosine of packet \(i\).

| Gram rank | Sufficient conditions established in round 5 |
|---|---|
| Any | \(L\le5/3\), or \(s\ge33\), or some \(c_i\ge12/25\) |
| Five | \(L\le129/64\), or \(s\le20+1/400\), or \(s\ge30\) |
| Six | \(L\le17/10\) |

## Statement, sources and tests

Partition the Gram matrix \(A\) of ten complex vectors into five pairs. Set \(P_{ij}=\operatorname{per} A_{ij}\). The target is \(\operatorname{per} A\ge\operatorname{per} P\), with equality for positive definite \(A\) precisely when the off-diagonal packet blocks vanish. A zero atom gives equality. Individual unit normalization divides both permanents by the same positive factor. All the spectral and angle conditions below refer to these unit atoms. Write \(L=\lambda_{\max}(A)\), \(s=\operatorname{tr}A^2\) and \(c_i=|u_i^*v_i|\) within packet \(i\).

The local STATEMENT.md records the survey statement. On 26 November 2026 I searched for the Marcus–Minc five-pair case, resolutions of Tubbenhauer's remaining cell, and Gram permanent lower bounds. I checked Tubbenhauer v1 and the author's project page. Its five-block theorem assumes block size at least three. Its four-block theorem applies at block size two. The original 1965 DOI did not return the text. I found no unrestricted (5,2) resolution in those sources. No priority claim is made. [Marcus–Minc](https://doi.org/10.1080/00029890.1965.11970575), [Zhang, §7](https://arxiv.org/abs/1608.02844), [Tubbenhauer, §§1,5,9](https://arxiv.org/html/2611.22058v1), [author's project page](https://www.dtubbenhauer.com/blockpermanents.html), [Lieb's block inequality](https://doi.org/10.1512/iumj.1967.16.16008).

The initial refutation probe generated 20 Gaussian-integer frames at each rank from 5 through 10. A triangular leading minor certifies the rank. Respectively 3, 13, 17, 16, 18 and 20 frames passed the strict five-angle filter. All 87 gave positive exact gaps. The smallest ratio was \(688688613205664/398081140810223\), at rank ten. The same samples audit every pair identity, all 30 oriented triple bounds, both averaged inequalities below, and the centered matrix identity (5). The verifier checks integer magnitude bounds before lifting modular residues. Two structured examples also have independent ordinary polynomial checks.

## 1. A lower bound from triples in any dimension

Use the holomorphic Gaussian norm \(\|z^\alpha\|^2=\alpha!\), with distinct monomials orthogonal. Put \(d_i=1+c_i^2\). Normalize each packet quadratic \(q_i\) to norm one and write
\[
 q_i(z)=z^TS_i z/\sqrt2,\qquad \Gamma_i=S_iS_i^*,\qquad
 R_i=(u_i u_i^*+v_i v_i^*)/2.
\]
The eigenvalues of \(\Gamma_i\) on its two-plane are \(1/2\pm c_i/d_i\), and those of \(R_i\) on the same axes are \((1\pm c_i)/2\). These are the normalized sum and difference axes after phasing the atoms. Write \(\Gamma=\sum_i\Gamma_i\). Regard the \(q_i\) also as coefficient vectors of unit linear forms on the coarse Gaussian space of quadratics. By Wick expansion the normalized fine and coarse squared norms are \(F=\operatorname{per} A/\prod d_i\) and \(C=\operatorname{per} P/\prod d_i\).

For packet edges put
\[
 w_{ij}=|\langle q_i,q_j\rangle|,\quad z_{ij}=4\operatorname{tr}(\Gamma_i\Gamma_j),
 \quad x_{ij}=z_{ij}+w_{ij}^2,\quad T=\sum_e w_e^2,\quad Z=\sum_e z_e .
\]
Set \(W=(w_{ij})\) with zero diagonal and \(U=\operatorname{per}(I+W)\), so \(C\le U\). Let \(J\) be the maximum, over edges, of the sum of the six weights sharing exactly one endpoint with that edge. Write
\[
 D_3=\sum_{a,b,c\ {\rm distinct}}\operatorname{tr}(\Gamma_a\Gamma_b\Gamma_c),
 \qquad E_{22}=\frac1{15}\sum_{\{e,f\}\ {\rm disjoint}}x_ex_f .
\]
The trace sum is ordered and real, and the edge-pair sum is unordered. Then
\[
 F\ge 1+\frac{T}{5}+
       \left(\frac25-\frac{J}{30}\right) Z+\frac4{15}D_3+E_{22}.       \tag{1}
\]
A second lower bound replaces \(4D_3/15\) by \(-Z\sqrt{Z/200}\).

For a unit quadratic \(q\), commute its annihilation operators through its creation operators. In Takagi axes, \([\partial_j,z_k]=\delta_{jk}\) gives
\[
 \|qH\|^2=\|H\|^2+2\sum_s\lambda_s\|D_{u_s}H\|^2+\|M_q^*H\|^2 ,
\]
where \((\lambda_s,u_s)\) diagonalize \(\Gamma_q\), \(D_u=\sum\bar u_j\partial_j\), and \(M_q\) means multiplication by \(q\). In particular the two-packet fine norm squared is \(1+x_{ij}\). The rank-two trace/Frobenius inequality on \(S_i^*S_j\) gives \(z_{ij}\ge2w_{ij}^2\). With \(h_i=1/2-c_i/d_i\) one also has \(z_{ij}\ge4\sqrt{h_i h_j}\,w_{ij}\). Indeed in the Takagi bases \(w_{ij}\) is at most the sum of \(\sqrt{\lambda_{is}\lambda_{jt}}\,|u_{is}^*u_{jt}|^2\); in \(z_{ij}/4\) the weights are \(\lambda_{is}\lambda_{jt}\).

In a triple mark \(c\) and differentiate \(q_aq_b\) along \(u\). Write \(l_i=D_uq_i\), a linear form with coefficient \(\sqrt2 S_i\bar u\). The two derivative terms are \(l_aq_b\) and \(l_bq_a\). Their inner product expands by commuting one linear annihilator into \(\langle l_a,l_b\rangle\langle q_b,q_a\rangle\) and \(\langle D_{l_b}q_b,D_{l_a}q_a\rangle\), up to simultaneously conjugating the expressions. Here \(D_{l_i}q_i=2\Gamma_i u\). The first term and its conjugate cost at most \(w_{ab}(\|l_a\|^2+\|l_b\|^2)\). The two diagonal squared norms are at least \(\|l_a\|^2+\|l_b\|^2\). Sum in the eigenbasis of \(\Gamma_c\) to obtain the lower bound for the triple
\[
 1+x_{ab}+(1-w_{ab})(z_{ac}+z_{bc})
                 +16\Re\operatorname{tr}(\Gamma_a\Gamma_b\Gamma_c).       \tag{2}
\]
Alternatively,
\[
 |\langle\Gamma_a u,\Gamma_b u\rangle|
 \le\|\Gamma_a^{1/2}\Gamma_b^{1/2}\|
       \sqrt{(u^*\Gamma_a u)(u^*\Gamma_b u)} .
\]
The operator norm is at most \(\sqrt{z_{ab}}/2\). Thus (2) also holds with its final term replaced by \(-\sqrt{z_{ab}}(z_{ac}+z_{bc})\).

For each of the 30 choices of a complementary pair \(e\) and a base pair \(f=ab\) in the remaining triple, Lieb gives \(F\ge(1+x_e)H\), where \(H\) is the triple fine norm squared. Use (2) for \(H\) and \(H\ge1+x_f\) for \(x_eH\). Each edge occurs six times as a base or complementary pair combined and six times incident to the marked singleton within its triple. The loss from \(w_f\) is bounded by \(JZ/30\). Each unordered triple contributes its trace three times, while its six ordered traces sum to six times the real part. This proves (1).

For the alternative, Cauchy–Schwarz bounds \(\sum_{f\sim g}\sqrt{z_f}z_g\) by \(\sqrt{6Z\sum_{f\sim g}z_fz_g}\), with ordered adjacent pairs. The inner sum is at most \(3Z^2/4\). Normalize to total mass one. Moving the combined mass of two nonadjacent supported vertices of the line graph onto the endpoint with larger neighbor sum does not decrease this objective. A maximizer can thus be supported on a clique. A pairwise intersecting family of edges in the five-vertex graph has at most four members, and \(1-\sum p_i^2\le3/4\) there. Division by 30 gives \(Z\sqrt{Z/200}\).

## 2. A frame cap at arbitrary rank

**If \(L\le3/2\), the inequality is strict whenever some cross-packet atom inner product is nonzero.** Every \(c_i\le1/2\) here since the two-atom principal Gram has eigenvalue \(1+c_i\).

For packets \(i,j\) write \(m=w_{ij}\). If \(x,y\) bound their respective sums of edges to the other three vertices, the coarse norm squared divided by the coarse triple norm squared is at most
\[
 1+m^2+x^2+y^2+2mxy+x^2y^2.                                  \tag{3}
\]
Multiplying the coarse triple polynomial \(H\) by the two unit linear forms gives the constant \(1+m^2\), their first-derivative norms squared divided by \(\|H\|^2\), the cross term with coefficient of modulus \(2m\), and the mixed second-derivative norm squared divided by \(\|H\|^2\). The product rule bounds the derivative norms by \(x\|H\|,y\|H\|,xy\|H\|\). Products with factors omitted have norm at most \(\|H\|\) by Lieb. On the fine side the ratio to the same coarse triple squared norm is at least \(1+m^2+z_{ij}\) by Lieb and the three-packet theorem. An edge with \(z_{ij}\) greater than the four nonconstant costs in (3) settles the input strictly.

Let \(b_{ij}=|P_{ij}|\). The two terms of the block permanent give \(b_{ij}\le2\operatorname{tr}R_iR_j\), including equality at \(i=j\). As \(2\sum R_i\preceq LI\), every raw row sum is at most \(L\). Valid upper radii are \(x=(L-d_i)/\sqrt{d_i}-m\sqrt{d_j}\) and \(y=(L-d_j)/\sqrt{d_j}-m\sqrt{d_i}\), since \(d_k\ge1\) on the complementary vertices. Set \(k=2(1-c_i)(1-c_j)/\sqrt{d_id_j}\), so \(z_{ij}\ge km\). The 826 closed rational rectangles in codex_round5_cap.py show that every edge escaping (3) satisfies
\[
                       m\le1/6,\qquad z_{ij}\ge(9/2)m^2.                  \tag{4}
\]
On each angle rectangle the verifier rounds \(k\) down to \(k_0\), sets \(m_0=\min(1/6,2k_0/9)\), and bounds \(x,y\) above there. Negative remaining capacity excludes larger edges. Otherwise \(k_0m_0\) exceeds the cost. For larger feasible \(m\), \(x,y\) decrease with slopes at most \(-1\) and are at most \(1/2\). Differentiating \(x^2+y^2+2mxy+x^2y^2\) shows it decreases. Smaller \(m\) already satisfies (4). Maximum subdivision depth is 15.

Let \(g(t)=1+2t+9t^2/2+22t^3/5\). Counting permutations by their 2, 3, 4 or 5 moved vertices gives \(U\le1+g(\mu)T\) if every \(w_e\le\mu\). Retain two moved factors, use \(2ab\le a^2+b^2\), bound the rest by \(\mu^{j-2}\), and average over retained positions. The four counts are \(10,20,45,44\). At \(\mu=1/6\), \(g=1597/1080\). Normalized row sums are at most \(1/2\), so \(T\le5\mu/4\) and \(J\le1\). If \(F\le U\), averaging disjoint pairs gives \(F\ge1+(T+Z)/5\), hence \(Z\le(5g-1)5\mu/4\) and \(\sqrt{Z/200}<41/500\). For \(T>0\) the alternative to (1) implies
\[
 F\ge1+[1/5+(9/2)(2/5-1/30-41/500)]T>1+gT.
\]
For \(T=0\), \(C=1\), and a nonzero cross-packet atom correlation gives \(z_{ij}>0\) for some pair. Orthogonal packet planes give equality by direct factorization.

## 3. Rank-five and rank-six neighborhoods of tightness

For dimension \(r=5,6\), put \(t=5/r\), \(B=\Gamma-tI\), \(V=\operatorname{tr}B^2\), and \(G_2=\sum_i\operatorname{tr}\Gamma_i^2\). In this section \(c_i\le1/2\) throughout. If \(\Pi_i\) projects onto packet \(i\)'s two-plane and \(\Delta_i\) is the product of the two eigenvalues of \(\Gamma_i\), put \(M=\sum_i\Delta_i\Pi_i\). Direct expansion gives
\[
\begin{split}
 Z&=2(5t-G_2+V),\\
 D_3&=5t^2-5+3(1-t)G_2+3(t-1)V+\operatorname{tr} B^3+3\operatorname{tr} BM .
\end{split}                                                        \tag{5}
\]
Indeed \(\Gamma_i^2=\Gamma_i-\Delta_i\Pi_i\) and \(2\operatorname{tr}\Gamma_i^3=3\operatorname{tr}\Gamma_i^2-1\). Expand \(\operatorname{tr}\Gamma^3-3\operatorname{tr}(\Gamma\sum_i\Gamma_i^2)+2\sum_i\operatorname{tr}\Gamma_i^3\). Since \(B\succeq-tI\), \(\operatorname{tr}B^3\ge-tV\).

For \(q\in\{0,1/4,3/10,7/20,2/5\}\), bound \(M+q\Gamma\) in an eigenvalue interval of width \(H\). In the packet axes the eigenvalue ratios of \(\Delta_i\Pi_i+q\Gamma_i\) to \(R_i\) are
\[
 (1\pm c_i)(1\mp c_i)^2/(2d_i^2)+q(1\pm c_i)/d_i .
\]
Interval endpoints on closed angle bins of width \(1/100\) give lower and upper constants \(\ell,u\). Thus \(\ell\sum R_i\preceq M+q\Gamma\preceq u\sum R_i\). The frame has trace ten and eigenvalues at most \(L\), so one may take
\[
 H=u L/2-\ell\max(0,10-(r-1)L)/2 .
\]
The squared Hilbert–Schmidt norm of the traceless part of a Hermitian matrix with spectral range \(H\) is at most \(rH^2/4\), by expanding about the midpoint. Therefore
\(\operatorname{tr} BM\ge-qV-\sqrt{rV}H/2\).

Let \(k=2/5-J_{\max}/30\), where \(J_{\max}\) is any certified upper bound for \(J\). Combining (1) and (5) yields a fine lower bound of \(T/5+E_{22}\) plus
\[
 1+10kt+\tfrac4{15}(5t^2-5)
 +[-2k+\tfrac45(1-t)]G_2
 -\frac{rH^2}{25[\,2k+\tfrac4{15}(2t-3-3q)\,]}.                    \tag{6}
\]
Use (6) only for positive denominator inside the square brackets. It follows by minimizing a quadratic in \(\sqrt V\). The coefficient of \(G_2\) is negative in every accepted use. Since \(g(d)=1/2+2(d-1)/d^2=\operatorname{tr}\Gamma_i^2\) for \(d=d_i\) is increasing and concave on \([1,5/4]\), for a mean-diagonal bin \([a,b]\) the verifier substitutes \(G_2\le5g(b)\). The bin also gives \(\max(0,5(a-1)-1)\le c_i^2\le\min(1/4,5(b-1))\).

Two independent floors are retained. The spherical Jensen argument in PROOF.md gives \(F\ge(r)_{10}e^{-10H_{r-1}}/b^5\), with rising factorial and harmonic number. The matching bound in CODEX_ROUND3.md §4 gives \(F\ge b_*(S_0)+T/5\), with \(S_0=\max(0,2(25/r-5g(b)))\) and \(b_*(x)=\min((1+x/10)^2,1+x/4)\). Here \(Z\ge S_0\) and both branches of \(b_*\) have slope at least \(1/5\). The elementary matching average also gives \(1+(T+Z)/5+E_{22}\).

**Graph verification.** Each mean bin has width \(1/100\). On an edge box with lower magnitudes \(l_e\) and upper magnitudes \(h_e\), row and total raw budgets are \(L\) and \(5L\). If \(m=\max(1,5a-5)\), then every \(d_i\ge m\) and
\(\sqrt{d_i d_j}\ge p=m+(47/100)(5a-15/4-2m)_+\). The square-root chord on \([m,5/4]\) proves this, as in round 4. Hence \(J_{\max}=2(L-m)/p\) works, and the sum of normalized edges is at most \((5L-5a)/(2p)\). The verifier also uses individual raw rows. Writing \(v_i=d_i-1\), \(r_i=\sum_{e\ni i}l_e\), it uses
\[
 1+r_i+(1+0.47r_i)v_i+0.47\sum_{j\ne i}l_{ij}v_j\le L .
\]
This first supplies individual capacities for \(v_i\). Subtract the other capacities from \(5(a-1)\) for mandatory lower bounds on each \(v_i\). Substitution tightens the row and edge upper endpoints. In the total budget the cheapest admissible allocation of \(\sum v_i\ge5(a-1)\) to the row coefficients gives an upper bound on the remaining edge mass. Integer capacity bounds round outward. Vertex relabeling and the affine majorant for \(U\) on each box use the round-four checker. Its 1,024 direct permutation audits run at startup.

The new graph checker compares the floors above, every disjoint-pair product, and the two-packet cut. For a cut \(e\) let \(H_e\) denote the *coarse squared norm* of its complementary triple. One has \(H_e\ge\max(1,1+\sum_{\rm triple} l_f^2-2\prod_{\rm triple}h_f)\). The cross-cut terms of \(C\) have absolute sum at most
\[
 U(h)-(1+h_e^2)\operatorname{per}(I+W(h))_{\rm triple},
\]
where the final permanent is taken on the complementary principal submatrix. This subtracts precisely the internal permutations at the same upper corner; the remaining polynomial has nonnegative coefficients. The fine lower is \((1+w_e^2+z_e)H_e\). Thus the cross-cut upper must be at least \(z_e H_e\) for a failure. It gives an upper bound on each \(z_e\); each disjoint-pair product gives another. Their sum must reach \(S_0\). Lower bounds on \(z_e\) use both inequalities following (1), with individual angle capacities rounded outwards. When the largest edge is at most \(1/16\), \(Z\ge(2/5)\sum w_e\) and the elementary matching average beats \(1+g(1/16)T\) for \(T>0\). If \(T=0\), Lieb handles the input directly.

Edges use a mesh of \(1/128\). They remain continuous variables in closed boxes. Among equivalent labelings edge 01 is largest, 02 is the largest edge from that pair to the other three vertices, and 03 is at least 04. Every inconclusive box with width greater than one mesh unit is replaced by its two closed children. A remaining inconclusive terminal box fails the run. Fine and coarse comparisons are strict in integer units of \(128^{-5}\), except for the direct small-edge test. All 25 bins passed in both runs.

| Ambient dimension | Atom frame upper bound \(L\) | Mean bins | Graph boxes visited |
|---|---:|---:|---:|
| 5 | \(129/64\) | 25 | 31,596,655 |
| 6 | \(17/10\) | 25 | 11,220,613 |

A normalized tight frame of rank \(r\) has exactly \(r\) nonzero frame eigenvalues, all \(10/r\). For ranks five and six this is inside the table; for ranks seven through ten it is inside §2. A packet with \(c_i\ge1/2\) is already covered in every rank by round 4. Ranks one through four are covered by its rank-four proof draft. This proves the tight-frame statement for every pairing.

There is also a full **rank-five band \(20\le s\le20+1/400\)**, without an independent bound on \(L\). Write the frame as \(2I+H\). Then \(\operatorname{tr}H=0\), \(\operatorname{tr}H^2=s-20\), and \(L\le2+\sqrt{4(s-20)/5}\) by Cauchy–Schwarz on the other four eigenvalues. The raw row bound improves to \(2+\sqrt{(d_i/2-1/5)(s-20)}\) by pairing \(H\) with the traceless part of \(R_i\). The total raw budget is \(s/2\). With these bounds and the local triple tests below, all 25 bins pass in **42,777,293 boxes**. This band includes the descent endpoint in §6. An attempted extension to \(s\le20+1/100\) left a terminal box in mean bin 12; no whole-band claim is made there.

**Unrestricted rank through \(L=5/3\).** A second application of the graph checker pads every input to dimension ten. It needs neither a lower bound on the smallest physical frame eigenvalue nor (6). The 25 bins gave **37,392,405 graph boxes**, all certified. Here are the additional tests used in this run.

* For an input with \(F\le U\), \(Z\le5(U-1)-T\). Use the box upper for \(U\) and lower for \(T\), then round \(\sqrt{Z/200}\) up. For the coefficient in (1), bound each six-neighbor sum by both the six upper edge endpoints and the two endpoint row budgets minus twice the edge lower endpoint. If its resulting coefficient of \(Z\) in the dimension-free version is positive, substitute the larger of the available sum lower bounds. Keep \(E_{22}\) using the disjoint lower products.
* If the sum of the two unknown squared cosines is at most \(2v\), the linear edge coefficient in §2 is at least \(2(1-\sqrt v)^2/(1+v)\), for \(v\le1/4\). For fixed sum of squares \(b\), the numerator without its factor two is \(1-\sqrt{b+2p}+p\), \(p=c_ic_j\). It is decreasing up to \(p=b/2\) since \(c_i+c_j\le1\); the denominator is at most \(1+b/2\). The checker derives the sum cap from both individual capacities and the mean-bin upper endpoint after deducting mandatory masses on other vertices.
* From the complementary cut and all disjoint pairs obtain conditional upper bounds \(\bar z_f\) on the physical exchange. For each complementary pair \(e\) and base pair \(f\) of its triple, the dimension-free form of (2) gives the lower bound
\[
 (1+x_e)\big[1+x_f+(1-w_f-\sqrt{\bar z_f})_+(z_g+z_h)\big]
\]
for \(F\). The positive part is legitimate because Lieb separately gives \(1+x_f\) for the triple. The two remaining triple edges are \(g,h\). All square roots on the adverse side round up by integer square root.

Thus \(\operatorname{per}A\ge\operatorname{per}P\) for every normalized \(A\) with \(L\le5/3\). The graph proof is strict when there is nonzero inter-packet coupling and all \(c_i\le1/2\), including \(T=0\) by the argument in §2. For larger \(c_i\), use round 4. For positive definite \(A\) this also gives the equality clause: subtract a small positive multiple \(tI\), then renormalize. The marked cosine increases, so the inequality holds for the residual. CODEX_ROUND2.md §3 gives an additional gap at least \(t^8\sum_{i<j}\|A_{ij}\|_F^2\) on adding back \(tI\). Orthogonal packet blocks give equality.

## 4. Two further dimension-free tests

**Marked angle.** The covariance insertion proof of CODEX_ROUND4.md §1 extends from \(c\ge1/2\) to \(c\ge12/25\). Only the additional band needs checking. In its notation \(h=(1-c)^2/[2(1+c^2)]\), take \(t_1=311/200,\ a=t_1^2-1,\ t_2^2=1+ha/(a-1+h)\). The coarse rank-one comparison is an equality in the inverse-diagonal test. The fine comparison on every binary degree \(1\le n\le8\) uses the diagonal
\[
 1+[(1-h)i(i+3)+h j(j+3)]/2-t_1^i t_2^j
\]
and squared link \(h(1-h)i(i-1)(j+1)(j+2)/4\), \(i+j=n\). The first diagonal at each parity and each subsequent Schur pivot are bounded below on 14 closed cells, from \(h=1/10\) to the value for \(c=12/25\). Here \(t_2\) increases with \(h\); the square-root endpoint is rounded upward by integer square root. Degree zero is equality. Applying the four-packet theorem after the common physical substitution gives the unrestricted-rank marked-packet claim.

**Small normalized packet rows.** When all \(c_i\le c\), write \(\theta=c/(1+c^2)\), \(h=1/2-\theta\), \(S=\sum_i r_i\), \(r_i=\sum_jW_{ij}\le R\). The following three pairs \((c,R)\) suffice in any rank:
\[
          (0,33/32),\qquad(1/20,7/8),\qquad(1/10,2/3).
\]
For the proof, let \(H_2=\sum_i(c_i/d_i)^2\le5\theta^2\). Since \(\operatorname{tr}\Gamma^3\ge(\operatorname{tr}\Gamma^2)^2/5\), \(G_2=5/2+2H_2\), and \(\Gamma_i^2\preceq(1/2+\theta)\Gamma_i\), expansion of the ordered distinct trace gives
\[
 D_3\ge Z^2/20-(1/4+3\theta/2)Z-H_2.
\]
Use (1), \(J\le2R\), and \(Z\ge(1-2\theta)S\). All resulting linear coefficients of \(Z\) used here are positive. For \(\mu=\max w_e\le1/5\), the matching average already suffices since \(1/5+4h/(5\cdot(1/5))>g(1/5)\). Otherwise \(S\ge2/5\), allowing the constant cost \(4H_2/15\) to be absorbed in the coefficient of \(S\). If \(\mu\ge R/2\), use (3) on that edge with \(x,y\le R-\mu\) and \(z_e\ge4h\mu\). Checking at \(\mu=R/2\) suffices since the cost decreases on the remaining interval.

In the remaining region the proposed upper-minus-lower test can be made affine in each row separately. In (1) the resulting fine lower is at least
\[
 1+T/5+
 \left[(1-2\theta)(1/3-R/15-2\theta/5)-\frac{2\theta^2}{3(1/5)}\right] S
 +\frac{(1-2\theta)^2}{60}\sum_{i\ne j}r_i r_j+E_{22}.
\]
Here \(S^2\ge(5/4)\sum_{i\ne j}r_i r_j\). Replace each \(w_e^2\) by \(W_{ij}W_{ji}\), each linear \(w_e\) by \((W_{ij}+W_{ji})/2\), and use \(x_e\ge w_e^2+4h w_e\) in disjoint products. These substitutions agree on symmetric inputs and the resulting difference against \(\operatorname{per}(I+W)\) is affine in each directed row. Every row vertex has zero, one or two off-diagonal coordinates equal to \(R/2\), all others zero. Simultaneous relabeling fixes the first row up to three choices; the verifier checks all \(3\cdot11^4=43923\) representatives. The verified minimum slack per positive unit of \(S\) is \(251/61440,\ 1266377/205825280,\ 15379/1377135\), respectively. These are sufficient conditions even when the atom frame upper bound in §2 fails.

## 5. The higher-purity end of the residual problem

For all ranks, \(s\ge33\) suffices. In rank at most five, \(s\ge30\) suffices. With the marked-angle theorem it suffices here to consider \(c_i\le12/25\). Set \(D=1+(12/25)^2\). The matrix \((b_{ij}/D)\) has entries at most one, with total at most \(s/(2D)\). The interpolated Brégman bound of CODEX_ROUND.md gives the coarse upper \([D f(\min(5,10p/D))]^5\), where \(p=s/100\) and \(f\) is the increasing concave rational majorant of the row factors \((j!)^{1/j}\) used in the earlier certificates.

For reproducibility, here is the spectral certificate. Pad to dimension \(d=10\) or \(5\). Let the \(\lambda_j\) be the decreasing eigenvalues of the trace-one average atom projector, and \(\Lambda_r=\sum_{j\le r}\lambda_j\). For \(r\le4\), \(0\le k\le10\) and decreasing positive diagonal \(t_j=(17/16)^{n_j}\) ending at one, the unnormalized fine log permanent has lower bound
\[
 \log\frac{(d+9)!(r+k-1)!}{(d+k-1)!(r-1)!}
 -(10-k)H_{d+k-1}-kH_{r+k-1}
 +10(H_{r+k-1}-H_{r-1})\Lambda_r
 +\sum_j(1+10\lambda_j)\log t_j
 -(10+d)\log\frac{\sum_jt_j+(k/r)\sum_{j\le r}t_j}{d+k}.
\]
This is the Gaussian substitution and tilted-sphere argument in CODEX_ROUND2.md §1 and CODEX_ROUND3.md §3. The tilt is the \(k\)-th power of the squared projection onto the top \(r\) dimensions. Its normalization and log moment are beta moments. For an atom its tilted log overlap has a concave dependence on projected mass, so the endpoint chord gives the displayed \(\Lambda_r\) coefficient. The common diagonal substitution only raises that mass. Log concavity bounds transformed squared lengths below by their weighted coordinate logs, and bounds the radial-denominator log above by its log mean. These steps do not use dimension four.

The new verifier tracks four leading eigenvalues in closed boxes. Initially \(\lambda_j\le\min(37/50,1/j)\), because each pair's atom frame has norm at most \(1+12/25\). In a box \([a_j,b_j]\), enforce ordering and the trace. A required \(p\ge p_0\) also implies
\[
 p_0\le\sum_{j<i}b_j^2+\lambda_i(1-\sum_{j<i}a_j).
\]
For an upper purity bound, extend the four upper caps by repeating the fourth and greedily fill them from the largest until mass one is exhausted. This vector majorizes every admissible spectrum, hence bounds its squared norm above. For each \(j\), lower-bound \(\Lambda_j\) by the maximum, over \(0\le i\le\min(j,4)\), of \(A_i+(j-i)(1-A_i)/(d-i)\), \(A_i=\sum_{k\le i}a_k\). This follows by averaging the remaining ordered coordinates. Summation by parts gives the affine witness its lower value throughout the box. Floating point proposes the integer indices; harmonic numbers, spectral feasibility and accepted log bounds are rational. A box must pass a strict comparison, be excluded, or be split. No depth-limit failure is accepted.

| Padded dimension | Certified \(s\) range | Positive boxes | Boxes excluded by the purity cap |
|---|---|---:|---:|
| 10 | \(s\ge33\) | 8,685 | 1,664 |
| 5 | \(s\ge30\) | 36,220 | 10,729 |

At \(s=32\) the dimension-ten relaxation reached a terminal box near \((0.45453,0.31597,0.06918,0.05311)\) for the four tracked lower endpoints. This is a failure of that witness search. It supplies neither a Gram counterexample nor a sharp transition.

## 6. Exact benchmarks and remaining work

For an explicit five-dimensional example let \(u_i=5e_i+3e_{i+1}\), \(v_i=5e_i-3e_{i+1}\), cyclically. Unit normalization gives a tight frame, \(s=20\), and all five cosines are \(8/17<12/25\). The exact ratio is \(52861717621486/17022804655861\). The largest four-packet deletion ratio is only \(691010549221/326701304221<5\). Ordinary integer polynomial convolution on the five physical coordinates and a direct five-factor permutation sum reproduce the ratio independently.

Changing only the weak axis of the last packet from \(e_1\) to \(e_2\) gives \(L=43/17,\ s=5942/289\) and the same cosines. The ratio is \(264681933141289/70755883998763\); the largest deletion ratio is \(921594794701/335761625317<5\). Thus the simple frame, purity, marked-angle and deletion cutoffs leave realizable non-tight spectra. This particular frame satisfies Marcus by exact evaluation. It does not give a negative witness.

The targeted rank-five descent started from three cyclic assignments and proposed 2,100 single-coordinate Gaussian-integer moves. The strict angle, low-purity and anisotropy filters passed 1,664 proposals; eight moves were accepted. The lowest visited ratio was \(1351421679794/429669398823\). The endpoint has \(s=468212/23409\), maximum squared cosine \(64/289\), largest deletion ratio \(196321516429/90714471429\), and \(L\ge310/153\) by a diagonal Rayleigh quotient. The script checks its rank by a signed Gaussian-integer determinant and its ratio by independent complex polynomial convolution and a direct coarse permutation sum. These are finite tests, with no extremality claim.

A separate exact check uses the first \(r\) rows of the order-ten Fourier matrix, \(5\le r\le10\), with column pairs \(02,14,37,58,69\) in zero-based notation. All angles are below \(12/25\); ranks five and six have mixed angles. The unnormalized Grams have diagonal \(r\). Independent Ryser sums in \(\mathbb Z[\zeta_5]\) give positive gaps through rank nine and zero at rank ten. At rank six, for example, twice the unnormalized gap is \(570449272+26644176\sqrt5\). Orthogonality of the Fourier rows gives normalized frame bound \(10/r\) exactly.

The general non-tight problem remains. Round 1's block-diagonal increment lemma reduces a possible strict violation to rank at most eight; ranks at most four are covered by round 4. That reduction need not preserve the cosine or spectrum of the original normalized Gram. The quantitative necessary conditions here apply to the normalized candidate at the rank under consideration. A next step is to retain more of the six-atom contraction data in (2) when closing a specific packet cut. In particular, coordinatewise edge boxes allow a nearly isolated triangle whose three squared overlaps all rise while their physical plane overlaps consume the same angle budget. Keeping that common budget inside the three-packet comparison would tighten the search in the remaining non-tight band.

## Local replay and review status

Run in the target directory with assertions enabled. The frame verifier compiles one C++17 process in a temporary subdirectory of this folder. The spectral verifier uses only the standard library and the previously hashed rational-enclosure helpers. Each command has a separate timeout below 45 minutes.

~~~sh
python3
for f in codex_round5_audit.py codex_round5_fourier.py codex_round5_descent.py \
         codex_round5_cap.py codex_round5_rows.py codex_round5_spectral.py \
         codex_round5_frame.py
do
    timeout 12m "$py" -Bu "$f" || exit 1
done
awk '/  (CODEX_ROUND5\.md|codex_round5_[^ ]+)$/ {print}' SHA256SUMS_codex.txt | shasum -a 256 -c -
~~~

The larger experimental rank-five frame cap \(33/16\) did not finish within its exploratory time limit. No coverage of that entire cap is claimed.

All results are local proof drafts or exact finite tests as labeled. No material was sent for external review, uploaded or published. There is no independent manuscript review or Lean verification of round 5.
