# Codex round 4 — PARTIAL RESULT

> Public edition with scope and attribution corrections. See the [public note](../PUBLIC_NOTE.md) and the [AI review](REVIEW_of_CODEX_ROUND4.md).

PARTIAL RESULT
Exact majorization holds at every rank for four qubits on 2/3 ≤ p ≤ 4/3 and for two uses in every dimension on the full CPTP range. The proof also gives rank-specific comparisons on five and six qubits and covers locally orthogonal branches at any blocklength.
For unrestricted four-qubit inputs at 0 < p < 2/3, ranks 2–4 remain open here. The unrestricted triple layer and the general conjecture remain open.

## Referee corrections and change of method

Round 3's strictness applies when $0<\epsilon<\epsilon_n$, where $\epsilon=\sqrt{1-\max_{\phi\ \mathrm{product}}|\langle\phi|\psi\rangle|^2}$. The condition excludes the entire product set. Product inputs attain $\operatorname{Tr}(W_n-I)_+=n-1$, even when they are arbitrarily close to a particular product input. The local majorization bound and second-order estimate otherwise stand. The reduction identity and pairwise Schmidt blocks in Round 3 already occur in the GitHub appendix. The contribution isolated in Round 3 is the combination of the two spectra at threshold $I/2$ and the resulting sufficient condition. Priority for that condition, the near-product bound, and the other Round 3 results remains provisional. The Round 2 three-use novelty claim remains withdrawn. [Round 3 review](REVIEW_of_CODEX_ROUND3.md) · [GitHub Schmidt blocks](https://github.com/Steve11ex/compatible-spin-alignment/blob/83ebc86e8da0b02e2aec902b83914976d8cd87f6/paper/main.tex#L292-L311)

Round 2 closed a case already implied by prior work. Round 3 covered a narrow high-noise interval and gave sufficient conditions on the three-body layer. This round works directly with the channel. A sum of positive spin-flipped marginals eliminates the three-body term, and the product reference puts that correction outside the top eigenspaces used in the comparison. The spin-flip identity itself is already in the GitHub four-qubit pair proof. [GitHub pair proof and remaining triple-layer problem](https://github.com/Steve11ex/compatible-spin-alignment/blob/83ebc86e8da0b02e2aec902b83914976d8cd87f6/paper/main.tex#L130-L183)

## Four-qubit theorem and larger qubit blocks

Write $P=|0^n\rangle\langle0^n|$, $R_j(\rho)=\sum_{|S|=j}\rho_S\otimes I_{S^c}$, and $R_0(\rho)=I$ for a state. For $0<p\le1$, set $x=2(1-p)/p$. The scaled output $M=(2/p)^n D_{p,2}^{\otimes n}(\rho)$ is $\sum_{j=0}^n x^jR_j(\rho)$. At $P$ the corresponding $R_j$ has value $\binom{n-w}{j}$ at Hamming weight $w$, with $\binom ab=0$ for $a<b$. These layers have a common descending order by $w$.

The singleton layer is majorized by $R_1(P)$ by separately taking the pure-state convex decompositions of the local marginals and using Ky Fan convexity. The pair layer uses the GitHub uniform pair theorem at $n=4$. For larger $n$, the argument below checks the required pair prefixes explicitly.

For a four-subset $T$ define $\widetilde\rho_T=\sigma_y^{\otimes4}\rho_T^{\mathsf T}\sigma_y^{\otimes4}$. Let $F_4=\sum_{|T|=4}\widetilde\rho_T\otimes I_{T^c}\succeq0$. The identity $\sigma_y B^{\mathsf T}\sigma_y=(\operatorname{Tr}B)I-B$ at one qubit, tensored on each $T$, gives
$$
F_4=\binom n4 I-\binom{n-1}3R_1+\binom{n-2}2R_2-(n-3)R_3+R_4 .
\tag{1}
$$
An embedded $j$-site marginal occurs once for each four-subset containing its support, with sign $(-1)^j$. At $P$, $F_4$ has value $\binom w4$, since each spin-flipped product marginal projects onto the strings having ones at all its sites.

With $s=x^3/(n-3)$, adding the positive $sF_4$ gives
$$
M+sF_4=
(1+s\binom n4)I+(x-s\binom{n-1}3)R_1+
(x^2+s\binom{n-2}2)R_2+
(x^4+s)R_4+\sum_{j=5}^n x^jR_j .
\tag{2}
$$
The coefficients are nonnegative for $0\le x\le \sqrt{6/((n-1)(n-2))}$.

For $n=4$, the GitHub uniform pair theorem supplies $R_2(\rho)\prec R_2(P)$. The $R_4$ layer is the input state and is majorized by a rank-one projector. At every $1\le k\le15$, the first $k$ product strings by Hamming weight avoid $1111$. The negative correction $-sF_4(P)$ therefore has zero trace on this product subspace. By Loewner monotonicity, Ky Fan subadditivity, and the common product ordering for the layers of (2),
$$
K_k(M)\le K_k(M+sF_4)\le K_k(M(P)+sF_4(P))=K_k(M(P)).
$$
The last rank is equality by trace. This proves the entire interval $2/3\le p\le1$, including $x=1$, where the singleton coefficient vanishes. The proof holds directly for mixed states. At $p>1$, put $p'=2-p$, and spin flip the full input. On each site $D_{p',2}(\sigma_y B^{\mathsf T}\sigma_y)=D_{p,2}(B)$. Tensoring shows that the output equals the $p'$ output on the positive spin-flipped input, and the spin-flipped reference is another pure product. This proves $1<p\le4/3$. [Four-qubit uniform pair theorem](https://github.com/Steve11ex/compatible-spin-alignment/blob/83ebc86e8da0b02e2aec902b83914976d8cd87f6/paper/main.tex#L130-L158)

