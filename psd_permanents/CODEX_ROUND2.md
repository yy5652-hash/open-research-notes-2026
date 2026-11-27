# Marcus (5,2) · Codex round 2 · 26 November 2026

**PARTIAL RESULT.** Five blocks of size two give a complex Hermitian PSD matrix \(A\) of order **ten**. The matrix \(P=(\operatorname{per} A_{ij})_{i,j=1}^5\) has order five. Write \(G(A)=\operatorname{per}A-\operatorname{per}P\). The target is \(G(A)\ge0\) for every such \(A\), together with the block-diagonal equality condition when \(A\) is positive definite, as stated in the local source. The unrestricted inequality and the entire rank-four stratum remain open in this round.

Normalize the ten atoms of a Gram representation to unit length. A zero atom makes both permanents zero. Scaling a nonzero atom multiplies both permanents by the same squared modulus. All numerical cutoffs below apply **after** normalization. Write \(c_i=|\langle u_i,v_i\rangle|\) for the cosine within pair \(i\), \(R=\frac1{10}\sum_{a}aa^*\), \(p=\operatorname{tr}R^2=\sum_{ij}|a_{ij}|^2/100\), and \(\tau=\sum_{j>4}\lambda_j(R)\) for the mass beyond the largest four eigenvalues. For nonzero atoms \(\operatorname{per}P>0\) by its Gaussian Gram representation.

| Domain certified | Conclusion |
|---|---|
| Every rank, \(p\ge 1/2\) | \(\operatorname{per}A/\operatorname{per}P\ge1000143173/10^9\) |
| Rank at most four, \(p\ge9/20\) | Ratio at least \(1001054971/10^9\) |
| Every rank, \(\tau\le1/10000\) and every \(c_i\le1/3\) | Ratio greater than \(1000001/1000000\). Includes every rank-four matrix with these five angle bounds |
| Rank at most four, all normalized off-diagonal packet inner products at most \(19/100\) in modulus | \(G(A)>0\), with arbitrary angles inside the packets |
| Positive definite, \(\lambda_{\min}(A)\ge5/9\) | \(G(A)\ge0\), with equality exactly for block-diagonal \(A\) |
| \(A=B\otimes K\), \(B\succeq0\) of order five and \(K\succeq0\) of order two | \(G(A)\ge0\), including full rank. Adding any PSD packet-block-diagonal matrix preserves the inequality |
| Rank at most four, every \(c_i\ge2499/2501\) | \(G(A)>0\). For parallel pairs the ratio is at least \(69/64\) |

Sections 1 and 2 give rational certificates independent of the rank-three proof and of the four-block theorem. Section 3 uses the four-block theorem. Section 4 uses the order-five Chollet theorem. Section 3 also reduces the **positive definite equality clause** to the remaining inequality. No priority claim is made.

## Sources and refutation attempts

