PARTIAL RESULT
Sorted CB is optimal for a three-exception family on equal registers, for explicit new unrestricted-cut spectra, and for arbitrary rank-eight spectra under the binary flag encodings below.
Rank eight on unrestricted larger cuts for every spectrum, and the full conjecture of STATEMENT.md, remain open.

## 1. Three exceptional amplitudes on equal registers

Let each register have dimension \(d=2^n\ge8\). The full list has \(d-3\) copies of \(a>0\) and three amplitudes \(ax_1,ax_2,ax_3\), with \(x_i\ge0\). Normalization can be imposed at the end. Put \(u_i=x_i-1\) and \(v=(u_1u_2,u_1u_3,u_2u_3)\). Sorted CB attains the full complex two-unitary optimum if
\[
                         2\sum_e v_e^2\ \ge\ (\sum_e v_e)^2.                 \tag{1}
\]
In particular this holds whenever the exceptions straddle \(a\), with no size restriction. In that case two entries of \(v\) are nonpositive and one is nonnegative, and expansion gives (1). One zero \(u_i\) also suffices. An example outside the dyadic staircases has raw amplitudes \(17,5^{\times13},2,1\) on \(4|4\). The full-register condition matters when appending zeros.

**Proof.** Set \(a=1\), work in Sierant's paired reduction, and let \(P=\Pi_F,\ q=4/d\) on the four-wedge. Write \(n_i\) for occupation of exceptional eigenmode \(i\). These three projections commute. We use \(P n_i P=qP\) and the scalar three-body contraction of \(P/q\). The latter says that for *every* orthonormal frame, the diagonal weights \(w_I=P_{II}/q\) obey \(\sum_{I\supset T}w_I=1\) for any triple \(T\) in the full ambient basis. Summing this equality over triples containing a fixed set of size at most three gives frame-independent inclusion sums at every lower order. These are physical identities before restricting the number of occupied labels. [Sierant, Appendix C](https://arxiv.org/html/2609.13106v2)

Let \(D_B\) be the joint occupation projector onto exactly the subset \(B\subseteq\{1,2,3\}\). Its trace against \(P\) is frame-independent by the preceding sums and inclusion–exclusion. Set \(x_B=\prod_{i\in B}x_i\). Then \(\Lambda^4N=\sum_B x_B D_B\), so both its trace against \(P\) and that of \(\Lambda^4(N^2)\) are constant on the orbit. It remains to maximize \(Q=\operatorname{Tr}[(P\Lambda^4 N P)^2]\) in the master identity, since the Pauli defect is nonnegative and vanishes at CB.

Take an orthonormal eigenbasis of this compression on \(\operatorname{ran}P\). For one such vector \(e\), let \(\lambda_B=\langle e,D_B e\rangle/q\) for nonempty \(B\). These nonnegative weights satisfy \(\sum_{B\ni i}\lambda_B=1\) for each \(i\). Its eigenvalue is \(1+qm\), where \(m=\sum_{B\ne\varnothing}\lambda_B(x_B-1)\). The sum of the linear terms \(m\) over the eigenbasis is constant. We need a linear upper bound for \(m^2\) which is attained at CB.

Every such fractional partition is a mixture of the five ordinary partitions and the half-weight triangle on \(12,13,23\). To see this, split off the mass on \(123\), which consumes equal amounts in all constraints. After rescaling the remainder, the three pair weights are nonnegative with incident sums at most one. The singleton weights are their degree deficits. On a zero-edge face one obtains a simplex. At an all-positive vertex all three degree inequalities must be tight, giving the half-weight triangle. This argument allows vertices beyond physical feasibility and uses only the stated constraints.

Write \(L=\sum_i u_i\), set \(g_i=L^2/3\), \(g_{ij}=(L+u_i u_j)^2-L^2/3\), and \(g_{123}=(x_1x_2x_3-1)^2\). At each ordinary partition, \(m^2=\sum_B\lambda_B g_B\) by substitution. At the triangle \(m=L+\tfrac12\sum_e v_e\), and the linear bound minus \(m^2\) equals \([2\sum v_e^2-(\sum v_e)^2]/4\). Convexity proves the upper bound on the entire polytope under (1). Summed over the eigenbasis its right side is \(\sum_B g_B\operatorname{Tr}(PD_B)/q\), already known to be constant.

