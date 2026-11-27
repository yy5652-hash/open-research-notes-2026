# Endpoint behavior and failed strengthenings of Bourin’s crossed-Heinz inequality

Yi Yu (New York University)

## Abstract

We study Bourin’s crossed-Heinz question for the Ky Fan 2-norm of $3\times3$ matrices outside the known central interval.  
For each fixed positive definite pair, we prove the inequality for all unitarily invariant norms on a pair-dependent interval adjoining $t=0$.  
The Ky Fan 2- and 3-norm bounds there are strict for noncommuting pairs.  
An operator factorization proves the corresponding limit inequality for families with exponentially vanishing eigenvalues.  
We document violations of several stronger inequalities and audit the constant in a published line of work.  
The dimension-three Ky Fan 2 inequality on the full outer interval remains unresolved.

## 1. Problem statement

Question 4 of Bourin [1] asks whether, for $A,B\in M_n(\mathbb C)$ positive semidefinite, real $p,q\ge 0$, and every unitarily invariant norm,

$$
\|A^pB^q+B^pA^q\|\le \|A^{p+q}+B^{p+q}\|.
\tag{1}
$$

A norm is unitarily invariant if $\|UXV\|=\|X\|$ for all unitary $U,V$. For $p,q>0$, put $t=p/(p+q)$ and absorb the power $p+q$ into the matrices. In the resulting notation,

$$
C_t(A,B)=A^tB^{1-t}+B^tA^{1-t},\qquad H=A+B,\qquad \|C_t(A,B)\|\le\|H\|.
\tag{2}
$$

Positive powers are defined by spectral calculus, with $0^\alpha=0$ for $\alpha>0$. The adjoint identity $C_{1-t}=C_t^*$ reduces the outer intervals to $0<t<1/4$. Write $s_j(X)$ for singular values and $\lambda_j(H)$ for Hermitian eigenvalues, both in decreasing order, and set $\|X\|_{(k)}=\sum_{j=1}^k s_j(X)$. The target is

$$
s_1(C_t)+s_2(C_t)\le\lambda_1(H)+\lambda_2(H),
\qquad n=3,\quad A,B\succeq0,\quad 0<t<1/4 .
\tag{3}
$$

Ky Fan dominance gives (2) for every unitarily invariant norm from the bounds for all $k$.

## 2. Prior work and reproduced results

- **Central interval.** Kittaneh and Ricard [2] proved (2) for every unitarily invariant norm, in every matrix dimension, for $1/4\le t\le3/4$.
- **Trace norm and dimension two.** Sababheh and Bourin [3, Proposition 2.1 and Theorem 3.6] record the all-dimensional trace-norm bound and prove the dimension-two result for every unitarily invariant norm, both for $0<t<1$. The trace bound follows directly from Schatten Hölder and scalar Young, which give $\|A^tB^{1-t}\|_1\le(\operatorname{tr}A)^t(\operatorname{tr}B)^{1-t}\le t\operatorname{tr}A+(1-t)\operatorname{tr}B$. Add the bound with $A,B$ exchanged. The dimension-two theorem also covers two rank-one matrices in dimension three by restricting to the span of their ranges.
- **Operator and Frobenius norms.** Tian and Xu [4] proved (2) in both norms in every dimension for $0<t<1$. Their operator-norm theorem supplies the $k=1$ step in Section 3 below.
- **Comparison with the ordinary Heinz sum.** Bottazzi, Elencwajg, Larotonda, and Varela [5, Example 3.1] gave the dimension-three counterexample to $\|C_t\|_{\mathrm{op}}\le\|A^tB^{1-t}+A^{1-t}B^t\|_{\mathrm{op}}$ recalled here.
- **Outer-interval constants.** The larger constant reproduced by auditing Liu, He, and Zhao’s preprint [6] appears on the upper interval in their journal abstract [7]. Zhang [8, Theorem 1.3] establishes the symmetric bound with multiplier $2^{\max\{2|t-1/2|-1/2,\,0\}}$. Section 6 explains the relation and credits that bound to the literature.

In dimension three the operator- and trace-norm bounds cover $k=1,3$. Even with the Frobenius bound, these comparisons alone leave $k=2$ undetermined at the level of vectors: $(1,0.8,0)$ and $(1,0.65,0.65)$ are ordered in the largest entry, total sum and sum of squares, while their first two entries sum to $1.8$ and $1.65$, respectively.

The local priority search found no prior statement of the exact fixed-pair result in Section 3. Its coverage was incomplete and priority remains unverified. The limit factorization in Section 4 is credited to the second AI review. The examples in Section 5 are presented as documented obstructions to specific arguments, without a priority claim. [Search record](NOVELTY.md) · [First AI review](astra_review_out.txt) · [Second AI review](astra_review2_out.txt)