### Exact prefixes on five and six qubits

For $n\ge5$, (2) gives the channel comparison at any rank $k$ satisfying
$$
\sum_{w=0}^{n-4}\binom nw\ \le k\le\ \sum_{w=0}^{3}\binom nw .
\tag{3}
$$
The additional hypothesis is $K_k(R_2(\rho))\le K_k(R_2(P))$ for that rank. The lower bound in (3) guarantees that $R_j(P)$ for $j\ge4$ has already reached its full trace, so positivity and equal trace suffice for those layers. The upper bound guarantees that the product prefix sees none of $F_4(P)$. Put $p_n=2/(2+\sqrt{6/((n-1)(n-2))})$. The flip extends the positive result to $[p_n,2-p_n]$.

- For $n=5$, sum the lifted four-qubit pair-layer inequalities over the five four-subsets. Each pair occurs three times. The lifted reference is $6^{[2]},3^{[8]},1^{[12]},0^{[10]}$, with prefixes 24 at $k=6$ and 42 at $k=16$. Multiplying by $5/3$ gives 40 and 70, exactly the corresponding five-qubit pair prefixes. At $k=6$ apply (3) to obtain $[p_5,2-p_5]$. At $k=16$ every layer $j\ge3$ has reached its trace on the reference, so the original expansion and the flip cover the full CPTP range.
- For $n=6$, sum over the 15 perfect matchings, dividing by three because every pair occurs three times. Each matching's three disjoint pair marginals can be independently decomposed into pure states. Their embedded sum has the common pure reference $3^{[1]},2^{[9]},1^{[27]},0^{[27]}$, given by the number of matching pair projections. Its rank-22 prefix is 33. Multiplying by five gives 165, the six-qubit reference pair prefix, so (3) gives rank 22 on $[p_6,2-p_6]$.
- At $n=6,k=42$, sum the pair layers across the ten splits into two disjoint triples. Every pair occurs four times. On each split the spectrum is a Kronecker sum of spectra majorized by $3,1^{[3]},0^{[4]}$ on the two triples. Majorization of the two input vectors implies majorization of their pairwise sums, by taking the tensor product of the corresponding doubly stochastic matrices. The reference of the Kronecker sum is $6^{[1]},4^{[6]},3^{[8]},2^{[9]},1^{[24]},0^{[16]}$. Its rank-42 prefix is 90. Multiplying by $10/4$ gives 225, the six-qubit reference pair prefix. Every layer $j\ge3$ has reached its reference trace at this rank, so the result covers the full CPTP range. [Song–Chen Proposition 3](https://arxiv.org/html/2603.25410v1#S3)

At rank one, every input marginal has norm at most one and the product vacuum maximizes each layer. This also verifies rank one for all $d,n$ for $0\le p\le1$.

For four qubits at $0<p<2/3$, the original expansion already covers $k=1$ and $k\ge5$: at the latter ranks all layers of order at least three reach their trace on the product reference. A next step is to bound the singleton deficit using the pair deficit, the input overlap and the spin-flipped input overlap for $k=2,3,4$. Indeed, for a rank-$k$ projection $E$ put $\delta_j=K_k(R_j(P))-\operatorname{Tr}(ER_j(\rho))$. The required estimate for $x>1$ is
$$
(1-x^{-2})\delta_1\le(1+x^{-1})\delta_2+(1+x)\delta_4+\operatorname{Tr}(E\widetilde\rho).
\tag{4}
$$
This follows as an equivalent formulation by subtracting the tested trace in (2) from the product prefix and dividing by $x^3$. At finite $x$, the criterion must hold for all rank-$k$ projections. For a fixed $E$, $(1+x)\delta_4$ diverges as $x\to\infty$ if $\delta_4>0$, so only fixed projections with $\delta_4=0$ leave a finite limiting constraint. [Review](REVIEW_of_CODEX_ROUND4.md)

## Orthogonal branches and two uses at negative retention

Let $n,d\ge2$. For any pure $\psi=\sum_{a=1}^{L}v_a|a\rangle^{\otimes n}$, $L\le d$, the comparison holds throughout $0\le p\le d^2/(d^2-1)$. This includes arbitrary local-unitary images and their convex hull by covariance and Ky Fan convexity.

For $p>0$, set $x=d(1-p)/p\in[-1/d,\infty)$ and scale by $(d/p)^n$, so the local map becomes $B\mapsto(\operatorname{Tr}B)I+xB$. Split the output into the block on the $L$ branch strings and its orthogonal complement. Every distinct pair of branch strings differs on every site. Their off-diagonal matrix unit is therefore multiplied by $h=x^n$ and has no entries outside the branch block. Write $c=(1+x)^n-1$, $\Lambda=\operatorname{diag}(|v_a|^2)$, and $v=(v_a)_a$. The branch block is
$$
I_L+\Delta,\qquad \Delta=(c-h)\Lambda+hvv^\dagger,\qquad \operatorname{Tr}\Delta=c.
$$
For $x\ge0$, $c\ge h\ge0$, so $\Delta\succeq0$. For $-1/d\le x<0$ take $t=-x$ and $a_0=-c\ge t$. If $n$ is odd then $-\Delta=(a_0-t^n)\Lambda+t^nvv^\dagger\succeq0$. If $n$ is even, $vv^\dagger\preceq L\Lambda$ by Cauchy–Schwarz, so $-\Delta\succeq(a_0-(L-1)t^n)\Lambda\succeq0$, since $(L-1)t^{n-1}\le(d-1)/d$. Thus in either sign the branch block is majorized by the common branch-block spectrum of every product branch, $1+c,1^{[L-1]}$, by its trace and the semidefinite sign of $\Delta$.

On the complementary block the output is a convex combination, with weights $|v_a|^2$, of the corresponding product-branch outputs. The complementary product blocks have identical spectra because simultaneous permutations of the branch labels preserve the split and exchange the product branches. Ky Fan convexity gives the comparison on this block. The direct sum preserves both comparisons since its rank-$k$ prefix is the maximum of the sums of two prefixes whose ranks add to $k$. Scaling back proves the result. For $p=0$ the pure output is rank one, and the convex-hull extension again follows by convexity.

For $n=2$, every pure bipartite vector has the required form in its two local Schmidt bases. Convexity covers every mixed input. The fixed GitHub manuscript already proves the nonnegative-retention case even with different local dimensions, different retentions and an arbitrary noiseless finite reference. For qubits the negative range also follows from the global flip. [Prior two-use theorem](https://github.com/Steve11ex/compatible-spin-alignment/blob/83ebc86e8da0b02e2aec902b83914976d8cd87f6/paper/main.tex#L322-L338)

This gives the negative-retention range $1<p\le d^2/(d^2-1)$ as well as a direct derivation of the previously known positive-retention result. For $n\ge3$, the nonnegative-retention case of this family also follows directly from the replacement expansion because all proper marginals coincide with the corresponding marginals of the incoherent branch mixture. [Fujiwara–Hashizumé](https://doi.org/10.1016/S0375-9601(02)00735-1) · [Datta–Ruskai, Theorem 1 and discussion](https://arxiv.org/abs/quant-ph/0505048)

## Exact checks and novelty recheck

The specified Python ran [scripts/check_round4.py](../scripts/check_round4.py) without a priority adjustment. The script independently checks 135 Pauli-weight coefficient identities, 15 four-qubit signed channel matrix identities, 450 four-qubit non-full prefixes, six five-qubit and six six-qubit non-full prefixes, 150 two-use non-full prefixes, and 15 orthogonal-branch matrix decompositions. The prefix tests use integer matrix-unit channel application and exact dyadic spectral enclosures from shifted characteristic polynomials. Descartes' sign count is exact here because every polynomial root is real. Exact grid roots are handled by their multiplicity. These finite checks support the algebra and exercise signs, equality, and endpoints. The proofs above establish the universal results.

The scoped search on 2026-11-26 used the original title and arXiv number plus queries for exact depolarizing majorization with “four qubits,” “five qubits,” “six qubits,” “entanglement breaking,” “spin flip,” “negative parameter,” and “orthogonal Schmidt branches.” Site-restricted searches included indexed arXiv 2024–2026, author pages, GitHub including OpenAI Math, Zenodo, OpenReview, Preprints.org, Hexagon Math, ResearchGate and Google Scholar. The search found the fixed GitHub manuscript's four-qubit identity and pair-layer theorem, Wang's three-qubit and restricted-input results, and Zhang's uniform-weight note, whose PDF leaves the support of the uniform measure unspecified and gives no explicit $W_4$ comparison. The two-use references located attribute the majorization argument to the positive-retention regime and the general Schatten-norm result to King. No matching explicit four-qubit interval, larger-block rank estimates, or negative-retention orthogonal-branch certificate appeared in the sources inspected. This bounded check leaves priority provisional. [Original conjecture](https://arxiv.org/html/2609.37240v2#S1) · [GitHub reduction](https://github.com/Steve11ex/compatible-spin-alignment/blob/83ebc86e8da0b02e2aec902b83914976d8cd87f6/paper/main.tex#L130-L196) · [Wang manuscript](https://doi.org/10.5281/zenodo.23253915) · [Zhang note](https://yuxuanzhang1995.github.io/assets/pdf/agentic/songchen-n4.pdf)