At CB use one exterior projector vector per two-dimensional binary direction. Its squared coefficient is \(q\) on each coset plane of that direction. The vectors have disjoint supports and diagonalize the compression. The cosets partition the three exceptional labels, giving an ordinary partition for every vector, including when two or three labels share a coset. All bounds are attained simultaneously. Sierant's two-frame Cauchy–Schwarz gives the conclusion for independent complex unitaries. This extends the two-exception occupation argument by a quadratic comparison on fractional partitions. For three equal nonzero \(u_i\), the triangle slack is \(-3u_i^4/4\); only this majorant fails. [Two-exception predecessor, lines 95–116](https://github.com/shunyaekam/Physics-Workbench/blob/a924c28f3fe9d7f3f7992ca778d1f16710070219/papers/schmidt-rank-seven.tex#L95-L116)

## 2. An ambient-dimension transfer test, allowing zero amplitudes

Fix a dyadic \(r\), with both local dimensions at least \(r\). Pad the normalized sorted spectrum \(\mu\) to length \(r\), so its actual rank may be smaller. Let \(F_r\) be the maximum homogeneous purity on the \(r|r\) dimensional registers, \(M=\mu_0,\ \alpha=1/(rM^2),\ \beta=\sum_i\mu_i/(rM)\). Here \(r|r\) denotes **dimensions**; elsewhere \(3|3,4|4\) denote qubit counts. Given any lower bound \(f\le P_{\rm CB}(\mu)\) with \(p_*=2(1-f)\le1/4\), set
\[
 C_*=\frac4{\alpha^3}\left[1-7\left(1-\frac{\beta+\alpha(1-p_*)}{2}\right)\right].
 \qquad C_*>15p_* .                                                        \tag{2}
\]
If the strict test in (2) holds, the optimum on every such larger cut equals \(F_r(\mu)\). This determines the sorted-CB answer wherever the minimal-register result is known.

**Localization.** For clarity, here are the inputs inherited from Round 3 §4. For an optimizer of purity at least \(f\) in total dimension \(D\), the squared Pauli expectations \(t_R\) satisfy \(\sum t_R=D\) and \(\sum t_R(1-t_R)\le(1-f)D\). Those with \(t_R>1/2\) commute pairwise by anticommutation. They carry mass at least \((1-p_*)D\). Completing them to a maximal commuting group and applying Walsh Parseval to its outcome probabilities gives one stabilizer of fidelity at least \(1-p_*\). Its dyadic Schmidt rank is at most \(r\) because a flat stabilizer of rank \(s\ge2r\) has fidelity at most \(r/s\) with our state. Enlarge its two local stabilizer supports to codes of dimension \(r\). Their product contains the stabilizer. The actual probability \(p\) outside this product is at most \(p_*\).

Decode the codes by local Cliffords, and let \(\nu\) be the sorted unnormalized singular values of the zero-syndrome block. Min–max gives \(0\le\nu_i\le\mu_i\) and \(\sum\nu_i^2=1-p\). In the homogeneous Gowers cube expansion the nonempty proper zero-syndrome masks have 4, 2 or 1 sites with counts 14, 28 and 8. Mixed cube Cauchy–Schwarz and the norm bound for each slice give
\[
 P_{\rm phys}\le F_r(\nu)+14(1-p)^2p^2+28(1-p)p^3+8\sqrt{1-p}\,p^{7/2}+p^4
              \le F_r(\nu)+15p^2.
\]
For \(p>0\) the remainder divided by \(p^2\) is at most \(14-13p^2+8p^{3/2}\le15\) when \(p\le1/4\). The zero case follows directly. [Round 3, cube and leakage proofs](CODEX_ROUND3.md)

**Recovering the lost mass without a smallest-amplitude bound.** Choose a maximizing paired frame at \(\nu\) on the \(r\)-dimensional registers. Its nonnegative eight-site weights \(w_s\) evaluate the paired purity at any amplitude list \(z\) by \(\sum_s w_s\prod_j z_{s_j}\). On each affine basis of four cube sites the label marginal is identically one. This follows since the two complementary affine bases both parametrize all affine words, so the cube tensor across this split is a permutation matrix, even after taking its reduced matrix in rotated local bases. Every distinct pair of sites extends to an affine basis. Thus the weights with a fixed label at one site have mass \(r^3\); conditionally on that label the label at each *other* site is uniform. Joint independence is unnecessary.

