PARTIAL RESULT
Above Pauli purity 3/4 there is a sharp, dimension-independent stabilizer fidelity bound. It proves all-cut sorted-CB optimality for a new open rank-eight family and for flat ranks 15 and 30.
Rank eight for every spectrum on unrestricted larger cuts, and the full conjecture, remain open.

## 1. A sharp inverse theorem for high Pauli purity

Write \(P(\psi)=D^{-1}\sum_R\langle\psi|R|\psi\rangle^4\), using one Hermitian representative of each unsigned Pauli in dimension \(D\). For a unit pure state with \(P(\psi)\ge f>3/4\), put
\[
 a=(1-\sqrt{4f-3})/2,\qquad
 \eta(f)=(1-\sqrt{1-a})/2 .
\]
There is a unique nearest stabilizer state \(s\), up to phase, and
\[
                  |\langle s|\psi\rangle|^2\ge 1-\eta(f).                 \tag{1}
\]
The Paulis with squared expectation above \(1/2\), given the signs of their expectations, form its full stabilizer group. The bound is attained for every \(3/4<f\le1\). The new method is to continuously suppress a physical Pauli branch while retaining the initial purity lower bound. This path is in pure-state space and need not preserve Schmidt amplitudes. The bipartite applications below compare states on the specified orbit separately.

**Binary split.** For \(|0\rangle v+|1\rangle w\), let \(x_R=\langle v|R|v\rangle,\ y_R=\langle w|R|w\rangle,\ z_R=\langle v|R|w\rangle\). Brackets denote the sum over spectator Paulis divided by spectator dimension \(d\). Put \(A=[x^4], B=[y^4], C=[x^2y^2], E=[z^4]\). One has \([|z|^4]=C\): expand the two rank-one projectors in \(|z_S|^2=\mathrm{Tr}(|v\rangle\langle v|S|w\rangle\langle w|S)\). This gives the symplectic Walsh transform of \(x_Ry_R\) with unitary normalization \(1/d\), so Parseval gives the identity. Summing the four control Paulis gives
\[
         P(|0\rangle v+|1\rangle w)=A+B+12C+2\Re E,\qquad
                    |E|\le C\le\sqrt{AB}.                                \tag{2}
\]
Indeed \(I,Z\) contribute \(A+B+6C\) and \(X,Y\) contribute \(6[|z|^4]+2\Re E\). This holds for unnormalized and complex slices. In particular, for *unit* fixed branches with probabilities \(1-p,p\) the purity is
\[
 (1-p)^4 A+p^4 B+p^2(1-p)^2 L,\qquad L=12C+2\Re E\le14,\quad A,B\le1.
\]
The last caps follow from Pauli Parseval and unit operator norm. Thus the purity is at most
\[
    b(p)=(1-p)^4+p^4+14p^2(1-p)^2=1-4p(1-p)(1-2p)^2 .
\]
For any nonidentity physical Pauli \(R\), decode it to a control \(Z\) by a Clifford. With \(t_R=\langle R\rangle^2=(1-2p)^2\), this proves \(P\le1-t_R(1-t_R)\). At \(P\ge f\) every \(t_R\) belongs to \([0,a]\cup[1-a,1]\).

**A path above the threshold.** In dimension \(D\ge2\) some nonidentity Pauli has \(t_R>1/2\). Otherwise \(\sum_R t_R=D\) gives \(P\le(1+(D-1)/2)/D\le3/4\). In its decoded coordinates choose the minority branch and set \(u=p/(1-p)<3-2\sqrt2\). A zero branch can be dropped immediately. Keeping both normalized branch vectors fixed and decreasing \(u\) to zero preserves \(P\ge f\). To check this, multiply the purity minus \(f\) by \((1+u)^4\). The result is
\[
 \frac{(u^2-6u+1)^2}{4}
 -(1-A)-(14-L)u^2-(1-B)u^4-(f-3/4)(1+u)^4 .
\]
On \(0\le u\le3-2\sqrt2\) the first term is nonincreasing in \(u\) and each subtracted quantity is nondecreasing. At zero the larger branch remains tensored with a stabilizer qubit. Its purity equals that of the full state there. Repeat on the remaining qubits. Reversing the coordinate identifications gives a continuous path in the original space ending at a stabilizer \(s\).

