PARTIAL RESULT  
A Pauli-transfer bound proves the sorted-CB upper bound for two conditional stabilizer codes in specified all-spectrum cases. At amplitudes proportional to (8,7,6,5,4,3,2,1), it strictly excludes all 35 flag partitions with distinct unsigned Alice codes and a uniform coherent neighborhood, for every Bob frame.  
Unrestricted larger-cut rank eight and the full sorted-CB conjecture remain open.

## 1. Pauli transfer at fixed physical branch densities

Rounds 5 and 6 left the mixed term at a Cauchy–Schwarz ceiling. We change method by applying a fourth-moment estimate to the actual Pauli transfer matrix for each Alice Pauli. This keeps the transport rank and, at rank two, the determinants of the compressed densities.

Use the purity \(P(w)=D^{-1}\sum_R\langle w|R|w\rangle^4\) for possibly unnormalized vectors on \(D\) dimensions. Decode a physical Alice flag to one qubit and write \(\psi=|0\rangle u+|1\rangle v\), with \(u,v\) on residual Alice and Bob. Put \(A=P(u)\), \(B=P(v)\) and \(C=D^{-1}\sum_R \langle u|R|u\rangle^2\langle v|R|v\rangle^2\). Write \(E_4=D^{-1}\sum_R\langle u|R|v\rangle^4\). The two flag correlations for \(I,Z\) give \(A+B+6C\); those for \(X,Y\) give \(6C+2\Re E_4\). Here
\[
 C=\frac1D\sum_R|\langle u|R|v\rangle|^4,\qquad
 P(\psi)=A+B+12C+2\Re E_4\le A+B+14C.                       \tag{1}
\]
For the first identity expand \(|v\rangle\langle v|\) in Paulis in \(\operatorname{tr}(|u\rangle\langle u|R|v\rangle\langle v|R)\). This writes \(|\langle u|R|v\rangle|^2\) as the unitary symplectic Fourier transform of \(\langle u|S|u\rangle\langle v|S|v\rangle\). Parseval gives the identity and then \(|E_4|\le C\). The identity and binary expansion were used in Round 5 Eq. (2) and Round 6 Eq. (2). [Round 5](CODEX_ROUND5.md) · [Round 6](CODEX_ROUND6.md)

Let \(G=\operatorname{tr}_B|u\rangle\langle u|\), \(H=\operatorname{tr}_B|v\rangle\langle v|\), with support projectors \(E,F\). In Alice computational coordinates let \(U,V\) be the rectangular matrices of Bob branch columns. For an Alice Pauli \(Q\), the transition coefficient is \(\langle u|Q\otimes R|v\rangle=\operatorname{tr}(R M_Q)\) where \(M_Q=VQ^\mathsf{T}U^\dagger\). Since \(U^\dagger U=G^\mathsf{T}\) and \(V^\dagger V=H^\mathsf{T}\), polar decomposition and transposition identify the nonzero singular values of \(M_Q\) with those of \(L_Q=\sqrt G Q\sqrt H\). Thus if \(d_A,d_B\) are the residual dimensions and \(g(M)=d_B^{-1}\sum_R|\operatorname{tr}(RM)|^4\),
\[
 C=d_A^{-1}\sum_Q g(M_Q).
\]
If every \(EQF\) has rank at most \(k\), then
\[
 C\le k^2\operatorname{tr}(G^2)\operatorname{tr}(H^2).        \tag{2}
\]
Indeed \(|\operatorname{tr}(RM)|\le\|M\|_1\) and Pauli Parseval give \(g(M)\le\|M\|_1^2\|M\|_{\rm HS}^2\). On a list of at most \(k\) singular values this is at most \(k^2\sum_i s_i^4\), by two applications of Cauchy–Schwarz. With \(J=QHQ\), \(\sum_i s_i^4=\operatorname{tr}(GJGJ)\le\operatorname{tr}(G^2J^2)\). The difference is \(\|GJ-JG\|_{\rm HS}^2/2\). The Pauli twirl \(\sum_Q QH^2Q=d_A\operatorname{tr}(H^2)I\) gives (2). The bound holds with arbitrary complex branch frames, including arbitrary relative Bob support.

