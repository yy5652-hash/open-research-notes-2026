# Exact output majorization for depolarizing channels in finite parameter ranges

Yi Yu (New York University)

## Abstract

We study when the output of a pure product input majorizes every output of a tensor power of the quantum depolarizing channel.  
An explicit two-sided interval about complete depolarization works for every finite local dimension and blocklength.  
For four qubits, a comparison of one- and two-body spectral deficits proves the bound at every rank for $19/29\le p\le4/3$, with a slightly smaller exact endpoint.  
We obtain selected five- and six-qubit rank bounds and an exact block comparison for locally orthogonal branches.  
The block argument covers the full physical parameter range for two uses in any local dimension.  
We also give restricted-state bounds for the sum of the embedded three-body marginals of a four-qubit state.  
The three-qubit channel theorem is reproduced from prior work. The unrestricted conjecture remains open in the sources examined.

## Problem

Let $d\ge2$ and $n\ge1$ be integers. For $0\le p\le d^2/(d^2-1)$, let
$$
D_{p,d}(X)=(1-p)X+\frac{p}{d}\operatorname{Tr}(X)I_d.
$$
The parameter $p=1$ gives complete depolarization, and $r=1-p$ is the retention coefficient. For each density matrix $\rho$ on $(\mathbb C^d)^{\otimes n}$, the conjecture of Song, Wang, Tomamichel and Fang is
$$
D_{p,d}^{\otimes n}(\rho)\prec D_{p,d}^{\otimes n}(P),\qquad
P=|0^n\rangle\langle0^n|.
$$
Here $A\prec B$ means $K_k(A)\le K_k(B)$ for every $1\le k\le d^n$ with equality at full rank, where $K_k$ sums the $k$ largest eigenvalues with multiplicity. The one-site product spectrum has one entry $1-p+p/d$ and $d-1$ entries $p/d$. Their order reverses above $p=1$. Local unitary covariance makes the reference spectrum independent of the chosen pure product. This is the full CPTP range and the full set of inequalities in equations (1)–(2) of the original source. [Song et al., arXiv:2609.37240v2, §1][song]

## Prior work and reproductions

