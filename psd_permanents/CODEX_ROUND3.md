# Marcus (5,2), rank four · Codex round 3 · 26 November 2026

**PARTIAL RESULT.** Let \(A\) be the ten-atom complex Gram matrix with five packets of two atoms, and \(P_{ij}=\operatorname{per} A_{ij}\). Normalize each atom to unit length. Write \(s=\sum_{a,b}|A_{ab}|^2\), counting both triangles and the diagonal, and \(r=\operatorname{per}A/\operatorname{per}P\). Both permanents scale by the same factor under atom rescaling. A zero atom gives equality before normalization. For nonzero atoms the denominator is positive.

* **Every rank-four matrix with \(37\le s<45\) has \(r>1\)**, irrespective of its five deletion results. The previous spectral cutoff was 45. The new exact cover actually applies to rank at most four and all \(s\ge37\).
* **At \(s=26\) a family that fails all five deletion tests attains \(r=9-4\sqrt3=2.0717967697\ldots\).** For the three cyclic packets defined below and **any two further quadratic packets in four dimensions**, this is the sharp constant over the family. The verifier establishes the sharp lower bound for each individual value of the cyclic parameter as well.
* If three packets are coordinate monomials in one orthonormal frame, then \(r>2\) for arbitrary last two packets. Two coordinate monomials and a third packet supported on any two quadratic monomials give \(r>101/100\). Independent one-percent perturbations of each of three monomial packets, or of the three cyclic packets, still give \(r>1\).
* Rank four is also covered if the normalized between-packet row sums are at most \(2/3\), or if \(25\le s\le25+1/400\) and the largest and smallest squared within-packet cosines differ by at most \(1/100\). An exact, dense complex example at \(s=26.0044259962\ldots\) fails all five deletion tests. Its first three packets certify \(r>11/10\) for every choice of the other two.
* The whole rank-four region below 37 remains **unresolved**. No counterexample was found. The benchmark gives an upper bound on the infimum over the requested region. Its matching lower bound here applies to the cyclic family.

## Sources and search order