## 3. A fixed-pair endpoint result

**Proposition.** For each positive definite pair $A,B\in M_3(\mathbb C)$, some $t_0=t_0(A,B)>0$ satisfies (2) for every unitarily invariant norm and $0<t<t_0$. If $AB\ne BA$, the $k=2,3$ inequalities are strict on such an interval.

**Proof.** Set $S=H/2$, $D=(A-B)/2$, and $E=-(\log A-\log B)(A-B)$. Expanding $H-C_t=(A^t-B^t)(A^{1-t}-B^{1-t})$ gives $C_t=H+tE+O(t^2)$. For a unit eigenvector $v$ of $S$ with eigenvalue $a>0$, define $g_a(x)=(x-a)(\log x-\log a)$ for $x>0$. This nonnegative function vanishes only at $a$. The identity $(A-aI)v=-(B-aI)v=Dv$ gives

$$
-v^*Ev=2v^*[g_a(A)+g_a(B)]v\ge0,
$$

with equality exactly when $Dv=0$. Indeed, the $\log a$ terms cancel on expanding the two scalar products. Thus for each orthogonal projection $P$ commuting with $H$, $\operatorname{Re}\operatorname{tr}(PE)\le0$, with equality exactly when $DP=0$, by summing over an $S$-eigenbasis of its range.

The right derivative at zero of $\|C_t\|_{(k)}$ is the maximum of $\operatorname{Re}\operatorname{tr}(PE)$ over the projections $P$ onto the top $k$ eigendirections of $H$, including all choices at a tie. To see this, compress the derivative of $C_t^*C_t$ at zero to a $\lambda$-eigenspace of $H$ with projection $Q$. It equals $\lambda Q(E+E^*)Q$ there. Taking square roots gives first-order singular-value shifts equal to the eigenvalues of $Q(E+E^*)Q/2$. Selecting the largest shifts at the cutoff yields the stated maximum.

For $k=2$, if an admissible $P$ has $DP=0$, Hermiticity gives $D=(I-P)D(I-P)=d(I-P)$ for some real $d$, as $I-P$ has rank one. Then $[S,D]=0$ and $A,B$ commute. For $k=3$, equality forces $D=0$. For a noncommuting pair, compactness of the admissible projections makes the two derivatives strictly negative, giving the strict inequalities for sufficiently small positive $t$. The $k=1$ bound follows from Tian and Xu [4], and Ky Fan dominance gives (2). For commuting matrices, simultaneous diagonalization and scalar weighted AM–GM give (2) throughout $0<t<1$. $\square$

Operator-norm equality can persist for a noncommuting pair. For noncommuting positive definite $2\times2$ contractions $X,Y$, take $A=2\oplus X$, $B=2\oplus Y$. Both $H$ and $C_t$ have scalar block $4$, and their other blocks have operator norm at most $2$. This fixes the strictness claim at $k=2,3$. The proof provides no uniform lower bound for $t_0(A,B)$. The maximal validity radius could still be uniform, and common rescaling leaves it invariant.

The round proof gives a resolvent derivation of the same projected trace estimate. The two scripts check the scalar identity and the resolvent identity numerically. [Proof record](PROOF.md) · [AI review](astra_review_out.txt) · [Scalar check](check_scalar_proof.py) · [Resolvent check](check_deriv_identity.py)

## 4. A limit inequality for varying pairs

In any finite dimension, consider a family with fixed eigenbasis and eigenvalues $c_i e^{-\ell_i/t}$, where $c_i>0$ and $\ell_i\ge0$, as $t\downarrow0$. Its $t$th power converges to $M_A$ with eigenvalues $e^{-\ell_i}$, and its $(1-t)$th power converges to $A_0$ with eigenvalues $c_i\mathbf 1_{\ell_i=0}$. Use $M_B,B_0$ for a second such family. In particular $0\preceq M_A,M_B\preceq I$, $M_A A_0=A_0$, and $M_B B_0=B_0$. The resulting inequality extends by continuity to every such pair of positive contractions acting as the identity on the respective supports, including eigenvalue zero on the kernels.

The limiting crossed sum satisfies

$$
M_A B_0+M_B A_0=(M_A+M_B-I)(A_0+B_0).
$$

Since $-I\preceq M_A+M_B-I\preceq I$, the singular-value product bound yields $s_j(M_A B_0+M_B A_0)\le s_j(A_0+B_0)$ for each $j$. This implies the limiting inequality in every unitarily invariant norm. Equality occurs for positive definite $A_0,B_0$, where $M_A=M_B=I$. The limit is a necessary consequence of a uniform finite-$t$ interval, and control of the finite-$t$ error near equality remains open. [Round 2, §3](ROUND2.md) · [AI review and factorization](astra_review2_out.txt) · [Identity check](check_limit_identity.py)

