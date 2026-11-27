# Algebraic closest separable states of two qubits

**Outcome: FULL PROOF DRAFT for the all-ranks CSS classification.** This is a paper proof with exact rational example checks. It uses the previously reviewed full-rank and rank-3 results in [PROOF.md](PROOF.md). The non-elementarity of the REE remains open in this round.

## Problem and literature

> “The problem is to find a closed formula for this quantity for systems consisting of two qubits.”
>
> [IQOQI, Open Quantum Problem 8](https://oqp.iqoqi.oeaw.ac.at/qubit-formula-for-relative-entropy-of-entanglement)

The quantity is $E_R(\rho)=\min_{\sigma\in\mathrm{Sep}}D(\rho\|\sigma)$. Here $D(\rho\|\sigma)=\operatorname{Tr}\rho(\log\rho-\log\sigma)$ on support inclusion and is $+\infty$ otherwise. Sep is the trace-one positive semidefinite (PSD) set with PSD partial transpose in this dimension. This round asks which CSS ranks admit a minimizer with algebraic entries for each algebraic input. [Prior statement and definitions](STATEMENT.md).

The literature check on 2026-11-26 used arXiv and indexed citing papers for 2024–2026 with the terms “relative entropy of entanglement”, “closest separable state”, “two qubit”, “rank two”, “uniqueness”, and “algebraic” or “transcendental”. The indexed novelty queries combined those terms with Zenodo, GitHub (including openai/math), Preprints.org, OpenReview, hexagonmath.org, ResearchGate and Google Scholar domain filters. [NOVELTY.md](NOVELTY.md) records the prior worker’s additional repository and archive checks. This search located the known maximal-correlation formula, the geometry of product vectors in two-dimensional subspaces, the inverse optimality results, and Bell-state nonuniqueness. It did not locate the rank-2 necessity or general mixed-state uniqueness statements below. The indexed searches have limited coverage, and this draft makes no priority claim.

- The maximal-correlation and pure-state CSS constructions have precedents in Rains and Vedral–Plenio. The classification of two-dimensional supports by product vectors is studied by Boyer, Liss and Mor. The proof below uses just the elementary span and tangent conditions. [Rains](https://arxiv.org/abs/quant-ph/9809082), [Vedral–Plenio](https://arxiv.org/abs/quant-ph/9707035), [Liss–Mor–Winter, 2024, Theorem 1](https://link.springer.com/article/10.1007/s11005-024-01816-w).
- The supported matrix logarithm derivative and supporting-hyperplane criterion are in the inverse-problem framework of Girard–Gour–Friedland, §2.2. The full-rank inverse formula and Bell-state nonuniqueness appear in Miranowicz–Ishizaka, §VII. Friedland–Gour prove uniqueness for full-rank inputs. [Girard–Gour–Friedland](https://arxiv.org/abs/1402.0034), [Miranowicz–Ishizaka](https://arxiv.org/abs/0805.3134), [Friedland–Gour](https://arxiv.org/abs/1007.4544).
- The equal-diagonal single-coherence class and its Horodecki-type subfamily have known witnesses. Park derives implicit equations for more general single-coherence states. [Chen et al.](https://arxiv.org/abs/quant-ph/0502036), [Kim et al., Eq. (5.8)](https://arxiv.org/abs/1002.4695), [Park](https://arxiv.org/abs/1005.4777).

## Classification

Write $P_v=|v\rangle\langle v|$, $\psi_\pm=(|01\rangle\pm|10\rangle)/\sqrt2$, and $B_i$ for the four Bell projectors. A state or operator is **algebraic** when all its entries are algebraic complex numbers. All normal forms in the table are up to local unitaries. Define the Chen form by its weights $(A_1,A_4,r_+,r_-)$ in the ordered basis $(00,11,\psi_+,\psi_-)$. The weights are nonnegative and sum to one. Local phase and bit flips permit $r_+>r_-$ for entangled Chen states and interchange $A_1,A_4$.

For an **entangled algebraic** $\rho$, the following list is necessary and sufficient for the existence of an algebraic CSS of the indicated rank.

| CSS rank | Inputs |
| --- | --- |
| 1 | None. |
| 2 | Every pure entangled state, and every rank-2 state supported on the span of $00,11$ in local orthonormal bases. |
| 3 | Rank-3 Bell-diagonal states, and Chen states with $r_-=0$, $r_+>0$. The latter include rank-2 Horodecki states and the pure Bell state. |
| 4 | Full-rank Bell-diagonal or Chen states, rank-3 Chen states with $A_1=0<A_4$ and $r_+>r_->0$, and pure Bell states. |

The rank-2 condition also characterizes existence of a rank-2 CSS for inputs with transcendental entries. Every two-qubit input except a pure maximally entangled state has a unique CSS. Thus for an entangled algebraic input outside the table, its unique CSS has at least one transcendental entry. For a pure algebraic Bell state, ranks 2, 3 and 4 each admit both algebraic and transcendental CSSs, described below. A separable input has the unique CSS $\rho$, of its own rank.

## 1. Optimality on a singular support

Let $\sigma$ be a PPT state with $R=\operatorname{supp}\rho\subseteq S=\operatorname{supp}\sigma$, and let $f_\rho(\omega)=-\operatorname{Tr}\rho\log\omega$. A minimizer always satisfies this inclusion because $f_\rho(I/4)$ is finite. Let $W$ equal $D\log(\sigma_S)[\rho_S]$ on $S$ and zero on $S^\perp$. Then
$$
 \sigma\text{ is a CSS}\quad\Longleftrightarrow\quad
 \operatorname{Tr}(W\omega)\le 1\quad\text{for every PPT state }\omega . \tag{1}
$$
In particular it suffices to have $I-W=P+Q^\Gamma$ with $P,Q\succeq0$, where $\Gamma$ transposes the second subsystem. Also, $W\succeq0$ by the resolvent formula for $D\log$.

Here is the rank-independent derivative argument. In the decomposition $S\oplus S^\perp$, the segment $(1-t)\sigma+t\omega$ has top block $A_t=(1-t)\sigma_S+t\omega_{SS}$, off-diagonal block $tB$, and bottom block $tD$, with $D\succeq0$. For $s>0$, the compressed resolvent is
$$
 \big(A_t+sI-t^2 B(tD+sI)^{-1}B^\dagger\big)^{-1}.
$$
Positivity of $\omega$ implies $B(\ker D)=0$, by testing its quadratic form on $(u,cv)$ with $v\in\ker D$ and scalar $c$. If $D=0$, the correction is zero. Otherwise, for $d$ the smallest positive eigenvalue of $D$, the norm of the correction inside the inverse is at most $t^2\|B\|^2/(td+s)$. This is $O(t)$ uniformly in $s$, so the two matrices being inverted have smallest eigenvalue at least $a/2+s$ for small $t$, where $a=\lambda_{\min}(\sigma_S)>0$. The difference of their inverses is at most
$t^2\|B\|^2/[(td+s)(a/2+s)^2]$, which integrates on $s\in(0,\infty)$ to $O(t^2\log(1/t))$. The trace of the logarithm integral against $\rho$ is finite along this segment for $0\le t<1$ since its support contains $S$.

It follows that the right derivative is $-\operatorname{Tr}(W(\omega-\sigma))$, by differentiating the logarithm of $A_t$ on $S$ and using self-adjointness of $D\log(\sigma_S)$. Also $\operatorname{Tr}(W\sigma)=\operatorname{Tr}(\rho_S D\log(\sigma_S)[\sigma_S])=1$. Convexity of $f_\rho$ on PPT states proves (1), including when a segment endpoint has infinite objective.

## 2. Rank two

A separable rank-1 state is a product projector. An entangled input cannot have its support contained there.

Suppose $\sigma$ is a rank-2 CSS of an entangled state. A separable decomposition of $\sigma$ yields two independent unit product vectors $u,v$ spanning $S$. Both attain equality in (1) because $\operatorname{Tr}(W\sigma)=1$ and each term in the decomposition has expectation at most one. The local factors of $u,v$ must be independent on each side. A common factor on either side would make every state supported on $S$ separable.

Take $u=00$ by local unitaries. At this product maximizer of $\langle u|W|u\rangle$, vary the first factor towards $|1\rangle$ and towards $i|1\rangle$. The real and imaginary parts of $\langle10|W|00\rangle$ vanish. Varying the second factor gives $\langle01|W|00\rangle=0$. Together with the value one at $u$, this yields
$$
 (W-I)u\in\mathbb C|11\rangle\cap S.
$$
If $11\notin S$, the Hermitian operator $W_S-I_S$ kills $u$ and is a real scalar on the one-dimensional complement of $u$ in $S$. Its expectation at $v$ is zero and $v$ has a nonzero projection onto that complement. The scalar therefore vanishes. Invertibility of $D\log(\sigma_S)$ on Hermitian operators (all its divided differences are positive) then gives $\rho_S=\sigma_S$, a contradiction. Hence $11\in S$ and $S=\operatorname{span}\{00,11\}$. Equivalently the two product lines in $S$ have orthogonal local factors on both sides. In particular orthogonality of the product vectors alone is insufficient.

Conversely suppose that $\rho$ has block $\left(\begin{smallmatrix}p&c\\\bar c&q\end{smallmatrix}\right)$ on $00,11$, with $p+q=1$ and $c\ne0$. Positivity implies $p,q>0$ and $|c|\le\sqrt{pq}$. Set $\sigma=pP_{00}+qP_{11}$. In (1) the diagonal of $W_S$ is $(1,1)$ and the upper off-diagonal is $k=c\,g(p,q)$, where $g(p,q)=(\log p-\log q)/(p-q)$, with $g(p,p)=1/p$. Writing $x=\tfrac12\log(p/q)$ gives $\sqrt{pq}\,g=x/\sinh x\le1$, with limit one at zero. Thus
$$
 I-W=Q^\Gamma,\qquad
 Q=P_{01}+P_{10}-k|01\rangle\langle10|-\bar k|10\rangle\langle01|\succeq0.
$$
This proves optimality by (1) and gives $E_R(\rho)=S(\sigma)-S(\rho)$ in this class, with $S$ the von Neumann entropy. Every entangled pure state is of this form in Schmidt bases.

For algebraic $\rho$, the local unitaries and the weights in any of the displayed algebraically defined normal forms can be chosen algebraic. Indeed unitarity, the matrix equalities, and the signs and ranks in the particular normal form are polynomial equalities and inequalities in real and imaginary parts. If there is a real witness, the same existential statement holds over the real algebraic numbers by real-closed-field transfer, with the entries of $\rho$ as algebraic parameters. In particular the constructed rank-2 $\sigma$ is algebraic. The same observation applies to the explicit witnesses below.

## 3. Ranks three and four

**Rank three.** This is Theorem 6 of [PROOF.md](PROOF.md). For clarity, in the $r_-=0$ Chen case put $\lambda=r_+$, $p=A_1+\lambda/2$, $q=A_4+\lambda/2$, and $h=\lambda/(2pq)-1$. Then $\sigma$ with weights $(p^2,q^2,2pq,0)$ is PPT, with partial-transpose kernel vector $v=q|00\rangle-p|11\rangle$. Its compressed derivative verifies
$$
 I-W=(1-h)P_{\psi_-}+\frac{h}{pq}(|v\rangle\langle v|)^\Gamma ,
$$
where $v$ is unnormalized. Indeed the diagonal of the right-hand side in the ordered Chen basis is $(h q/p,h p/q,-h,1)$. The first two entries equal $1-A_1/p^2$ and $1-A_4/q^2$, because $p^2-hpq=p-\lambda/2$ and $q^2-hpq=q-\lambda/2$. Entanglement implies $\lambda>2pq$ since $\lambda^2>4A_1A_4$. Also $4pq-\lambda=4A_1A_4+\lambda(1-\lambda)\ge0$, so $0<h\le1$. This gives the algebraic rank-3 witness directly from (1). For rank-3 Bell-diagonal inputs the Bell-diagonal witness has weight $1/2$ on the dominant Bell vector and redistributes the other $1/2$ proportionately among the remaining positive weights. Both constructions agree with Theorem 6.

**Rank four, necessity.** By Theorems 1–2 of [PROOF.md](PROOF.md), an algebraic full-rank CSS gives a commuting triple and
$$
 \rho=\sigma(I-\mu H),\qquad
 H=(|\phi\rangle\langle\phi|)^\Gamma,\quad \mu>0,
$$
where $\phi$ spans $\ker\sigma^\Gamma$. Its Schmidt coefficients are $a\ge b>0$. For a singular input, positivity of $\rho$ and invertibility of the commuting $\sigma$ imply $\mu=1/\lambda_{\max}(H)$. In Schmidt bases the spectrum of $H$ is $a^2,b^2,ab,-ab$. When $a>b$ the top eigenspace is the line of $00$; in the common Chen frame the input therefore has weights $(0,d,r_+,r_-)$, with $d,r_+,r_->0$. A local phase makes $r_+>r_-$, which is strict by entanglement. When $a=b$, the top eigenspace is the three-dimensional symmetric subspace. The only remaining input eigenvector is the singlet, giving a pure Bell state. For full-rank $\rho$, Theorems 1–2 already give the two classes in the table.

**Rank four, sufficiency.** Theorem 3 of [PROOF.md](PROOF.md) handles full-rank inputs. For rank-3 Chen weights $(0,d,r_+,r_-)$ as above, set $t=(r_+-r_-)/(1+d)\in(0,1)$ and take
$$
 (s_1,s_4,s_+,s_-)=\left(
 \frac{t^2 d}{1-t^2},\ \frac{d}{1-t^2},\
 \frac{r_+}{1+t},\ \frac{r_-}{1-t}\right).
$$
All four are positive, and the sum is one since $r_++r_-=1-d$ and $r_+-r_-=t(1+d)$. Moreover $s_+-s_-=2td/(1-t^2)=2\sqrt{s_1s_4}$, giving PPT and the partial-transpose kernel $\phi=(|00\rangle-t|11\rangle)/\sqrt{1+t^2}$. The matrices $\sigma^{-1}\rho$ and $I-(1+t^2)(P_\phi)^\Gamma$ are both diagonal in the ordered basis with eigenvalues $0,1-t^2,1+t,1-t$. They coincide with $W$ because $\rho$ and $\sigma$ commute. Equation (1) proves optimality, and the formula is rational in the input weights. For a pure Bell input the Bell-diagonal weights $(1/2,1/6,1/6,1/6)$ give the full-rank algebraic witness, as shown in §5.

## 4. Uniqueness

For two CSSs $\sigma_1,\sigma_2$, their midpoint $M$ is also a CSS. Write $K=\sqrt\rho$ and $F=\sigma_1-\sigma_2$. At a fixed $s>0$, let $A=\sigma_1+sI$, $B=\sigma_2+sI$, and $C=M+sI$. The traced gap for the inverse is
$$
 \operatorname{Tr}\rho\left(\frac{A^{-1}+B^{-1}}2-C^{-1}\right)
 =\frac12\big\|A^{1/2}(A^{-1}-C^{-1})K\big\|_F^2+
  \frac12\big\|B^{1/2}(B^{-1}-C^{-1})K\big\|_F^2 .
$$
This is obtained by expanding the squares and using $(A+B)/2=C$. The logarithm resolvent integral of the gap is zero by optimality and finiteness of the three objectives. Since its integrand is continuous and nonnegative on $s>0$, both terms are zero at every $s$, giving $F(M+sI)^{-1}K=0$. Expansion at infinity yields $FM^nK=0$ for all $n\ge0$.

If $F\ne0$, its Hermiticity and zero trace imply $\operatorname{rank}F\ge2$. Also $R=\operatorname{supp}\rho\subseteq\ker F$, so mixed inputs can only violate uniqueness at $\operatorname{rank}\rho=2$, with $\ker F=R$. Since $FMK=0$, $R$ reduces $M$. For PSD endpoints $\operatorname{supp}F\subseteq\operatorname{supp}M$, and the latter also contains $R$. As $\operatorname{supp}F=R^\perp$ in this case, $M$ is full rank. Now
$$
 D\log(M)[\rho]=\int_0^\infty (M+sI)^{-1}\rho(M+sI)^{-1}\,ds
$$
is positive definite on $R$ and zero on $R^\perp$. Its rank is exactly two. For entangled $\rho$, the full-rank CSS condition (Lemma A of [PROOF.md](PROOF.md)) gives $D\log(M)[\rho]=I-\mu H$ with $\mu>0$. The top eigenvalue of $H$ has multiplicity one or three as in §3. Positivity of $I-\mu H$ therefore permits nullity only zero, one or three, contradicting rank two. Separable inputs have the unique optimum $\rho$ by the equality case of relative entropy.

For a pure nonmaximally entangled input, take $\sigma_1$ to be its rank-2 Schmidt-diagonal CSS from §2. The same zero-gap argument gives $F(\sigma_1+sI)^{-1}K=0$, because $A^{-1}K=C^{-1}K$. Hence $F$ annihilates $\psi$ and $\sigma_1\psi$, which span its support since the Schmidt weights are distinct and positive. The other CSS agrees on this two-dimensional support, where it already has trace one. Its positivity forces its complementary block to vanish, so it equals $\sigma_1$.

## 5. The pure Bell exception

Take the input to be the singlet projector $B=P_{\psi_-}$ by local unitaries. Its fidelity with a PPT state satisfies $\langle\psi_-|\sigma|\psi_-\rangle\le1/2$ since $(I/2-B)^\Gamma=P_{\Phi_+}$ and $\sigma^\Gamma\succeq0$. Here $\Phi_\pm=(|00\rangle\pm|11\rangle)/\sqrt2$. Scalar Jensen for $\log$ applied to the spectral probabilities in $\psi_-$ bounds $\langle\psi_-|\log\sigma|\psi_-\rangle\le\log(1/2)$. Bell-diagonal states with weight $1/2$ on $B$ attain it. Strictness of scalar Jensen gives the following equivalence on PPT states.
$$
 \sigma\text{ is a CSS }\quad\Longleftrightarrow\quad
 \sigma\psi_-=\psi_-/2 .
$$
Equivalently every CSS is $\sigma=(B+\tau)/2$, with $\tau$ a state on the triplet subspace that is real symmetric in the ordered basis $(\Phi_+,i\Phi_-,i\psi_+)$. To see necessity, saturation of the PPT bound gives $\sigma^\Gamma\Phi_+=0$, or $\tau^\Gamma\Phi_+=\Phi_+/2$. Symmetry of the triplet on the right tensor indices yields $\tau^\Gamma\Phi_+=\operatorname{vec}(\operatorname{Tr}_B\tau)/\sqrt2$, so $\operatorname{Tr}_B\tau=I/2$. The coefficient matrices for the triplet basis are $I,iZ,iX$, each divided by $\sqrt2$. Their Hermitian cross products cancel for the real symmetric part of $\tau$. The three imaginary antisymmetric coordinates contribute independently in the three Pauli directions. Since the diagonal contributes $I/2$, the vanishing Pauli components force $\tau$ to be real symmetric.

Conversely diagonalize a real symmetric $\tau$ in real orthonormal triplet vectors. A real unit vector of coefficients $(u,v,w)$ represents a maximally entangled state because $uI+ivZ+iwX$ is unitary. Each such triplet vector is orthogonal to the singlet. Any pair of orthogonal maximally entangled vectors can be made $\Phi_+,\Phi_-$ by local unitaries. After the first is made $\Phi_+$, the second is $(V\otimes I)\Phi_+$ with $V$ a traceless two-by-two unitary, which can be diagonalized by conjugation while fixing $\Phi_+$ via $U\otimes\bar U$. The equal mixture of the pair is then separable. Thus $(B+\tau)/2$ is separable by mixing these pair witnesses, and is a CSS.

For algebraic input take the local frame algebraic as in §2. A CSS in this frame is algebraic exactly when the real symmetric matrix of $\tau$ is algebraic, and its rank is $1+\operatorname{rank}\tau$. For each of ranks 1, 2 and 3 of $\tau$, an algebraic example uses equal weights on that number of coordinate directions. For a transcendental $z\in(0,1)$, examples of the same three ranks use the projector onto $(\sqrt z,\sqrt{1-z},0)$, or diagonal weights $(z,1-z,0)$ and $(z/2,(1-z)/2,1/2)$, respectively.

## 6. Verification and optional value problem

The existing unmodified rank-2 convex-solver script produced agreement within $1.2\times10^{-6}$ in REE for three maximally correlated samples. In one non-biorthogonal example its approximate minimizer had four positive eigenvalues, the smallest about $1.9\times10^{-5}$. These are floating-point checks only. That run was stopped after the platform denied changing the process priority with `nice -n 10`. No numerical rank decision is used in the proof.

[The exact check script](codex_rank_checks.py) uses Python standard-library rational arithmetic and verifies support, PPT, entanglement, and the primal–dual identity in (1) for three rational examples with CSS ranks 2, 3 and 4. It also checks the product-span minor criterion with both, one, or neither local overlap zero. The paper arguments above cover the general cases. An independent read-only referee within this research session checked the rank-2 tangent argument and boundary formulas and supplied the general mixed-state uniqueness argument. The external Astra wrapper was not used, in keeping with the local-only delivery constraint. This draft has no Lean formalization.

On the optional question, there is a reduction at the level of function germs. On the full-rank open entangled real six-element X family, conjugations by $u_s\otimes u_s$ with $u_s=\operatorname{diag}(1,e^{is})$ and entrywise complex conjugation fix the input and preserve the separable set and objective. They fix the CSS by uniqueness, so it lies in the same real block matrix space. Thus $\log\sigma$ lies in the five-dimensional real linear space of the block matrices, whose trace-zero part is the four-dimensional input tangent space. Write $G(\rho)=E_R(\rho)+S(\rho)$. For a trace-zero variation $H$ in that space,
$$
 DG(\rho)[H]=-\operatorname{Tr}(H\log\sigma(\rho)).
$$
For this envelope identity, full-rank $\rho$ in a sufficiently small neighborhood satisfies $\rho\succeq\epsilon I$. The comparison with $I/4$ bounds the objective by $\log 4$, so $\sigma(\rho)$ stays uniformly positive. Indeed $-\log\sigma\succeq0$, so $-\epsilon\log\lambda_{\min}(\sigma)\le\log 4$. Compactness and uniqueness then give continuity of the optimizer, and comparing the two old and new optimizers gives the derivative.

In linear coordinates on the trace-one slice, the gradient determines the traceless matrix $L=\log\sigma-(\operatorname{Tr}\log\sigma)I/4$ by a fixed trace Gram matrix. Then $\sigma=\exp(L)/\operatorname{Tr}\exp(L)$. Differentiation preserves elementary germs, and these fixed-size matrix exponentials and logarithms use algebraic spectral operations and scalar exponentials or logarithms on an open set of constant eigenvalue multiplicities. Hence elementary formulas for $E_R$ and for the CSS entries imply each other locally there. The remaining gap is a differential-algebraic obstruction to the optimizer as a function of the input. Transcendental optimizer entries at algebraic points do not supply that obstruction.