### A sharp matrix estimate at transfer rank two

For any complex square matrix of rank at most two with singular values \(a\ge b\ge0\), the following bound is attained by \(\operatorname{diag}(a,b,0,\ldots,0)\) in every dimension of at least two.
\[
 g(M)\le a^4+6a^2b^2+b^4=(a^2+b^2)^2+4a^2b^2.             \tag{3}
\]
To reduce to positive \(M\), put \(T(M)=M^{\otimes2}\otimes\overline M^{\otimes2}\) and \(\Pi=d_B^{-2}\sum_R R^{\otimes4}\). The fourth phase power is one so the average \(\Pi\) is an orthogonal projection. Since \(\overline R=\pm R\) and two slots are conjugated, \(g(M)=d_B\operatorname{tr}(\Pi T(M))\). If \(M=W S Z^\dagger\) is an SVD, set \(X=T(W)T(S)^{1/2}\), \(Y=T(Z)T(S)^{1/2}\). Hilbert–Schmidt Cauchy–Schwarz on \(\Pi X,\Pi Y\) bounds \(g(M)\) by \(\sqrt{g(WSW^\dagger)g(ZSZ^\dagger)}\).

For positive \(M=a|e\rangle\langle e|+b|f\rangle\langle f|\), put \(x=\langle e|R|e\rangle\), \(y=\langle f|R|f\rangle\). With \(d_B^{-1}\) as the summation weight their second sums are both one and the cross sum is zero by orthogonality. If \(b=0\), \(x^4\le x^2\) suffices. Otherwise set \(r=a/b\ge1\), \(c=4/r-1/r^2\). The pointwise inequality on \([-1,1]^2\) is
\[
 (ax+by)^4\le (a^4+ca^2b^2)x^2+(b^4+(6-c)a^2b^2)y^2
                     +4ab(a^2+b^2)xy.
\]
On the edge \(x=1,y=t\) the difference is
\((1-t^2)a^2b^2(c+4t/r+t^2/r^2)\), nonnegative by its minimum in the bracket at \(t=-1\). On \(y=1,x=t\) it is \((1-t^2)a^2b^2(6-c+4rt+r^2t^2)\). For \(1\le r\le2\) the minimum bracket is \(6-c-4r+r^2=(r+1/r-2)^2\). For \(r\ge2\) the minimum is \(2-c\ge1/4\). Simultaneously changing both signs gives the other edges. Radial scaling into the square preserves the inequality because the right side is quadratic and the left side is nonnegative and quartic. Summing over \(R\) proves (3). At the stated diagonal matrix exactly the zero-shift Paulis contribute, with half of their diagonal values \(a+b\) and half \(a-b\).

## 2. Two conditional stabilizer supports

Suppose the flag separates the occupied Schmidt terms into two lists of at most four, and on residual Alice each list is encoded in a four-dimensional stabilizer code. The orientations inside the codes and the opposite Schmidt frame are arbitrary complex isometries. For positive rank eight with a four-versus-four split, the two codes are precisely the branch supports. Let \(S,T\) be their unsigned check subspaces of the binary symplectic space. If residual Alice has \(m+2\) qubits, both check dimensions are \(m\). Let \(p\) be the rank of the symplectic pairing between \(S\) and \(T\), \(j=\dim(S\cap T)\), and \(\ell=m-j-p\).