The definition and positive definite equality clause are recorded in the existing STATEMENT.md, following Zhang §7. The 1965 DOI again did not return the original full text. I checked Tubbenhauer v1, the author's project page, and Lavi's Conjecture 9 page before searching the residual matrices. Searches included “Marcus Minc per in per inequality five quadratic blocks rank four permanent proof counterexample 2026 arXiv” and “Marcus Minc block permanent conjecture five blocks degree 2”. The five-quadratic-packet case lies outside Tubbenhauer's stated theorem. Lavi lists three quadratic packets and some sparse block patterns. The cyclic sharpness example with two isolated packets overlaps the three-packet result as a sign assertion. The completion theorem here allows arbitrary interactions with the last two packets. Ma's spectral tilts for the distinct Chollet problem and the previous local rounds are precedents for §3. I found no resolution of the requested full stratum in this check and make no priority claim. [Zhang](https://arxiv.org/abs/1608.02844), [Marcus–Minc bibliographic record](https://doi.org/10.1080/00029890.1965.11970575), [Tubbenhauer v1](https://arxiv.org/html/2611.22058v1), [author's project page](https://www.dtubbenhauer.com/blockpermanents.html), [Lavi](https://yair-lavi.com/mincs-list/conjecture-9/index.html), [Ma](https://arxiv.org/html/2609.37461v1).

The initial refutation test produced 200 perturbed coordinate frames with Gaussian-integer entries. The exact rank, squared-entry sum and all five ratios \(\operatorname{per}A_{\hat i}/\operatorname{per}P_{\hat i}\) selected 99 rank-four starts with \(s<45\) and every ratio strictly below 5. The smallest exactly computed \(r\) among these starts was \(89106388794020157843650927157576/28742739009067568407768772496605\). Every fifth retained start was then optimized by unconstrained one-atom updates. With the other nine atoms fixed both permanents are positive Hermitian forms in the remaining atom. A four-dimensional generalized eigenvalue minimization gives its update. The fine form uses the coefficients of the degree-nine product. The outer form uses the four-by-four packet permanent and its third-order minors. All 20 rounded endpoints passed the original region filters in exact arithmetic. This finite search provides no bound on the infimum. The start giving the best rounded endpoint had an unrounded ratio of about 2.07186. The exact branch in §2 was identified from the threefold pattern in the overlaps.

## 1. Positive matrices that test every completion by two packets

Use the complex Gaussian polynomial inner product, where distinct monomials are orthogonal and \(\|z^\alpha\|^2=\alpha!\). A product of atom linear forms has squared norm equal to the fine permanent. The ten quadratic monomials \(m_a=z_i z_j\), \(i\le j\) in four variables, have squared norms \(d_a=1+\mathbf1_{i=j}\). Introduce independent complex Gaussian variables \(Y_a\) of variances \(d_a\). Replacing every \(m_a\) in a single packet by \(Y_a\) is an isometry of the packet space. The squared norm of the product of these linearized packets is the outer permanent, by Wick's identity. This gives meaning to both norms for arbitrary homogeneous quadratics. An actual Gram packet is a product of two linear forms.

Fix three packets. Let \(F\) and \(H\) be their products in the fine and outer spaces respectively. The two variable packets have coefficients \(x_a,y_b\) in the monomial basis. Define
\[
 K_{ab,cd}=\langle F m_a m_b,F m_c m_d\rangle,
 \qquad L_{ab,cd}=\langle H Y_a Y_b,H Y_c Y_d\rangle .
\]
One may retain any fraction between zero and one of the squared norm of each fine output monomial, using the same resulting weighted inner product in \(K\). This gives a lower bound on the full fine norm. For a desired ratio \(R\), form
\[
 B_{ab,cd}=K_{ad,cb}-R L_{ad,cb}.
\]
The quadratic form of \(B\) on \(x\otimes\overline y\) is the weighted fine norm squared minus \(R\) times the outer norm squared. Interchanging the dummy indices \(b,d\) proves the identity over the complex numbers. Thus a positive semidefinite \(B\) certifies the ratio simultaneously for **every** two-packet completion. A positive definite \(B\) gives strictness for nonzero packets. All subsequent ratio statements assume the packets are nonzero. Failure of this sufficient matrix test does not determine the sign of the original gap.

**Three monomials.** For a fixed multiset of three quadratic monomials, let \(u\) be the exponent of their fine product. Then \(K_{ad,cb}\) vanishes unless \(\alpha_a-\alpha_b=\alpha_c-\alpha_d\); its nonzero value is \((u+\alpha_a+\alpha_d)!\) times the chosen retention. The coarse entry further requires equality of the mode multisets \(\{a,d\}=\{c,b\}\). Its value is \(\prod_j n_j!d_j^{n_j}\) for the multiplicities of the five modes. The difference weights split the 100-dimensional matrix into one block of size 10, twelve of size 4 and 42 singletons. Coordinate permutations reduce the 220 possible cores to 20 cases. At \(R=2\) all 1,100 blocks have strictly positive leading principal minors. Four cases use the explicit 35-entry tables of retained thousandths in codex_round3_two_free.py. The others retain the entire fine norm. The verifier uses fraction-free integer elimination.

**Two monomials and one binomial.** Write the third packet, after scaling, as \(m_c+t m_d\), \(0\le t\le1\). Exchanging the modes puts the larger coefficient first. A diagonal coordinate unitary absorbs their relative phase because their exponent difference is nonzero. The first two monomial packets change only by phases. Each matrix entry is a polynomial of degree at most two in \(t\). The torus weights are now taken modulo the real line through \(\alpha_c-\alpha_d\), since fine output terms on opposite sides can differ by this vector. The coarse orthogonality constraint is tested by complete mode multisets. On a closed interval \([l,h]\), the Bernstein coefficients of \(a+bt+ct^2\) are \(a+bl+cl^2,\ a+b(l+h)/2+clh,\ a+bh+ch^2\). Positive definiteness of these three coefficient matrices implies positive definiteness throughout the interval.

There are 4,950 profiles, counting the third packet's ordered modes and the first two as an unordered pair. Of 247 coordinate-permutation classes, 246 pass directly at \(R=101/100\) on a total of 382 closed intervals. In the remaining class the first packets are \(z_0^2,z_1^2\) and the third is supported on the perpendicular coordinate plane as \(z_2^2+t z_2 z_3\). A unitary Takagi factorization in that plane converts it to a scalar multiple of \(z_2^2+t' z_3^2\), \(0\le t'\le1\), a directly checked class. This reduction allows every third quadratic in that perpendicular plane. The last two packets are arbitrary before and after the unitary. codex_round3_binomial.py lists the actual retention rule, constructs each pencil and rechecks all intervals.

**One-percent stability.** For either a three-monomial core or the cyclic core in §2, write each of the first three packets as \(q_i+e_i\), with \(\|e_i\|\le\|q_i\|/100\) in the quadratic Gaussian norm. Inserting a degree-two form into total degree \(k\le10\) costs at most \(\sqrt{\binom{k}{2}}\le\sqrt{45}\) times the product of norms. Symmetrization is an orthogonal projection and the Gaussian norm in degree \(k\) differs from the symmetric tensor norm by \(\sqrt{k!}\), giving this bound. Deleting the original factors costs at most their reciprocal norms by Lieb's principal-block product inequality, since the unperturbed packets factor into atom pairs (for this corollary take actual Gram completions). The same bounds in the outer space are \(\sqrt5\) for insertion of a linear form and the reciprocal norm for deletion. The fine norm therefore retains at least \(1-[(1+7/100)^3-1]\) of its value, while the outer norm grows by at most \((1+9/400)^3\). The square of the latter is strictly smaller than twice the square of the former. Both initial families have a ratio of squared norms at least 2, yielding strictness throughout these independent perturbations.

## 2. A sharp family inside the failed-deletion region

On a two-plane with coordinates \(x,y\), put \(\omega=e^{2\pi i/3}\). Take the first three quadratics, up to packet phases, to be
\[
 q_j=xy+h(\omega^{-j}x^2+\omega^j y^2),\quad j=0,1,2,\qquad 0\le h\le 1/2 .
\]
They are realized by the unit atom forms \(a x+b\omega^j y,\ b x+a\omega^j y\) with \(a,b\ge0,\ a^2+b^2=1,\ ab=h\). Let \(t=h^2\). **For each fixed \(h\), the minimum over the last two arbitrary quadratics in four dimensions is**
\[
 R(h)=\frac{36-216t+324t^2+1440t^3}{6+36t^2+96t^3}.
\]
Use \(U=Y_{xx}, V=Y_{xy}, W=Y_{yy}\). The cubic product identity for the three cube roots of unity gives
\[
 F=(1-3h^2)x^3y^3+h^3(x^6+y^6),\qquad
 H=V^3-3h^2UVW+h^3(U^3+W^3).
\]
Their squared norms are the numerator \(N\) and denominator \(D\) displayed in \(R(h)\); the three coarse variable variances are \(2,1,2\).

Here is the interval certificate for the unrestricted last two packets. Retain the fractions \((62,50,61,69,100)/100\) of a fine squared coefficient according as its total degree in the two complementary coordinates is \(0,1,2,3,4\). Use the matrix of §1 for \(D K-N L\) after partial transpose. Each entry is an integer polynomial of degree at most 12 after clearing the common factor 100. A block label for \((a,b)\) consists of its two complementary exponent differences and its first-coordinate exponent difference modulo 3. This accounts for every possible nonzero entry, because the three exponents in \(F\) differ in that coordinate by multiples of 3, and matching coarse modes also matches physical exponents. The script computes inner products directly from shifts of the four listed terms of \(F,H\).

All 13 Bernstein coefficient matrices on the **single closed interval** \([0,1/2]\) are positive semidefinite. In degree \(n\), the coefficient numbered \(i\) for a power \(h^k\) on \([l,u]\) is
\[
 \sum_j \binom{i}{j}\binom{n-i}{k-j}u^j l^{k-j}/\binom nk .
\]
This follows by polarizing the product of \(k\) equal variables over \(n\) slots. codex_round3_cyclic.py clears denominators and uses integer Schur complements. A zero diagonal pivot is accepted only with a zero remaining row. Bernstein basis functions are nonnegative and sum to one, proving the bound including all interval endpoints.

Taking the last packets as squares on the two orthogonal complementary coordinate lines realizes \(R(h)\) for every \(h\); both norms squared acquire the same factor 4. For \(q=9-4\sqrt3\) and \(t_0=(\sqrt3-1)/4\), exact coefficient comparison gives
\[
 N-qD=(t-t_0)^2\big[(576+384\sqrt3)t+288+240\sqrt3\big].
\]
Thus the minimum over \(h\) and both remaining packets is exactly \(q\).

For the attaining completion, the ten-atom frame operator has eigenvalues \(3,3,2,2\) because the three cyclic pairs sum to \(3I\) on their plane. Hence rank is exactly four and \(s=26\). At \(t_0\), deleting either complementary packet leaves ratio \(q<5\). Deleting any cyclic packet leaves
\((4+4t+52t^2)/(2+4t+20t^2)<5\), obtained by multiplying the two remaining quadratics or using their two-by-two coarse Gram. This verifies all five failures. The within-packet squared cosines are \(4t_0\) on the plane and one on its complement. The largest normalized off-diagonal packet magnitude is \((1-2t_0)/(1+4t_0)>19/100\).

## 3. Full spectral band, including all five failed deletions

Let \(R=\frac1{10}\sum_u uu^*\), with sorted eigenvalues \(\lambda_j\), \(S_r=\sum_{j\le r}\lambda_j\), and \(p=\operatorname{tr}R^2=s/100\). Pad to four dimensions. For uniform \(w\) on the complex unit sphere, \(\operatorname{per}A=(4)_{10}\mathbb E\prod_u|u^*w|^2\), where the rising factorial comes from the Gaussian radius. Use a diagonal covariance change \(T=\mathrm{diag}(t_1,\ldots,t_4)\) in the eigenbasis, \(t_1\ge\cdots\ge t_4=1\). Gaussian substitution and radial integration give
\[
 (4)_{10}\det T\;\mathbb E\frac{\prod_u|u^*T^{1/2}w|^2}{(w^*Tw)^{14}} .
\]
Take the logarithmic Jensen lower bound under the density proportional to \(\|E_rw\|^{2k}\), with \(E_r\) the top \(r\)-plane, \(r=1,2,3\), \(0\le k\le10\) integral. For a unit vector \(v\), its expected log squared overlap is at least \(-H_{3+k}+\|E_rv\|^2(H_{r+k-1}-H_{r-1})\), with \(H_j\) the harmonic number and \(H_0=0\). This is the round-2 log-moment lemma: the one-direction tilt gives a binomial average of the concave sequence \(H_j\), mixing directions uniformly in \(E_r\) gives the stated density, and the chord in the projected squared length gives the bound. Its normalization and entropy follow from the beta law of \(\|E_rw\|^2\).

The normalized transformed atom \(T^{1/2}u/\|T^{1/2}u\|\) has squared mass in \(E_r\) at least that of \(u\), because every top multiplier is at least every bottom multiplier. Concavity of log gives \(\log(u^*Tu)\ge\sum_j|u_j|^2\log t_j\). For the radial denominator, the tilted first moments have weights \(b_j=(1+(k/r)\mathbf1_{j\le r})/(4+k)\): the tilted mass in the top plane has beta parameters \(r+k,4-r\), and the two internal directions stay uniform. Hence the log fine permanent is bounded below by
\[
 \log\frac{13!(r+k-1)!}{(3+k)!(r-1)!}
 -(10-k)H_{3+k}-kH_{r+k-1}
 +10 S_r(H_{r+k-1}-H_{r-1})
 +\sum_j(1+10\lambda_j)\log t_j-14\log\Big(\sum_j b_j t_j\Big).
\]
This simultaneous use of the covariance change and subspace tilt retains spectral information within the two subspaces.

For packet \(i\), let \(R_i=(u_i u_i^*+v_i v_i^*)/2\). The real matrix \(J_{ij}=\operatorname{tr}(R_iR_j)\) has entries in \([0,1]\), total \(25p\) and \(|P_{ij}|\le2J_{ij}\) by the arithmetic-geometric mean inequality on the two terms in the packet permanent. Thus \(\operatorname{per}P\le32\operatorname{per}J\). Round 1's rational concave Brégman row envelope gives \(\operatorname{per}J\le f(5p)^5\), where \(f\) upper-interpolates the binary row factors \((j!)^{1/j}\). We also prove \(\operatorname{per}J\le21/5\) whenever its total is at most \(19/2\). For prescribed row sums a maximum lies at a row vertex in every row. Independently rounding the at-most-one fractional entry in each vertex row interpolates the binary degree-profile maxima from round 2. On each integer row box this bound \(U\) is multiaffine. codex_round3_rows.py checks either its upper corner or the affine majorant \(21/5+b(\sum s_i-19/2)\) at all corners, with a common feasible \(b\ge0\) per box. Ordering the five variables and bisecting covers the admissible domain in 128 accepted leaves. The binary profile table is regenerated from its existing integer enumeration.

The sorted spectrum simplex has vertices uniform on the first \(j\) coordinates, \(j=1,\ldots,4\). Bisection of a longest edge makes two closed tetrahedra with union their parent. Convexity puts the maximum purity at a vertex. For each candidate tetrahedron, floating point only proposes \(r,k\) and nonincreasing nonnegative integer powers \(n_j\) for \(t_j=(17/16)^{n_j}\). With those fixed the displayed lower bound is affine in the spectrum, hence its minimum occurs at a vertex. The acceptance test uses rational log enclosures from the round-1 verifier and the upper bound on the outer permanent at the maximum purity. **4,380 positive tetrahedra** and **2,208 below the cutoff** suffice; the maximum accepted depth was 26, and the certified log ratio over the positive leaves is at least \(128290/10^9\). A tetrahedron is excluded only if its maximum purity is strictly below \(37/100\).

## 4. Between-packet correlations and nearly tight spectra

Write \(d_i=P_{ii}=1+c_i^2\), \(c_i=|u_i^* v_i|\), \(w_{ij}=|P_{ij}|/\sqrt{d_i d_j}\) for \(i\ne j\), and \(T_2=\sum_{i<j}w_{ij}^2\). Divide both sides by \(\prod d_i\). For a normalized quadratic represented by a symmetric matrix \(S_i\) as \(z^TS_i z/\sqrt2\), put \(\Gamma_i=S_i S_i^*\), of trace one. The two-packet fine norm squared is \(1+e_{ij}\), where
\[
 e_{ij}=4\operatorname{tr}(\Gamma_i\Gamma_j)+w_{ij}^2\ \ge\ 3w_{ij}^2 .
\]
The identity is the four-atom Wick expansion in round 2, §2. For the inequality, \(w_{ij}=|\operatorname{tr} S_i^*S_j|\), the squared Frobenius norm of \(S_i^*S_j\) is \(\operatorname{tr}\Gamma_i\Gamma_j\), and its rank is at most two for actual atom pairs. The singular values squared of \(S_i\) are \((1\pm c_i)^2/(2d_i)\), from the orthogonal sum and difference directions of its phased unit atoms. Consequently \(\operatorname{tr}\Gamma_i^2=g(d_i)=1/2+2(d_i-1)/d_i^2\), increasing on \([1,2]\). Cauchy–Schwarz in dimension four gives \(\operatorname{tr}(\sum_i\Gamma_i)^2\ge25/4\), so \(\sum_e e_e\ge S_0+T_2\) with \(S_0=25/2-2\sum_i g(d_i)\ge5/2\).

For disjoint edges \(e,f\) of the five-vertex packet graph, Lieb's product inequality bounds the full fine side below by \((1+e_e)(1+e_f)\). Let \(M\) be the maximum of these 15 products and set \(b(S)=\min\{(1+S/10)^2,1+S/4\}\). Then \(M\ge b(\sum_e e_e)\). Here is a proof. When \(M>1\), put \(y_e=\log(1+e_e)/\log M\). The feasible polytope is contained in \(0\le y_e\le1,\ y_e+y_f\le1\) on disjoint edges. The convex objective \(\sum_e(M^{y_e}-1)\) is maximized at a vertex. Every vertex is half-integral: in a connected component of fractional variables linked by tight sum constraints, a bipartite component could be perturbed by opposite increments, and an odd cycle forces every value to be \(1/2\). The variables equal to one form an intersecting family \(I\). Only the \(N\) unselected edges intersecting every member of \(I\) can have a half. Enumeration of the 1,024 subsets checks \(|I|\le4\) and \(5|I|+2N\le20\), including \(I=\varnothing\). At \(\sqrt M=3/2\) this gives \(|I|(\sqrt M+1)+N\le10\); below that point the same upper bound holds, and above it the slope is at most four. Multiplying by \(\sqrt M-1\) gives \(\sum_e e_e\le\max\{10(\sqrt M-1),4(M-1)\}\), as required. For \(M=1\) all excesses vanish. For \(S\ge5/2\) both branches of \(b\) have slope at least \(1/4\). A convenient fine lower bound is therefore \(b(S_0)+T_2/4\), in addition to all the individual disjoint-pair products.

The outer side is at most \(\operatorname{per}(I+W)\), where \(W\) is symmetric with off-diagonals \(w_{ij}\) and zero diagonal. codex_round3_graph.py certifies strictness for **every rank-four input with \(\max_i\sum_{j\ne i}w_{ij}\le2/3\)**. It also uses the following tests for nearly tight spectra. The spherical Jensen lower bound gives the unnormalized fine permanent at least \((13!/6)e^{-55/3}>113/10\). If \(d_i\le h\) for all packets, the normalized fine side is at least \((113/10)/h^5\), as well as \(b(25/2-10g(h))+T_2/5\).

Here are the details of the finite graph cover. Relabel the largest edge as 01. By exchanging its ends and relabeling the other three vertices, put the largest edge from that pair to its complement at 02, with \(w_{03}\ge w_{04}\). Bound the ten edge magnitudes in closed boxes and tighten upper endpoints by the row budgets minus the lower endpoints on the other incident edges. Each feasible matrix remains in at least one child when splitting. The first test bounds twice \(T_2\) by maximizing each row's sum of squares with its available entry caps, greedily filling the largest caps. If \(\mu\) bounds all entries, permutations moving \(k\) indices contribute at most the mean of their moved squared entries times \(\mu^{k-2}\), by pairing two entries and averaging. Counting the permutations for \(k=2,3,4,5\) gives the outer upper bound \(1+T_2(1+2\mu+9\mu^2/2+22\mu^3/5)\). The second test expands the actual outer polynomial with all absolute-value monomials evaluated at the upper corner, cancelling \(T_2/4\) when using the matching lower bound. The last test compares with \((1+3w_e^2)(1+3w_f^2)\) for each disjoint pair, cancelling the common monomials before bounding each remaining term in the adverse direction. Only strict integer comparisons accept boxes. An inconclusive box at the minimum mesh raises an error.

An additional upper bound uses the actual row cap \(t\). Write \(C_k\) for the sum of directed simple \(k\)-cycle monomials, and \(D_{22},D_{23}\) for the two disjoint-cycle contributions. Then \(3C_3=\operatorname{tr}W^3\le 2tT_2-2\sum_e w_e^3\). Indeed \(2w_{ik}w_{jk}\le w_{ik}^2+w_{jk}^2\) on each common neighbor of an edge \(ij\), followed by summing the incident row, gives this inequality. For \(k=4,5\), counting closed walks and using the spectral radius bound \(\rho(W)\le t\) gives \(kC_k\le\operatorname{tr}W^k\le 2t^{k-2}T_2\). Also \(C_4\le2D_{22}\), by averaging the two opposite-edge matching products on each 4-cycle. The checker takes the smaller valid upper bounds in each degree and rounds upwards when converting to integers.

A trial with raw row cap 2.59 did not complete its cover within its six-minute run limit. No bound is asserted for that trial. The certified second cover assumes \(\max_i d_i-\min_i d_i\le1/100\) and \(\max_i\sum_j |P_{ij}|\le509/200\); the latter includes the diagonal. If \(\min d_i\ge153/100\), the normalized off-diagonal row sum is at most \((509/200)/(153/100)-1<2/3\). Otherwise cover \(\min d_i\) by the 53 closed intervals \([u/100,(u+1)/100]\), \(u=100,\ldots,152\). Use \(l=u/100\), \(h=(u+2)/100\) and normalized off-diagonal row cap \((509/200)/l-1\). This follows from \(\sqrt{d_i d_j}\ge l\) and the diagonal lower bound \(d_i\ge l\). Across the standalone row-sum test and these 53 bins, 1,025,868 leaves pass a rank or absolute test and 311,203 pass a disjoint-pair test.

In particular this proves strictness when **\(25\le s\le25+1/400\)** and the five squared within-packet cosines differ by at most \(1/100\). Indeed \(\operatorname{tr}(R_iR)\le1/4+\sqrt{(d_i/2-1/4)(p-1/4)}\) by Cauchy–Schwarz on the traceless parts. Here \(\operatorname{tr}R_i^2=d_i/2\), \(d_i\le2\) and \(p-1/4\le1/40000\), so the raw row sum \(\sum_j|P_{ij}|\le10\operatorname{tr}(R_iR)<509/200\). At exact tightness this includes every common packet angle from orthogonality through parallelism. Also at exact tightness, if every squared cosine is at least 1/2, then every normalized off-diagonal row sum is at most (5/2)/(3/2)−1=2/3. The row-sum theorem covers this case for arbitrary spread among the five angles.

**Why the mixed-angle gap persists.** At exact tightness, consider relaxed data with two diagonal packet norms squared equal to 2, the other three equal to 1, and only the three edges within the latter triple nonzero, each of normalized magnitude \(3/4\). These obey the individual raw row caps \(5/2-d_i\). Their normalized absolute permanent is \(113/32\), whereas \(b(S_0+T_2)=179/64\), the largest disjoint-pair bound using only the edge magnitudes is \(43/16\), and the spherical Jensen floor divided by the diagonal product is about 2.8314. These particular scalar estimates cannot certify the sign for the relaxed data.

There is no tight four-dimensional Gram with these data. The three low-diagonal rows exhaust their raw row budgets, so the nonnegative slacks \(2J_{ij}-|P_{ij}|\) vanish throughout each such row. Hence all fine atom inner products between the high and low groups vanish. The two high packets are squares on orthogonal lines since their mutual coarse entry is zero. Each of those lines then has frame eigenvalue 2, contradicting the tight value \(5/2\). Keeping the common symmetric slack variables and bounds on their possible values for two nearly parallel packets would exclude configurations that independent row budgets admit.

## 5. Dense exact check and remaining work

codex_round3_fiber.py stores all ten Gaussian-integer vectors of the best rounded search endpoint. The permanent ratio is unchanged by unit normalization. For the integer Gram, the fine and outer permanents are respectively

~~~
64330947904396764926116183919827931620297800474599438152991568
31049698325197830572647761649825662217637127414047564305936660
~~~

One implementation uses a subset recurrence over a modulus above the integer permanent bound, and checks the outer permanent by permutations. The independent implementation multiplies polynomials with ordinary pairs of signed integers and sums squared coefficients times factorial weights. The resulting exact ratio begins **2.07187030387957515324580196615737963799654771505314**. Exact comparisons give \(26<s<27\), largest deletion ratio \(2.0718201812\ldots<5\), and squared maximum normalized between-packet correlation \(0.1345570992\ldots>(19/100)^2\). The angles also escape both uniform within-packet criteria of round 2. A nonzero four-by-four determinant between two disjoint unions of packets proves rank four and rules out a rank-three PSD core plus a packet-block-diagonal increment.

Fixing only packets 1, 2 and 3 of this dense example, the matrix in §1 with full retention is positive definite at ratio \(11/10\). The checker uses cross-Gram permanents to form the entries. It recovers integer real and imaginary parts from the conjugate entries modulo \(2^{255}-19\), using an explicit factorial bound for uniqueness. On the realification it eliminates each positive pivot and rounds down the Schur quotient entries. Subtracting the current matrix size on the diagonal dominates the rounding error by the maximum absolute row sum. Positive pivots in these lower matrices certify positive definiteness of the original matrix. This verifies a continuum of completions independently of the structural assumptions of §§1–2.

**Remaining gap.** Cauchy–Schwarz gives \(s\ge 25\) for ten unit atoms in four dimensions. The spectral cover leaves \(25\le s<37\), before intersecting with the other sufficient criteria. None of the arguments shows that every rank-four matrix there has a suitable three-packet core or passes the correlation tests. A next test would pick three-packet cores from the remaining mixed-angle region, search for a rigorous parameter cover for their completion matrices, and optimize retained fine coefficients if full retention fails. The finite descent results do not exclude a smaller ratio or a violation there.

### Local reproduction

Run with assertions enabled in this folder, using the specified interpreter and one process at a time. All certificates use standard-library integer or rational arithmetic. The spectral script uses floating point only to select a candidate inequality that is subsequently verified in rational arithmetic. The optional descent uses NumPy 2.5.5; CVXPY 1.9.3 was used only to suggest retention coefficients, which are embedded and checked exactly. Context7 returned its quota limit. I checked the NumPy 2.5 eigensolver documentation and the CVXPY semidefinite-constraint documentation; the tagged CVXPY page was unavailable through the web tool. [NumPy](https://numpy.org/doc/2.5/reference/generated/numpy.linalg.eigh.html), [CVXPY](https://www.cvxpy.org/tutorial/constraints/index.html).

~~~sh
python3
for script in codex_round3_two_free.py codex_round3_binomial.py codex_round3_cyclic.py \
              codex_round3_spectrum.py codex_round3_graph.py codex_round3_fiber.py \
              codex_round3_search.py
do
    timeout 20m "$py" -B "$script" || exit 1
done
shasum -a 256 -c SHA256SUMS_codex.txt
~~~

The spectral verifier calls the row-envelope verifier. STATUS.md and the existing checksum manifest are append-only for this round. All certificate, search and verification runs were local. The no-upload instruction precluded external Astra review.
