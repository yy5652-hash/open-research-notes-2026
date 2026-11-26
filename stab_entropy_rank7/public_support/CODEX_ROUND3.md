# Rank eight on larger cuts and an arbitrary-rank sufficient condition

**26 November 2026 · PARTIAL RESULT**

For every qubit bipartition and the full complex local-unitary orbit, the sorted computational representative is optimal under each of the following hypotheses.

| Schmidt rank | Sufficient spectral hypothesis | Proof |
|---|---|---|
| Any | Every successive nonzero **amplitude** ratio is at most \(56^{-1/4}\). A dyadic multiplicity variant is given below. | §2, affine interpolation |
| Eight | At least six of the eight nonzero amplitudes are equal. The other two may lie on either side of the common value. Ambient zeros are unrestricted. | §3, a sharp determinant correction |
| Eight | The normalized amplitude vector has Euclidean distance at most \(1/32\) from the uniform eight-vector. All eight amplitudes may differ. | §4, exclusion of support leakage |
| Eight | Five equal largest amplitudes, with three tails passing the 30 inequalities in §3. One whole family has successive tail ratios at most \(1/3\). | §3, three distinguished modes |
| Eight | Four equal largest amplitudes. After scaling them to one, the sixteen subset products of the other four are distinct and decrease successively by factors of at least five. | §3, four distinguished modes |

For every rank-eight spectrum the minimal-cut result also extends to local embeddings that coherently apply arbitrary unitaries controlled by a local ancilla, as specified in §6. The two sides may use independent controls and complex unitaries. This is a restriction on the embeddings.

For arbitrary complex frames and spectra, (5a) splits the excess into eight-mode determinant terms, intersecting four-set terms, and a nonnegative support leakage penalty. For real eigenframes a stronger all-rank bound uses eight-dimensional minors. A complex product-ancilla example violates that stronger formula exactly. The unweighted rank-eight determinant bound outside the cases proved here, and the unrestricted entropy conjecture, remain open in this work. No claim of priority or formal verification.

## 1. Literature and normalization

The primary-source search on 26 November preceded the new derivations. Queries included “rank eight / rank-8 / rank 8” and “general Schmidt rank” with “nonlocal stabilizer entropy”, “Sierant”, “computational basis”, “optimality” and “local isometry”. Follow-ups covered “two exceptional Schmidt amplitudes”, “near-flat”, and “exponentially decaying Schmidt spectrum”. The GitHub repository search for “nonlocal stabilizer” in names, descriptions and READMEs found two relevant repositories. The analogous “stabilizer entropy” plus “rank eight” query found none. Searches included arXiv, the nine OpenAlex-indexed citing works, GitHub including openai/math, Zenodo records through DataCite, and site-restricted searches for Preprints.org, OpenReview, HexagonMath and ResearchGate. The direct Zenodo API returned 403 and the direct Google Scholar results could not be verified. The previous round also searched the original author's publications page. These checks located no general proof of sorted-CB optimality at rank eight or higher. Search coverage is incomplete.

