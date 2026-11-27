# Marcus (5,2) in Gram dimension four · Codex round 4

**FULL PROOF DRAFT for the rank-four task.** For every complex Hermitian positive semidefinite Gram matrix of rank at most four, partitioned into five pairs, \(\operatorname{per}A\ge\operatorname{per}P\). The proof covers all five failed deletion tests simultaneously and uses no deletion-ratio hypothesis. For arbitrary Gram rank, it also proves the inequality whenever at least one within-packet cosine is at least \(1/2\). The full unrestricted-rank conjecture remains open in this work.

| Hypothesis on ten nonzero normalized atoms | Certificate |
|---|---|
| Some \(c_i\ge1/2\), any rank or \(s\) | Four-packet theorem and 12 exact insertion intervals, §1 |
| All \(c_i\le1/2\), rank at most four, \(25\le s\le27\) | 160 closed parameter cells, 16,109,444 graph boxes, §3 |
| Same angles and rank, \(27\le s\le29\) | 16 joint row and spectrum intervals, §2 |
| Same angles and rank, \(29\le s\le37\) | 482 positive spectral tetrahedra, §2 |
| Rank at most four, \(s\ge37\) | Previously certified in CODEX_ROUND3.md §3 |

Since the frame operator has trace ten and rank at most four, Cauchy–Schwarz gives \(s\ge25\). The overlapping endpoints in the table exhaust its domain. The low-angle certificates give strict inequality. The arbitrary-rank insertion result asserts weak inequality, which suffices throughout the marked case. In particular it covers the earlier \(s=26\) cyclic extremizer because its complementary packets are squares. The minimum ratio over general rank-four inputs is not determined here.

## Statement and literature

Let ten vectors in a complex Hilbert space have Gram matrix A. Group them into five ordered pairs and put \(P_{ij}=\operatorname{per} A_{ij}\) for the corresponding two-by-two blocks. The requested inequality is \(\operatorname{per}A\ge\operatorname{per}P\). A zero vector gives equality. Otherwise normalize each vector to unit length, which divides both permanents by the same positive factor. Put \(c_i=|\langle u_i,v_i\rangle|\), \(d_i=1+c_i^2\), and \(s=\sum_{a,b}|A_{ab}|^2\), including the diagonal and both triangles. The outer permanent is positive since it is the squared norm of a product of nonzero linear forms.