- **Two uses and general spectral bounds.** Fujiwara and Hashizumé proved the two-use product majorization result for nonnegative retention. Datta and Ruskai describe the scope of that argument and discuss King's maximal output Schatten norm results. The fixed *Compatible-marginal spin alignment* manuscript already proves the nonnegative-retention two-use comparison for different dimensions and retentions and an arbitrary finite noiseless reference, with a pure product reference across all three factors. King proves maximal output Schatten norm multiplicativity. Song et al. prove shifted log-determinant ordering, approximate majorization, and a third-order coding formula. AIM entry 1040 is a partial-status record and discusses the approximate and log-determinant results using v1 of the original paper. [Fujiwara–Hashizumé][fujiwara] · [Datta–Ruskai][datta] · [King][king] · [Two-use manuscript theorem][twouse] · [Song et al.][song] · [AIM 1040][aim]
- **Three qubits.** Song and Chen's Proposition 3 proves majorization of the weighted compatible pair layer at maximally mixed background. It implies the nonnegative-retention channel comparison by summing the constant, singleton, pair and full layers in their common product order. The qubit reflection below then gives the entire physical interval. Haoran Wang's Zenodo manuscript and the fixed GitHub manuscript independently prove stronger three-qubit theorems for arbitrary nonnegative subset weights and qubit backgrounds. The GitHub manuscript also states the replacement-channel corollary with possibly different nonnegative retentions. Alhejji and Knill formulated the strong spin-alignment problem for independently chosen subsystem states. Song and Chen's counterexample in that setting uses incompatible marginals. Channel marginals always come from a single input. The prior compatible-marginal work also uses Alhejji's two-summand tensor inequality. [Song–Chen, Proposition 3][songchen] · [Wang][wang] · [GitHub manuscript and channel corollary][three] · [Alhejji–Knill][ak] · [Alhejji][alhejji]
- **Rounds 1 and 2 reproduce the three-qubit channel theorem by a different route.** They compare the trace of the positive part at the two interior eigenvalues of the product spectrum. At $p=1/2$, the product eigenvalues in units of $1/64$ are $27,9,9,9,3,3,3,1$. The thresholds $3/64$ and $9/64$ have positive-part traces at most $42/64$ and $18/64$, respectively. Convexity between the product knots and the endpoint spectral bounds give all ranks. Round 1 uses the Acín normal form for the numerical search and the one-qubit marginal polygon inequalities of Higuchi, Sudbery and Szulc in the certificate. Round 2 extends the upper-knot estimate to $0<p<1/2$ using a direct rank-one domination bound with scalar constant $7/16$. Priority for this alternative certificate is undetermined. The Round 2 claim of novelty for the theorem is withdrawn. The Round 1 scalar obstruction at $r=3/4$ concerns a relaxed inequality and supplies no counterexample to output majorization. [Round 1](public_sources/CODEX_ROUND1.md) · [Review 1](public_sources/REVIEW_of_CODEX_ROUND1.md) · [Round 2](public_sources/CODEX_ROUND2.md) · [Review 2](public_sources/REVIEW_of_CODEX_ROUND2.md) · [Exact Round 1 check](scripts/verify_exact.py) · [Acín sweep](scripts/search_canonical.py) · [Round 2 check](scripts/check_round2.py) · [Acín et al.][acin] · [Higuchi–Sudbery–Szulc][hss]
- **Four-qubit layers.** The fixed GitHub manuscript already proves the uniform pair-layer theorem, including arbitrary qubit background. It gives the four-site spin-flip identity, the reduction of the symmetric problem to a triple-layer threshold, and the triple-layer bounds for biseparable states and for pure states with $\sum_i\|\boldsymbol r_i\|^2\le4/5$. This reduction uses the maximally mixed background. Its appendix already contains the reduction-map identity and two-dimensional Schmidt blocks used below. Zhang's note states a uniform-weight four-site result and gives a clipped complementary-pair estimate. The support of the measure and the step from that estimate to the unrestricted triple-layer operator inequality are unspecified in the note. [Four-qubit manuscript results][four] · [Reduction and Schmidt blocks][blocks] · [Zhang][zhang]
- **Other compatible input classes and purity identities.** Wang also gives a simultaneous marginal-replacement criterion using positivity of iterated local reduction operators, with fully PPT inputs as a consequence, and proves flat-background alignment for convex mixtures of locally rotated pure stabilizer states in prime local dimension. Gour and Wallach's Theorem 6 and Lewis's Lemma 2 already give the four-qubit identity between the purities of the three two-pair splits and the four-tangle. Lewis's Appendix B, Theorem 16, gives the paired magic-basis form up to local unitaries for pure states with every one-site marginal maximally mixed. We use these identities and normal forms as prior results. [Wang's archived TeX][wangtex] · [Gour–Wallach][gw] · [Lewis][lewis] · [Reviews 3](public_sources/REVIEW_of_CODEX_ROUND3.md) · [4](public_sources/REVIEW_of_CODEX_ROUND4.md) · [5](public_sources/REVIEW_of_CODEX_ROUND5.md)

The results below are the additions supported by the research record and its AI reviews. The literature search was bounded. Priority for these additions remains provisional.

## Notation and common reductions

For a state $\rho$, write $R_j(\rho)=\sum_{|S|=j}\rho_S\otimes I_{S^c}$, placing each marginal on its original sites and taking $R_0=I$. For $p>0$ put $x=d(1-p)/p$. The scaled output $M(\rho)=(d/p)^nD_{p,d}^{\otimes n}(\rho)$ is $\sum_{j=0}^n x^j R_j(\rho)$. On product strings of Hamming weight $w$, $R_j(P)$ has value $\binom{n-w}{j}$, with a common decreasing order in $w$. The Ky Fan variational formula maximizes $\operatorname{Tr}(EA)$ over rank-$k$ orthogonal projections $E$. It yields convexity, subadditivity and operator monotonicity of each $K_k$. The singleton layer is majorized by its product counterpart because one can independently decompose all one-site marginals into pure states and every resulting tuple is locally unitarily equivalent to the reference tuple.

For qubits let $L(B)=\sigma_y B^{\mathsf T}\sigma_y=(\operatorname{Tr}B)I-B$. Then $D_{2-p,2}L=D_{p,2}$, and $L^{\otimes n}$ is a full transpose followed by unitary conjugation. It preserves density matrices and takes a product projector to a product projector. This reflects positive-retention bounds to negative retention. At $p=0$ the product reference has rank one. Rank one for $p\le1$ also follows directly in every dimension and blocklength since every marginal has norm at most one and the product vacuum maximizes all layers at once.

## 1. An explicit interval about complete depolarization