**Simultaneous form.** A single spectator Clifford gives \(p\) qubits fixed along \(Z\) in one branch and along \(X\) in the other, \(j\) qubits fixed along \(Z\) in both (the signs may differ), \(\ell\) qubits fixed along \(Z\) only in the first and \(\ell\) fixed only in the second, and \(2-\ell\) qubits free in both. In particular \(0\le\ell\le2\), and \(S\ne T\) exactly when \(p+\ell>0\). To see this, take paired bases of the two subspaces for the nondegenerate part of the pairing. These are \(p\) mutually orthogonal symplectic pairs. The residual spaces commute across the pair and each has dimension \(m-p\). Take a basis of their intersection, then extend it in each space. The union of these basis lists after removing the repeated intersection is independent and isotropic. Complete it to a symplectic basis in the orthogonal complement of the \(p\) pairs, and implement the basis change by a Clifford. The eigenvalue signs only select the fixed states. [Symplectic description of Cliffords](https://arxiv.org/abs/quant-ph/0304125)

The fixed qubits factor from each branch. Removing them leaves \(A,B\) unchanged. Each of the \(p\) incompatible fixed qubits contributes a factor \(1/2\) to \(C\) from the transfer expression (1). For example, every squared modulus \(|\langle0|R|+\rangle|^2\) is \(1/2\), and the sum of their squares divided by two is \(1/2\). A common-axis fixed qubit contributes one, including when the signs differ. After removing the \(p+j\) qubits, the two supports are affine computational 2-planes whose direction spaces intersect in dimension \(2-\ell\). A Pauli translates one plane and adds phases. Its compression between the two planes therefore has rank at most \(2^{2-\ell}\). It follows from (2) and Cauchy–Schwarz that
\[
 C\le 2^{-p}\min\left(\sqrt{AB},\ 2^{\,4-2\ell}\operatorname{tr}(G^2)\operatorname{tr}(H^2)\right).     \tag{4}
\]
Here \(G,H\) can be evaluated before or after removing the fixed qubits.

**All-spectrum consequence.** If \(p+2\ell\ge4\), the purity cannot exceed sorted CB. Put \(A_*,B_*\) equal to the sorted-CB purities of the two branch spectra. Sierant's rank theorem gives \(A\le A_*\), \(B\le B_*\). In a scalar binary array, use the first branch's sorted CB label array in a flag-zero affine plane and the second's in a flag-one affine plane with disjoint direction space. Assign zero everywhere else. An affine cube that crosses the flag has two parallel equally sized images in the two planes, so their common direction space being zero forces each half to have singleton image. Each cross pair contributes exactly 14 orders of its two labels, giving the scalar cube sum
\[
 A_*+B_*+14\operatorname{tr}(G^2)\operatorname{tr}(H^2).
\]
The scalar rearrangement inequality bounds this sum by sorted CB for the union of the two Schmidt lists. Padding the comparator with zeros allows the two planes to be placed in a sufficiently large binary space. The Pauli–cube identity identifies the sorted scalar sum with sorted CB on the actual cut. Equations (1) and (4) complete the comparison. In particular the result covers arbitrary spectra and orientations in the two four-dimensional codes when \(\ell=2\). The same argument using (2) gives the conclusion for arbitrary support pairs with \(EQF\) of rank at most one for every \(Q\), whenever the two branch spectra have known all-cut CB optima. Use disjoint coordinate spaces of sufficient dimensions for those branch arrays. [Sierant, Theorem 2](https://arxiv.org/html/2609.13106v2) · [Round 3, §6](CODEX_ROUND3.md#6-arbitrary-spectra-under-two-conditions-on-the-local-frames)

### The common-direction case \(\ell=1\)

After removing the fixed qubits, partition each plane into its two parallel lines along the common direction. Let \(G_i,H_j\) be the compressions of the residual densities to those lines, ordered within each line by that direction. Write
\[
 S_G=\sum_i\operatorname{tr}(G_i^2),\quad D_G=\sum_i\det G_i,
 \qquad S_H=\sum_j\operatorname{tr}(H_j^2),\quad D_H=\sum_j\det H_j .
\]
For each pair of lines there are two shifts matching them, and no shift matches two different pairs. This follows since the two direction planes modulo their common direction have independent generators. For a given matching shift, spectator Pauli phases reduce on the line to \(I\) or \(Z\) with equal multiplicity. Hence each pair sees two shifts with the four relative Pauli operations \(I,Z,X,XZ\) equally often. In the sum \(d_A^{-1}\sum_Q\), each shift has weight one. The singular-square sum of the corresponding transfer is \(t_Q=\operatorname{tr}(G_i Q H_j Q^\dagger)\); the product of the two squared singular values is \(\det G_i\det H_j\). These assertions follow by writing the support compression of \(Q\) as the line isometry between the two coordinate lines and applying polar decomposition to its adjacent factors.

In the \(2\times2\) Pauli representations \(G_i=(g_0I+\boldsymbol g\cdot\boldsymbol\sigma)/2\), \(H_j=(h_0I+\boldsymbol h\cdot\boldsymbol\sigma)/2\), the average of \(t_Q^2\) is \(((g_0h_0)^2+\sum_k g_k^2h_k^2)/4\). This is maximal at fixed eigenvalues when the two Bloch vectors are along the same Pauli axis, since \(\sum_k g_k^2h_k^2\le|\boldsymbol g|^2|\boldsymbol h|^2\). The determinant term in (3) is independent of the Bloch vectors. To evaluate the resulting bound take both matrices diagonal, with entries \(g_+,g_-\) and \(h_+,h_-\). The two values of \(t_Q\) are \(g_+h_++g_-h_-\) and \(g_+h_-+g_-h_+\). Their squares plus \(8\det G_i\det H_j\) give \((g_+^2+g_-^2)(h_+^2+h_-^2)+12\det G_i\det H_j\). Sum over line pairs to obtain
\[
 C\le 2^{-p}(S_G S_H+12D_GD_H).                               \tag{5}
\]

There are two useful consequences.

- **All spectra with line-block-diagonal densities.** If \(G,H\) commute with their individual line projectors, the line eigenvalues are the actual branch probabilities in some assignment. In a scalar array on the two planes with a flag, put the square roots of those eigenvalues on the respective lines. Both branch cube sums are \(A_*,B_*\), since every permutation of the four sites of a binary 2-plane is affine. In the scalar mixed term, each matching shift gives the two relative signs on a line. For two nonnegative products \(x,y\), their mean fourth power is \(x^4+6x^2y^2+y^4\). Summing the two shifts per pair gives exactly \(S_GS_H+12D_GD_H\). All real scalar vectors give \(E_4=C\) because the Hermitian Pauli matrix elements are real or purely imaginary. Thus the scalar flag cube sum equals \(A_*+B_*+14(S_GS_H+12D_GD_H)\) and bounds the physical state by (1) and (5). Binary rearrangement gives the desired comparison for every spectrum, including arbitrary polar frames inside the lines.
- **Spectral envelope without block diagonality.** For \(G\) with eigenvalues \(\lambda_1\ge\cdots\ge\lambda_4\ge0\), set \(s=\sum_i\lambda_i^2\), \(K=(\lambda_1+\lambda_2)^2+(\lambda_3+\lambda_4)^2\). Pinching gives \(S_G\le s\). The two line traces sum to \(\sum_i\lambda_i\) and each lies between the sums of the bottom and top two eigenvalues by the variational bound for a rank-two projection. Hence \(S_G+2D_G=\sum_i(\operatorname{tr}G_i)^2\le K\). Also \(2D_G\le S_G\) by the two-by-two eigenvalue inequality. The same bounds hold for \(H\). Therefore the right side of (5) is at most \(2^{-p}\) times the largest \(x y+12de\) over two vertices \((x,d)\) per branch:
\[
 x\in\{s,\min(s,K/2)\},\qquad d=\min(x,K-x)/2.               \tag{6}
\]
For fixed nonnegative variables from the other branch, the maximum on \(0\le x\le s\) with the stated upper bound on \(d\) lies at one of these vertices. The function is increasing weakly up to \(K/2\) and linear thereafter. Applying this maximization on both sides gives (6).

## 3. Exact rank-eight certificate on arbitrary larger cuts

Take raw amplitudes \((8,7,6,5,4,3,2,1)\), purity divisor \(N=204^4\) and raw sorted value \(T=1091996928\). The normalized value is \(473957/751689<3/4\). For each of the 35 unordered four-versus-four partitions, let \(A_*,B_*\) be the raw branch optima. Use the following bounds on \(C\) with the raw branch probabilities.

| Geometry | Bound on \(C\) used |
| --- | --- |
| \(p\ge1\) | \(\sqrt{A_*B_*}/2\) from (4) |
| \(p=0,\ \ell=2\) | \(\operatorname{tr}(G^2)\operatorname{tr}(H^2)\) from (4) |
| \(p=0,\ \ell=1\) | The four vertex comparisons in (6) |

The exact verifier checks \(A_*+B_*+14C_{\rm bound}<N(939/1000)^8\) in every row for every partition. It compares the square-root row by checking positivity of the slack before squaring. In the \(\ell=1\) row the largest raw upper bound is \(1039960216\). All pairs of distinct unsigned check subspaces occur in these three rows. The earlier global branch ceiling \(A_*+B_*+14\sqrt{A_*B_*}\) had just 14 strict passes. The extra 21 partitions here are proved for the indicated support geometry with arbitrary conditional orientations and every opposite frame.

Every such Alice isometry has an operator-norm neighborhood of radius \(1/250\) with the same strict conclusion for all Bob isometries. Round 3 §4 and Round 6 §1 give the cube triangle inequality for \(P^{1/8}\) and \(P(w)^{1/8}\le\|w\|_2\). For the same Bob encoding the unit vectors differ by at most the Alice operator-norm perturbation. Thus throughout the neighborhood \(P^{1/8}<939/1000+1/250=943/1000<(T/N)^{1/8}\), with the last comparison exact.

The script includes an explicit \(4|3\) realization of the previously inconclusive split \((8,7,6,5)\mid(4,3,2,1)\). The Alice plane supports including the flag are \((0,1,2,3)\) and \((8,9,12,13)\). Each branch frame is rotated within its plane by \(I+(z-1)|+\rangle\langle+|\) with the uniform unit vector on those four coordinates and \(z=(24\pm7i)/25\). The Alice frame is then perturbed coherently on all 16 coordinates by the same type of rotation with \(z=(999999+2000i)/1000001\), at distance less than \(1/500\). The Bob frame uses a full eight-coordinate rotation. The leading columns on both sides have full support and a unique maximum coordinate. Any Pauli stabilizing such a vector must have zero shift to fix its unique peak and constant character on its full support. The top Schmidt eigenvalue is simple, so each reduced density in this perturbed example commutes with only the identity Pauli. The bound applies uniformly over Bob and the displayed physical instance was also checked by direct exact Pauli sums.

The same-unsigned case \(p=\ell=0\) leaves the rank-four transfer problem. General frames may have arbitrary Pauli compressions and no near decomposition into the above code supports. For \(\ell=1\) with off-diagonal line blocks and arbitrary spectra, a next target is a joint estimate that exchanges the increase in (5) after pinching for a loss in the conditional fourth moments \(A,B\).

## 4. Round 6 referee fixes and novelty

- The Pauli–cube identity, mixed cube inequality and norm bound come from Round 3 §4. Round 3 §6 proves the one-sided all-rank result, including higher-dimensional check eigenspaces, and gives the identical direction-sorting proof. Round 6's joint readout groups both parties' decoded bits into a single classical label register. Round 5 Eq. (2) supplies the two-sector identity. Round 6's contributions within this folder are the pairwise loss, the occupied-prefix rigidity proof, and the specific strict split certificates and their one-sided neighborhoods, each uniform over Bob. At dyadic rank the rigidity also follows by flattening the positive weights after each cube separately saturates and applying the stabilizer Choi-state characterization. The occupied non-dyadic prefix is the distinct scope of that proof. [Round 3](CODEX_ROUND3.md) · [Round 6 referee](REVIEW_of_CODEX_ROUND6.md)
- The 21 inconclusive comparisons apply to the indicated four-versus-four ceilings using \(C\le\sqrt{AB}\); other Pauli readouts remain available. The referee's general obstruction to using only optimized Alice branch purities is a one-qubit \(\rho_A\) of Bloch vector \((1,1,1)/\sqrt6\) with any purification on Bob. With squared imbalance \(t\), the two-branch optimum ceiling is \(1-t(1-t)\), since the two probabilities have product \((1-t)/4\). All three Alice Pauli readouts have \(t=1/6\) and ceiling \(31/36\), while the sorted Schmidt value uses \(t=|\boldsymbol r|^2=1/2\) and is \(3/4\). [Round 6 referee, line 60](REVIEW_of_CODEX_ROUND6.md)
- The Round 6 referee independently replayed both scripts, the four-versus-four count, the neighborhood example and the rigidity checks. The rigidity enumeration concerns injective label maps and fourth-root phase tables pinned at zero **after** the stabilizer reduction, on the three-bit output space for prefix lengths 5–8. The original Round 6 note about the lack of an independent review described its state before the current review. No Lean verification was used. [Round 6 referee](REVIEW_of_CODEX_ROUND6.md)

**Literature and limited novelty re-check, 26 November 2026.** The source statement is Sierant v2, Conjecture 1, and retains the full local-unitary orbit. The paper proves the dyadic-staircase and rank-at-most-six cases at any cut. Liu–Cui establish local optimality of the ordered Schmidt representative. The November Wu preprint gives exact optimal values for its first two tensor powers, both of rank at most four, and interval bounds for higher powers. The checked rank-seven repository links its deposit, and the earlier local referee checked the Physics-Workbench two-exception theorem on equal full registers. Indexed searches on arXiv, citing work, Zenodo, GitHub including openai/math, Preprints.org, OpenReview, HexagonMath, ResearchGate, Scholar and author pages used variants of “CB optimality Schmidt rank eight”, “Pauli coefficient fourth moment rank two singular values” and “mixed Pauli moments two conditional stabilizer codes”. Direct coverage of Scholar, Zenodo and the pinned Physics-Workbench source was incomplete in this round. [Sierant](https://arxiv.org/html/2609.13106v2) · [Liu–Cui](https://arxiv.org/abs/2609.01993) · [Wu, §VIII](https://arxiv.org/html/2611.21490) · [Rank-seven repository](https://github.com/heming-xiao/rank-seven-stabilizer-entropy) · [Round 6 referee](REVIEW_of_CODEX_ROUND6.md)

The four-copy Pauli projector, the Fourier method, symplectic basis completion and the diagonal-reduction Cauchy–Schwarz technique have prior uses. I found no matching reference in this search for the sharp rank-two **matrix** inequality (3), its common-line branch estimate (5), or the resulting support and neighborhood certificates. The analytic statements are scoped to the hypotheses above, and priority beyond this limited search is unverified. [Gross–Nezami–Walter](https://arxiv.org/abs/1712.08628) · [Grewal–Iyer–Kretschmer–Liang](https://arxiv.org/html/2304.13915) · [Dehaene–De Moor](https://arxiv.org/abs/quant-ph/0304125) · [Sierant, §III.3](https://arxiv.org/html/2609.13106v2)

## 5. Verification

The standard-library script runs with the designated local Python. It checks the CB targets both by binary autocorrelations and by Pauli sums, all 35 partitions, the 70 scalar comparators, the two-line maximum, 15 complex transfer-matrix fixtures, diagonal saturation, a physical flag comparison and the incompatibility factor, and the perturbed \(4|3\) example. A separate exploratory mode tried 16 unrestricted complex frames on each of \(4|3\) and \(4|4\), sampling the displayed spectrum and random integer spectra. The highest floating purity-to-CB ratios were \(0.066319\) and \(0.028995\), respectively. This limited scan found no violation. The general conclusions use the analytic arguments. The local read-only Astra attempt stopped at app-server initialization with EPERM. Round 7 has no independent model verdict or Lean verification. [Exact verifier](../scripts/round7_exact.py)

> Publication summary and referee corrections are in [PUBLIC_NOTE.md](../PUBLIC_NOTE.md).