Integrate the derivative of the word polynomial on \(z(t)=\nu+t(\mu-\nu)\), \(0\le t\le1\). In each of its eight derivative terms, condition on the differentiated label. For the seven other factors \(y_j=z_{s_j}(t)/M\in[0,1]\), the inequality \(\prod y_j\ge1-\sum(1-y_j)\) bounds their conditional mean below by \(1-7(1-\sum_i z_i(t)/(rM))\). Integration averages the two endpoint means. At \(\mu\) the mean is \(\beta\); at \(\nu\) it is at least \(\sum\nu_i^2/(rM^2)=\alpha(1-p)\), since \(\nu_i/M\ge(\nu_i/M)^2\). Finally \(\sum_i(\mu_i-\nu_i)\ge p/(2M)\). Under (2) the integrated lower bound is positive. Adding all eight sites gives
\[
 F_r(\mu)-F_r(\nu)\ \ge\
 8r^3M^7\sum_i(\mu_i-\nu_i)
 \left[1-7\left(1-\frac{\beta+\alpha(1-p)}2\right)\right]
 \ \ge C_*p .
\]
The frame chosen for \(\nu\) is feasible at \(\mu\). For \(p>0\) the loss exceeds \(15p^2\), contradicting the existence of a larger-cut optimizer with that leakage, since a minimal-register optimizer embeds. For \(p=0\) decoding gives the minimal-register bound itself. This proves (2) even at a zero entry.

**A sufficient condition using only the largest Schmidt probability.** The single inequality
\[
                              r\mu_0^2\le64/63                              \tag{3}
\]
implies transfer. The flat rank-\(r\) stabilizer has squared overlap \((\sum\mu_i)^2/r\ge\alpha\) at CB because \(\sum\mu_i\ge1/M\). Jensen on its signed stabilizers gives \(P_{\rm CB}\ge\alpha^4\). Also \(\beta\ge\alpha\). Put \(a_0=63/64,\ e=2(1-a_0^4)=1024255/8388608<1/4\). For \(\alpha\ge a_0\) the lower bound on \(C_*-15p_*\) obtained by taking \(p_*=2(1-\alpha^4)\) is at least
\[
            4[1-7(1-a_0+e/2)]-15e=181021/8388608>0 .
\]
The bracket is positive, which justifies using \(\alpha^{-3}\ge1\). No assumption on the smallest occupied probability enters.

Three consequences illustrate the distinction between transfer and CB optimality.

- On **every admissible cut**, a flat spectrum of rank \(r-1\) for dyadic \(r\ge64\), or rank \(r-2\) for dyadic \(r\ge128\), has sorted-CB optimum. The same holds for one or two *arbitrarily attenuated* entries, respectively, in an otherwise flat length-\(r\) list. Indeed with \(h\) attenuated entries, \(rM^2\le r/(r-h)\), and the full-list two-exception theorem identifies \(F_r\). The rank exceeds \(r/2\), so both local dimensions are at least \(r\).
- At rank eight the raw list \((103,102,101,100,99,98,97,80)\) has unrestricted-cut sorted-CB optimum, as does a relative open neighborhood by strictness. From the exact CB cube sum, \(p_*=52692990557144/1346278219882299<1/25\) and \(C_*>9/5\). Its normalized distance from the flat amplitude vector exceeds \(1/32\); all entries differ. Round 2 supplies the minimal-register theorem. [Rank-eight minimal cut](CODEX_ROUND2.md)
- For raw \((101,100^{\times13},98,96)\) on any admissible cut, §1 identifies \(F_{16}\). Using just \(f=[(\sum\mu_i)^2/16]^4\) in (2) gives \(p_*<1/1000,\ C_*>3\). The same argument covers the entire intersection of (1) and (2). For a spectrum satisfying only (3) at general \(r\), the value of \(F_r\) can remain unknown.

## 3. Removing a coherent binary flag by a logical phase

This route works directly with the four Pauli moments on a control qubit. Let a logical state be \(|0\rangle f+|1\rangle g\), where \(f,g\) are unnormalized vectors on all remaining systems, including the entire opposite register. A local isometry appends an arbitrary normalized pure auxiliary vector \(a\) or \(b\) according to the control, retaining the control. Then
\[
 P(|0\rangle f a+|1\rangle g b)\ \le\
              \max_\theta P(|0\rangle f+e^{i\theta}|1\rangle g).           \tag{4}
\]
The relative phase on the right is a local unitary, so the Schmidt spectrum is unchanged. The flag states may overlap and may be complex.