For $n,d\ge2$, let $t_*$ be the unique root in $(0,1)$ of
$$
C_{n,d}(t)=\sum_{j=2}^n\binom nj(d^j-1)t^{j-1}=(1-t)^{n-1}.
$$
The conjectured majorization holds for every input and rank whenever $|x|\le t_*$, equivalently $d/(d+t_*)\le p\le d/(d-t_*)$. The left polynomial increases and the right side decreases on $[0,1]$. The inequality implies $t_*\le d^{-2}$, so the interval is physical. For $n=1$, all pure outputs are isospectral and convexity gives every input. For $n=4,d=2$, $t=1/23$ satisfies the criterion and gives $[46/47,46/45]$.

**Proof sketch.** At $x=0$ the output is constant. Otherwise subtract the identity from $M$ and divide by $x$ on the space of states. For negative $x$, all-rank comparison survives this normalization because the traces agree and $K_k(-A)=K_{d^n-k}(A)-\operatorname{Tr}A$. Choose a product basis diagonalizing the one-site marginals. For an input basis string $u$, write $l_u(z)$ for the number of matches with output string $z$. Its normalized output is diagonal with score $f_x(l)=((1+x)^l-1)/x$. For a fixed test projection, let $\Delta$ be the input-diagonal-weighted deficit in the linear match score. It is a sum of missed weights above the cutoff shell and included weights below it, each multiplied by its integer gap from the shell. The adjacent gaps of $f_x$ are at least $g=(1-|x|)^{n-1}$, giving diagonal deficit at least $g\Delta$.