The statement in STATEMENT.md agrees with Zhang's survey. On 26 November 2026 I attempted the original 1965 DOI and checked the theorem, its negative marked-closure example, and the open case in Tubbenhauer v1. The DOI did not supply the original text. A search for “Marcus Minc per in per conjecture five blocks size two rank four block permanent arxiv 2024 2025 2026 proof” located the author's project page and Lavi's list. I found no full five-quadratic-packet result there. The proof below uses Tubbenhauer's **four**-packet theorem at size two as an input. No priority claim is made. [Marcus–Minc](https://doi.org/10.1080/00029890.1965.11970575), [Zhang, §7](https://arxiv.org/abs/1608.02844), [Tubbenhauer, Theorems 1A.1 and 5D.1 and §9A](https://arxiv.org/html/2611.22058v1), [author's project page](https://www.dtubbenhauer.com/blockpermanents.html), [Lavi’s list, item 9](https://yair-lavi.com/mincs-list/conjecture-9/index.html).

The initial exact refutation test used 80 perturbed coordinate frames in four dimensions. Of these, 32 had a nonzero four-atom Gram determinant and satisfied \(25<s<37\) and all five deletion ratios were below five. The smallest ratio on those 32 was
\(399416763648636695225198857368/125553249340431641010153155683\).
Direct Gaussian-integer polynomial multiplication independently reproduces that ratio. Another 88 low-angle examples come from two five-vector simplices spanning a common four-dimensional space. They have \(25\le s<27\), including 44 exact tight frames. Each has a successful deletion test. These are finite checks only.

## 1. Inserting one packet with cosine at least one half, in any dimension

Use the complex Gaussian polynomial norm with \(\|z^\alpha\|^2=\alpha!\) and orthogonal monomials. The product of the ten atom forms has squared norm \(\operatorname{per}A\). Regard the homogeneous quadratics as a Hilbert space \(K\) with the same norm. Replacing each quadratic by the corresponding linear form on a standard complex Gaussian on \(K\) gives the outer squared norm \(\operatorname{per}P\). Both identities follow by Wick expansion.

Normalize the marked quadratic to norm one. After phasing its atoms and taking their normalized sum and difference as axes, it has the form
\[
 q=(\sqrt{1-h}\,x^2+\sqrt h\,y^2)/\sqrt2,\qquad
 h=(1-c)^2/[2(1+c^2)] .
\]
A phase on the second coordinate gives the indicated sign. For parallel atoms the unused axis may be supplied by an isometric embedding. Thus \(c\ge1/2\) is precisely \(0\le h\le1/10\).

Write \(S_m(T)\) for the restriction of \(T^{\otimes m}\) to symmetric tensors of order \(m\). The squared norm after variable substitution by \(T^{1/2}\) is the quadratic form of \(S_m(T)\) in the degree-\(m\) Gaussian space. The constant factorial relating the symmetric tensor and Gaussian norms cancels in this operator identity. Take \(T\) diagonal with entries \(t_1=31/20\) on \(x\), \(t_2=1+h a/[2(a-1+h)]\) on \(y\), and one on the perpendicular space, where \(a=t_1^2-1=561/400\).

**Coarse comparison.** On \(K\), \(S_2(T)\succeq I+|q\rangle\langle q|\). Indeed outside the two distinguished square monomials the increment is nonnegative. On their span the rank-one comparison for \(h>0\) follows from
\[
 \frac{1-h}{t_1^2-1}+\frac h{t_2^2-1}\le1 .
\]
This holds because \(t_2^2-1\ge ha/(a-1+h)\). At \(h=0\) it follows directly. On four packet factors, tensoring and expanding \((I+|q\rangle\langle q|)^{\otimes4}\) therefore dominates the identity plus the sum of the four single-slot projections. Restricted to symmetric tensors the latter is \(I+N_q\), with \(N_q\) counting the degree in direction \(q\). This is exactly the squared-norm multiplier for inserting the corresponding unit Gaussian linear form. Thus the coarse norm of five packets is bounded above by the coarse norm of the other four after the common physical substitution.

**Fine comparison.** For multiplication by the same quadratic, \(M_q^*M_q\succeq S_8(T)\) on degree eight. To check this, fix a monomial in the perpendicular coordinates. If the remaining degree is \(n\le8\), use the normalized binary monomials \(x^i y^j/\sqrt{i!j!}\), \(i+j=n\). The difference splits by parity of \(i\). Its diagonal and squared link to index \(i-2\) are respectively
\[
 1+(1-h)i(i+3)/2+h j(j+3)/2-t_1^i t_2^j,\qquad
 h(1-h)i(i-1)(j+1)(j+2)/4 .
\]
These follow by multiplying each basis monomial by the two terms of \(q\). Degree zero gives equality. For each positive degree the verifier lower-bounds successive tridiagonal Schur pivots on closed rational intervals of \(h\). For the first even pivot it uses the diagonal divided by \(h\), expanding \(((1+hL)^n-1)/h\) by the binomial theorem with \(L=a/[2(a-1+h)]\). The next squared link is then also divided by \(h\). The function \(L\) decreases, while \(1+hL\) increases. Ordinary endpoint bounds on the other positive terms and squared links give lower Schur pivots. All are positive on 12 intervals of maximum subdivision depth 9. Continuity handles the endpoint zero. A separate exact check multiplies 135 complex binary polynomials by the marked quadratic directly. This proves the fine comparison in every dimension.

Apply the four-packet Marcus theorem to the eight transformed atoms. The preceding two comparisons put the desired five-packet fine and outer squared norms on opposite sides of this four-packet inequality. The other four packets are arbitrary. This includes a single square with four completely unrestricted packets.

## 2. Rank four with five cosines at most one half

Take \(D=5/4\), so that \(1\le d_i\le D\). For a packet put \(R_i=(u_i u_i^*+v_i v_i^*)/2\) and \(R=\sum_i R_i/5\). In four dimensions let \(p=\operatorname{tr}R^2=s/100\) and \(v=p-1/4\). Pad lower-rank inputs if necessary. Set \(b_{ij}=|P_{ij}|\), \(w_{ij}=b_{ij}/\sqrt{d_i d_j}\) off the diagonal. The two products in a two-by-two permanent and \(2|ab|\le|a|^2+|b|^2\) give \(b_{ij}\le2\operatorname{tr}(R_iR_j)\). Summing gives
\[
 \sum_{ij} b_{ij}\le s/2,\qquad
 \sum_j b_{ij}\le 5/2+\sqrt{(d_i/2-1/4)(s-25)}.
\]
The row inequality is Cauchy–Schwarz on the traceless parts, using \(\operatorname{tr}R_i^2=d_i/2\).

**Spectral lower bounds.** Here is the precise use of the spherical estimates from rounds 2 and 3. For \(N\) unit atoms in dimension four, take sorted eigenvalues \(\lambda_j\) of their trace-one average. For \(r=1,2,3\), integer \(k\ge0\), and nonincreasing \(t_j=(17/16)^{n_j}\) ending at one, the log fine permanent is at least
\[
 \log\frac{(N+3)!(r+k-1)!}{(3+k)!(r-1)!}
 -(N-k)H_{3+k}-kH_{r+k-1}
 +N(H_{r+k-1}-H_{r-1})\sum_{j\le r}\lambda_j
 +\sum_j(1+N\lambda_j)\log t_j
 -(N+4)\log\frac{\sum_j t_j+(k/r)\sum_{j\le r}t_j}{4+k}.
\]
Indeed diagonal Gaussian substitution gives determinant \(\prod t_j\) and radial denominator \((w^*Tw)^{N+4}\) on the unit sphere. Tilt by the probability density proportional to the \(k\)-th power of the squared top-\(r\) projection. Its normalization and log moment follow from the beta law. A single unit direction of squared overlap \(z\) gives a tilted log overlap \(-H_{3+k}+\mathbb E H_J\) with \(J\) binomial of parameters \(k,z\). The binomial average is concave in \(z\). Averaging directions within the top plane and taking the chord gives the coefficient of top-plane mass displayed above. Diagonal substitution only increases that mass for a normalized transformed atom. Apply log concavity to each transformed squared length and to the radial denominator. This is the derivation in CODEX_ROUND2.md §1 and CODEX_ROUND3.md §3 with the number of atoms left symbolic.

On the ordered spectrum simplex, each displayed witness is affine. Longest-edge bisection gives closed tetrahedra. To dominate a convex function of the spectrum by a fixed affine witness, it suffices to check the four vertices. Optimizing the witness uses floating point only to select integer indices. The accepted log comparisons use rational series enclosures. For \(N=10\), throughout \(25\le s\le37\) the certified lower is
\[
 (113/10)\exp(16v+25v^2).
\]
It can be combined by a maximum with the earlier radial lower \(C_{10}\exp(L_{10}v-K_{10}v^{3/2})\). For \(N=6\), on the whole simplex the certified lower is \(\exp(8z+5z^2)\), where \(z=\min(v,3/8)\) and now \(v=\operatorname{tr}R_6^2-1/4\). Each accepted tetrahedron for this capped bound beats either the complete convex polynomial at its vertices or the constant cap everywhere. For either atom count the radial constants are
\[
 C_N=(N+3)!e^{-NH_3}/6,\quad t=1+N/4,\quad
 L_N=N^2/(2t)+(N+4)(N/t)^2/40,\quad
 K_N=(3/5)\big[N^3/(6t^2)+(N+4)(N/t)^3/180\big].
\]
These follow from the degree-three Taylor estimates in CODEX_ROUND2.md §2 applied to \(T=(I+NR_N)/t\). The exponents used here are increasing for \(0\le v\le3/4\). The ten-atom lower uses 45 excluded tetrahedra, 4 accepted by the old radial estimate and 140 by affine witnesses. The six-atom lower uses 859 positive tetrahedra.

**The band from 27 to 37.** The matrix \(X=(b_{ij}/D)\) has entries at most one by packet Gram Cauchy–Schwarz. Its total is at most \(s/(2D)\) and each row sum is at most \((5/2+\sqrt{(D/2-1/4)(s-25)})/D\). On sixteen closed intervals of length \(1/8\) from 27 to 29, bound \(\operatorname{per}X\) by row interpolation. Explicitly, maximizing separately over each row of a given sum gives a vertex with at most one fractional entry. Independently rounding these entries interpolates the maxima of binary permanents by five row degrees, exactly enumerated by codex_round2_binary.py. On each unit row box the upper interpolation is multiaffine. The verifier checks either the upper corner or every vertex against an affine majorant in the total row sum. At a split it only removes coordinates excluded by sorting. It takes upper row constraints at the high endpoint and compares \(D^5\) times the resulting upper bound with the spectral lower over the closed band. There are 2,579 accepted row leaves and 2,986 positive spectral tetrahedra across the sixteen intervals.

From 29 to 37 the Brégman row envelope gives the simpler bound \(\operatorname{per}P\le[D f(10p/D)]^5\), where \(f\) is the rational increasing concave majorant of the interpolated values \((j!)^{1/j}\) from the first-round verifier. Concavity bounds the logarithm of this expression by its tangent at \(p=29/100\), which lies in the linear piece with row argument between two and three. Comparing affine spherical witnesses with this tangent at the simplex vertices certifies the band in 482 positive tetrahedra, with 408 excluded by the spectral range. Round 3 supplies the range above 37.

## 3. The last two units of squared-entry sum

The following certificate is for \(25\le s\le27\) and \(d_i\le5/4\). Divide both sides by \(\prod_i d_i\), and set the diagonal of \(W\) to zero and its off-diagonal to \(w_{ij}\). The normalized outer permanent is at most \(U(W)=\operatorname{per}(I+W)\). The checker compares three lower bounds to this single upper polynomial.

1. If the mean diagonal is in \([a,b]\), the ten-atom spectral floor at the low endpoint of the \(s\) bin, divided by \(b^5\), is a normalized fine lower bound.
2. For disjoint packet edges \(e,f\), the lower bound is \((1+3w_e^2)(1+3w_f^2)\). Indeed, write a normalized quadratic as \(z^TS_i z/\sqrt2\), with \(\Gamma_i=S_iS_i^*\) of trace one. The two-packet squared norm by Wick is \(1+4\operatorname{tr}(\Gamma_i\Gamma_j)+w_{ij}^2\). Cauchy–Schwarz on at most two singular values gives \(w_{ij}^2=|\operatorname{tr}(S_i^*S_j)|^2\le2\operatorname{tr}(\Gamma_i\Gamma_j)\). Lieb's principal-block product inequality supplies the disjoint product, including the fifth normalized singleton. [Lieb](https://doi.org/10.1512/iumj.1967.16.16008).
3. For the triple complementary to any edge \(e\), write \(x\) for the sum of its three edge magnitudes. The six-atom spectral lower bound on the triple is multiplied by \(1+3w_e^2\), again by Lieb. To tabulate the normalized triple lower bound use \(t_i=d_i-1\in[0,1/4]\). On this interval \(\sqrt{d_i d_j}\ge1+(47/100)(t_i+t_j)\). This follows by taking the chord of the square root on \([1,5/4]\), multiplying the two nonnegative lower bounds and using \(1/(1+\sqrt{5/4})>47/100\). Each triple vertex has incident sum at least \((x-1)_+\). If its average diagonal is in \([a',b']\), the six-atom squared-entry sum is consequently at least
\[
 6+4x+3(a'-1)\big[2+(188/100)(x-1)_+\big].
\]
This is the restriction of the raw total bound to the triple, keeping its own diagonal. Divide by 36 and subtract \(1/4\), taking the positive part, for a lower bound on its spectral variance. Evaluate both six-atom spectral floors and divide by \((b')^3\). The verifier takes the minimum over 25 closed mean-diagonal bins of width \(1/100\), then the maximum with Lieb's lower bound one. Rounding \(x\) down to a sixteenth and rounding the resulting table down preserve validity.

**Feasible graph boxes.** For an \(s\)-bin \([s_0,s_1]\), let \(L=5/2+\sqrt{(D/2-1/4)(s_1-25)}\) and \(m=\max(1,5a-4D)\). Every \(d_i\ge m\), and \(\sqrt{d_i d_j}\ge g=m+(47/100)(5a-3D-2m)_+\) by the same square-root chord starting at \(m\). Thus normalized off-diagonal row sums are at most \((L-m)/g\) and the sum of all ten normalized edges is at most \((s_1/2-5a)/(2g)\).

Write \(l_e,h_e\) for the endpoints of an edge box, and \(r_i=\sum_{e\ni i}l_e\). A candidate graph must satisfy
\[
 1+r_i+(1+0.47r_i)t_i+0.47\sum_{j\ne i}l_{ij}t_j\le L,\qquad
 5+2\sum_e w_e+\sum_i(1+0.94 r_i)t_i\le s_1/2 .
\]
For \(K=\sqrt{s_1-25}/2\le1\), use also the row right side \(5/2+K(1+t_i)\), since \(\sqrt{1+2t_i}\le1+t_i\). Add these inequalities over each prefix of vertices sorted by decreasing \(r_i\). All costs of \(t_i\) on the left, after moving the tangent term, are nonnegative. For a known lower bound on \(\sum t_i\), one obtains a lower cost by filling the cheapest coordinates first to their allowed capacities. Initial capacities are the lesser of \(1/4\) and \((L-1-r_i)/(1+0.47r_i)\). Subtracting the other four capacities from the required sum gives an individual lower bound. The checker uses these implications to exclude boxes and tighten upper edge endpoints. The mean bin gives \(\sum t_i\ge5(a-1)\). A second lower bound follows by AM–GM whenever the current upper bound on \(U\) is smaller than the absolute fine floor divided by \((1+k/256)^5\): a violation would require mean diagonal above \(1+k/256\). The implementation uses weak necessary constraints, rounding capacities up and mandatory masses down.

**Upper polynomial.** Label the largest edge 01. By exchanging its ends and permuting the other vertices put the largest edge joining this pair to its complement at 02 and arrange \(w_{03}\ge w_{04}\). This includes ties. The verifier enumerates all 120 permutations and merges equal monomials of degree at least three. The degree-two sum is \(T_2=\sum_e w_e^2\). Under a budget on a sum of edges, an upper bound on their sum of squares comes from filling the largest upper endpoints first. Apply this both globally and to individual rows. For a quick upper test, permutations moving \(k\) indices contribute at most their count times \(\mu^{k-2}T_2/10\), where \(\mu\) bounds the largest edge. This follows by bounding all but two moved entries by \(\mu\), using \(2ab\le a^2+b^2\), and averaging both retained positions. The counts at \(k=2,3,4,5\) are \(10,20,45,44\). The full upper test instead evaluates the degree-three through degree-five monomials at their upper endpoints.

One additional linear bound saves subdivisions. For a polynomial \(U\) with nonnegative coefficients, the expansion of \(U(l+(h-l)y)\) has nonnegative coefficients. Each nonconstant monomial in \(0\le y\le1\) is bounded above by the arithmetic mean of its factors, including repetitions. The resulting affine upper bound agrees with \(U\) at \(h\); its slopes in the edge variables are
\[
 g_e=\int_0^1 \partial_e U(l+t(h-l))\,dt .
\]
For a degree-\(k\) monomial its contribution to the slope is at least \([\partial_e U(h)+(k-1)\partial_e U(l)]/k\) with \(U\) here denoting that monomial. The derivative along the segment has nonnegative coefficients of degrees zero through \(k-1\). The square terms have exact slopes \(h_e+l_e\). Using downward-rounded slopes in \(U(h)-\sum_e g_e(h_e-w_e)\) preserves an upper bound. A global edge budget requires a minimum total deficit from the upper endpoints. Assign that deficit to the cheapest slopes first. A separate lower bound on the loss sums the five row deficit bounds and divides by two, since each edge is counted twice.

The edge endpoints are multiples of \(1/128\). Each bisected box uses two closed children meeting at the midpoint. The endpoints restrict the unknown real magnitudes only by inequalities; they do not quantize them. Integer upper and lower bounds are compared strictly in units of \(128^{-5}\). A box still inconclusive at unit mesh returns a failure to the parameter driver, which must refine the external parameters or halt. The verifier self-checks the linear majorant at 1,024 test graphs against a separate permutation sum. The covering comparisons and the derivation above, rather than those spot checks, establish the continuous-domain implication.

**Completed cover.** All 16 closed bins of width 1/8 for the squared-entry sum, each with ten closed bins of width 1/40 for the mean diagonal, passed at their original widths. In increasing order of the squared-entry sum, the numbers of graph boxes visited were
~~~
498260    665056    788894    921898
982176   1004784   1087574   1134370
1118246  1152410   1185616   1166022
1165160  1109650   1085236   1044092
~~~
The sum is 16,109,444, counting internal nodes and discarded boxes as well as positive leaves. No cell reached an unresolved terminal box. This certifies all of the last interval, including arbitrary angle spread and exactly tight frames.

### Reproduction and scope

Use the specified local interpreter with assertions enabled. The only compiled component is the C++17 graph checker. Its Python driver compiles in a temporary directory inside this folder and removes the executable afterwards. The one-minute load rule applies before starting a heavy run. The commands use a per-run time limit below 45 minutes.

~~~sh
python3
for f in codex_round4_audit.py codex_round4_transfer.py codex_round4_subframe.py \
         codex_round4_spectrum.py codex_round4_band.py codex_round4_angles.py
do
    timeout 20m "$py" -u -B "$f" || exit 1
done
shasum -a 256 -c SHA256SUMS_codex.txt
~~~

The next check is an independent replay and review of the one-packet comparison and the graph majorant. For extension to rank five, §1 already removes every case with a cosine at least one half. The four-dimensional spherical floors and the traceless row constraint are the dimension-dependent steps to replace.

The no-upload instruction precluded sending the proof to the external Astra reviewer. No independent manuscript review or Lean formalization has been performed for this round.
