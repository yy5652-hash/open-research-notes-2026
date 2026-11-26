# Round 5 — four-qubit deficits and the triple layer

Corrected public edition of the Round 5 proof, following the [AI referee report](REVIEW_of_CODEX_ROUND5.md). The [public note](../PUBLIC_NOTE.md) gives the complete problem statement and source attributions.

## Singleton and pair deficits

On four qubits, put $R_j(\rho)=\sum_{|S|=j}\rho_S\otimes I_{S^c}$, $P=|0000\rangle\langle0000|$, and
$$
\delta_j(\rho)=K_k(R_j(P))-\operatorname{Tr}(ER_j(\rho)),
$$
where $E$ is an arbitrary rank-$k$ orthogonal projection, $k=2,3,4$. We prove $\delta_1\le c_k\delta_2$ for $c_k=2k+7+2\sqrt6$. Both sides are affine in the state at fixed $E$, so consider a pure state $\rho=|\psi\rangle\langle\psi|$.

For each of the three unordered two-pair splits $A|A^c$, let $a_A$ be the greatest squared Schmidt coefficient. The embedded pair marginals form a Kronecker sum with top eigenvalue $2a_A$. All other entries in this spectrum are bounded by the sum of the two largest Schmidt weights, hence by one. The product pair prefix is $3k+3$, giving
$$
\delta_2\ge2\sum_{A|A^c}(1-a_A)
           \ge\sum_{A|A^c}(1-\operatorname{Tr}\rho_A^2).
\tag{1}
$$
The second inequality uses $\operatorname{Tr}\rho_A^2\ge a_A^2$ and $1-a_A^2\le2(1-a_A)$.