Zhang's §7 gives the target and its positive definite equality clause. Tubbenhauer v1, Thms 1A.1 and 5D.1, covers at most four packets and covers five at size at least three. Section 9A gives a negative individual marked closure. The author's current project page still lists five quadratic packets. Lavi's Conjecture 9 page includes a neighbourhood of positive definite diagonal matrices, forest supports and related subcases. Thus the positive definite region below has known qualitative overlap. The 1965 original DOI did not provide readable full text in this round. I used the checked statement in Zhang. The exact and review files from round 1 are prior local inputs. Searches on 26 November included “five quadratic blocks Marcus Minc permanent inequality (5,2)”, “Marcus block permanent near diagonal” and “Kronecker product positive semidefinite two by two factor permanent”. I found no full resolution of this cell. [Zhang, §7](https://arxiv.org/abs/1608.02844), [Marcus–Minc bibliographic record](https://doi.org/10.1080/00029890.1965.11970575), [Tubbenhauer v1](https://arxiv.org/html/2611.22058v1), [author's project page](https://www.dtubbenhauer.com/blockpermanents.html), [Lavi's Conjecture 9 page](https://yair-lavi.com/mincs-list/conjecture-9/index.html).

The initial refutation pass tested 80 complex Gaussian-integer rank-four Grams and their 80 positive definite diagonal increments. The sample minima of the exact ratios were \(1937669309576/135685878137\) and \(6006111940685/469695612102\), respectively. Each rank-four input had a nonzero four-row Gram determinant. Evaluation maps \(i\) into \(\mathbb Z/(2^{255}-19)\), verifies its square is \(-1\), and bounds the nonnegative integer permanents below the modulus using entry bounds. The degree-five outer permanent is checked both by subset recursion and by all permutations. Further structured probes and an exact failed proof strategy appear below. Finite probes carry no universal conclusion.

## 1. A dimension-independent region from spherical tilts

Put \(R_i=(u_i u_i^*+v_i v_i^*)/2\) and \(H_{ij}=\operatorname{tr}(R_iR_j)\). Entrywise \(0\le H_{ij}\le1\) and \(|P_{ij}|\le2H_{ij}\) by \(2|xy|\le |x|^2+|y|^2\) on the two monomials of a block permanent. The average row sum of \(H\) is \(5p\). Hence
\[
 \operatorname{per}P\le \big[2F(5p)\big]^5.
\]
Here \(F\) is the concave, increasing rational piecewise-linear upper bound from the hashed round-1 verifier for the interpolation of \((j!)^{1/j}\), with value zero at zero. For fixed row sums a multilinear maximum occurs at row vertices. A row vertex is a convex combination of binary rows with adjacent degrees. Independent interpolation, Brégman's binary bound, AM–GM and concavity give the displayed estimate. Integer powers and second differences check the rational envelope. [Brégman bound](https://ir.cwi.nl/pub/9892/9892D.pdf).

Embed in \(\mathbb C^d\), with \(d=4\) or \(10\). For uniform complex unit \(w\), write \(F_0(w)=\prod_a|a^*w|^2\). Gaussian Wick expansion and radial integration give \(\operatorname{per}A=(d)_{10}\mathbb E F_0\), where \((d)_n=d(d+1)\cdots(d+n-1)\). For any density \(q\), log Jensen bounds the log of this integral from below by \(\log(d)_{10}+\mathbb E[q\log F_0]-\mathbb E[q\log q]\). Use the following density with \(E\) the orthogonal projector onto the top \(r\) eigenvectors of \(R\), \(s=w^*Ew\), \(\Lambda_r=\operatorname{tr}(ER)\), and \(H_j=\sum_{l=1}^j1/l,\ H_0=0\):
\[
 q=\frac{(d)_k}{(r)_k}s^k .
\]
The beta law of \(s\) gives \(\mathbb E[q\log s]=H_{r+k-1}-H_{d+k-1}\). For a unit atom \(a\) we have
\[
 \mathbb E[q\log|a^*w|^2]\ \ge\
 -H_{d+k-1}+\|Ea\|^2(H_{r+k-1}-H_{r-1}).                                    \tag{1}
\]

Here are the details of (1). First take a unit direction \(e\) and a density proportional to \(|e^*w|^{2k}\). In coordinates with \(a\) first and \(e\) in the first two axes, phase integration expands the density into terms with exponents \(j,k-j\). The uniform simplex moments cancel one of the two binomial factors. The tilted log moment becomes \(-H_{d+k-1}+\mathbb E H_J\), \(J\sim\operatorname{Binomial}(k,|e^*a|^2)\). Indeed the Dirichlet moment of the log of the first coordinate square, size-biased by powers \(j,k-j\), is \(H_j-H_{d+k-1}\). The Bernstein polynomial \(\mathbb E H_J\) is concave in its argument because its second derivative is \(k(k-1)\) times a Bernstein average of nonpositive second differences. Average these single-direction densities over unit \(e\) in \(E\). Their mixture equals \(q\) by rotational invariance and normalization. Now \(|e^*a|^2=\|Ea\|^2 |e^*\widehat{Ea}|^2\), so the log moment is concave in \(\|Ea\|^2\). At zero it is \(-H_{d+k-1}\). At one the independent direction in \(E\) and the beta variable \(s\) give \(H_{r+k-1}-H_{d+k-1}-H_{r-1}\). Taking the chord proves (1).

Summing (1) and subtracting the entropy gives the lower bound
\[
 L_{d,r,k}=\frac{(d+9)!(r+k-1)!}{(d+k-1)!(r-1)!}
 \exp\!\left[-(10-k)H_{d+k-1}-kH_{r+k-1}
           +10\Lambda_r(H_{r+k-1}-H_{r-1})\right].                                \tag{2}
\]
The program takes \(r=1,2,3\) and \(k=2,3,4,5,6,8,10\). At \(k=10\) (2) is independent of ambient dimension.

For a closed rectangle \([a,b]\times[c,d']\) containing the two largest eigenvalues \(x,y\), the remaining mass is \(1-x-y\) and every remaining eigenvalue is at most \(y\). Thus
\[
 p\le \min\{b,\ b^2+d'^2+(1-a-c)\min(d',1-a-c)\}.
\]
The lower bounds for \(\Lambda_1,\Lambda_2,\Lambda_3\) are \(a,\ a+c,\ a+c+(1-a-c)/(d-2)\), respectively. Empty ordered rectangles are discarded. Starting with the unit square, bisecting longer sides and testing (2) against the row upper bound gives 42 positive leaves for \(d=10,p\ge1/2\), and 44 for \(d=4,p\ge9/20\). An additional 42 and 32 boxes, respectively, lie strictly below the specified thresholds. Exponentials are bounded by rational Taylor sums with a geometric upper tail. The verifier also checks the bounds against \(\prod n_i!\) on every coordinate-multiplicity partition of ten in the two dimensions.

## 2. A rank-four result covering every spectrum with bounded packet angles

Assume \(c_i\le1/3\) and actual tail mass at most \(t=1/10000\). Set \(D=10/9\). Positive semidefiniteness of the packet Gram and \(P_{ii}=1+c_i^2\) give \(X_{ij}=|P_{ij}|/D\in[0,1]\). Write \(s_i=\sum_jX_{ij}\). We use their actual sorted values as the five variables of the certificate.

**Lower bound.** Project onto the top four eigenvectors by \(Q\), padding the ambient space if needed. The fine permanent dominates the fine permanent after projection: in the Gaussian norm of the product of the ten linear forms, its term of complementary degree zero is orthogonal to all higher degrees. The product of the squared projected lengths is at least \(1-10t>0\), by the elementary product bound and the total lost squared length. Normalize the projected atoms separately, let \(R'\) be their trace-one average and write its eigenvalues as \(1/4+\delta_j\). Set \(v=\sum\delta_j^2\in[0,3/4]\).

We derive a scalar lower bound for this normalized four-dimensional permanent. Substitute \(z=T^{1/2}y\) in the Gaussian integral, with \(T= (I+10R')/(7/2)\) and \(\operatorname{tr}T=4\). Radial integration gives
\[
 (4)_{10}\det(T)\ \mathbb E_w\!
 \left[\frac{\prod_a|a^*T^{1/2}w|^2}{(w^*Tw)^{14}}\right].
\]
Log Jensen and \(\mathbb E\log|b^*w|^2=\log\|b\|^2-H_3\) yield a factor \(C=(13!)/[6\exp(55/3)]\). With \(t_j\) the eigenvalues of \(T\), concavity of log gives \(\log(a^*Ta)\ge\sum_j |a_j|^2\log t_j\). The remaining logarithmic gain is therefore at least
\[
 \sum_j(1+10\lambda_j(R'))\log t_j -14\,\mathbb E\log(w^*Tw).
\]
Expand \(x\log(x/(7/2))\) to degree three at \(7/2\). Its fourth derivative is positive. Summing the tangents with remainders bounded this way gives \(100v/7-(2000/147)\sum\delta_j^3\) for the first term. Write \(w^*Tw=1+Z\) with \(Z=(20/7)\sum_j\delta_j|w_j|^2\). The simplex moments give
\(\mathbb EZ=0,\ \mathbb EZ^2=(20/7)^2v/20,\ \mathbb EZ^3=(20/7)^3\sum\delta_j^3/60\).
Use \(\log(1+Z)\le Z-Z^2/2+Z^3/3\) for \(Z>-1\). Finally \(\sum\delta_j^3\le v^{3/2}/\sqrt3\le(3/5)v^{3/2}\). To check the first inequality, maximize the cubic on the zero-sum unit sphere. The multiplier equation is quadratic in each coordinate, so at an extremum there are two coordinate values. Their multiplicities \(1+3,2+2,3+1\) give extrema bounded above by \(1/\sqrt3\). Scaling back proves the claim, also at \(v=0\). We have obtained
\[
 \operatorname{per}A\ge(1-10t)C\exp h(v),\qquad
 h(v)=\tfrac{120}{7}v-\tfrac{1360}{147}v^{3/2}.                                    \tag{3}
\]
The exponent is increasing on the entire domain. The verifier also proves \(e^{h(v)}\ge f(v)=1+16v+80v^2+200v^3\) on 750 closed rational intervals. On \([l,u]\) it lowers the coefficient of \(v\) in \(h(v)\) to \(k=120/7-(1360/147)\sqrt u_{\rm up}\). It uses either \(1+kv+(kv)^2/2\), comparing after removing a factor \(v\), or the exponential at \(l\) against \(f(u)\). The square root is rounded upwards by an integer square root.

**Link to the row sums.** We have \(s_i\le(10/D)\operatorname{tr}(R_iR)\). Since \(QRQ\preceq R'\), \(\operatorname{tr}R^2\le1/4+v+t^2\). Here \(Q\) is a spectral projector and the complementary block has trace at most \(t\). Squared trace norms respect the PSD order, by \(\operatorname{tr}(V^2-U^2)=\operatorname{tr}((V-U)(V+U))\ge0\) for \(0\preceq U\preceq V\). Let \(S_i=QR_iQ\). Its trace is at least \(1-5t\) since \(\sum_i R_i=5R\). Its squared trace norm is at most \(\operatorname{tr}R_i^2=(1+c_i^2)/2\le D/2\), by compression. The complementary contribution to \(\operatorname{tr}(R_iR)\) is at most \(t(1-\operatorname{tr}S_i)\). Cauchy–Schwarz on the traceless parts in four dimensions then gives
\[
 \operatorname{tr}(R_iR)\le \tfrac14+
       \sqrt{[D/2-(1-5t)^2/4]\,v}.
\]
Together these imply
\[
 v\ge \max\left(0,\frac{D\sum_i s_i}{50}-\frac14-t^2,\
 \frac{(D\max_i s_i/10-1/4)_+^2}{D/2-(1-5t)^2/4}\right).                         \tag{4}
\]

**Exact upper bound and cover.** Let \(M(d_1,\ldots,d_5)\) be the maximum permanent of a binary matrix with these integer row degrees. Enumeration of all nonzero row masks, with rows sorted and the first row fixed by permuting columns, gives all 126 positive-degree profiles. A separate column enumeration counts the row degrees and evaluates Ryser sign sums. The two tables agree entry for entry. A zero degree contributes zero. For real row sums the multilinear interpolation \(U(s)\) of \(M\) on each integer box bounds \(\operatorname{per}X\): maximize first at row vertices, then expand the fractional entries as independent Bernoulli choices. \(U\) is increasing in each argument since an entry can be added to a binary row. Consequently \(\operatorname{per}P\le D^5 U(s)\).

The cover begins with every sorted integer box for \(s\in[0,5]^5\). One test uses (4) at the lower corner and \(U\) at the upper corner. The other takes an affine minorant of \(f(v)\) in \(\sum s_i\) using its tangent at the positive part of the middle estimate \(D\sum s_i/50-1/4-t^2\). At zero any slope from zero to 16 gives a minorant. Since the slope is nonnegative, substituting this affine estimate for \(v\) remains valid. The difference between this affine lower bound and a multiple of \(U(s)\) is multiaffine within the box. All its corners are checked, including unsorted corners of the surrounding box. When a split is needed, sorting tightens only redundant coordinate endpoints. Closed children cover the ordered parent. The mesh \(1/2048\) limits subdivision depth. Every accepted leaf certifies its whole box.

The final run used **154127 interval leaves and 11404 affine leaves**. Both tests included the requested strict comparison with \(1000001/1000000\) times the outer permanent. An exact boundary test in the Gram script takes \(v_i=u_i+(2+2i)J\overline{u_i}\), with the standard paired skew unitary \(J\) in dimension four. Its five cosines are all \(1/3\); its ratio is \(70477695146743820985/305583899872913701\). A nonzero \(4\times4\) minor between two disjoint unions of packets proves this example cannot be a rank-three Gram plus a packet-block-diagonal matrix. After unit normalization, \((1-\epsilon)A+\epsilon I\), \(0<\epsilon\le1/6000\), has rank ten, tail \(6\epsilon/10\), and satisfies the same angle condition.

### Small correlations between packets, with arbitrary angles inside

Normalize each quadratic packet to Gaussian norm one for this paragraph. This divides both permanents by \(\prod P_{ii}\). Let \(C_{ij}=P_{ij}/\sqrt{P_{ii}P_{jj}}\), \(w_{ij}=|C_{ij}|\), \(T_2=\sum_{i<j}w_{ij}^2\), and \(\mu=\max_{i\ne j}w_{ij}\). Write the normalized quadratic as \(z^TS_i z/\sqrt2\) with \(S_i^T=S_i\) and \(\operatorname{tr}(S_iS_i^*)=1\). Set \(\Gamma_i=S_iS_i^*\). The normalized two-packet fine permanent equals
\[
                1+4\operatorname{tr}(\Gamma_i\Gamma_j)+w_{ij}^2 .
\]
To see this, expand its four-factor Wick norm. The four permutations preserving both pairs give 1 after the normalization by 4. The four interchanging the pairs give \(w_{ij}^2\). The remaining sixteen exchange one leg from each pair. Symmetry of both \(S_i,S_j\) gives the same contraction \(\|S_i^*S_j\|_F^2=\operatorname{tr}(\Gamma_i\Gamma_j)\) in every such term before the factor \(1/4\). The exact checker verifies this identity on all ten packet pairs of the complex angle-boundary example.

By Lieb, each matching consisting of two disjoint packet pairs gives a lower bound equal to the product of their two-packet norms squared; the fifth singleton packet contributes one. Average over the 15 matchings and discard the nonnegative product of excesses. Each edge appears with frequency \(1/5\). In dimension at most four,
\[
 \sum_{i<j}\operatorname{tr}(\Gamma_i\Gamma_j)
  =\tfrac12\left(\operatorname{tr}[(\textstyle\sum_i\Gamma_i)^2]
                      -\textstyle\sum_i\operatorname{tr}\Gamma_i^2\right)
  \ge\tfrac12(25/4-5)=5/8 .
\]
The fine permanent divided by \(\prod P_{ii}\) is therefore at least \(3/2+T_2/5\).

In the coarse permanent a permutation moving \(k\ge2\) indices has monomial modulus at most \(\mu^{k-2}\) times the mean squared modulus of its \(k\) moved entries. This follows by retaining two positions, applying \(2ab\le a^2+b^2\), and averaging the choice of positions. There are \(10,20,45,44\) permutations moving \(2,3,4,5\) indices. By symmetry all ten unoriented edges have the same weight at each \(k\). Hence the normalized coarse side is at most \(1+T_2(1+2\mu+9\mu^2/2+22\mu^3/5)\). Use \(T_2\le10\mu^2\). At \(\mu=19/100\) the normalized gap is at least \(5600893/1250000000>0\), and smaller \(\mu\) only improves this bound. The same test works in higher rank whenever \(\operatorname{tr}[(\sum_i\Gamma_i)^2]\ge25/4\).

## 3. Positive definite matrices and the equality clause

For any PSD \(B\) and \(t\ge0\), expand \(G(B+tI)\) in powers of \(t\). Each subset \(S\) of retained atoms contributes at degree \(10-|S|\). Let \(U\) index the packets wholly in \(S\), and let \(J\) be the set of singleton atoms retained from the other packets. The contribution is
\[
 \operatorname{per}B[S]-
     \left(\prod_{j\in J}b_{jj}\right)\operatorname{per}P(B)[U].                     \tag{5}
\]
In the coarse expansion an atom using \(t\) forces its packet to be fixed. Its partner is either retained on its own diagonal or also deleted. This gives (5) with no multiplicities beyond the choice of \(S\). For every proper \(S\), at most four packets are intact. Lieb's principal-block product bound and Tubbenhauer's result on the intact packets make (5) nonnegative. The empty permanent is one. In particular the degree-eight coefficient is \(W=\sum_{i<j}\|B_{ij}\|_F^2\), where \(i,j\) index packets. Each retained cross-packet pair contributes its squared correlation. Thus
\[
                         G(B+tI)\ge G(B)+t^8W.                                      \tag{6}
\]
[Lieb's principal-block inequality](https://doi.org/10.1512/iumj.1967.16.16008), [Tubbenhauer, Theorems 1A.1 and 5D.1](https://arxiv.org/html/2611.22058v1).

For a positive definite \(A\) with a nonzero off-diagonal block, take \(0<t<\lambda_{\min}(A)\). If \(G(A)\le0\), (6) forces \(G(A-tI)<0\). The previous round's projection of one packet onto the span of the other eight atoms preserves cross-block entries and leaves a PSD single-packet residual. Block-increment monotonicity therefore descends this strict violation to rank at most eight. Ranks at most three are already excluded. Conversely a block-diagonal matrix gives equality by multiplication of permanents. **Proving nonnegativity through rank eight would therefore prove the entire stated cell, including its positive definite equality clause.** This implication uses the positive definiteness of the whole matrix for the equality assertion.

Here is a quantitative result requiring no unknown five-packet inequality. Suppose now \(A\) is a correlation matrix with \(\lambda_{\min}(A)\ge5/9\). Put \(t=5/9,\ \delta=4/9,\ B=A-tI\), so \(B\) is PSD with constant diagonal \(\delta\). Use the four-packet result and Lieb again to obtain
\(\operatorname{per}B\ge P(B)_{ii}\operatorname{per}P(B)[\widehat i]\) for each \(i\). Subtract the coarse permanent and average over \(i\). A coarse permutation moving \(i\) has its other four factors bounded in modulus by \(2\delta^2\); its \(i\)-th factor is bounded by \(\|B_{i,\sigma(i)}\|_F^2/2\). For each prescribed ordered move \(i\mapsto j\) there are \(4!\) permutations. Therefore
\[
                             G(B)\ge -(384/5)\delta^8 W.                             \tag{7}
\]

To recover a lower bound from the nonconstant coefficients, consider any retained subset with \(s\ge2\) singleton atoms. Split the intact packets from the singletons using Lieb. For any matching of \(\lfloor s/2\rfloor\) singleton pairs, split those pairs off using Lieb again. A matched pair contributes \(\delta^2+|b_{kl}|^2\). The intact fine permanent dominates its coarse permanent and is at least \(\delta^{2|U|}\). Keeping the constant and linear terms in the matched squared correlations and averaging over matchings gives the following lower bound for (5):
\[
 \delta^{|S|-2}\frac{\lfloor s/2\rfloor}{\binom{s}{2}}
       \sum_{\{k,l\}\subset J}|b_{kl}|^2 .
\]
Fix one cross-packet pair of singleton atoms. Both partners must be absent, contributing \(t^2\). Of the other three packets, let \(h\) supply one singleton. Each such packet contributes \(2t\delta\). Each remaining packet contributes \(t^2+\delta^2\) upon summing its empty and intact choices. With \(x=t/\delta\) the nonconstant part thus contributes at least \(\delta^8 W K(x)\), where
\[
 K(x)=x^2\sum_{h=0}^{3}\binom3h(2x)^h(1+x^2)^{3-h}
                  \frac{\lfloor(h+2)/2\rfloor}{\binom{h+2}{2}} .
\]
Exactly \(K(5/4)=5364025/65536>384/5\). Combining with (7) gives strictness whenever \(W>0\). This proves the positive definite entry in the results table. The integer checker also compares all 1024 subset terms against direct permanent evaluations of one complex Gram at four distinct shifts.

## 4. A structured unrestricted-rank family and a second rank-four angle regime

Let \(B\succeq0\) have order five and \(K=\bigl(\begin{smallmatrix}a&z\\\bar z&b\end{smallmatrix}\bigr)\succeq0\). In \(A=B\otimes K\) the natural five blocks have \(P=(ab+|z|^2)(B\circ B)\). We first give a coefficient comparison
\[
                 \operatorname{per}(B\otimes K)\ge(ab+|z|^2)^5(\operatorname{per}B)^2.       \tag{8}
\]
For fixed \(k\), index two matrices by the \(k\)-subsets of \([5]\), with \(C_{IJ}=\operatorname{per}B[I,J]\) and \(D_{IJ}=\operatorname{per}B[I^c,J^c]\). Both are Gram matrices of products of linear forms in the Gaussian norm. After grouping the atoms by the two layers, the coefficient multiplying \((ab)^{5-k}|z|^{2k}\) in the fine permanent is \(\operatorname{tr}[(CD^T)^2]\). Indeed the terms indexed by four chosen crossing subsets are \(C_{IL}C_{MJ}D_{IJ}D_{ML}\), summed over \(I,L,M,J\). A Laplace expansion with fixed \(I\) gives \(\operatorname{tr}(CD^T)=\binom5k\operatorname{per}B\). The transpose \(D^T\) is PSD, and cyclicity gives the same first two traces for the PSD matrix \(C^{1/2}D^T C^{1/2}\). Cauchy–Schwarz on its eigenvalues bounds the square trace from below by the squared trace divided by \(\binom5k\). This proves (8), including singular factors. The same argument works with any number of rows in \(B\).

Lavi's Theorems 2.1 and 4.1 give the complex order-five Chollet inequality, in particular \(\operatorname{per}(B\circ B)\le(\operatorname{per}B)^2\). It follows that \(G(B\otimes K)\ge0\). This uses the preprint as a theorem input; its separate computer certificate was not replayed. The case \(K=J_2\) in (8) is Pate's classical bound. The round-1 monotonicity lemma extends the conclusion to \(B\otimes K+D_0\) with \(D_0\succeq0\) supported on diagonal packets. For positive definite factors, strictness for a nonzero cross-block also follows from (6): subtract a small multiple of \(I_5\) from \(B\), leaving a PSD Kronecker core and a positive definite block-diagonal remainder from which a small \(tI_{10}\) can be removed. [Lavi, Theorems 2.1 and 4.1](https://hexagonmath.org/pdf/2611.00429v1), [Zhang on Pate's two-copy theorem](https://arxiv.org/abs/1608.02844).

For five pairs of parallel unit vectors in dimension four, phase normalization gives \(K=J_2\) with \(\operatorname{rank}B\le4\). At \(k=1,4\), either \(C\) or \(D\) has rank at most four, so the trace-square lower bound improves from \(5(\operatorname{per}B)^2\) to \((25/4)(\operatorname{per}B)^2\) **at each of these two indices**. Summing the six coefficients gives a fine permanent at least \((69/2)(\operatorname{per}B)^2\), while the coarse permanent is at most \(32(\operatorname{per}B)^2\).

For the near-parallel extension, phase each unit pair to have nonnegative inner product. Its quadratic polynomial, up to a common scalar on the two sides, is \(z_{e_i}^2-b_i z_{f_i}^2\), where \(e_i,f_i\) are the normalized sum and difference directions, \(z_e\) is the linear form for \(e\), and \(b_i=(1-c_i)/(1+c_i)\). If \(c_i=1\) the second term vanishes. The Gram \(B\) of the five \(e_i\) has rank at most four. Expand the five packets multilinearly for the fine Gaussian norm and for the coarse Gaussian norm on the packet space. Both square roots of permanents are norms. In a term changing \(j\) of the five directions, let \(B_S\) be the Gram of the resulting five directions. Then
\[
 \operatorname{per}B_S \le \frac{5!}{(5-j)!}\operatorname{per}B.
\]
Indeed adding a unit linear factor to a product of degree \(s-1\) increases its squared Gaussian norm by a factor at most \(s\), by orthogonal symmetrization and the factorial norm conversion. Deleting the corresponding unit factors from the original Gram can only decrease its permanent by Lieb. For the changed all-square term, the fine norm is at most \(\sqrt{\binom{10}{5}}\operatorname{per}B_S\): symmetrize two copies of the same degree-five tensor and use the same factorial conversion. Its coarse norm is at most \(\sqrt{32}\operatorname{per}B_S\) by order-five Chollet.

If \(b_i\le1/2500\), the total possible reduction of the difference of the two norms is bounded by \((\sqrt{252}+\sqrt{32})E\operatorname{per}B\), where
\[
 E=\sum_{j=1}^5\binom5j\frac{5!}{(5-j)!2500^j}
   =24492281287503/2441406250000000 .
\]
This is smaller than the pure-case gap \((\sqrt{69/2}-\sqrt{32})\operatorname{per}B\). The verifier squares rational bounds \(5.8736<\sqrt{69/2}\), \(\sqrt{32}<5.6569\) and \(\sqrt{252}<15.875\). Since \(b_i\le1/2500\) is equivalent to \(c_i\ge2499/2501\), this proves the final entry of the table.

**An obstruction to extending (8) coefficient by coefficient.** Take the two layers with diagonal Grams \(2I_5\) and cross Gram \(\sqrt t\,D\), where \(D=\bigl(\begin{smallmatrix}1&1\\1&-1\end{smallmatrix}\bigr)\oplus I_3\). This gives a positive definite matrix for \(0\le t\le1\) since \(\|D\|=\sqrt2<2\). The coefficient of \(t^5\) in the five-packet gap equals \(|\operatorname{per}D|^2-\operatorname{per}(D\circ D^T)=-2\). Direct exact evaluation at \(t=1\) gives fine permanent 4000 and coarse permanent 3250. Thus the coefficient obstruction occurs on a genuinely positive definite input with positive gap.

## 5. What remains and how to reproduce the checks

A useful exclusion for further work costs only order-eight permanents. For any packet \(i\), Lieb gives \(\operatorname{per}A\ge P_{ii}\operatorname{per}A_{\hat i}\). Adding its packet vector to the other four in the coarse Gaussian norm gives \(\operatorname{per}P\le5P_{ii}\operatorname{per}P_{\hat i}\) by the degree-five symmetrization bound used above. Thus every strict counterexample must have \(\operatorname{per}A_{\hat i}<5\operatorname{per}P_{\hat i}\) for all five deletions. All 80 generic rank-four probes satisfied the sufficient test for at least one deletion.

The between-packet test resolves an exact input missed by deletion, purity and both within-packet angle criteria. Let \(x_i=5e_i-\mathbf1\in\mathbb C^5\) and use \(u_i=8x_i+x_{i+1},\ v_i=8x_i+\mathrm i x_{i+2}\) cyclically. The atoms span the zero-sum four-dimensional subspace: on the five cyclic coordinates \(8I+\mathrm{shift}\) is invertible. After normalization \(p=3190913/12576980\) and \(c_i^2=12317/12688\). The largest deletion ratio is \(931194140850392224/403901831389201393<5\). The actual five-packet ratio is \(6827876757091324110720/2065906187002733673217>3\). Here \(\mu^2=626148/69472225<(19/100)^2\), so the sign also follows from the uniform between-packet theorem. The script checks three other strengths and their positive definite diagonal shifts. These examples suggest retaining the actual packet correlations as well as their row sums in the low-purity region. A remaining rank-four violation would require \(p<9/20\), at least one \(c_i>1/3\), at least one \(c_j<2499/2501\), \(\mu>19/100\), and all five deletion tests to fail. None of these necessary conditions gives a sign on its own.

Run from this directory with assertions enabled. No packages beyond the Python standard library are required. The spectral verifiers import the previously hashed rank-three script only for elementary rational arithmetic and the row envelope. The binary cover has a five-minute process alarm.

~~~sh
python3 -B codex_round2_purity.py
python3 -B codex_round2_binary.py
python3 -B codex_round2_loading.py
python3 -B codex_round2_product.py
python3 -B codex_round2_grams.py
shasum -a 256 -c SHA256SUMS_codex.txt
~~~

All new results received local exact checks. No external second-opinion service was used under the no-upload instruction. No proof, certificate or manuscript was transmitted or published.