- Sierant proves dyadic staircases at any rank and all spectra through rank six, with a rank-independent sector identity. His eight-form and eight-site affine configurations are used below. Liu and Cui prove local optimality and study exponentially decaying spectra using the reference state. They distinguish their Eq. (3) identification from unrestricted global optimality. The ratio theorem below allows nonconstant adjacent ratios and proves a global bound. [Sierant, §§III–V and Appendices A, C](https://arxiv.org/html/2609.13106v2) · [Liu and Cui, Eqs. (3)–(5) and Appendices E, G](https://arxiv.org/html/2609.01993v2)
- A 25 November Physics-Workbench manuscript treats equal full register dimensions when all but two of the **full-register** amplitudes coincide, including zeros. On \(3|3\) this includes the six-equal family. With rank eight in dimension sixteen, the eight extra zeros change that hypothesis. Its rank-seven and regional results also overlap earlier work. Xiao's pinned unrestricted-rank-seven claim was audited in round 2. [Physics-Workbench, two-exception theorem](https://github.com/shunyaekam/Physics-Workbench/blob/a924c28f3fe9d7f3f7992ca778d1f16710070219/papers/schmidt-rank-seven.tex#L95-L116) · [Xiao, rank seven](https://zenodo.org/records/24432657)
- Huang, Chen and Yao assert invariance under enlargement to a bigger register and study the quadratic response near zero magic. Their Eq. (8) would transfer the entire minimal-cut theorem. Invariance of a fixed state's purity on appending a stabilizer ancilla gives the feasible embedding direction. The reverse optimum bound requires control of unitaries mixing the ancillary directions. Our local code estimate in §4 supplies that bound in a specified neighborhood. Jha et al. give an arbitrary-rank anti-flatness bound. [Huang et al., §§III–IV](https://arxiv.org/html/2606.24368v1) · [Jha et al., Appendix E](https://arxiv.org/html/2609.28634v2) · [OpenAlex citing-work index](https://api.openalex.org/works?filter=cites:W7213117659)

Let \(\mu_0\ge\cdots\ge\mu_{r-1}>0\) be the Schmidt amplitudes, normalized by \(\sum\mu_i^2=1\), and padded by zeros. We maximize \(P_2=d_{\rm tot}^{-1}\sum_R|\langle R\rangle|^4\) over independent local unitaries. The minimum entropy is \(-\log_2\max P_2\). We use degree-eight homogeneous extensions when the vector is subnormalized. On a balanced cut of dimension \(d\) per side let \(N=V\operatorname{diag}(\mu)V^\dagger\). Sierant's paired reduction gives \(G=d^2\operatorname{Tr}(P_W N^{\otimes4}P_W N^{\otimes4})\). For independent frames Cauchy–Schwarz bounds the purity by the geometric mean of the two corresponding paired purities. A smaller register embeds into the larger by adjoining zeros and a stabilizer ancilla. An upper bound in the larger balanced dimension therefore bounds every original orbit point. The sorted state attains the same reference value on the original cut. [Reduction and minimal-cut theorem](CODEX_ROUND2.md)

For reference, at rank eight the attained value in each proven case is
\[
 7(\textstyle\sum_i\mu_i^4)^2-6\sum_i\mu_i^8
 +168\!\sum_{F\ {\rm affine\ plane\ in}\ \mathbb F_2^3}\prod_{i\in F}\mu_i^2
 +1344\prod_{i=0}^7\mu_i .
\]

## 2. Full complex orbit at arbitrary rank for separated amplitudes

**Theorem.** For every \(r,n_A,n_B\) that admit the spectrum, if \(\mu_{j+1}/\mu_j\le \rho=56^{-1/4}\) for \(0\le j<r-1\), sorted CB maximizes purity. Equivalently the probability ratios are at most \(1/\sqrt{56}\). Endpoints and arbitrary truncation are allowed.

Identify the eight tensor sites with \(X=\mathbb F_2^3\) and the \(d\) basis labels with \(Y=\mathbb F_2^n\), ordered as binary integers. The unnormalized vector \(C=d\,\mathrm{vec}(P_W)\) has coefficient one on all words \(g:X\to Y\) that are affine and zero elsewhere. Indeed its two opposite four-site faces are \((x,x+a,x+b,x+a+b)\) and their common translate by \(c\), by the entries of \(P_W\). All additions here are XOR. If \(B\subset X\) is an affine basis of four sites, both \(B\) and \(B^c\) determine \(g\) uniquely. A four-set fails to be a basis exactly when its XOR is zero, and the complement has the same XOR. Consequently the coefficient matrix of \(C\) across this split is a permutation matrix. Its reduced matrix on \(B\) is the identity.

Measure \(C\) in the tensor product of the eigenbases of \(N\) on one face and their conjugates on the other, and denote the **unnormalized** squared coefficients by \(w_f\). Vectorizing the paired trace gives
\[
 G=\sum_f w_f M(f),\qquad M(f)=\prod_{x\in X}\mu_{f(x)},\qquad
 \sum_{f:\, f|_B=b}w_f=1
 \quad\text{for every basis \(B\) and every assignment \(b\) on it}.
\]
The last identity survives arbitrary complex product basis changes. At CB, \(w_g=1\) for affine \(g\) and all other masses vanish. Given \(B,f\), let \(g_B(f)\) interpolate \(f\) affinely on \(B\). Summing each marginal shows
\[
 \sum_f w_f\,\frac1{56}\sum_B M(g_B(f))=\sum_{g\ {\rm affine}}M(g).
 \tag{1}
\]
We will dominate \(M(f)\) by the pointwise average on the left.

**Affine minorant.** Every word \(f\) admits an affine word \(g\) with \(g(x)\le f(x)\) at every site, equal to \(f\) on a spanning set. Process the output bits from most significant to least significant. Maintain the spanning set \(T\) of sites still tied on the chosen prefix, starting at \(X\). On \(T\), if there are no zero bits in the next bit of \(f\), choose the constant one. Otherwise take an affine basis of the zero sites' hull and extend it to an affine basis of \(X\) from \(T\). On these basis sites prescribe their actual bits. The affine extension is zero on all the zero sites. Thus it is at most the given bit on \(T\), and its equality set contains the chosen basis. Earlier strict inequalities are preserved by binary order. Induction proves the claim.

If \(f\) is nonaffine, write \(k=|\{x:f(x)>g(x)\}|\). Then \(1\le k\le4\), and for \(M(f)>0\), \(M(f)\le \rho^k M(g)\). Of the 56 affine bases, exactly \(m_k=28,12,4,1\), respectively, lie in the agreement set. To count them, subtract the affine planes from the four-subsets of the agreement set. The full cube has 14 planes, seven through a point, three through a pair and one through a triple. For \(k=4\) the four agreeing sites span. Each of these \(m_k\) interpolants equals \(g\). The four integer inequalities \(56^{4-k}\le m_k^4\) prove \(\rho^k\le m_k/56\). This yields the pointwise domination. Affine words give equality and zero-weight words are automatic. Equation (1) proves the theorem. For example, arbitrary ranks with successive amplitude ratios at most \(1/3\) satisfy it.

The same conclusion holds if each distinct *listed level* of such a spectrum is repeated \(L=2^\ell\) times. After zero padding and partition into aligned blocks of \(L\) labels, sum \(w_f\) over all refinements of a block-label word and divide by \(L^4\). The basis marginals still equal one. An affine block word has \(L^4\) affine refinements, since each of the four affine coefficients has \(L\) freely chosen low-bit values. Applying (1) to block labels and restoring \(L^4\) proves the assertion.

**Limitation.** Equation (1) alone does not compare arbitrary spectra pointwise. In dimension eight take amplitudes \((9,8,7,6,5,4,3,2)\) and word \((0,5,6,2,2,4,1,5)\) in increasing site order. The sum of the 56 interpolated products is \(39654788<47416320=56M(f)\). This concerns a sufficient test on individual words. The physical purity sums over all words.

**A stronger obstruction in dimension 16.** Even a nonnegative array with uniform marginals on *every* four-set can exceed the reference objective. Take homogeneous amplitudes \((13,12,11,5,4,3,2,1,0,\ldots,0)\). Draw a subset of the eight sites with probability \(c_k/16^4\) per particular subset of size \(k\), where
\[
 c_0=10387,\quad c_1=4017,\quad c_2=117,\quad c_3=351,\quad c_8=81
\]
and all other counts vanish. For \(0\le j\le4\), \(\sum_{k\ge j}\binom{8-j}{k-j}c_k=3^j16^{4-j}\), so inclusion–exclusion gives independent Bernoulli \(3/16\) memberships on any four sites. Conditional on the chosen set, label marked sites independently and uniformly from the first three labels and unmarked sites from the other thirteen. Multiplying this probability law by \(16^4\) gives every four-site assignment marginal one. Just its all-marked term contributes \(81\cdot12^8=34828517376\), exceeding the entire sorted value \(34545087513\). The array is nonphysical, as is seen also by testing it on the flat rank-three spectrum: it gives 81 whereas the proven reference maximum is 45 in the same homogeneous units. Thus no argument using only these marginals and positivity can settle general rank eight on larger cuts. Additional physical constraints are essential.

## 3. Determinant correction on an arbitrary eight-dimensional support

Let \(q=4/d\), \(P=\Pi_F\) be Sierant's four-wedge projector, and \(U:\mathbb C^r\to\mathbb C^d\) the Schmidt frame. On four-subsets of the occupied modes put
\[
 K=(\Lambda^4 U)^\dagger P(\Lambda^4 U)/q,\quad w_I=K_{II},\quad
 a_I=\prod_{i\in I}\mu_i,\quad A=\operatorname{diag}(a_I),\quad
 B_4=\operatorname{Tr}(KA^2),\quad H_4=\operatorname{Tr}(KAKA).
\]
These \(w_I\) are exterior weights, distinct from the eight-site weights \(w_f\) above. The master identity reads \(G=\mathcal I+96H_4+72B_4-\mathcal D\), with \(\mathcal D\ge0\) and zero at the diagonal. At rank-eight CB, \(B_4\) is the sorted sum over planes and \(H_4=B_4+14\delta\), where \(\delta=\prod_{i=0}^7\mu_i\). Thus \(H_4\le B_4+14\delta\) and \(B_4\le B_{4,\rm CB}\) together suffice. The determinant uses the eight occupied modes even when the ambient determinant vanishes.

Use \(v_I=q^{-1/2}P u_I\) as Gram vectors. For any fixed occupied mode \(i\), both positive operators \(\sum_{I\ni i}v_Iv_I^\dagger\) and \(\sum_{I\not\ni i}v_Iv_I^\dagger\) are at most the identity on the range of \(P\), **at rank eight**. For containment this follows by domination by \(q^{-1}P n_iP=P\) in the full ambient wedge. For avoidance the seven remaining occupied modes give Sierant's rank-seven operator cap; the two Gram products have the same nonzero spectrum. Also \(\sum_{I\supset T}w_I\le1\) for a triple \(T\), because completion in the full ambient space has sum one. Double counting gives \(\operatorname{Tr}K\le14\). All three statements allow leakage. [Sierant, Appendix C.1, C.11–12](https://arxiv.org/html/2609.13106v2)

**Two exceptional amplitudes.** Scale the other six to one and call the two exceptions \(x,y>0\). For a unit eigenvector \(u\) of \(\sum_I a_Iv_Iv_I^\dagger\), group \(|\langle u,v_I\rangle|^2\) by membership in the two distinguished modes into a \(2\times2\) table \(p\). Its row and column sums are at most one by the two caps. Write \(a_b\in\{1,x,y,xy\}\) for the corresponding cell weights. Then
\[
 \left(\sum_b p_b a_b\right)^2\le\sum_b p_b(a_b^2+xy).
 \tag{2}
\]
Indeed a doubly substochastic table is a convex combination of partial matchings. For instance, pad \(p\) to the doubly stochastic block matrix \(\begin{pmatrix}p&D_{\rm row}\\D_{\rm col}&p^\top\end{pmatrix}\) with diagonal deficit blocks and apply the permutation decomposition. A singleton satisfies (2). In a two-cell matching the two products multiply to \(xy\), so (2) is an equality. Convexity gives (2) for the full table. Summing over a complete eigenbasis and restoring scale gives
\[
 H_4\le B_4+\delta\operatorname{Tr}K\le B_4+14\delta.
 \tag{3}
\]

For the overlap, the eight-mode caps below are sharp at sorted CB for **any specified** one or two labels.

| Four-set event | total | contains \(i\) | avoids \(i\) | contains both | avoids both | contains \(i\), avoids \(j\) |
|---|---:|---:|---:|---:|---:|---:|
| Upper bound for the sum of \(w_I\) | 14 | 7 | 7 | 3 | 3 | 4 |

Triple counting proves the total, contains-one and contains-two entries. Six arbitrary modes have total at most 3 by the rank-six flat overlap theorem. Summing over six-mode deletions inside seven modes counts each four-set three times and yields \(7\cdot3/3=7\). For the mixed entry delete one of the six remaining ordinary modes and retain the distinguished \(i\) with five other modes. Within those six the weight containing \(i\) is at most two: take the probability weight of \(i\) to infinity in the homogeneous rank-six overlap theorem with the other five weights equal to one and compare the leading coefficient. The first binary label is in two of the three reference planes. Summing the six deletion inequalities counts every desired block three times, proving \(6\cdot2/3=4\).

Now write an exceptional squared factor \(t\ge1\) as \(1+(t-1)\mathbf1_{i\in I}\); more precisely this is its factor in \(a_I^2\). For \(0<t\le1\) the factor is \(t+(1-t)\mathbf1_{i\notin I}\). Expanding the two factors uses nonnegative coefficients and exactly the events in the table. Hence \(B_4\le B_{4,\rm CB}\). The master identity gives the full all-cut conclusion, including mixed high/low exceptions.

**Three smaller amplitudes.** With five bulk ones let \(0<z\le y\le x\le1\) be the remaining amplitudes. Equation (2) now uses the eight weights \(a_b=x^{b_1}y^{b_2}z^{b_3}\) and \(\delta=xyz\). It suffices to check
\[
 (\textstyle\sum_{b\in E}a_b)^2\le2\sum_{b\in E}(a_b^2+\delta)
 \tag{4}
\]
on all nonempty subsets of each of the two parity classes of three bits (30 checks). To see this, complete a table of mass \(s<2\) to mass two with all one-bit marginals one. Add a product law of mass \(2-s\) using the normalized deficits for each bit. A balanced table is a mixture of full complementary pairs and tables of mass \(1/2\) on the four nodes of one parity. Indeed the four even-parity sign vectors \(((-1)^{b_i})_{i=1}^3\) span \(\mathbb R^3\) with their sum the only linear relation up to scaling. Balance makes all four differences of opposite masses identical. Remove that common excess from the heavier parity; the rest consists of opposite pairs. The component masses give a convex mixture since the total is two. Independently thinning each cell to its original proportion gives a mixture of partial pairs and partial half-parity tables. For the latter, (4) is exactly the required convex inequality. The argument for (3) now applies verbatim.

The overlap is multiaffine in \(x^2,y^2,z^2\) on the unit cube. At each corner the remaining five through eight modes have total bounded by \(1,3,7,14\) respectively, by the rank-five and rank-six results and the bounds above. Every corresponding subset of binary labels attains its bound, by inclusion–exclusion on the at most three deleted points of the eight-cube. Nonnegative multilinear interpolation proves the overlap. If \(x\ge3y,\ y\ge3z\), the four weights in each parity class, when sorted, decrease by factors of at least three. In the even class the order is \(1,xy,xz,yz\), and the odd class is their complementary reciprocal order times \(\delta\). The sum of all smaller weights is at most half a given weight. Expanding the square then proves (4), even after dropping \(2|E|\delta\). The exact example \((x,y,z)=(3/4,1/4,1/16)\) passes with strict slack. The simple one-bit constraints do not suffice for every triple: the half-weight even-parity table for three equal *high* outliers \(2,2,2\) gives excess \(7/4\) in (2) with \(xy\) replaced by their product. Physical realization of such a table as part of the spectral sum is not asserted.

**Four smaller amplitudes.** Scale the four largest to one and call the other four \(x_i\in(0,1]\). Here the product weights are \(a_b=\prod_i x_i^{b_i}\), indexed by four bits, and \(\delta=\prod_i x_i\). Suppose all sixteen weights are distinct and, in decreasing order, each is at least five times the next. An example is \((x_1,x_2,x_3,x_4)=(5^{-1},5^{-2},5^{-4},5^{-8})\).

As in the three-bit argument, first complete the eigenvector's membership table to a balanced four-bit table of mass two, and decompose it into vertices of the balanced polytope. A vertex has affinely independent support. Extend that support to five affinely independent cube points, allowing zero weights. The denominator of each weight divides the absolute determinant of their homogenized columns, by the integer right-hand side \((2,1,1,1,1)\). Flipping coordinates to move one point to zero reduces this to a four-by-four zero-one determinant. Border it by ones and convert its binary entries to signs to see that its absolute value is at most \(5^{5/2}/16<4\) by Hadamard. Each positive entry is at most one by a bit marginal. An entry equal to one forces the rest of the mass onto its bitwise complement. Every other vertex therefore has all entries at most \(2/3\). Thinning cells to undo the initial completion preserves this bound. A thinned complementary pair is a convex combination of partial pairs, which already satisfy (2) with \(xy\) replaced by \(\delta\).

For a thinned nonpair table ordered by decreasing \(a_b\), the ratio condition gives \(\sum_{c>b}p_ca_c\le (2/3)a_b/4=a_b/6\). Hence the cross terms of the squared mean charged to cell \(b\) are at most \(p_ba_b^2/3\le p_b(1-p_b)a_b^2\). Summing proves \((\sum p_b a_b)^2\le\sum p_b a_b^2\) on this component. Convexity gives (2) with \(\delta\) for the original table and then (3). For the overlap, at a corner of the four tail squares, between four and eight modes remain. The five- through eight-mode bounds are those above. When precisely four remain, they are the first four binary labels, an affine plane, and decomposable occupancy is at most one by the triple cap. Thus every corner is bounded by its value in the same ordered CB frame. Multiaffine interpolation gives the result for the four-tail family.

## 4. Excluding leakage uniformly near the flat spectrum

**Theorem.** Let the rank be a power of two \(r\), let \(F_r(\mu)\) be the paired optimum on the minimal \(r\)-by-\(r\) cut, and put \(\Delta=\|\mu-r^{-1/2}\mathbf1\|_2\). On every admissible cut the optimum equals \(F_r(\mu)\) whenever
\[
 \Delta\le \min\{1/32,1/(8\sqrt r)\}.
\]
For \(r=8\), round 2 identifies this optimum with the displayed sorted-CB value. For larger dyadic ranks the theorem transfers the minimal-cut optimum, whose value can still be unknown.

For a possibly unnormalized pure-state amplitude function \(f\) on \(\mathbb F_2^N\), its homogeneous purity is the unnormalized Gowers cube sum
\[
 P(f)=\sum_{x,h_1,h_2,h_3}\prod_{\omega\in X}\mathcal C^{|\omega|} f(x+\omega\cdot h).
\]
Here \(\mathcal C\) conjugates. To obtain the formula, for a fixed Pauli shift \(a\) take the Walsh transform of \(f(x)\overline{f(x+a)}\). Summing fourth powers over characters imposes the parallelogram relation among the four summation sites. The two translated parallelograms have offset \(a\), giving exactly the eight factors above. The character sum cancels the purity prefactor \(2^{-N}\). Gowers–Cauchy–Schwarz bounds the mixed cube sum for eight different functions by \(\prod_\omega P(f_\omega)^{1/8}\). The unnormalized factors agree on both sides by homogeneity in counting measure. Pauli Parseval and \(|\langle f,Rf\rangle|\le\|f\|_2^2\) give \(P(f)\le\|f\|_2^8\). [Gowers–Cauchy–Schwarz, Exercise 19](https://terrytao.wordpress.com/2010/04/23/254b-notes-3-linear-patterns/)

**A code containing most of an optimizer.** The flat sorted stabilizer \(s_0\) has overlap \(1-\Delta^2/2\) with the sorted state. In total dimension \(D\) the mean of the signed expectations over its \(D\) stabilizers equals the squared overlap. Jensen's inequality gives \(P_{\rm CB}\ge (1-\Delta^2/2)^8\ge1-4\Delta^2\). A maximizing state exists by compactness. Write \(\epsilon=4\Delta^2\), and for any such state put \(t_R=|\langle R\rangle|^2\). Then \(\sum_R t_R=D\) and \(\sum_R t_R(1-t_R)\le\epsilon D\). The Paulis with \(t_R>1/2\) pairwise commute, since anticommuting Paulis satisfy \(t_R+t_S\le1\) by squaring a real linear combination. The remaining Paulis carry at most \(2\epsilon D\) of the sum of the \(t_R\). Complete the commuting set to a maximal commuting Pauli group modulo phases. In its joint stabilizer basis the measurement probabilities satisfy \(\sum_s p_s^2=D^{-1}\sum_{R\in L}t_R\ge1-2\epsilon\) by Walsh Parseval, so one stabilizer has fidelity at least \(1-2\epsilon\).

A bipartite stabilizer has equal nonzero Schmidt amplitudes and Schmidt rank \(R\) a power of two. For \(R>r\) the fidelity to a rank-\(r\) state is at most \(r/R\le1/2\), by the singular-value trace inequality. Thus \(R\le r\). Its local Schmidt supports are stabilizer codes. Enlarge each to dimension \(r\) by dropping independent checks, then decode each by a local Clifford. The product code is now the zero joint syndrome. The optimizer has probability \(p\le2\epsilon\le8\Delta^2\le1/128\) outside this code. [Bipartite stabilizer normal form, Fattal et al.](https://arxiv.org/abs/quant-ph/0406168)

**Cost of the leakage.** Split the decoded amplitude function into its disjoint restrictions \(f=f_0+g\) on and off the code. For any cube the zero syndrome sites form an affine subspace of \(X\) or are empty. Thus in the multilinear expansion the proper nonempty possible masks have sizes \(4,2,1\) and multiplicities \(14,28,8\). The mixed cube bound gives
\[
 P(f)\le P(f_0)+14(1-p)^2p^2+28(1-p)p^3+8\sqrt{1-p}\,p^{7/2}+p^4
       \le P(f_0)+15p^2 .
\]
Let \(\nu\) be the unnormalized sorted singular values of the compressed coefficient matrix. Left and right orthogonal compression gives \(\nu_i\le\mu_i\) by the min–max principle, and \(\sum_i(\mu_i^2-\nu_i^2)=p\). After removing the fixed ancillas, \(P(f_0)\le F_r(\nu)\).

Take a maximizing paired frame for \(\nu\) on the minimal cut and evaluate the same frame at \(\mu\). Its weights in §2 have single-site marginals \(r^3\), by summing the other three labels in an affine basis. Write \(m=\min_i\mu_i,\ M=\max_i\mu_i\). For each word the difference of the two products is at least \((\mu_{f(0)}-\nu_{f(0)})m^7\), by bounding the other seven factors of the subtracted product by their \(\mu\) values. Consequently
\[
 F_r(\mu)-F_r(\nu)\ge r^3 m^7\sum_i(\mu_i-\nu_i)
 \ge \frac{r^3m^7}{2M}p .
\]
The radius guarantees \(m\ge 7/(8\sqrt r),\ M\le9/(8\sqrt r)\). The coefficient is at least \((7/8)^7/(2\cdot9/8)>15/128\). For \(p>0\) the compression loss strictly exceeds the possible gain \(15p^2\), contradicting maximality because the minimal optimum embeds on the larger cut. For \(p=0\) the state already lies in the decoded product code. This proves the assertion.

**All positive spectra, local in the support.** The leakage estimate and the amplitude loss did not use closeness of \(\mu\) to uniform. For *every* positive dyadic-rank spectrum and every product of local stabilizer codes of dimension \(r\), if the physical state's probability outside that code obeys
\[
 0<p\le1/128,\qquad p<r^3m^7/(30M),
\]
its purity is strictly below the minimal-cut optimum. For \(p=0\) it is bounded by that optimum. At rank eight this rules out an improvement by arbitrarily small leakage from **any** such code, even for a spectrum with eight unequal amplitudes far from uniform. For very small \(m\) the certified neighborhood can be very narrow.

## 5. Exterior determinant correction at general rank

**An exact identity for every complex frame and spectrum.** Complete the occupied frame to an ambient unitary and denote the full compression in this basis by \(K^{\rm full}\). Define
\[
 h_S=\sum_{I\subset S,\ |I|=4}|K_{I,S\setminus I}|^2,\qquad
 \ell_I=\sum_{i\in I}\sum_{J\ni i,\ J\not\subseteq [r]}|K^{\rm full}_{IJ}|^2 .
\]
Here \([r]\) denotes the occupied labels. Although the second expression uses a completion, it is determined by the occupied frame. For each \(i\in I\), \(q^{-1}Pn_iP=P\) gives \(\sum_{J\ni i}|K^{\rm full}_{IJ}|^2=w_I\). Subtract the diagonal and sum over the four choices of \(i\) to obtain
\[
 \ell_I=4w_I(1-w_I)-\sum_{J\ne I}|I\cap J|\,|K_{IJ}|^2\ge0 ,
\]
where the last sum uses occupied four-sets. With \(m_{IJ}=|I\cap J|\), expansion and pairing both orders give the identity
\[
 \begin{aligned}
 H_4-B_4={}&\sum_{|S|=8}h_S\delta_S-\tfrac14\sum_I\ell_I a_I^2\\
 &+\sum_{I<J,\ m_{IJ}>0}|K_{IJ}|^2
 \left[2a_Ia_J-\tfrac{m_{IJ}}4(a_I^2+a_J^2)\right].
 \end{aligned}\tag{5a}
\]
Here \(\delta_S=\prod_{i\in S}\mu_i\). The order \(I<J\) counts unordered pairs once. Disjoint pairs give exactly the eight-mode determinant terms. Every intersecting pair with \(a_I/a_J+a_J/a_I\ge8/m_{IJ}\) gives a nonpositive term. In particular (5a) bounds the excess by its disjoint correction when the remaining positive terms are covered by the displayed leakage. This identity retains a physical penalty that is lost by applying the one-mode inequalities separately. At rank eight only one eight-set appears. In coordinate frames all intersecting off-diagonal terms vanish and all \(\ell_I\) are zero.

**Real Schmidt frames, arbitrary amplitudes.** Let \(K_0=P/q\) in the full coordinate four-wedge and let \(\Theta=\sum_H e_H\), summed over the affine three-dimensional flats of the binary label space, with increasing wedge orientation. Put \(T_{IJ}=\langle e_I\wedge e_J,\Theta\rangle\). Sierant uses this eight-form in his Appendix C. The following matrix inequality extracts a weighted correction from it:
\[
 K_0\preceq 1+T.
\]
On coordinate affine planes \(K_0\) has ones for equal or parallel planes and zeros elsewhere. Two disjoint planes contribute to \(T\) exactly when complementary in a three-flat, equivalently when parallel. Their shuffle sign is positive. Indeed the increasing order on any affine three-flat identifies it affinely with binary integers 0 through 7 (use the three leading free bits in echelon form as coordinates). The XOR of the four indices of a plane is zero, so their sum is even, and the shuffle parity is that sum minus six. Each nonplane four-set spans a unique three-flat. Its complement there is another nonplane. On these coordinates \(K_0=0\) and \(T\) pairs complementary sets as a signed involution. Thus \(1+T\) is positive on that block. This proves the matrix inequality.

Under a real isometry \(U\), exterior congruence gives \(K\preceq 1+T_{U^*\Theta}\). For an occupied eight-set \(S\) let \(\theta_S=\langle\Theta,\wedge_{i\in S}u_i\rangle\), \(\delta_S=\prod_{i\in S}\mu_i\), and \(*_S\) the sign-weighted complement on four-subsets of \(S\), zero elsewhere. Then
\[
 A T_{U^*\Theta} A=\sum_{|S|=8}\theta_S\delta_S *_S,\qquad
 \operatorname{Tr}(K *_S)=14\theta_S .
\]
For the second identity, antisymmetrize \(K_0\) by forming \(\sum_{I,J}(K_0)_{IJ} e_I\wedge e_J\). Each oriented three-flat has coefficient 14, one for each ordered first plane, and every other coefficient vanishes. Pullback by \(U^*\) distributes over wedges, yielding the trace identity coefficient by coefficient. Taking the trace against the positive matrix \(AKA\) gives
\[
 \boxed{\ H_4-B_4\le14\sum_{|S|=8}\theta_S^2\delta_S\ }. \tag{5}
\]
This is sharp in a coordinate frame, where precisely the three-flats contribute. At rank eight positivity of \(1+\theta *_S\) on the two star eigenspaces gives \(|\theta|\le1\), so (5) implies the desired \(14\delta\) correction for every real frame and spectrum. The separate overlap and defect still enter the entropy comparison.

For example, sorted-CB optimality follows for independent **real** rank-eight frames with the two smallest amplitudes equal. Write \(t_i=\mu_i^2=t_7+s_i\), with \(s_6=s_7=0\). In \(B_4\), the degree-four term in the \(s_i\) is bounded by Sierant's rank-six overlap inequality. Each coefficient of degree zero through three is bounded by the corresponding plane occupancy cap \(14,7,3,1\) from §3, all attained simultaneously at CB. All monomials are nonnegative. Combine with (5), the master identity, and paired Cauchy–Schwarz.

**Exact obstruction for complex frames.** At rank eight set every occupied amplitude to one in homogeneous units and take
\[
 u_i=(3e_i+(1+\mathrm i)e_{8+i})/\sqrt{11},\qquad 0\le i<8 .
\]
These are orthonormal complex vectors. Projection onto the four-copy Pauli invariant subspace factors across the common one-qubit ancilla, giving \(K=w K_{\rm CB}\) with
\[
 w=\tfrac12(1+2(6/11)^4+(7/11)^4)=9817/14641 .
\]
The eight-form evaluates to \(\theta=(3^8+14\cdot3^4(1+\mathrm i)^4+(1+\mathrm i)^8)/11^4=2041/14641\). The surviving determinants select the sixteen affine binary graphs on the eight labels, of weights zero, four and eight with multiplicities \(1,14,1\) and positive shuffle signs. Thus \(H_4-B_4=14w(2w-1)=686227934/214358881\), whereas \(14|\theta|^2=58319534/214358881\). Their positive difference is \(627908400/214358881\). This disproves the proposed complex version of (5) with modulus-squared minors. The example satisfies the unweighted bound \(H_4-B_4\le14\delta\). The complex pullback of a bilinear wedge pairing uses transpose while the physical compression uses the adjoint.

**Complex frames, separated fourfold products.** A related all-rank bound remains possible without using an eight-form. Suppose the positive \(a_I\), when sorted, decrease by factors at least three between successive entries. Put \(d_I=w_I(1-w_I)\) and \(h_S=\sum_{I\subset S,\ |I|=4}|K_{I,S\setminus I}|^2\). Then
\[
 H_4-B_4\le\sum_{|S|=8} h_S\delta_S,\qquad 0\le h_S\le14 .
\]
In the expansion of the left side, diagonal terms equal \(-d_Ia_I^2\). For intersecting distinct \(I,J\), choose a shared mode \(i\). The full one-mode cap gives \(\sum_{J'\ni i}|K_{I J'}|^2\le w_I\) by evaluating the frame operator at \(v_I\), and the diagonal term in this sum is \(w_I^2\). Hence \(|K_{IJ}|^2\le d_I\). Charge both off-diagonal orders to the larger product \(a_I\). The sum of the later products is at most \(a_I/2\), so the diagonal losses cover all intersecting terms. Disjoint terms give the displayed correction exactly. Cauchy–Schwarz gives \(|K_{IJ}|^2\le w_I w_J\le w_I\), and triple counting on eight modes gives \(\sum_{I\subset S}w_I\le14\). At CB \(h_S=14\) for a three-flat and is zero otherwise. Away from CB the individual caps do not establish the required collective comparison across different \(S\).

## 6. Arbitrary spectra under two conditions on the local frames

There is a separate arbitrary-rank result with a condition on the **frames**. If the Schmidt vectors on one side lie in distinct joint eigenspaces of a commuting Pauli family, the purity is bounded by sorted CB for every spectrum and every complex frame on the opposite side. The eigenspaces can have dimension larger than one.

Decode the local Pauli family by a Clifford and write the full amplitudes as \(f(a,z)=b(a)h_a(z)\), with syndrome \(a\), one occupied amplitude \(b(a)=\mu_i\) per occupied syndrome and \(\|h_a\|_2=1\). Empty syndromes have \(b(a)=0\). Fixing a syndrome cube in the raw cube formula gives a mixed cube sum on the remaining variables \(z\); its absolute value is at most one by §4. Thus \(P(f)\le P(b)\). It remains to sort the nonnegative entries of \(b\), including zeros.

For a nonzero direction \(v\), let \(H\) be the subspace where its highest nonzero bit is zero. Every syndrome is \(h+tv\), \(h\in H\), and write \(b(h+tv)=m_h+(-1)^t c_h\). Replacing \(c_h\) by \(|c_h|\) puts the larger of each pair at the smaller binary index. For a fixed cube in \(H\), its lifts sum over the sixteen affine binary functions \(t\) on the sites. Expand the eight factors. Each character in the lift variables sums to either zero or sixteen. All mean factors are nonnegative, so replacing each difference by its absolute value weakly increases the total. This works even when several sites have the same \(h\). If the list contains an inversion, choose \(v\) as the XOR of its two indices. Sorting in that direction strictly decreases \(\sum_a a\,b(a)\) over the finite permutation orbit. Iteration terminates at the decreasing list. Its cube sum is the sorted bipartite reference purity because the reference state is supported on the diagonal linear subspace, whose cubes are precisely cubes in its binary labels. This proves the bound. A fully arbitrary Schmidt frame need not admit a distinguishing Pauli family.

**Coherently controlled local unitaries.** Let \(r\) be dyadic. Allow arbitrary local Clifford changes of physical coordinates. Suppose the two Schmidt isometries in decoded coordinates have the form
\[
 V_A v=\sum_a c_a|a\rangle U_a v,\qquad
 V_B v=\sum_b d_b|b\rangle W_b v,
\]
where the \(U_a,W_b\) are independent complex \(r\)-dimensional unitaries and the control vectors are normalized. Then the physical purity for any spectrum is at most
\[
 F_r(\mu)\, P(|c|)\,P(|d|)\ \le\ F_r(\mu).
\]
Indeed, on fixing a cube in the two controls, the eight logical slices after stripping their scalar amplitudes are normalized states in the minimal-cut orbit. The mixed cube bound applies to these eight different slices and gives \(F_r(\mu)\). The remaining sum of absolute values is the cube sum of the product function \(|c_a|\,|d_b|\), which factorizes. In particular at rank eight the full minimal-cut answer bounds all these orbits, irrespective of support leakage or the spectrum. Equivalently each local syndrome slice has Gram matrix a scalar multiple of the identity on the logical support. This hypothesis allows coherent mixing of Schmidt modes and excludes general mode-dependent filters.

## 7. Verification and the remaining inequality

Each new script uses integer or rational arithmetic. The physical tests exercise admissible frames with independently chosen local rotations. They check examples of the analytic statements and do not exhaust an orbit.

| Script | Checks |
|---|---|
| [round3_cube.py](../scripts/round3_cube.py) | All 5,760 spanning partial Boolean assignments, the agreement-set basis counts, all 896 four-site marginal cells of a complex rotated example, both marginal obstructions above, the four-bit simplex determinant bound, and exact rank-9 and rank-11 orbit points on \(4\vert4\). |
| [round3_purity.py](../scripts/round3_purity.py) | Eighteen exact rank-eight orbit points on \(3\vert4\) and \(4\vert4\), including unequal complex local frames. Two also pass the independent round-2 Pauli–Walsh evaluation. Checks the 30 parity inequalities for the stated example, all 15 sorting directions on a 16-label example, both frame bounds in §6, and the flat-code constants and mask counts. |
| [round3_exterior.py](../scripts/round3_exterior.py) | Direct signed determinant expansions in dimension 16 for real rank eight and nine, identity (5a) including nonnegative leakage on every tested frame, and the exact complex product-ancilla obstruction checked against a separate single-qubit Pauli calculation. At rank nine verifies equality at CB, positive exterior excess on a leaky real frame, and the disjoint bound on a complex frame with separated products. Checks the three-bit relaxation obstruction by rational arithmetic. |

Run each locally with the project interpreter and bytecode generation disabled, for example:
```sh
python3 -B scripts/round3_exterior.py
python3 -B scripts/round3_purity.py
python3 -B scripts/round3_cube.py
```

The exterior script also evaluates a genuinely complex, leaky \(4|4\) paired frame at \((9,8,7,4,4,4,4,4)\) and at \((13,12,11,5,4,3,2,1)\). In both cases each exterior excess in the inequality below is negative and the inferred master-identity defect is positive. It prints all three signed rational values and evaluates physical purity directly. The defect is a residual of the identity, rather than an independent evaluation of its three positive components.

Independent workers reviewed the combinatorial and exterior arguments. An additional Astra review of round 3 was attempted. The local Codex runner could not start under the sandbox (EPERM), and the local proxy rejected authentication (HTTP 401). The separately filed Astra review concerns round 2. No round-3 Lean verification or priority claim.

**Open step.** For arbitrary complex rank-eight frames on larger cuts it suffices, and within the paired reduction is necessary, to show
\[
 96(H_4-B_4-14\delta)+168(B_4-B_{4,\rm CB})\le\mathcal D .
\]
The separate inequalities of §3 need not be necessary. The phase-sensitive counterexample in §5 rules out one proposed route to bounding the first term. A concrete next proof target in dimension 16 is to bound the positive intersecting-pair contributions of (5a) by the physical leakage and Pauli defect while keeping the overlap excess in the inequality. The four-site obstruction in §2 gives an exact test that any proposed physical constraint should exclude. For arbitrary rank, (5) supplies a real determinant correction, but controlling its sum and the competing overlap for unrestricted spectra and complex frames remains open.

> Publication summary and referee corrections are in [PUBLIC_NOTE.md](../PUBLIC_NOTE.md).