**Rounding and the constant.** Along the path no \(t_R\) can cross the gap and no high expectation can change sign. At the endpoint precisely the \(D\) unsigned Paulis in a maximal commuting group \(H\) have \(t_R=1\). Hence this is the high group all along, with the endpoint signs. In its joint eigenbasis let \(p_j\) be the measurement probabilities and \(F=p_s\). Averaging the signed group gives \(F\ge\sqrt{1-a}>1/2\). Set \(c=D^{-1}\sum_{R\in H}t_R=\sum_jp_j^2\) by Walsh Parseval. The sum of the deficits \(1-t_R\) inside \(H\), divided by \(D\), and the mass of \(t_R\) outside \(H\), divided by \(D\), both equal \(1-c\). Therefore
\[
 1-f\ \ge\ D^{-1}\sum_R t_R(1-t_R)\ \ge\ 2(1-a)(1-c).
\]
Using \(1-f=a(1-a)\) and \(c\le F^2+(1-F)^2\) gives \(4F(1-F)\le a\), proving (1). Two distinct stabilizers have overlap modulus at most \(1/\sqrt2\): projection onto a signed stabilizing Pauli of one that does not stabilize the other has probability at most \(1/2\) in the other. The largest eigenvalue of the sum of their rank-one projectors is consequently at most \(1+1/\sqrt2\). Since \(1-\eta(f)>(1+1/\sqrt2)/2\), the nearest stabilizer is unique. A real qubit \(\sqrt{1-p}|0\rangle+\sqrt p|1\rangle\), \(0\le p<(1-1/\sqrt2)/2\), has \(P=b(p)\), \(F=1-p\), and attains (1). At the excluded endpoint it has two equally close stabilizers, \(|0\rangle\) and \(|+\rangle\).