For a pair of input strings at distance $h$, an off-diagonal contribution has coefficient $x^{h-1}(1+x)^c$, where $c$ counts matches on the common coordinates. At $h=1$ one can subtract $1$ from the coefficient because the marginal off-diagonal sum vanishes for each fixed output pair. The absolute coefficients are bounded by $a_1=(1+t)^{n-1}-1$ and $a_h=t^{h-1}(1+t)^{n-h}$ for $h\ge2$, with $t=|x|$. On the high side use the two-by-two positivity inequalities for $I-E$ and $\rho$, and on the low side use $E$ and $\rho$. The matched counts are $c+h$ and the crossed counts are $c$, so the relevant gaps are at least one. For a fixed input pair, each side charges distinct deficit entries as the common output coordinates vary. Thus the full absolute off-diagonal trace is at most $\Delta\sum_h\binom nh(d-1)^h a_h=C_{n,d}(t)\Delta$. The stated condition makes the diagonal deficit dominate, uniformly in the projection. [Round 3 proof](public_sources/CODEX_ROUND3.md#exact-interval-in-every-finite-dimension-and-blocklength) · [Check](scripts/check_round3.py)

## 2. Four-qubit and selected larger-block channel bounds

For four qubits, the comparison holds at every rank and for every state on $[p_4^*,4/3]$, and in particular on $[19/29,4/3]$. Ranks $1,5,\ldots,16$ hold on the full physical interval. For ranks $k=2,3,4$ the exact individual left endpoints are
$$
c_k=2k+7+2\sqrt6,\qquad
p_k^*=\frac{2(c_k-1)}{3c_k-2}.
$$
They are approximately $0.6520778,0.6537710,0.6551120$, respectively. Replacing $c_k$ by $2k+12$ gives the rational endpoints $15/23,17/26,19/29$. All ranks also hold at $p=0$.

**Spin-flip elimination.** On qubits let $F_4=\sum_{|T|=4}L^{\otimes4}(\rho_T)\otimes I_{T^c}\succeq0$. Tensor expansion gives
$$
F_4=\binom n4 I-\binom{n-1}3R_1+\binom{n-2}2R_2-(n-3)R_3+R_4.
$$
The four-site identity is prior work. In the actual scaled channel output, adding $sF_4$ with $s=x^3/(n-3)$ eliminates $R_3$. The coefficients on $R_1,R_2,R_4$ become $x-s\binom{n-1}{3}$, $x^2+s\binom{n-2}{2}$ and $x^4+s$. The constant and all surviving coefficients are nonnegative for $0\le x\le\sqrt{6/((n-1)(n-2))}$. The product correction $F_4(P)$ has value $\binom w4$, so its trace vanishes on product prefixes through weight three. At $n=4$ those prefixes cover ranks $1$ through $15$. The singleton, pair and full-layer comparisons now prove those ranks by subadditivity, and the last rank follows by trace. This gives $[2/3,4/3]$ after reflection. At ranks $k\ge5$, the reference prefixes of the third and fourth layers already contain their full trace. The original expansion then gives these ranks for every $p\le1$, followed by reflection. [Round 4 proof](public_sources/CODEX_ROUND4.md#four-qubit-theorem-and-larger-qubit-blocks) · [Check](scripts/check_round4.py)

**Extending below $2/3$.** For a fixed rank-$k$ projection $E$, let $\delta_j=K_k(R_j(P))-\operatorname{Tr}(ER_j(\rho))$ and $\widetilde\rho=L^{\otimes4}(\rho)$. For $k=2,3,4$ the same identity gives the exact output deficit
$$
K_k(M(P))-\operatorname{Tr}(EM(\rho))
=x(1+x)\big[x\delta_2-(x-1)\delta_1\big]
+x^3(1+x)\delta_4+x^3\operatorname{Tr}(E\widetilde\rho).
$$
The last two terms are nonnegative. The bound $\delta_1\le c_k\delta_2$ holds for every $E$ and every state. To see it, reduce to pure states by affinity in the input at fixed $E$. If $a_A$ is the largest squared Schmidt coefficient on a two-pair split, the corresponding pair sum has leading eigenvalue $2a_A$ and every other eigenvalue at most one. Since the product prefix is $3k+3$, summing the three complementary-pair comparisons gives $\delta_2\ge2\sum_A(1-a_A)\ge\sum_A(1-\operatorname{Tr}\rho_A^2)$. Let $r_i$ be the one-qubit Bloch lengths, $A_1=\sum_i r_i^2$, and $\tau=|\langle\psi|\sigma_y^{\otimes4}\overline\psi\rangle|^2$. The prior purity identity makes the last sum $(4-A_1-\tau)/2$. Trace-distance contraction gives $\tau\le1-t^2$ for $t=\max_i r_i$. If $\delta_2<1$, then $s_0=A_1-t^2>1$, so $\sum_i r_i(1-r_i)\ge(1-t)(t+s_0)\ge\tau$. A union bound on the local maximizing eigenprojections gives the best-product infidelity $\epsilon\le\sum_i(1-r_i)/2\le\delta_2$. If $\delta_2\ge1$, $\epsilon\le\delta_2$ holds directly.

In a best-product basis write $\psi=\sqrt f\,|0000\rangle+\sqrt\epsilon\,\eta$ with $f=1-\epsilon$. Stationarity eliminates every single excitation in the unit vector $\eta$. If $h$ is the trace of $E$ on the weight-at-least-two subspace, the product deficits satisfy $\delta_1^P\le\delta_2^P$ and $\delta_2^P\ge2h$. The singleton cross term vanishes. The pair cross operator contains only weight-two amplitudes and has Frobenius norm at most two, so its tested trace has modulus at most $2\sqrt h$. The singleton deficit of the remainder is at most $2k+2$, by the top and bottom singleton product prefixes. With $z=\sqrt{f\delta_2^P}$, this gives $\delta_1\le z^2+(2k+2)\epsilon$ and $\delta_2\ge z^2-2\sqrt{2\epsilon}\,z$. Solving the quadratic and using $\epsilon\le\delta_2$ gives $z\le(\sqrt2+\sqrt3)\sqrt{\delta_2}$, including zero deficit. Thus $\delta_1\le c_k\delta_2$. The bracket in the output deficit is nonnegative up to $x=c_k/(c_k-1)$, giving $p_k^*$. The inequality applies to **all** rank-$k$ projections at each finite $x$. In the $x\to\infty$ limit, for a fixed projection the term $(1+x)\delta_4$ in the deficit divided by $x^3$ diverges if $\delta_4>0$. Only fixed projections with $\delta_4=0$ leave a finite limiting constraint. The finite-$x$ restriction to projections containing the input vector is withdrawn. Review 4 gives a rank-two example whose maximizing projections omit part of the input vector. [Round 5 proof](public_sources/CODEX_ROUND5.md#singleton-and-pair-deficits) · [Review 4](public_sources/REVIEW_of_CODEX_ROUND4.md) · [Review 5](public_sources/REVIEW_of_CODEX_ROUND5.md) · [Check](scripts/check_round5.py)

**Five and six qubits.** Set $p_n=2/(2+\sqrt{6/((n-1)(n-2))})$. At $n=5$, rank $6$ holds on $[p_5,2-p_5]$ and rank $16$ on the full physical interval. At $n=6$, rank $22$ holds on $[p_6,2-p_6]$ and rank $42$ on the full physical interval. For ranks $6$ and $22$, the spin-flip elimination works because the product prefix covers the support of layers of order at least four and avoids weight four and above. The required pair prefixes are obtained by grouping pairs. On five sites each pair belongs to three four-subsets. Their lifted pair-layer prefixes are $24$ and $42$, so summing and dividing by three gives the exact reference bounds $40$ and $70$. On six sites each pair belongs to three of the fifteen perfect matchings. On one matching, independent pure decompositions reduce the prefix comparison to three commuting pair projections, with rank-$22$ prefix $33$. This gives the product value $165$. At rank $42$, group instead into the ten partitions into two triples. Each pair occurs four times. The pair-layer spectra on the two triples are majorized by Song–Chen's references. Tensoring their doubly stochastic maps gives the bound for the Kronecker sum, whose reference rank-$42$ prefix is $90$, yielding $225$. At ranks $16$ and $42$, the reference already attains the full trace of every layer of order at least three, so use the unmodified channel expansion for $p\le1$ and then reflect. [Round 4 proof](public_sources/CODEX_ROUND4.md#exact-prefixes-on-five-and-six-qubits) · [Check](scripts/check_round4.py)

## 3. Orthogonal branches and two uses

For $d,n\ge2$, the comparison holds on the full physical interval for every locally orthogonal branch vector $\psi=\sum_{a=1}^{m}v_a|a\rangle^{\otimes n}$, $m\le d$, and for convex mixtures of local-unitary images of these vectors. For two uses the Schmidt decomposition gives this form for every pure input, and convexity covers every mixed input. The part at nonnegative retention for two uses is a reproduction. For qubits the negative part already follows by reflection. The negative-retention block argument for general branch states and its $d\ge3$ two-use consequence are the additions, with priority provisional. At nonnegative retention the branch-state result also follows by replacing the input by its incoherent branch mixture in every proper marginal and using the rank-one bound on the full layer.

**Proof.** For $p>0$, use $x=d(1-p)/p\in[-1/d,\infty$). The scaled output on the branch span is $I+\Delta$, where
$$
\Delta=(c-h)\Lambda+hvv^\dagger,\qquad
c=(1+x)^n-1,\quad h=x^n,\quad\Lambda=\operatorname{diag}(|v_a|^2).
$$
Distinct branches differ on every site. Their off-diagonal elements therefore have the factor $h$ and vanish off this block. For $x\ge0$, $c\ge h\ge0$ gives $\Delta\succeq0$. For $x=-t<0$, $a_0=-c\ge t\ge t^n$. Odd $n$ gives $-\Delta=(a_0-t^n)\Lambda+t^nvv^\dagger\succeq0$. For even $n$, $vv^\dagger\preceq m\Lambda$ and $(m-1)t^{n-1}\le(d-1)/d$ give $-\Delta\succeq0$. In either sign, the semidefinite sign and $\operatorname{Tr}\Delta=c$ give majorization by the product-branch spectrum $(1+c,1,\ldots,1)$. On the complementary block the output is a convex combination of product-branch blocks with equal spectra. Each prefix of the direct sum is the maximum over allocations of its rank to the two blocks, so the comparisons combine. [Round 4 proof](public_sources/CODEX_ROUND4.md#orthogonal-branches-and-two-uses-at-negative-retention) · [Check](scripts/check_round4.py)

## 4. Bounds on the embedded marginals omitting one qubit

Let $W_n=R_{n-1}(\rho)$. Its product spectrum is $n,1^{[n]},0^{[2^n-n-1]}$, where brackets denote multiplicity. The trace is $2n$, so $\operatorname{Tr}(W_n-I)_+\le n-1$ suffices for all ranks, using $K_k(W_n)\le\min(k+n-1,2n)$. Here $B_+$ denotes the positive part of a Hermitian matrix. At $n=4$, pairing the triple-layer comparison with the known other layers yields the channel result on the full physical interval for the classes below. Use local-unitary covariance, qubit reflection, and convexity to include their local-unitary images and mixtures. For $n=2,3$, ordinary majorization of $W_n$ already follows from the singleton and Song–Chen pair comparisons, respectively. The quantitative estimates and the general-blocklength arguments are the contributions here.

- **Near pure products, any qubit blocklength.** Let $e=\sqrt{1-\max_{\phi\text{ product}}|\langle\phi|\psi\rangle|^2}$. For each $n\ge2$, uniformly in the direction of approach,
  $$
  \operatorname{Tr}(W_n-I)_+\le n-1-\frac{4e^2}{n(n-1)}+O(e^3).
  $$
  Thus the inequality is strict when $0<e<e_n$ for some $e_n>0$. All pure product states have equality. At a maximizing product, stationarity eliminates single excitations. The vacuum, singleton and higher-weight sectors start at eigenvalues $n,1,0$. An off-diagonal unitary rotation removes first-order couplings, followed by a second-order rotation using the same fixed spectral gaps. If $q_w$ is the normalized remainder's weight-$w$ mass, the vacuum loss at second order is $\sum_w(2w-w^2/n)q_w$. The singleton positive part at second order is at most $4(1-1/(n-1))q_2+\sum_{w=3}^{n-1}wq_w$. This uses the excitation incidence Gram matrix $Q_w$, of trace $wq_w$, and $Q_2\preceq(n-1)\operatorname{diag}Q_2$ by columnwise Cauchy–Schwarz. The difference is at least $4/[n(n-1)]$. The higher-weight sector stays below the threshold and the rotation remainder is uniform on the unit sphere for fixed $n$. [Round 3 proof](public_sources/CODEX_ROUND3.md#a-strict-neighborhood-of-products-for-every-qubit-blocklength) · [Review 3](public_sources/REVIEW_of_CODEX_ROUND3.md) · [Check](scripts/check_round3.py)
- **Single excitations, any qubit blocklength.** For $\psi=\sum_i v_i|i\rangle$, where $|i\rangle$ has a single excitation at $i$, write $D=\operatorname{diag}(|v_i|^2)$, $s=\max_i|v_i|^2$. The vacuum contributes zero above threshold. The two remaining blocks can be tested using $A=(n-2)vv^\dagger+2D-I$ and $B=vv^\dagger-2D$, the second obtained from the weight-two incidence Gram matrix. Each is nonpositive on $v^\perp$. For $A$, one uses $z^\dagger Dz\le1/2$ for unit $z\perp v$, including $s>1/2$ where it is at most $2s(1-s)$. The respective largest eigenvalues are at most $n-3+2s$ and $2(1-s)$. For the latter, weighted Cauchy–Schwarz uses $\sum_i |v_i|^2/[2(1-s)+2|v_i|^2]\le1$ for $s<1$, while $s=1$ is immediate. Their positive parts sum to at most $n-1$. [Round 3 proof](public_sources/CODEX_ROUND3.md#single-excitation-states) · [Check](scripts/check_round3.py)
- **A Schmidt condition on four qubits.** On a two-pair split $A|B$, the prior reduction identity writes $W_4=2\rho+Z_A+Z_B$, where $Z_A=I_A\otimes\rho_B-U_A\rho^{T_A}U_A^\dagger$ and $U_A=\sigma_y\otimes\sigma_y$, with $Z_B$ defined by exchanging the sides. In the previous Schmidt blocks, the six nontrivial spectral entries on each side are the pair sums $\lambda_i+\lambda_j$ of the squared Schmidt coefficients, with the remaining entries zero. The addition here compares both spectra at threshold $1/2$. If $a=\max_i\lambda_i\le1/2$ on some split, then $2\sum_{i<j}(\lambda_i+\lambda_j-1/2)_+\le1$. Indeed for $a\ge b\ge c\ge e$ the sum with the outer factor two is $4a-1$ if $a+e\ge1/2$, and $1-4e$ otherwise. Subadditivity gives $\operatorname{Tr}(Z_A+Z_B-I)_+\le1$. Adding $2\rho$ increases this trace by at most two. [Round 3 proof](public_sources/CODEX_ROUND3.md#a-schmidt-spectrum-condition) · [Check](scripts/check_round3.py)
- **An improved moment criterion on four qubits.** With $A_1,\tau$ as above, $\operatorname{Tr}W_4^2=8+3A_1+2\tau$. The diagonal terms contribute $2\sum_i\operatorname{Tr}\rho_i^2$ and the cross terms $2\sum_{i<j}\operatorname{Tr}\rho_{ij}^2$, which gives the formula by the prior purity identity. The Rayleigh quotient on the input gives $m=\lambda_{\max}(W_4)\ge2+A_1/2$. Keep $m-1$ exactly and apply $(z-1)_+\le z^2/4$ to the other eigenvalues. This subtracts $(m-2)^2/4$ from the moment bound, giving
  $$
  \operatorname{Tr}(W_4-I)_+\le2+\tfrac14(3A_1+2\tau-A_1^2/4).
  $$
  Thus $3A_1+2\tau-A_1^2/4\le4$ suffices. Since $\tau\le1-A_1/4$, this includes all $A_1\le5-\sqrt{17}$, improving the prior $4/5$ threshold. The normalized state with vacuum amplitude $5/7$ and each of the six weight-two amplitudes $2/7$ has $A_1=2500/2401$ and $\tau=576/2401$. It satisfies the new condition despite exceeding $4/5$ and having largest squared Schmidt coefficient at least $25/49>1/2$ on each two-pair split. [Round 5 proof](public_sources/CODEX_ROUND5.md#triple-layer-estimates) · [Check](scripts/check_round5.py)
- **A sharp positive-part bound for maximally mixed one-site marginals.** In the paired magic-basis form from Lewis, choose the pair bases fixed by their spin-flip antiunitaries, so they act by coefficient conjugation. Write $\psi=\sum_i c_i|e_i f_i\rangle$. The prior pair reduction identity gives $W_4=2\rho+Z_A+Z_B$. On the diagonal span $Z_A+Z_B$ vanishes. Each off-diagonal pair of basis strings forms a two-dimensional block with diagonal $|c_i|^2+|c_j|^2$ and off-diagonal $-2\operatorname{Re}(c_i\bar c_j)$. Only the larger eigenvalue can exceed one, and it is at most $(|c_i|+|c_j|)^2$. Form a simple graph with one edge for each block exceeding one. For its unsigned incidence matrix $B$, $m_0$ edges, and $v_i=|c_i|$, the excess is at most $\|Bv\|^2-m_0\le1$ because $BB^{\mathsf T}$ has diagonal two and off-diagonal entries at most one. The empty graph has zero excess. The diagonal span contributes one, so $\operatorname{Tr}(W_4-I)_+\le2$. Equality holds when $c_1=c_2=1/\sqrt2$ and the other coefficients vanish, giving spectrum $2^{[2]},(1/2)^{[8]},0^{[6]}$. Every pure state with maximally mixed one-site marginals has this form up to local unitaries, and the bound extends to their convex hull. Prior work already gave ordinary triple-layer majorization for this class. [Round 5 proof](public_sources/CODEX_ROUND5.md#triple-layer-estimates) · [Review 5](public_sources/REVIEW_of_CODEX_ROUND5.md) · [Lewis][lewis] · [Check](scripts/check_round5.py)

## Open problems

- The unrestricted four-qubit triple-layer inequality $\operatorname{Tr}(W_4-I)_+\le3$ remains unresolved here. It would give all missing four-qubit channel bounds. A separate sufficient route for the channel is $K_k(R_2-R_1)\le2$ for $k=2,3,4$. This is equivalent to $\delta_1\le\delta_2$ for all rank-$k$ tests and would give the channel bound at all $x\ge1$. The finite alternating search in Round 5 gives floating-point evidence only.
- For unrestricted four-qubit inputs, the ranks $2,3,4$ remain open here for $0<p<p_k^*$ at their respective ranks. For larger blocks and higher dimensions the general claim outside the stated cases remains unresolved in this note.

## Reproduction

From the directory containing this note, use Python 3.12 with NumPy installed. NumPy 2.5.5 was used for the recorded floating-point runs. Keep assertions enabled. The scripts require no input data or network access.

```sh
python -B scripts/verify_exact.py
python -B scripts/search_canonical.py
python -B scripts/check_round2.py
python -B scripts/check_round3.py
python -B scripts/check_round4.py
python -B scripts/check_round5.py
```

The first script checks exact matrix-unit identities, polynomial identities and calibration spectra. The Acín sweep is floating point only. Round 2 checks rational probability vectors and a separate floating-point channel implementation. Round 3 checks 50 exact rational signed-rank examples and numerical examples of the auxiliary estimates. Round 4 uses exact checked Pauli coefficients and rational spectral brackets for selected integer-matrix samples. Round 5 checks each of two purity identities on 26 states, 156 rational projected comparisons and 64 graph incidence cases, together with floating-point tests and an alternating search. The rational projected tests check specified projections. The sampled spectral comparisons maximize over projections numerically. The accompanying model reviews contain independent sample checks and scope corrections. Universal conclusions come from the analytic arguments.

## AI use

This work was produced and checked with AI tools, including OpenAI Codex models gpt-6.2-astra and gpt-6.2-sol and Anthropic Claude. The separate Astra checks attempted in Rounds 3 and 5 did not initialize. The accompanying referee reports are AI-generated. This note and its proofs have not been reviewed by a human expert.

## References

- Z. Song, X. Wang, M. Tomamichel and K. Fang, *Approximate majorization and high-order capacity of quantum depolarizing channels*, arXiv:2609.37240v2 (2026). [Preprint][song]
- A. Fujiwara and T. Hashizumé, *Additivity of the capacity of depolarizing channels*, Physics Letters A **299**, 469–475 (2002). [DOI][fujiwara]
- C. King, *The capacity of the quantum depolarizing channel*, IEEE Transactions on Information Theory **49**, 221–229 (2003). [Preprint][king]
- N. Datta and M. B. Ruskai, *Maximal output purity and capacity for asymmetric unital qudit channels*, arXiv:quant-ph/0505048. [Preprint][datta]
- M. A. Alhejji and E. Knill, *Towards a resolution of the spin alignment problem*, Communications in Mathematical Physics **405**, 119 (2024). [Preprint][ak]
- M. A. Alhejji, *Refining Ky Fan's majorization relation with linear programming*, Annales Henri Poincaré **27**, 909–932 (2026), Theorem 1.3. [DOI][alhejji]
- Z. Song and L. Chen, *A counterexample to the strong spin alignment conjecture*, arXiv:2603.25410v1 (2026), §III. [Preprint][songchen]
- H. Wang, *Compatible-Marginal Spin Alignment for Three Qubits*, Zenodo, DOI 10.5281/zenodo.23253915 (2026). [Record][wang] · [Source][wangtex]
- *Compatible-marginal spin alignment on three qubits and the uniform pair layer on four qubits*, author field blank in the GitHub manuscript, `Steve11ex/compatible-spin-alignment`, commit `83ebc86e8da0b02e2aec902b83914976d8cd87f6` (2026). [Manuscript][github] · [Three-qubit Lean statement][lean]
- Y. Zhang, *Song–Chen Conjecture 2 at $n=4$: a proof for uniform weights* (2026). [Manuscript][zhang]
- G. Gour and N. R. Wallach, *All maximally entangled four-qubit states*, arXiv:1006.0036, Theorem 6. [Preprint][gw]
- A. Lewis, *The most entangled states of four and seven qubits*, arXiv:2611.05757v2 (2026), Lemma 2 and Appendix B, Theorem 16. [Preprint][lewis]
- A. Acín et al., *Generalized Schmidt decomposition and classification of three-quantum-bit states*, arXiv:quant-ph/0003050. [Preprint][acin]
- A. Higuchi, A. Sudbery and J. Szulc, *One-qubit reduced states of a pure many-qubit state: Polygon inequalities*, arXiv:quant-ph/0209085. [Preprint][hss]
- AIM problem 1040, *Exact majorization of depolarizing-channel outputs*. [Catalog entry][aim]

[song]: https://arxiv.org/html/2609.37240v2#S1
[fujiwara]: https://doi.org/10.1016/S0375-9601(02)00735-1
[king]: https://arxiv.org/abs/quant-ph/0204172
[datta]: https://arxiv.org/abs/quant-ph/0505048
[ak]: https://arxiv.org/abs/2307.06894
[alhejji]: https://doi.org/10.1007/s00023-025-01592-w
[songchen]: https://arxiv.org/html/2603.25410v1#S3
[wang]: https://doi.org/10.5281/zenodo.23253915
[wangtex]: https://zenodo.org/api/records/23253915/files/compatible_marginal_spin_alignment.tex/content
[github]: https://github.com/Steve11ex/compatible-spin-alignment/blob/83ebc86e8da0b02e2aec902b83914976d8cd87f6/paper/main.tex
[three]: https://github.com/Steve11ex/compatible-spin-alignment/blob/83ebc86e8da0b02e2aec902b83914976d8cd87f6/paper/main.tex#L123-L128
[four]: https://github.com/Steve11ex/compatible-spin-alignment/blob/83ebc86e8da0b02e2aec902b83914976d8cd87f6/paper/main.tex#L130-L196
[blocks]: https://github.com/Steve11ex/compatible-spin-alignment/blob/83ebc86e8da0b02e2aec902b83914976d8cd87f6/paper/main.tex#L292-L311
[twouse]: https://github.com/Steve11ex/compatible-spin-alignment/blob/83ebc86e8da0b02e2aec902b83914976d8cd87f6/paper/main.tex#L322-L338
[lean]: https://github.com/Steve11ex/compatible-spin-alignment/blob/83ebc86e8da0b02e2aec902b83914976d8cd87f6/lean/ThreeQubitMajorization/PaperStatements.lean#L159-L168
[aim]: https://raw.githubusercontent.com/MColbrook/AIM/main/problems/1040-exact-majorization-of-depolarizing-channel-outputs.md
[zhang]: https://yuxuanzhang1995.github.io/assets/pdf/agentic/songchen-n4.pdf
[gw]: https://arxiv.org/abs/1006.0036
[lewis]: https://arxiv.org/html/2611.05757v2
[acin]: https://arxiv.org/abs/quant-ph/0003050
[hss]: https://arxiv.org/abs/quant-ph/0209085