## 5. Obstructions to three stronger arguments

The following are explicit examples with high-precision numerical checks. The interval recomputations mentioned for the first two examples are reported in the AI review. The included scripts use ordinary multiprecision arithmetic, and the entrywise examples share their matrix construction between spectral checks. These runs furnish numerical evidence for violations of the stated strengthenings. Each example satisfies the target Ky Fan 2 inequality in the reported calculation.

**Top-eigenvalue clipping.** For $h_i=\lambda_i(H)$ and the top eigenprojection $P$, set $K=I+(\sqrt{h_2/h_1}-1)P$ and $C'=C_t(KAK,KBK)$. Then $KHK$ has eigenvalues $h_2,h_2,h_3$. The proposed estimate was $\sum_{i=1}^3 (s_i(C_t)-s_i(C'))_+\le h_1-h_2$. Take $A=XX^*$, $B=YY^*$ with the exact decimal entries in the linked data, and $t=0.12235563$. The differences are approximately $943.6052873,151.0121362,86.4113296$, all positive. The first two fit within the budget. The sum of all three exceeds it by $15.65537224254312\ldots$, or $0.0019737954\ldots$ after dividing by $h_1+h_2$. [Round 2, §1](ROUND2.md) · [AI review](astra_review2_out.txt) · [Exact inputs](clip_counterexample_data.json) · [Read-only check](reproduce_public_examples.py)

**Sylvester-integrand operator-norm bound.** For $A,B$ positive definite and $0<p<1$, define $X_p(A,B)$ by $(1-p)AX+pXB=AB$, and $R_p=X_p(A,B)+X_p(B,A)$. In eigenbases for $A,B$, $X_p(A,B)$ is computed by the scalar multiplier $ab/((1-p)a+pb)$ on the overlap of the eigenvectors with eigenvalues $a,b$. Integrating that multiplier gives

$$
C_t=\frac{\sin(\pi t)}{\pi}\int_0^1 p^{t-1}(1-p)^{-t}R_p\,dp.
$$

For the saved pair and $p\approx1.27314\times10^{-7}$, the Kronecker-system and spectral-multiplier implementations at 50 decimal digits agree on $\|R_p\|_{\mathrm{op}}/\|H\|_{\mathrm{op}}=1.000423951408557611\ldots$. The original proposed sufficient bound was for the Ky Fan 2-norm, where the ratio for this pair is approximately $0.98101139$. The counterexample concerns the operator norm of the integrand, so Tian and Xu’s theorem for the averaged $C_t$ applies as before. [Round 2, §2](ROUND2.md) · [AI review](astra_review2_out.txt) · [Inputs](lemma2_best_k1.npy) · [50-digit check](hp_check_Rp.py)

**Entrywise domination.** Write

$$
F_s=B^sA^{1-2s}B^s+A^sB^{1-2s}A^s,\qquad 0<s<1/4 .
$$

Two separate saved spectral parametrizations give $s_2(C_{1/8})/\lambda_2(H)\approx56.03$ and $\lambda_2(F_{1/8})/\lambda_2(H)\approx3061.84$, respectively. The corresponding Ky Fan 2 ratios are about $0.004863$ and $0.00002367$. Both $A,B$ in the $C$ example are positive definite and highly ill-conditioned. In the $F$ example $B$ carries the eigenvalue near $148$. The original runs used $t\approx0.47365$ for $C$ and rounded $s$ to $1/4$ for $F$. The AI review recomputed both at $1/8$. The included check reconstructs the matrices and repeats that computation at 120 decimal digits. The earlier Round 3 checks used two spectral calculations per example with shared input construction and supplied no rigorous spectral error enclosure. The corrected Round 3 record supersedes its original checksum. [Round 3, §2 and corrections](ROUND3.md) · [AI review](astra_review3_out.txt) · [$C$ inputs](sv_entry_C_j2.npy) · [$F$ inputs](sv_entry_f_j2.npy) · [120-digit check](reproduce_public_examples.py)

## 6. Audit of Liu–He–Zhao

Version 1 of Liu, He, and Zhao [6, Theorems 3.2–3.3] asserts the constant $1$ on the outer intervals. In Theorem 3.2, for a fixed $u\in(3/4,1)$, the proof uses $r=2u-1$ and $m=1/[2(1-r)]=1/[4(1-u)]$. Its last estimate on $F_{1-u}$ has multiplier $2^{1-1/m}=2^{4u-3}$. The stated arbitrariness of $m$ cannot remove this factor at fixed $u$, because $m\downarrow1$ entails $u\downarrow3/4$. Corollary 3.1 takes the square root of the factor, giving $2^{2u-3/2}$ for $C_u$ in the matrix setting. This audit recovers the upper-interval part of Zhang’s symmetric bound [8]. The constant-$1$ assertion of v1 remains unproved by that argument. Later papers describe the outer intervals as open, which establishes their stated assessment of the problem.

