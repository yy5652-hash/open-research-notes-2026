# Algebraic closest separable states of two qubits

Yi Yu (New York University)

## Abstract

We classify which entangled two-qubit states with algebraic entries admit a closest separable state with algebraic entries, at each optimizer rank.  
The rank-two necessity argument uses variations of product vectors, and the rank-three and rank-four obstructions use Hermite–Lindemann.  
We give a uniqueness proof for every mixed two-qubit input, including singular inputs, and identify pure maximally entangled states as the only exception among all inputs.  
The classification uses previously published optimizer formulas, including the singular Chen-family formula of Miranowicz and Ishizaka.  
For one rank-two generalized Horodecki state we certify a full-rank optimizer with a transcendental entry and enclose its relative entropy of entanglement in an interval of width less than $1.6\times10^{-39}$ nats.  
The general closed-form problem for the value remains open in this work.

## Problem and notation

Open Quantum Problem 8 asks, “The problem is to find a closed formula for this quantity for systems consisting of two qubits.” The source is the entry credited to J. Eisert in O. Krüger and R. F. Werner (eds.), *Some Open Problems in Quantum Information Theory*, arXiv:quant-ph/0504166, Problem 8, pp. 30–31. [Original compilation](https://arxiv.org/pdf/quant-ph/0504166) · [IQOQI problem page](https://oqp.iqoqi.oeaw.ac.at/qubit-formula-for-relative-entropy-of-entanglement)

For a density operator $\rho$ on $\mathbb C^2\otimes\mathbb C^2$, the quantity is
$$
E_R(\rho)=\min_{\sigma\in\mathrm{Sep}}D(\rho\|\sigma),
\qquad D(\rho\|\sigma)=\operatorname{Tr}\rho(\log\rho-\log\sigma).
$$
Here $D=+\infty$ unless $\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$, and the logarithms are natural. $\mathrm{Sep}$ consists of convex mixtures of product states. By the Peres–Horodecki criterion it equals the set of trace-one matrices $\sigma\succeq0$ with $\sigma^\Gamma\succeq0$, where $\Gamma$ is partial transpose on the second qubit. We call a minimizer a closest separable state (CSS). A minimizer exists by compactness, lower semicontinuity and finiteness at $I/4$. We call a matrix algebraic if every complex entry in the computational basis lies in $\overline{\mathbb Q}$. The question studied here is which algebraic inputs admit algebraic minimizers.

## Prior work and reproductions

- Vedral and Plenio gave the pure-state value and the Schmidt-diagonal CSS, and the Bell-diagonal CSS and value. For an entangled Bell-diagonal input with largest weight $\lambda_1$, the CSS caps that weight at $1/2$ and rescales the remaining weights to sum to $1/2$. The value is $\log 2-h(\lambda_1)$ for binary entropy $h$ in nats. Their work also treats special mixed states, including the original Horodecki family. Rains's Theorem 9 gives the maximally correlated CSS by dephasing, its divided-log bound and the entropy difference. The rank-two forward argument below reproduces these formulas. Hiroshima and Hayashi further studied maximally correlated states. Kim et al. and Jung and Park give related formulations of maximally correlated special cases.
- Chen, Meng, Jiang and Li computed a CSS and the REE for the equal-coherent-diagonal single-coherence family (Eqs. 12–14). Park derived implicit equations for broader families of states with $z$-directional Bloch vectors. Kim, Hwang, Jung and Park give the rank-three Horodecki-type witness used below in Eq. (5.8), with the input of Eq. (5.1) up to a local flip. The ordinary Horodecki and Gisin special cases also have earlier treatments by Vedral–Plenio and Miranowicz–Ishizaka.
- Miranowicz and Ishizaka already give the **entire rank-four CSS formula for the singular Chen family** in §VI, Eq. (43). The formula in [CODEX_ROUND.md §3](CODEX_ROUND.md) is a reproduction. For the weights $(0,d,r_+,r_-)$ below, flip both qubits and put $y=(r_+-r_-)/2$. Their $R_4=4dy^2/((1+d)^2-4y^2)$ and $R_1=d+R_4$ are the two product weights with that flip, and $R_2\pm\sqrt{R_1R_4}$ with $R_2=(1-d)/2-R_4$ are the two coherent-block eigenvalues. The same paper already gives Bell nonuniqueness, arbitrary residual Bell-diagonal weights, and rotated witnesses (Eqs. 48–49). Those constructions already give Bell optimizers of ranks two, three and four.
- The inverse construction underlying the proofs is due to Ishizaka and Miranowicz–Ishizaka (§II). Friedland and Gour extended it to all dimensions, treated singular support (Lemma 6 and Theorem 7), and proved CSS uniqueness for **full-rank inputs** (Theorem 3(b)). Girard, Gour and Friedland gave a general supporting-functional formulation (§2.2). Our support-derivative calculation recovers that criterion for this problem. Boyer, Liss and Mor and Liss, Mor and Winter studied the product geometry of two-dimensional supports. The optimization argument below imposes an additional constraint on such a support when it carries a rank-two CSS.

Miranowicz and Ishizaka also introduced the unequal-Schmidt generalized Horodecki example family used below (§VI, Eq. 44) and gave an implicit treatment. That family is distinct from the Bell-vector-plus-diagonal generalized Horodecki family of Kim et al. The [withdrawn local-response report](https://github.com/Naixu-Guo/quantum-open-problems/issues/104) concerns the same open problem and is recorded as withdrawn. The literature and novelty searches accompanying the drafts did not locate the rank-two necessity, the singular mixed-input uniqueness proof, or the algebraicity classification. The searches had incomplete indexing and access, so priority for those statements remains unestablished. [Search record](NOVELTY.md) · [Attribution audit](REVIEW_codex_astra.md)

## Classification and proof sketches

Write $P_v=|v\rangle\langle v|$, $\psi_\pm=(|01\rangle\pm|10\rangle)/\sqrt2$, and call a state *Chen form* if it is diagonal with weights $(A_1,A_4,r_+,r_-)$ in the basis $(00,11,\psi_+,\psi_-)$. In this family a local phase can arrange $r_+>r_-$ for entangled inputs. Local equivalence means conjugation by $U\otimes V$ for single-qubit unitaries $U,V$.

For an **entangled algebraic input** $\rho$, the following conditions are necessary and sufficient for the existence of an algebraic CSS of the indicated rank. The forms are up to local equivalence.

| CSS rank | Input condition |
| --- | --- |
| 1 | None. |
| 2 | A pure entangled state, or a rank-two state supported on $\operatorname{span}\{\lvert00\rangle,\lvert11\rangle\}$ in local orthonormal bases. |
| 3 | A rank-three Bell-diagonal state, or a Chen-form state with $r_-=0$ and $r_+>0$. The Chen case includes rank-two Horodecki inputs and pure Bell inputs. |
| 4 | A full-rank Bell-diagonal or Chen-form state, a Chen-form state with $A_1=0<A_4$ and $r_+>r_->0$, or a pure Bell input. |

For a separable input the unique CSS is $\rho$. For an entangled algebraic input outside all the rows, the unique CSS has at least one transcendental entry. At algebraic inputs this rules out universal CSS expressions that preserve algebraicity, such as arithmetic and radicals alone. The classification is an existence statement at each **optimizer** rank, so several rows can apply to a pure Bell input. [All-ranks proof draft](CODEX_ROUND.md) · [AI audit](REVIEW_codex_astra.md)

### Optimality on the support

Set $f_\rho(\sigma)=-\operatorname{Tr}\rho\log\sigma$. For feasible $\sigma$ with $S=\operatorname{supp}\sigma\supseteq\operatorname{supp}\rho$, let $W$ be $D\log(\sigma_S)[\rho_S]$ extended by zero on $S^\perp$. The right derivative along a feasible segment toward $\omega$ is $-\operatorname{Tr} W(\omega-\sigma)$. Indeed the off-support block contributes a Schur correction $t^2B(tD+sI)^{-1}B^\dagger$ to the compressed resolvent. Positivity forces $B\ker D=0$, so on the positive part of $D$ the resolvent error integrates to $O(t^2\log(1/t))$. When $D=0$ the correction vanishes. This gives the derivative at arbitrary CSS rank, and $\operatorname{Tr}(W\sigma)=1$ by self-adjointness of the log derivative. Convexity gives optimality exactly when $\operatorname{Tr}(W\omega)\le1$ for all PPT states. Equivalently $I-W=P+Q^\Gamma$ for PSD $P,Q$ by PPT cone duality. Complementarity puts $P$ and $Q$ on the kernels of $\sigma$ and $\sigma^\Gamma$, respectively. [PROOF.md, Lemmas A, C and D](PROOF.md) · [CODEX_ROUND.md §1](CODEX_ROUND.md) · [Round-two audit](REVIEW_sonnet_round2.md)

### Rank two

A rank-one separable state is a product projector, so its support cannot contain that of an entangled input. For a rank-two CSS, a separable decomposition contains two independent product vectors $u,v$ spanning $S$, each attaining $\langle W\rangle=1$. Put $u=00$ by local unitaries. Variations in each product factor, with both real and imaginary amplitudes, force $(W-I)u\in S\cap\mathbb C|11\rangle$. If $11\notin S$, then $(W-I)u=0$ and the only remaining scalar of $W_S-I_S$ vanishes by saturation at $v$. Invertibility of $D\log(\sigma_S)$ would give $\rho=\sigma$, contradicting entanglement. Thus $S=\operatorname{span}\{00,11\}$. This necessity applies to arbitrary inputs and requires orthogonality of the two product factors on **both** sides.

In this support write the input block as $\bigl(\begin{smallmatrix}p&c\\\bar c&q\end{smallmatrix}\bigr)$. The known dephased witness $pP_{00}+qP_{11}$ has $W_S$ with diagonal $(1,1)$ and upper off-diagonal $c\,g(p,q)$, with $g(x,y)=(\log x-\log y)/(x-y)$ and $g(x,x)=1/x$. The bound $|c|\le\sqrt{pq}$ and $\sqrt{pq}\,g(p,q)=x/\sinh x\le1$ for $x=\tfrac12\log(p/q)$ make the off-support $2\times2$ dual block PSD. The value is the dephased entropy minus $S(\rho)$. Schmidt decomposition covers every entangled pure state. For algebraic input all displayed normal forms can use algebraic local frames, by real-closed-field transfer of the polynomial unitarity, normal-form and rank conditions. [CODEX_ROUND.md §2](CODEX_ROUND.md) · [Exact rank-two witness check](codex_rank_checks.py)

The last AI audit also supplies a rational example whose two product vectors have orthogonal local factors on just one side. A rank-three separable competitor strictly improves on every rank-two feasible state in that example. Its independent proof compares objectives by exact rational quadrature bounds, and the standalone check is embedded in the audit. [Referee's exact example](REVIEW_codex_astra.md)

### Ranks three and four

At a full-rank CSS one has $P=0$ and $Q=\mu P_\phi$ with $\mu>0$, where $\phi$ spans $\ker\sigma^\Gamma$. The kernel is nonempty for entangled input by the optimality equations. It contains no product vector because $\sigma>0$ and $\langle ab|\sigma^\Gamma|ab\rangle=\langle a\bar b|\sigma|a\bar b\rangle$. Every two-dimensional subspace of two qubits contains a product vector, by the homogeneous coefficient determinant. Write $H=(P_\phi)^\Gamma$. For algebraic $\rho,\sigma$, choose algebraic eigenvectors of $\sigma$ and an algebraic unit $\phi$. The diagonal equations of $D\log(\sigma)[\rho]=I-\mu H$ make $\mu$ algebraic because $\operatorname{Tr}H=1$. A nonzero off-block entry across distinct eigenvalues $s_i,s_j$ would make the nonzero real logarithm $\log(s_i/s_j)$ algebraic. Hermite–Lindemann excludes this. Therefore $\rho,\sigma,H$ commute pairwise and $\rho=\sigma(I-\mu H)$. This implication needs only full rank of the CSS and applies to any such optimizer. [PROOF.md, Theorems 1–2](PROOF.md) · [Round-one audit](REVIEW_sonnet.md)

At rank three with kernel line $\mathbb C e$, a product kernel would give the same line for $\ker\sigma^\Gamma$. In a frame with $e=00$, positivity forces the $01,10$ entry to vanish, and conjugating one edge in the remaining three-dimensional block preserves its characteristic polynomial. The dual equation on $S$ would then give $\rho=\sigma$. Thus $e$ is entangled and $\ker\sigma^\Gamma$ is again an entangled line. Here $P=pP_e$ and the off-support equation gives $He=he$. Since $h\le\lambda_{\max}(H)<1$, the compressed trace $1-h$ is positive, and the same diagonal and divided-log argument gives the commuting triple. [PROOF.md, Theorem 4](PROOF.md) · [Numerical support and kernel checks](lemmaD_check.py) · [Product-kernel check](productkernel_check.py)

In Schmidt bases for $\phi$ the eigenvalues of $H$ are $a^2,b^2,ab,-ab$ for $a\ge b>0$. If $a>b$, its distinct eigenvalues yield Chen form. At CSS rank three the entangled kernel $e$ must be $\psi_+$ or $\psi_-$, so one of the corresponding weights vanishes. If $a=b$, then $H=\mathrm{SWAP}/2$. Complementarity fixes singlet weight $1/2$ in the CSS. The transposed-kernel condition makes the triplet density matrix real symmetric in the basis $(\Phi_+,i\Phi_-,i\psi_+)$, where $\Phi_\pm=(00\pm11)/\sqrt2$. The $U\otimes U$ action on this basis is the spin-one rotation group, which diagonalizes it. This gives Bell-diagonal form for both matrices. For a rank-two entangled Bell-diagonal input the unique Bell-diagonal optimum has rank two, and twirling a CSS cannot decrease its rank. This excludes that input from the rank-three Bell-diagonal case. [PROOF.md, Theorems 2 and 6](PROOF.md) · [Symbolic triplet check](classII.py) · [Round-three audit](REVIEW_sonnet_round3.md)

For singular $\rho$ and invertible $\sigma$, the commuting equation forces $\mu=1/\lambda_{\max}(H)$. That eigenspace has dimension one when $a>b$, removing the single product weight $A_1$ from $\rho$, and dimension three when $a=b$, leaving a pure Bell input. This exhausts the singular-input possibilities for an algebraic full-rank CSS. The converse uses the reproduced Miranowicz–Ishizaka witness and the known Bell family. For full-rank input, Bell twirling or averaging the common local phase rotations and SWAP gives a commuting CSS in the respective normal form. In the commuting case $W=\sigma^{-1}\rho$, so positivity, commutation and the optimality inequality are first-order polynomial conditions with an auxiliary inverse variable. Transfer from $\mathbb R$ to the real algebraic numbers gives an algebraic optimizer. [PROOF.md, Theorem 3](PROOF.md) · [CODEX_ROUND.md §3](CODEX_ROUND.md) · [Exact rank-four witness check](codex_rank_checks.py)

For rank-three sufficiency the known Bell-diagonal and Kim et al. witnesses are algebraic in algebraic local frames. In the Chen subcase, set $\lambda=r_+$, $p=A_1+\lambda/2$ and $q=A_4+\lambda/2$. The CSS with weights $(p^2,q^2,2pq,0)$ is a witness with zero $\psi_-$ weight. Its compressed derivative gives $I-W=(1-h)P_{\psi_-}+(h/pq)(P_v)^\Gamma$ with $v=q\,00-p\,11$ and $P_v$ here meaning the unnormalized $|v\rangle\langle v|$. The scalar $h=\lambda/(2pq)-1$ lies in $(0,1]$ by entanglement and $4pq-\lambda\ge0$. In the equivalent convex reduced KKT argument the active constraint is $s_+-s_--2\sqrt{s_1s_4}\le0$ and the nonnegativity multiplier for $s_-$ is $\eta=1-2\nu s_+\ge0$, where $\nu$ multiplies the quadratic constraint in the $s_-=0$ problem. The rank-three expansion in Lemma D uses a one-dimensional kernel. The general support calculation above permits the same optimality test at other ranks. [PROOF.md, Theorem 6](PROOF.md) · [CODEX_ROUND.md §3](CODEX_ROUND.md) · [Exact rank-three witness check](codex_rank_checks.py) · [Numerical class check](rank3_class_check.py)

### Uniqueness and the Bell exception

For two CSSs let $M=(\sigma_1+\sigma_2)/2$, $F=\sigma_1-\sigma_2$, and $K=\sqrt\rho$. For each $s>0$ write $A=\sigma_1+sI$, $B=\sigma_2+sI$ and $C=M+sI$. The traced midpoint gap for the inverse is the average of the squared Frobenius norms of $A^{1/2}(A^{-1}-C^{-1})K$ and $B^{1/2}(B^{-1}-C^{-1})K$. Its integral is the midpoint gap for $f_\rho$, which is zero. Therefore $A^{-1}K=B^{-1}K=C^{-1}K$, and expansion at infinity gives $FM^nK=0$ for all $n\ge0$.

A nonzero traceless Hermitian $F$ has rank at least two. For mixed input this forces $\operatorname{rank}\rho=2$ and $\ker F=\operatorname{supp}\rho=R$. The relation $FMK=0$ makes $R$ reducing for $M$. The support of $M$ contains $R$ by finiteness and $R^\perp=\operatorname{supp}F$ by positivity of the two endpoints. Thus $M$ is full rank even if an endpoint is singular. The log derivative at $M$ has rank two since its resolvent integral is positive definite on $R$ and zero on $R^\perp$. For an entangled input the full-rank normal equation gives $I-\mu H$ for this derivative. The top eigenvalue of $H$ has multiplicity one or three, so a PSD $I-\mu H$ has nullity zero, one or three. This contradiction establishes uniqueness for mixed entangled inputs. Separable inputs follow from equality in relative entropy.

For a pure entangled input with unequal Schmidt weights, use the dephased CSS $\sigma_1$. The endpoint resolvent identity gives $F\psi=F\sigma_1\psi=0$. The two vectors span $\operatorname{supp}\sigma_1$, the **optimizer's** two-dimensional support, since the weights are unequal. Positivity and trace one force agreement everywhere. [CODEX_ROUND.md §4](CODEX_ROUND.md) · [Uniqueness audit and independent rank-two example](REVIEW_codex_astra.md)

For the singlet input $B=P_{\psi_-}$, the PPT condition bounds its fidelity by $1/2$ since $(I/2-B)^\Gamma=P_{\Phi_+}$. Equality in the scalar log Jensen bound requires $\sigma\psi_-=\psi_-/2$. The other block is $\tau/2$, where $\tau$ is a triplet state. Saturation gives $\tau^\Gamma\Phi_+=\Phi_+/2$, equivalently $\operatorname{Tr}_B\tau=I/2$. The three imaginary antisymmetric coordinates in the triplet basis map independently to the three Pauli coordinates of that marginal. Hence $\tau$ is real symmetric. Conversely its real eigenvectors are maximally entangled, since their coefficient matrices are proportional to unitaries $uI+ivZ+iwX$. The equal mixture of the singlet and any such eigenvector is separable, as any orthogonal maximally entangled pair is locally equivalent to $\Phi_+,\Phi_-$. This proves exhaustion of the stated family, with $\operatorname{rank}\sigma=1+\operatorname{rank}\tau$. For an algebraic Bell input, the residual block can have algebraic entries or a transcendental entry at each of ranks one, two and three. For example use equal coordinate weights for algebraicity and, for a transcendental $z\in(0,1)$, the projector onto $(\sqrt z,\sqrt{1-z},0)$ or diagonal weights $(z,1-z,0)$ or $(z/2,(1-z)/2,1/2)$ for transcendence. The algebraic change of frame preserves these conclusions. [CODEX_ROUND.md §5](CODEX_ROUND.md) · [Symbolic triplet check](classII.py)

### Explicit transcendence examples and an interval for the value

A rational full-rank example has outer diagonal entries $1/10,1/20$ and inner block $\bigl(\begin{smallmatrix}1/2&1/4\\1/4&7/20\end{smallmatrix}\bigr)$ in the computational order. Its partial transpose has a principal determinant $-23/400$. Its spectrum is simple and it has no maximally entangled eigenvector, excluding both normal forms. Such algebraic inputs with a transcendental CSS entry are dense in the entangled state space because the closures of the two local-unitary families have dimension at most nine in the 15-dimensional state space. In the entangled real single-coherence family the same eigenvector test works on the dense simple-spectrum locus with unequal coherent-block diagonals. The decimal value printed by the numerical solver is an estimate. [PROOF.md, Corollary 3](PROOF.md) · [Numerical check](certify.py)

For the rank-two input $\rho_{\rm GH}=(P_{00}+P_\psi)/2$, where $\psi=\sqrt{3/10}\,|01\rangle+\sqrt{7/10}\,|10\rangle$, the Krawczyk operator maps a radius-$10^{-40}$ parameter box strictly into its interior in 80-digit interval arithmetic. The parameterization imposes the partial-transpose kernel exactly. The verified signs give a positive definite $\sigma$ and positive multiplier, so the zero gives a global optimizer by convexity. Its commutator entry lies in $(0.00248861,0.00248862)$, and the full-rank commutation obstruction therefore implies a transcendental entry. The uniqueness proof applies to this input. Evaluating $-\log 2-\operatorname{Tr}\rho_{\rm GH}\log\sigma$ on the enlarged box, including rounding of the saved center, yields the outward interval
```text
[0.0740281355968249852003757761286724564009622,
 0.0740281355968249852003757761286724564025133]
```
in nats. The AI reviews report a separate Arb check with a different parameterization giving a consistent, wider enclosure. The 50-digit point estimate in the earlier draft is numerical. [PROOF.md, Corollaries 5 and 7](PROOF.md) · [Krawczyk certificate](krawczyk_gh.py) · [Value enclosure](ree_interval_gh.py) · [Round-two audit](REVIEW_sonnet_round2.md) · [Round-three audit](REVIEW_sonnet_round3.md)

## Open problems

The original closed-form problem for $E_R$ on arbitrary two-qubit states remains unresolved here. Even within full-rank entangled real single-coherence $X$ states, pointwise transcendence of optimizer entries at algebraic inputs leaves elementarity in the input variables open. On that family the symmetry-reduced CSS lies in the real block space with two scalar outer blocks and a symmetric $2\times2$ inner block. By uniqueness, continuity and the envelope derivative,
$$
D(E_R+S)(\rho)[T]=-\operatorname{Tr}(T\log\sigma(\rho))
$$
for trace-zero perturbations $T$ in the block space. The pairings recover the traceless part of $\log\sigma$, and exponentiation and trace normalization recover $\sigma$. Conversely the CSS entries determine the value by taking matrix logarithms. This gives local equivalence of elementary formulas on open sets of constant eigenvalue multiplicities. A differential-algebraic obstruction for the resulting optimizer function remains to be established. The classification also leaves open the rank stratification of CSSs with transcendental entries as the input varies. [CODEX_ROUND.md §6](CODEX_ROUND.md) · [AI audit](REVIEW_codex_astra.md)

## Reproduction

Run the commands from a writable copy of the accompanying files with Python 3.12. The exact rational check needs only the standard library. The symbolic and interval checks were rerun with SymPy 1.14.0 and mpmath 1.3.0. The optional numerical checks also used NumPy 2.5.5, SciPy 1.18.1, CVXPY 1.9.3 and Clarabel 0.11.1.

```sh
python -m pip install sympy mpmath numpy scipy cvxpy clarabel
python codex_rank_checks.py
python classII.py
python krawczyk_gh.py
python check_kformula.py
python ree_interval_gh.py
```

The rational script checks examples at CSS ranks two, three and four. The Krawczyk script takes its initial guess from `certificate_rho_gh.json`, with exact input constants enclosed independently of that guess. Check that `krawczyk_contained`, `all_positive` and `commutator_nonzero` print true. It writes `krawczyk_gh_out.json` for the next two commands. The final command writes `ree_interval_gh_out.json` with the enclosed value.

```sh
python certify.py ex
python certify.py gh
python certify.py chen
python findpoly_test.py
python rank2_check.py
python rank3_class_check.py
python lemmaD_check.py
python productkernel_check.py
python lemma_checks.py
```

These optional scripts are numerical diagnostics, including the low-degree relation guesses and the solver's fitted ranks. `certify.py` writes `certify_out_<case>.json`. The reviewed proof arguments establish the general results. The public export includes redacted review and search records. [Problem statement and earlier literature notes](STATEMENT.md)

## AI use

This work was produced and checked with AI tools, including OpenAI Codex models gpt-6.2-astra and gpt-6.2-sol and Anthropic Claude. The accompanying referee reports are AI-generated audits. The work has not been reviewed by a human expert or formally verified in a proof assistant.

## References

1. O. Krüger and R. F. Werner (eds.), *Some Open Problems in Quantum Information Theory*, Problem 8, pp. 30–31 (2005). [arXiv:quant-ph/0504166](https://arxiv.org/abs/quant-ph/0504166)
2. A. Peres, *Separability Criterion for Density Matrices*, Phys. Rev. Lett. **77**, 1413 (1996). [arXiv:quant-ph/9604005](https://arxiv.org/abs/quant-ph/9604005)
3. M. Horodecki, P. Horodecki and R. Horodecki, *Separability of Mixed States: Necessary and Sufficient Conditions*, Phys. Lett. A **223**, 1–8 (1996). [arXiv:quant-ph/9605038](https://arxiv.org/abs/quant-ph/9605038)
4. V. Vedral and M. B. Plenio, *Entanglement Measures and Purification Procedures*, Phys. Rev. A **57**, 1619 (1998). [arXiv:quant-ph/9707035](https://arxiv.org/abs/quant-ph/9707035)
5. E. M. Rains, *An Improved Bound on Distillable Entanglement*, Phys. Rev. A **60**, 179 (1999), Theorem 9. [arXiv:quant-ph/9809082](https://arxiv.org/abs/quant-ph/9809082)
6. T. Hiroshima and M. Hayashi, *Finding a Maximally Correlated State*, Phys. Rev. A **70**, 030302(R) (2004). [Journal article](https://doi.org/10.1103/PhysRevA.70.030302)
7. S. Ishizaka, *Analytical Formula Connecting Entangled State and the Closest Disentangled State*, Phys. Rev. A **67**, 060301(R) (2003). [arXiv:quant-ph/0301107](https://arxiv.org/abs/quant-ph/0301107)
8. X.-Y. Chen, L.-M. Meng, L.-Z. Jiang and X.-J. Li, *Relative Entropy of Entanglement of a Kind of Two-Qubit Entangled States*, Chin. Phys. Lett. **22**, 2755–2758 (2005). [arXiv:quant-ph/0502036](https://arxiv.org/abs/quant-ph/0502036)
9. A. Miranowicz and S. Ishizaka, *Closed Formula for the Relative Entropy of Entanglement*, Phys. Rev. A **78**, 032310 (2008). [arXiv:0805.3134](https://arxiv.org/abs/0805.3134)
10. H. Kim, M.-R. Hwang, E. Jung and D. Park, *Difficulties in Analytic Computation for Relative Entropy of Entanglement* (2010). [arXiv:1002.4695](https://arxiv.org/abs/1002.4695)
11. D. Park, *Relative Entropy of Entanglement for Two-Qubit State with z-Directional Bloch Vectors*, Int. J. Quantum Inf. **8**, 869 (2010). [arXiv:1005.4777](https://arxiv.org/abs/1005.4777)
12. S. Friedland and G. Gour, *An Explicit Expression for the Relative Entropy of Entanglement in All Dimensions*, J. Math. Phys. **52**, 052201 (2011). [arXiv:1007.4544](https://arxiv.org/abs/1007.4544)
13. M. W. Girard, G. Gour and S. Friedland, *On Convex Optimization Problems in Quantum Information Theory*, J. Phys. A **47**, 505302 (2014). [arXiv:1402.0034](https://arxiv.org/abs/1402.0034)
14. E. Jung and D. Park, *REE From EOF*, Quantum Inf. Process. **14**, 531–546 (2015). [arXiv:1404.7708](https://arxiv.org/abs/1404.7708)
15. M. Boyer, R. Liss and T. Mor, *Geometry of Entanglement in the Bloch Sphere*, Phys. Rev. A **95**, 032308 (2017). [arXiv:1608.00994](https://arxiv.org/abs/1608.00994)
16. R. Liss, T. Mor and A. Winter, *Geometry of Entanglement and Separability in Hilbert Subspaces of Dimension up to Three*, Lett. Math. Phys. (2024). [Journal article](https://doi.org/10.1007/s11005-024-01816-w)