Let $r_i$ be the one-site Bloch lengths, $A_1=\sum_i r_i^2$, $\Theta=\sigma_y^{\otimes4}$ followed by conjugation, and $\tau=|\langle\psi|\Theta\psi\rangle|^2$. The last sum in (1) equals $(4-A_1-\tau)/2$, the prior four-tangle/purity identity of Gour–Wallach (Theorem 6) and Lewis (Lemma 2). For a swap derivation, jointly measure the four sitewise swaps on two copies of $\psi$. The total swap has sign $+1$. If $q_2,q_4$ denote the probabilities of two and four negative signs, the singleton impurity sum is $4q_2+8q_4$ and the three-split impurity sum is $4q_2$. Every two-minus pattern makes exactly two of the three split swaps negative. Four singlets give $q_4=\tau/16$ by contraction of the four alternating tensors, with amplitude factor $2^{-2}$. Finally $\operatorname{Tr}\rho_i^2=(1+r_i^2)/2$, giving the identity. [Gour–Wallach](https://arxiv.org/abs/1006.0036) · [Lewis](https://arxiv.org/html/2611.05757v2)

Write $t=\max_i r_i$ and $s_0=A_1-t^2$. Contractivity of trace distance between $\rho$ and its full spin flip gives $t\le\sqrt{1-\tau}$ because a marginal of maximum Bloch length has the opposite Bloch vector after the flip. Thus $\delta_2\ge(3-s_0)/2$. Let $f=\max_{\phi\ {\rm product}}|\langle\phi|\psi\rangle|^2$ and $\epsilon=1-f$. If $\delta_2\ge1$ then $\epsilon\le\delta_2$. Otherwise $s_0>1$, and
$$
\sum_i r_i(1-r_i)\ge(1-t)\sum_i r_i\ge(1-t)(t+s_0)\ge1-t^2\ge\tau.
$$
The product of the local maximum-eigenvalue projectors succeeds with failure probability at most $\sum_i(1-r_i)/2$ by the union bound for commuting projections. In the case $\delta_2<1$, the union bound yields
$$
\epsilon\le\tfrac12\sum_i(1-r_i)\le(4-A_1-\tau)/2\le\delta_2.
\tag{2}
$$

Use local unitaries and a phase to write $\psi=\sqrt f\,|0000\rangle+\sqrt\epsilon\,\eta$ relative to a maximizing product, with $\eta$ unit. Such a product exists and has $f>0$, because a product basis spans the space. Varying the complex coordinate of each individual factor at the maximizer makes every one-excitation amplitude vanish, so $\eta$ is supported on weights at least two. If $\epsilon=0$ any unit vector of that support suffices. Let $Q$ project onto weights at least two, and $h=\operatorname{Tr}(EQ)$. Denote the projection deficits evaluated on $P$ and $|\eta\rangle\langle\eta|$ by superscripts $P$ and $\eta$.

The product eigenvalues at weights $0,\ldots,4$ are $(4,3,2,1,0)$ for $R_1$ and $(6,3,1,0,0)$ for $R_2$. Subtract the common cutoff $3$ at ranks $2,3,4$. The missing vacuum has deficit factors $1,3$, and included weights two through four have factors $(1,2,3)$ and $(2,3,3)$, respectively. Hence $\delta_1^P\le\delta_2^P$ and $\delta_2^P\ge2h$. Equation (1) gives $\delta_2^\eta\ge0$. The singleton layer is majorized by its product counterpart by independently decomposing all its marginals into pure states and applying convexity. The top and bottom product $k$-sums are $3k+1$ and $k-1$, so $\delta_1^\eta\le2k+2$.

The singleton cross term vanishes. For the pair cross term set
$$
C=R_2(|\eta\rangle\langle0000|)
  =\sum_{|S|=2}\eta_S(|11\rangle\langle00|)_S\otimes I_{S^c}.
$$
Only weight-two amplitudes survive. The entries for distinct $S$ are disjoint since their row and column strings differ on exactly $S$. Each lifted unit has four nonzero entries of modulus one, giving $\|C\|_{\rm F}^2=4\sum_{|S|=2}|\eta_S|^2\le4$. Since $QC=C$, $|\operatorname{Tr}(EC)|\le2\|EQ\|_{\rm F}=2\sqrt h$. Put $z=\sqrt{f\delta_2^P}$. Linearity and the product deficit estimates give
$$
\delta_2\ge z^2-4\sqrt{f\epsilon h}\ge z^2-2\sqrt{2\epsilon}\,z,
\qquad
\delta_1\le z^2+(2k+2)\epsilon.
$$
The positive quadratic root is $\sqrt{2\epsilon}+\sqrt{2\epsilon+\delta_2}$. By (2), $z\le(\sqrt2+\sqrt3)\sqrt{\delta_2}$, including the case of zero deficit. Substitution gives $\delta_1\le c_k\delta_2$.

## Channel interval

At $0<p\le1$ put $x=2(1-p)/p$ and $M=(2/p)^4D_{p,2}^{\otimes4}(\rho)$. The scaled output is $\sum_j x^jR_j$, and all product layers share Hamming order. Put $\widetilde\rho=\Theta\rho\Theta^{-1}$. The prior spin-flip identity gives $R_3=I-R_1+R_2+R_4-\widetilde\rho$. Since these product prefixes avoid the flipped vacuum,
$$
K_k(M(P))-\operatorname{Tr}(E M(\rho))
=x(1+x)[x\delta_2-(x-1)\delta_1]+x^3(1+x)\delta_4+x^3\operatorname{Tr}(E\widetilde\rho).
\tag{3}
$$
The last two terms are nonnegative. For $1\le x\le c_k/(c_k-1)$, the bracket is nonnegative for every $E$. Thus the exact left endpoint for this certificate is $2(c_k-1)/(3c_k-2)$ at each respective rank. Using $c_k<2k+12$ gives $15/23,17/26,19/29$ as rational sufficient endpoints for ranks $2,3,4$. Round 4 supplies all ranks on $[2/3,4/3]$ and ranks $1,5,\ldots,16$ on the whole physical range. The common four-qubit interval therefore begins at the exact rank-four endpoint and includes $[19/29,4/3]$. [Prior spin-flip identity and pair theorem](https://github.com/Steve11ex/compatible-spin-alignment/blob/83ebc86e8da0b02e2aec902b83914976d8cd87f6/paper/main.tex#L130-L158) · [Round 4](CODEX_ROUND4.md)

At a finite $x$, (3) must be nonnegative for **every** rank-$k$ projection. Dividing by $x^3$, the term $(1+x)\delta_4$ diverges if $E$ is fixed and $\delta_4>0$. Only $\delta_4=0$ leaves a finite constraint in this fixed-projection limit. The finite-$x$ restriction to projections containing the input vector is withdrawn. For $x=2,k=2$, take $|00\rangle\otimes(\sqrt3|00\rangle+|11\rangle)/2$. The last two sites have a scaled branch block with diagonal $7,3$, off-diagonal $\sqrt3$, and complement eigenvalues $3,3$. The largest two output eigenvalues are $9(5+\sqrt7)$ and $27$. Every maximizing rank-two projection excludes the low branch eigenvector, which has nonzero overlap with the input. [Review 4](REVIEW_of_CODEX_ROUND4.md)

## Triple layer estimates

Write $W=R_3(\rho)$. The two-pair identity and equality of complementary purities give $\sum_{i<j}\operatorname{Tr}\rho_{ij}^2=2+A_1+\tau$. The diagonal terms of $\operatorname{Tr}W^2$ give $2\sum_i\operatorname{Tr}\rho_i^2$. Each cross term reduces to the purity $\operatorname{Tr}\rho_{ij}^2$ of the common pair, with factor two for ordered terms. The Rayleigh quotient on $\psi$ is $\sum_i\operatorname{Tr}\rho_i^2$ by the lifted marginal trace rule. Thus
$$
\operatorname{Tr}W^2=8+3A_1+2\tau,\qquad m=\lambda_{\max}(W)\ge 2+A_1/2.
$$
Keeping the leading contribution $m-1$ exactly and bounding the others by $(z-1)_+\le z^2/4$ gives
$$
\operatorname{Tr}(W-I)_+
\le \tfrac14[\operatorname{Tr}W^2-(m-2)^2]
\le 2+\tfrac14(3A_1+2\tau-A_1^2/4).
\tag{4}
$$
Thus $3A_1+2\tau-A_1^2/4\le4$ suffices. The prior manuscript applied a second-moment bound to give $A_1\le4/5$. Since $\tau\le1-A_1/4$, (4) includes $A_1\le5-\sqrt{17}$. The state $(5|0000\rangle+2\sum_{|S|=2}|S\rangle)/7$ has $A_1=2500/2401$ and $\tau=576/2401$ and satisfies (4) with right side below three. Its largest squared Schmidt coefficient is at least $25/49$ on every two-pair split. [Prior moment bound](https://github.com/Steve11ex/compatible-spin-alignment/blob/83ebc86e8da0b02e2aec902b83914976d8cd87f6/paper/main.tex#L183-L196)

For the second bound, let $\psi=\sum_i c_i|e_i f_i\rangle$ on a two-pair split, with orthonormal bases fixed by the respective pair spin-flip antiunitaries. In these bases the antiunitaries are coefficient conjugation. The prior pair reduction identity gives $W=2\rho+Z_A+Z_B$, with $Z_A=I_A\otimes\rho_B-\rho^{T_A}$ and $Z_B=\rho_A\otimes I_B-\rho^{T_B}$. Their sum is zero on the diagonal span. On $\operatorname{span}(|e_i f_j\rangle,|e_j f_i\rangle)$ its diagonal is $|c_i|^2+|c_j|^2$ on both entries and the off-diagonal is $-2\operatorname{Re}(c_i\bar c_j)$. The smaller eigenvalue is at most one, and the larger one is at most $(|c_i|+|c_j|)^2$. [Prior reduction blocks](https://github.com/Steve11ex/compatible-spin-alignment/blob/83ebc86e8da0b02e2aec902b83914976d8cd87f6/paper/main.tex#L292-L311)

Make a graph from the blocks with eigenvalues above one. Its unsigned incidence matrix $B$ has one row per edge. Write $m_0$ for the edge count and $v_i=|c_i|$. The block excess is at most $\|Bv\|^2-m_0$. The diagonal of $BB^{\mathsf T}$ is two and each off-diagonal entry is at most one, so the maximum row sum is at most $m_0+1$, giving excess at most one since $\|v\|=1$. An empty graph contributes zero, and the diagonal span contributes one from $2\rho$. This proves $\operatorname{Tr}(W-I)_+\le2$, with equality at $c_1=c_2=1/\sqrt2$, $c_3=c_4=0$. Its spectrum is $2^{[2]},(1/2)^{[8]},0^{[6]}$. Each state in the paired form has all one-site marginals $I/2$, since each pair basis projector is invariant under spin flip. By Lewis's Theorem 16, all pure states with these marginals admit the form up to local unitaries, with rephased basis vectors fixed by spin flip. The sharp upper bound extends by convexity to their convex hull. The prior $A_1\le4/5$ criterion already yielded ordinary majorization for this class. [Lewis, Appendix B](https://arxiv.org/html/2611.05757v2#A2) · [Review 5](REVIEW_of_CODEX_ROUND5.md)

The product prefixes of $W$ are $\min(k+3,8)$. Positivity, the trace of eight and the threshold bound $\operatorname{Tr}(W-I)_+\le3$ prove all its prefixes. Combining the common-order layers and applying the qubit reflection gives the full physical interval for the retained pure-state families and their convex hulls. The two conditions considered here are invariant under the global spin flip.

## Checks and open cases

[The Round 5 script](../scripts/check_round5.py) checks each of the two purity identities on 26 states, 156 rational projected endpoint comparisons, and all 64 simple graphs on four vertices. Separate floating-point calculations check 7,169 states and 1,025 paired-basis spectra. These are finite checks. The stronger bound $K_k(R_2-R_1)\le2$ at ranks $2,3,4$ is equivalent to $\delta_1\le\delta_2$ for every such projection. It would make (3) nonnegative for every $x\ge1$. The alternating search returned floating-point maxima $2,1.999999999831,1.99999999924$. The inequality, the remaining lower-noise ranks, and the unrestricted triple-layer comparison are open in this record.