**A bound at any Schmidt spectrum.** Let \(J=\max_s(\sum_{i<s}\mu_i)^2/s\), with zero padding and \(s\) running over admissible powers of two. This is the maximum squared stabilizer overlap anywhere on the orbit. Stabilizers have a flat dyadic Schmidt spectrum, the singular-value trace inequality gives this upper bound, and aligned Schmidt bases attain it. Consequently the orbit purity is at most \(3/4\) if \(J\le(1+1/\sqrt2)/2\), and at most \(b(1-J)\) otherwise, by monotonicity on the sharp branch of (1). For raw \((8,7,6,5,4,3,2,1)\) the maximum is \(169/204\), giving the all-cut bracket \([473957/751689,\,3/4]\) for optimal purity. Its lower endpoint is the CB cube sum. The exact dyadic stabilizer-overlap formula is due to Sierant and independently Viscardi–Leone–Hamma. [Sierant](https://arxiv.org/abs/2608.28563) · [Viscardi–Leone–Hamma](https://arxiv.org/abs/2609.04119)

## 2. Ambient transfer and a rank-eight example

Let \(r\) be dyadic and at least the Schmidt rank, with both physical dimensions at least \(r\). Normalize the sorted amplitudes and set \(M=\mu_0,\ \alpha=1/(rM^2),\ \beta=\sum_i\mu_i/(rM)\), and \(J_r=(\sum_i\mu_i)^2/r\). Suppose the CB purity is at least \(f>3/4\). By (1) any maximizer is within squared-overlap deficit \(\eta=\eta(f)\) of a bipartite stabilizer. Its Schmidt rank \(s\le r\) since \(s\ge2r\) gives overlap at most \(r/s\le1/2\). Its two local Schmidt supports are stabilizer codes (local Clifford normal form); extend them to dimension \(r\) by dropping checks. The probability \(p\) outside their product is at most \(\eta\). If \(1-\eta>1/(2\alpha)\), then \(s\le r/2\) is also impossible since the overlap is at most \(sM^2\). In this case the codes are exactly its Schmidt supports and
\[
 p\ \le\ \frac{2}{\sqrt\alpha}\big(\sqrt{J_r}-\sqrt{1-\eta}\big).         \tag{3}
\]
Indeed the zero-syndrome block has singular values \(\nu_i\le\mu_i\) by min–max. Its overlap with that rank-\(r\) stabilizer is at most \(\sum_i\nu_i/\sqrt r\) in modulus. Subtract from \(\sum_i\mu_i\) and use \(p=\sum_i(\mu_i^2-\nu_i^2)\le2M\sum_i(\mu_i-\nu_i)\). This accounts for the fidelity deficit already forced by the Schmidt spectrum.

Write \(F_r\) for optimal homogeneous purity on the \(r\)-by-\(r\) dimensional cut. For \(p\le1/4\), the decoded-cube estimate of Round 4 gives \(P_{\rm phys}\le F_r(\nu)+15p^2\). Its conditional-marginal argument gives \(F_r(\mu)-F_r(\nu)\ge C(h)p\) when \(p\le h\) and the bracket is positive, where
\[
       C(h)=4\alpha^{-3}\big[1-7(1-(\beta+\alpha(1-h))/2)\big].
\]
Those two steps in Round 4 depend only on an actual bound on \(p\); its old localization assumption can be replaced by (1) and (3). If \(C(h)>15h\) the optimizer has \(p=0\), since a minimal-cut optimizer embeds by stabilizer padding. This proves equality with \(F_r\). [Round 4, §2](CODEX_ROUND4.md)

**Uniform transfer whenever \(r\mu_0^2\le16/15\).** One has \(J_r\ge\alpha\ge15/16\), \(\beta\ge\alpha\), and \(f=J_r^4\) is a lower bound on CB purity by Jensen on the flat reference stabilizer's signed group. Since \((15/16)^4>b(1/10)\), (1) gives \(\eta<1/10\), forcing \(s=r\). If \(J_r\ge19/20\), \((19/20)^4>b(7/100)\) gives \(p<7/100\). Otherwise (3) bounds \(p\) by \(2\sqrt{16/15}(\sqrt{19/20}-\sqrt{9/10})<7/100\). For \(h=7/100\) the bracket is positive and \(C(h)\ge4[1-7(1-15/16+h/2)]>15h\). This proves transfer including zero entries.

In particular on **every admissible cut** sorted CB is optimal for a flat rank \(r-1\) spectrum for dyadic \(r\ge16\), and for flat rank \(r-2\) for dyadic \(r\ge32\). The same holds for arbitrary attenuation, including deletion, of respectively one or two entries of a flat length-\(r\) list. Indeed \(rM^2\le r/(r-h')\) for \(h'\) attenuations, the actual rank exceeds \(r/2\), and the two-exception theorem gives the minimal-cut optimum. The earlier transfer thresholds were 64 and 128. [Pinned two-exception theorem, lines 95–116](https://github.com/shunyaekam/Physics-Workbench/blob/f1ec9297efbae47119b3b391d5943404ac773712/papers/schmidt-rank-seven.tex#L95-L116)

**A spectrum-specific recovery bound.** Suppose sorted CB is optimal at both \(\mu\) and each possible compressed spectrum \(\nu\) on the minimal cut, as holds throughout \(r=8\) by Round 2. Write \(\lambda_i=\mu_i^2>0\). For a binary affine cube \(g:\mathbb F_2^3\to\mathbb F_2^{\log_2 r}\), let its weight be \(\prod_x\mu_{g(x)}\). Let \(c_i\) be the sum of the weights with \(g(0)=i\). By translation of the sites the same mass occurs at each other site. If \(p\le h\), then
\[
 F_r(\mu)-F_r(\nu)\ge p\,\min_i
 \frac{c_i}{\lambda_i}\sum_{j=0}^3(1-\min(1,h/\lambda_i))^j.              \tag{4}
\]
For each cube, AM–GM bounds the product of its eight ratios \(\nu_{g(x)}/\mu_{g(x)}\) by their averaged eighth powers. On summing, the loss is at least \(\sum_i c_i[1-(\nu_i^2/\lambda_i)^4]\). Factor each bracket as a probability deficit divided by \(\lambda_i\) times a four-term geometric sum, and use \(0\le\lambda_i-\nu_i^2\le h\). A minimum in (4) larger than \(15h\) again forces \(p=0\). [Minimal-cut rank-eight theorem](CODEX_ROUND2.md)

For raw \((100,99,98,97,96,95,94,24)\), exact summation gives \(f=P_{\rm CB}=14755763866921892173/19517505437423443921\). The preceding round's \(2(1-f)>1/4\). Here \(f>b(3/25)\), so \(\eta<3/25\); \(1-3/25>1/(2\alpha)\), and (3) gives \(p<3/50\). At \(h=3/50\) the exact minimum in (4) exceeds \(3/2>15h\). Thus the stated \(f\) is the unrestricted optimum on every admissible complex cut, and strictness gives the same CB conclusion on a relative open neighborhood of this eight-distinct-amplitude spectrum. The verifier independently evaluates \(f\) by direct Paulis and affine cubes and checks rational brackets for all radicals.

## 3. Independent polar isometries in the two physical slices

For one local encoding \(V=|0\rangle K_0+|1\rangle K_1\) from one register to a qubit plus a register of the original dimension, put \(\ell=\lambda_{\min}(K_0^\dagger K_0)\), \(h=\lambda_{\max}(K_0^\dagger K_0)\). Both polar unitaries and the common Gram eigenbasis are arbitrary. With the opposite register kept at its actual dimension, let \(F_{\rm small}\) be the optimum before adding the qubit. Every encoded state satisfies
\[
 P_{\rm enc}\le F_{\rm small}\,[h^4+(1-\ell)^4+14h^2(1-\ell)^2].          \tag{5}
\]
To prove it, each \(K_j/\|K_j\|\) is a convex combination of unitaries: in a singular-value decomposition write each singular value in \([0,1]\) as the mean of a sign and average the resulting diagonal sign unitaries. A zero slice is immediate. The homogeneous \(P^{1/8}\) is a norm (the raw complex Gowers \(U^3\) norm up to a dimension factor, by the Pauli cube formula and mixed cube Cauchy–Schwarz). Thus the slice purities are bounded by \(h^4F_{\rm small}\) and \((1-\ell)^4F_{\rm small}\), respectively. The second factor uses \(K_1^\dagger K_1=I-K_0^\dagger K_0\). Apply (2) with \(C\le\sqrt{AB}\). Equivalently one can expand the eight-linear cube after the unitary averaging and bound each mixed term by \(F_{\rm small}\). [Cube norm and normalization, Round 3, §4](CODEX_ROUND3.md)

Whenever the bracket is at most one, the encoding cannot improve the optimum, for any Schmidt spectrum. If independent encodings on both sides satisfy the test, apply the estimate on one side while keeping the opposite encoding fixed (the averaging acts only on the first side), then on the other side. This does not require scalar slice Grams or common logical Pauli controls. The exact \(4|3\)-qubit fixture has eight distinct Gram eigenvalues \(c_j^2\), where \(c_j=(1-u_j^2)/(1+u_j^2)\), \(u_j=(35+j)/200,\ 0\le j<8\). A Walsh rotation before filtering makes the Gram nondiagonal in the Schmidt basis. The two polars differ by a cyclic shift and phases. Direct physical Paulis give a ratio below (5)'s bracket, which is below \(901/1000\).

**Why branch purities alone lose information.** At the sorted CB point for \((13,12,11,5,4,3,2,1)\), split the leading binary bit on one side. Each slice reduces by Cliffords to its corresponding four amplitudes with stabilizer padding. If \(A,B\) are their raw purities and \(T\) is the raw CB purity, then \(T-A-B>0\) and \(196AB-(T-A-B)^2=367411724879267376>0\). Thus even a sorted optimizer can have \(A+B+14\sqrt{AB}>T\). Equation (2) identifies the information discarded here: the inner product of the two squared Pauli expectation profiles and the phase-sensitive fourth moment. For the unrestricted larger-cut problem, bounding this actual mixed contribution at fixed Schmidt data remains open.

## 4. Referee corrections, literature and verification

- The Round 4 affine-basis marginal is the diagonal of an **unnormalized** reduced matrix: entries one, total word mass \(r^4\), one-site mass \(r^3\), two-site mass \(r^2\). The flag attainment statement optimizes over flags that can vary. A fixed choice of flags has only the upper bound and can have strict loss.
- Its verifier used **two spectra with one pair of complex Givens frames**. Its leakage test used actual block projection and compared recovery at the compressed singular values to the known minimal-cut rank-eight optimum. Finite fixtures test proof inputs. The Round 4 referee independently replayed the scripts and returned VALID WITH FIXES. The invalid complex exterior modulus-square extension of Round 3 is unused. [Round 4 referee](REVIEW_of_CODEX_ROUND4.md)
- Huang–Chen–Yao's argument for Eq. (8) is in **§III**; §IV derives a consequence. Fixed stabilizer padding gives one direction for the optimized measure. A reverse bound for arbitrary enlarged local unitaries is the step supplied here under the hypotheses of §2. Sierant supplies the underlying conjecture, dyadic staircases and ranks through six; Xiao's rank-seven deposit and the independent equal-register two-exception theorem predate this round. [Huang–Chen–Yao](https://arxiv.org/html/2606.24368v1) · [Sierant](https://arxiv.org/html/2609.13106v2) · [Xiao's DOI metadata](https://api.datacite.org/dois/10.5281/zenodo.24432657)
- **Novelty re-check, 26 November 2026.** Queries included “stabilizer fidelity stabilizer purity sharp 3/4”, “near extremisers Gowers U3 L2”, “connected components stabilizer purity”, and “nonlocal stabilizer entropy rank eight local isometry”. Eisner–Tao give near-extremizer results. Quantum Gowers inverse theorems already relate purity to stabilizer fidelity, including a polynomial lower bound at general purity. Haug–Lee–Kim also bound stabilizer fidelity using stabilizer entropies. The single-qubit fourth moment is known. I found no matching sharp high-purity curve with the Pauli rounding argument, or the unrestricted-cut examples of §2, in this check. [Eisner–Tao](https://arxiv.org/abs/1012.3509) · [Quantum inverse theorem](https://arxiv.org/abs/2408.06289) · [Polynomial inverse theorem](https://arxiv.org/abs/2410.22220) · [Haug–Lee–Kim](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.132.240602)
- The OpenAlex Sierant citing-work query returned nine records. Direct DataCite and pinned GitHub manuscript checks confirmed the rank-seven title and full-list two-exception hypothesis. Targeted indexed searches included Zenodo, GitHub/openai/math, OpenReview, Preprints.org, HexagonMath, ResearchGate and Scholar-hosted results. Direct Google Scholar coverage was unverified. These checks leave priority unresolved. [Citing works](https://api.openalex.org/works?filter=cites:W7213117659)
- The new standard-library script passed under the project Python. It checks Gaussian-integer Pauli sums, 64 seeded complex fixtures, threshold-group closure for the 38 high-purity fixtures, complete two-qubit stabilizer fidelity where applicable, one-qubit saturation, the two exact transfer certificates and the physical polar example. The universal conclusions use the proofs. A local read-only Astra attack on the path argument ended before model execution with an app-server initialization permission error. Round 5 has no independent referee verdict or Lean verification. [Exact verifier](../scripts/round5_exact.py)

> Publication summary and referee corrections are in [PUBLIC_NOTE.md](../PUBLIC_NOTE.md).