The official journal abstract [7] prints $2^{2u-3/2}$ on both outer intervals. On the lower interval this formula fails even at $A=B=[1]$, which would require $1\le2^{2u-3/2}\le1/2$. If the stated upper-interval bound holds, adjoint symmetry gives the usable lower-interval multiplier $2^{1/2-2u}$. Zhang’s symmetric estimate [8] establishes this bound. The journal audit is limited to the abstract. The full journal statement and the optimality of the outer-interval constants remain unverified here. [Round 2, §4](ROUND2.md) · [Round 3 correction](ROUND3.md) · [Second AI review](astra_review2_out.txt) · [Third AI review](astra_review3_out.txt)

## 7. Open problems

1. Prove or refute (3) for every positive semidefinite pair and $0<t<1/4$. Even a uniform positive endpoint interval remains open in this note.
2. Decide whether $\|R_p\|_{(2)}\le\|H\|_{(2)}$ for all positive definite $3\times3$ pairs and $0<p<1$. A positive answer would imply (3) by the integral in Section 5 and continuity.
3. Decide whether $\|F_s\|_{(2)}\le\|H\|_{(2)}$ for all such pairs and $0<s<1/4$. Corollary 3.1 of [6] gives $\|C_{1-s}\|_{(2)}\le\sqrt{\|H\|_{(2)}\|F_s\|_{(2)}}$. Adjoint symmetry would then give (3). The archived search maxima for this bound and the $R_p$ bound are values from sampled points.

## 8. Reproduction

From the directory containing this note and its companion files, use Python 3.12 with NumPy, SciPy and mpmath. The checks were run with NumPy 2.5.5, SciPy 1.18.1 and mpmath 1.3.0. They run offline.

```sh
python -B check_scalar_proof.py
python -B check_deriv_identity.py
python -B check_limit_identity.py
python -B reproduce_public_examples.py
python -B hp_check_Rp.py
python -B hp_check_sv.py 2
python -B hp_check_sv_f.py 2
```

The first three commands check identities at sampled inputs. The fourth prints the clipping excess and both entrywise ratios at $1/8$. The fifth prints the two Sylvester computations and evaluates $C_t$ for the same pair at several $t$. The last two reproduce the original parameters and spectral checks for the second singular value and second eigenvalue, respectively. The displayed precision is arithmetic precision, and the example scripts do not implement rigorous interval enclosures.

## AI use

The work was produced and checked with AI tools, including OpenAI Codex models gpt-6.2-astra and gpt-6.2-sol, and Anthropic Claude. It has not been reviewed by a human expert.

## References

1. J.-C. Bourin, “Matrix subadditivity inequalities and block-matrices,” *International Journal of Mathematics* **20** (2009), 679–691, Question 4. [arXiv:0805.1954](https://arxiv.org/abs/0805.1954)
2. F. Kittaneh and É. Ricard, “On a question of Bourin,” *Linear Algebra and its Applications* **710** (2025), 356–362. [DOI 10.1016/j.laa.2025.02.004](https://doi.org/10.1016/j.laa.2025.02.004)
3. M. Sababheh and J.-C. Bourin, “Crossed-Heinz inequalities” (2026). [arXiv:2610.04567v2](https://arxiv.org/abs/2610.04567v2)
4. Y. Tian and J. Xu, “Bourin’s crossed-Heinz inequality in the operator and Frobenius norms” (2026). [arXiv:2611.22363v2](https://arxiv.org/abs/2611.22363v2)
5. T. Bottazzi, R. Elencwajg, G. Larotonda, and A. Varela, “Inequalities related to Bourin and Heinz means with a complex parameter,” *Journal of Mathematical Analysis and Applications* **426** (2015), 765–773. [arXiv:1403.7472](https://arxiv.org/abs/1403.7472)
6. J. Liu, K. He, and X. Zhao, “A norm inequality on noncommutative symmetric spaces related to a question of Bourin,” preprint v1 (2024). [arXiv:2404.09250v1](https://arxiv.org/abs/2404.09250v1)
7. J. Liu, K. He, and X. Zhao, “A norm inequality on noncommutative symmetric spaces related to a question of Bourin,” *Acta Mathematica Scientia*, Ser. B **46** (2026), 62–68. [Publisher abstract](https://link.springer.com/article/10.1007/s10473-026-0104-7)
8. T. Zhang, “Bourin-type inequalities for $\tau$-measurable operators in fully symmetric spaces” (2026). [arXiv:2602.00358](https://arxiv.org/abs/2602.00358)