**Proof.** Write \([h(R)]_R=D^{-1}\sum_R h(R)\) over Hermitian Paulis on the remaining dimension \(D\); this is the Pauli normalization, not a probability expectation. Write \(x_R=\langle f,Rf\rangle,\ y_R=\langle g,Rg\rangle,\ z_R=\langle f,Rg\rangle\). Define
\[
 A=[x^4],\quad B=[y^4],\quad C=[x^2y^2],\quad K=[|z|^4],\quad E=[z^4].
\]
Summing over \(I,Z\) on the control uses \((x+y)^4+(x-y)^4\). The \(X,Y\) terms use \(16[(\Re z)^4+(\Im z)^4]=12|z|^4+4\Re z^4\). Including the control's factor \(1/2\), the phase-optimized right side of (4) is \(A+B+6C+6K+2|E|\).

For flag Paulis \(S\), form the same five coefficients \(A',B',C',K',E'\) from \(a,b\), with the flag dimension in the denominator. Each matrix element in the enlarged output factors, giving the exact left side
\[
                       AA'+BB'+6CC'+6KK'+2\Re(EE').
\]
Pauli Parseval gives \([|\langle a,Sb\rangle|^2]_S=1\) and each matrix element has modulus at most one. Hence \(|E'|\le K'\le1\); likewise \(A',B'\le1\), and \(C'\le\sqrt{A'B'}\le1\). This proves (4).

If both branches are populated, inequality (4) is strict when either flag is nonstabilizer, since \(A,B>0\) and a pure state's Pauli purity equals one only for a stabilizer. For the latter fact, equality in the Pauli square-to-fourth bound forces every squared expectation to be zero or one, with precisely a maximal commuting stabilizer group attaining one. If both flags are stabilizers with different unsigned stabilizer groups then \(C'<1\), by counting their common Paulis, and \(C>0\) from the identity Pauli. These strictness statements concern comparison with the phase-optimized logical input.

**Applicability to a full spectrum.** After arbitrary local logical unitaries, either side may append any finite number of separate flag registers. Each flag state can depend on the sign of one logical Pauli from a *commuting* local family, and for each label the appended state is a product across these flag registers. Final local Cliffords are allowed. Decode one control to \(Z\) by a Clifford and apply (4) with all other registers as spectators. The resulting phase is a function of the original controlling Pauli. It commutes through all remaining flag isometries, so this removal iterates on both sides. The smaller-register optimum bounds every such state. At rank eight with three logical qubits per side, Round 2 therefore bounds these encodings for every spectrum. The optimum over the class attains CB by choosing identical stabilizer flags and the logical CB representative. For fixed nonstabilizer flags there may be strict loss.

This is a different class from requiring scalar slice Gram matrices in Round 3 §6. For example append to one logical bit the one-qubit flags \(a=(4,2+4i)/6,\ b=(1+5i,1+3i)/6\), retaining any other logical bits. No nonidentity physical Pauli has scalar compression to this support. Indeed, the absolute \(X,Y,Z\) expectations of the two flag states differ at each corresponding Pauli and all are nonzero. All four transition elements \(\langle a,Sb\rangle\) are nonzero. A control \(X\) or \(Y\) therefore gives a nonzero off-diagonal logical block. A control \(I\) or \(Z\) gives nonzero diagonal blocks; they cannot produce a scalar for nonidentity flag \(S\) by the unequal magnitudes, or for a nonidentity Pauli on the remaining logical bits. The case with identity flag and identity on the remaining bits is immediate. This property is Clifford invariant. A one-ancilla coherent control in the earlier sense requires a nonidentity Pauli with scalar compression, obtained by pulling back its measured ancilla \(Z\). An exact two-sided \(4|4\) example using the above flag and the spread spectrum \((13,12,11,5,4,3,2,1)\) is in the verifier.

## 4. Referee corrections, novelty and verification

- The Round 3 referee's overall verdict was **VALID WITH FIXES**. The invalid formula was the proposed complex modulus-square extension of its real (5). The complex compression uses an adjoint while the eight-form pulls back by transpose; the recorded exact excess over that formula is \(627908400/214358881>0\). No such extension is used here. In the rank-seven pair cap the five counted modes are restricted to the chosen seven-mode support; the leakage complement is the full physical complement.
- The Round 3 array obstructs positivity plus the *uniform affine-basis marginals* in its (1). Its uniform four-site plane marginals are an incidental property of the witness. At CB the plane labels obey XOR zero. Additional physical information about plane marginals remains available.
- The Round 3 exterior script inferred its leakage from the occupied Gram formula and its master defect from a residual. It did not independently sum omitted exterior columns or the three nonnegative defect components. The direct leakage test in this round measures probability lost from a product of physical codes, a different quantity. The final paired inequality of Round 3 is an equivalence on each balanced cut and for the all-cuts question collectively. Padding to a larger balanced cut gives sufficiency for an individual unequal cut. [Independent referee report](REVIEW_of_CODEX_ROUND3.md)
- Sierant supplied the paired reduction, occupation and contraction identities, dyadic staircases, ranks through six, and the underlying real eight-form. Liu–Cui's local optimality is Appendix C; Appendix E analyzes decaying reference spectra. Physics-Workbench already covers two exceptions in the **entire equal-register list**. Huang–Chen–Yao assert local-isometry invariance in Eq. (8), discuss the justification in §IV and quadratic response in §V.1. Fixed stabilizer padding proves feasibility in the enlarged orbit. I found no reverse bound there for arbitrary mixing with the added directions. Our transfer uses the explicit hypotheses in §2. [Sierant](https://arxiv.org/html/2609.13106v2) · [Liu–Cui](https://arxiv.org/html/2609.01993v2) · [Huang–Chen–Yao](https://arxiv.org/html/2606.24368v1)
- **Novelty re-check, 26 November 2026.** Search phrases included “nonlocal stabilizer entropy” with “three exceptional Schmidt amplitudes”, “rank eight”, “local isometries”, “flat rank”, “controlled ancilla” and “relative phase”. The GitHub README repository search for “nonlocal stabilizer” returned Xiao and Physics-Workbench. The latter's research branch still gave the two-exception section. DataCite title results gave rank-seven deposits and Sierant. OpenAlex listed nine papers citing Sierant, including the new fermionic paper whose three-pair result restricts to parity-preserving local unitaries. Targeted searches also covered arXiv, GitHub/openai/math, Zenodo metadata, Preprints.org, OpenReview, HexagonMath, ResearchGate, Scholar-indexed pages and author-publication terms. Direct Google Scholar coverage was not verified. No matching proof of (1), the transfer criterion with holes, or (4) was located in this limited check. Priority is unresolved. [Physics-Workbench manuscript](https://github.com/shunyaekam/Physics-Workbench/blob/f1ec9297efbae47119b3b391d5943404ac773712/papers/schmidt-rank-seven.tex) · [Xiao's rank-seven deposit](https://zenodo.org/records/24432657) · [Fermionic result, Proposition S4](https://arxiv.org/html/2611.07003v1) · [Citing works](https://api.openalex.org/works?filter=cites:W7213117659)

The [exact verifier](../scripts/round4_exact.py) uses standard-library integers and rational arithmetic. It enumerates the fractional triangle vertices, checks the slack identity on 216 triples including zeros, independently evaluates Pauli sums on two complex rank-sixteen framesets and larger-cut rank-eight examples, and enumerates the sorted CB affine cubes. In a separate small-leakage \(4|4\) test, direct block projection gives \(p=107151823070900/19494949105050507\); the physical remainder and the loss of the minimal-cut optimum both pass (2)'s proof bounds. Direct Pauli sums reproduce the flag formula on three fixtures. The two-sided flag example has exact \(P/P_{\rm CB}=95173978801368942431353827489110655386/800146301089947063368407435720219921875\). The universal statements use the proofs above. No numerical search certifies a full orbit. Run the script with the prescribed project Python and the -B option. A local Astra hostile check was attempted; the client stopped with EPERM at app-server initialization, before returning an opinion. No independent Round 4 review or Lean check is claimed.

**Next open step.** On \(4|4\) at rank eight an arbitrary isometry splits into two logical slice matrices at a physical ancilla. In the binary flag case the two matrices act by scalars on two common logical sectors, allowing (4). A general slice Gram matrix can instead have eight distinct eigenvalues, and its two polar isometries can differ. Bounding the corresponding mixed Pauli moments, or exhibiting an exact physical violation, would address the missing case directly.

> Publication summary and referee corrections are in [PUBLIC_NOTE.md](../PUBLIC_NOTE.md).
