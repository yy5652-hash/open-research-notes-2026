# Hypercontractivity for qubit erasure channels

Yi Yu (New York University)

## Abstract

We study the normalized Schatten norm inequality for tensor products of qubit erasure channels.  
Two exact diagonal examples reproduce the classical obstruction to the unrestricted correlation boundary, including a failure in the printed crossing range of Bao, Dong, Ou and Yao.  
Their crossing-range induction works with the actual classical one-bit condition and entrywise nonnegative norm compressions.  
For two qubits, a sorted product diagonal maximizes the erased moments at fixed positive spectrum, so admissibility is exactly classical.  
For arbitrary numbers of qubits, we derive explicit sufficient retention bounds above and below exponent two.  
At the classical boundary we prove local validity near a scalar input, including the sixth-order endpoint $q=2p+2$.  
The global three-qubit case $(p,q,r)=(3,6,2/5)$ remains unresolved here.

## Problem

Let $n\ge1$, $X\in M_{2^n}(\mathbb C)$, $1<p\le q<\infty$, and $r=1-\varepsilon\in[0,1]$, where $r$ is the probability of retaining a site. For a subset $S\subseteq[n]=\{1,\ldots,n\}$ of erased sites, let $\tau_S=2^{-|S|}\operatorname{Tr}_S$. Set $\|Y\|_{s,k}=(2^{-k}\operatorname{Tr}|Y|^s)^{1/s}$ on $k$ qubits, with $|Y|=(Y^*Y)^{1/2}$, and use absolute value on scalars. The inequality is

$$
 F_{n,q,r}(X):=\sum_{S\subseteq[n]}r^{n-|S|}(1-r)^{|S|}
       \|\tau_S X\|_{q,n-|S|}^{q}\ \le\ \|X\|_{p,n}^{q}.
 \tag{1}
$$

Here $\tau_\varnothing X=X$, and powers with exponent zero are one, including at the endpoints of $r$. Equation (1) is Eq. (10) of Bao, Dong, Ou and Yao, *Hypercontractivity for Quantum Erasure Channels via Variable Multipartite Log-Sobolev Inequality*, also published in *IEEE Transactions on Information Theory*. Their §1.3 asks about the range $p>2$ and sharpening the retention exponent. The unrestricted proposal examined here was that (1) holds for all the parameters above whenever $r\le(p-1)/(q-1)$. That proposal is withdrawn. A remaining question is whether the actual classical one-bit admissible region suffices for every quantum tensor power. [arXiv:2311.14321v2, Eq. (10) and §1.3](https://arxiv.org/html/2311.14321v2) · [Journal DOI](https://doi.org/10.1109/TIT.2025.3566485)

For a retained set $R=[n]\setminus S$, write $w_R=r^{|R|}(1-r)^{n-|R|}$, $T(X)_R=\tau_{R^c}X$, and $E_R X=(T(X)_R)\otimes I_{R^c}$, with tensor factors placed in site order. Give the output direct sum the trace $\omega_r(Y)=\sum_R w_R\,2^{-|R|}\operatorname{Tr}Y_R$ and write $\tau=2^{-n}\operatorname{Tr}$ on the input. Then $F_{n,q,r}(X)=\|T(X)\|_{q,\omega_r}^q$. For $0<r<1$, $T$ is unital, completely positive and trace preserving between these tracial algebras. For $r=0$, (1) follows from $|\tau X|\le\|X\|_{p,n}$. For $r=1$, the map is the identity and the classical criterion already excludes $p<q$.

## Prior work and exact reproductions

**Classical boundary.** The one-bit conditional expectation maps $f=(f_0,f_1)$ to $Kf=(f_0,f_1,(f_0+f_1)/2)$ with output probabilities $(r/2,r/2,1-r)$ and uniform input probabilities. This is (1) on a diagonal qubit. Nair and Wang’s Theorem 3 establishes precisely when the correlation boundary is attained. Taking their input exponent $lambda_1=p$ and dual output exponent $lambda_2=q/(q-1)$ turns $varepsilon-1/2\le3(\lambda_2-1)/2$ into $q\le2p+2$ at $r=(p-1)/(q-1)$. This classical obstruction predates the present work. Testing the nonnegative bit $(1+t,1-t)$ as $t\to0$ also gives the necessary quadratic condition $r\le(p-1)/(q-1)$. For smaller retention, admissibility means the actual one-bit norm bound $\|Kf\|_q\le\|f\|_p$ for every $f$. Convexity of the scalar $q$-moment makes that bound monotone in $r$, so the entire proposed interval is admissible in the classical case when $q\le2p+2$. [Nair–Wang, Theorem 3](https://staff.ie.cuhk.edu.hk/~cnair/pub/papers/HC/BEC.pdf)

The following rational witnesses reproduce the classical obstruction. For $X=\operatorname{diag}(x,0)$, the two sides are $r x^q/2+(1-r)(x/2)^q$ and $(x^p/2)^{q/p}$. Both rows use the proposed correlation boundary.

| $(p,q,r)$ | $x$ | Left side | Right side | Left minus right |
|---|---:|---:|---:|---:|
| $(3,9,1/4)$ | 2 | $259/4$ | $64$ | $3/4$ |
| $(3/2,6,1/10)$ | 4 | $1312/5$ | $256$ | $32/5$ |

The second witness contradicts Case 1 of Theorem 3.2 and the corresponding statement of Theorem 1.2 in the arXiv v2 and CWI manuscripts. The base case of Lemma D.3 invokes Nair–Wang without the extra boundary condition. [Bao et al., arXiv v2](https://arxiv.org/html/2311.14321v2) · [CWI manuscript](https://ir.cwi.nl/pub/35176/) · [Round 1, §1](public/CODEX_ROUND1.md#1--exact-witnesses-and-literature-status) · [Direct exact check](scripts/partial_trace_exact.py) · [Flagged exact check](scripts/flagged_exact.py)

**Crossing-range proof and square-retention bound.** Bao et al. supply the Appendix D induction, including the flagged-output formulation and the reduction from arbitrary inputs to positive semidefinite inputs. The corrected crossing-range theorem below reproduces their induction with two corrected hypotheses. Their Case 2 theorem establishes (1) for $1<p\le q\le2$ at $r\le[(p-1)/(q-1)]^2$. The differential argument in that proof uses Eq. (27) with $c=2$ in the subquadratic range. [Bao et al., §3 and Appendix D](https://arxiv.org/html/2311.14321v2#S3)

**Other ingredients reproduced here.** The two-qubit marginal constraints used below follow from Bravyi’s compatibility theorem. We rederive the needed inequalities by rank projections. King proved both the positive block norm-compression estimates in the crossing proof and the qubit depolarizing hypercontractivity used for an alternative $L^2$ anchor. The scalar tensorization uses the usual mixed-norm Minkowski argument. The exponent transfer uses standard spectral Jensen and Schatten Hölder and can also be obtained by tracial interpolation. [Bravyi](https://arxiv.org/abs/quant-ph/0301014) · [King, norm compression](https://arxiv.org/abs/quant-ph/0302069) · [King, depolarizing channels](https://arxiv.org/abs/1210.8412) · [Antezana–Massey–Stojanoff](https://arxiv.org/abs/math/0411442) · [Beigi](https://arxiv.org/abs/1306.5920)

Dong et al. study approximate tensorization for depolarizing semigroups and discuss erasure as an extension. Kundu and Lalonde use the printed erasure theorem in an application. The literature checks accompanying the two reviews found no matching earlier statement of the two-site erasure application, the explicit retention formulas, the fixed-size local proof, or the differential witness. The checks were limited and priority is undetermined. [Dong et al.](https://arxiv.org/abs/2606.17729) · [Kundu–Lalonde, Theorem 32](https://arxiv.org/html/2609.05122#S3.SS5) · [Round 1 AI review](public/REVIEW_of_CODEX_ROUND1.md) · [Round 2 AI review](public/REVIEW_of_CODEX_ROUND2.md)

## Corrected crossing-range theorem

For $1<p\le2\le q$, (1) holds at every $n\ge1$ if and only if $K$ contracts $L^p$ to $L^q$. In particular the correlation boundary holds in this range when $q\le2p+2$.

For arbitrary matrices, the positive polar block has diagonal blocks $|X^*|$ and $|X|$ and off-diagonal blocks $X,X^*$. Applying the erasure map blockwise preserves positivity. For a positive block matrix with diagonal blocks $C,E$ and off-diagonal block $Z$, write $Z=C^{1/2}WE^{1/2}$ with $\|W\|_\infty\le1$ by the Schur complement and a limit from invertible diagonal blocks. Hölder gives $\|Z\|_q\le\|C\|_q^{1/2}\|E\|_q^{1/2}$, also for the weighted output trace. Thus the estimate on positive inputs suffices for all inputs, including the blocks used by induction.

For the induction use ordinary unnormalized Schatten norms and the flagged erasure map $\Phi_m(X)=(\Pi^{1/(2q)})^{\otimes m}D^{\otimes m}(X)(\Pi^{1/(2q)})^{\otimes m}$, where $D(A)=A\oplus\operatorname{Tr}(A)/2$ and $\Pi=\operatorname{diag}(r,r,2(1-r))$. The base case follows by diagonalizing a positive qubit and using the actual classical bound, with factor $2^{1/q-1/p}$. For a positive input with first-site blocks $X_{ij}$, put $W_{ij}=\Phi_{n-1}(X_{ij})$. The first-site retained block is $r^{1/q}W$ and the erased block is $(2(1-r))^{1/q}(W_{11}+W_{22})/2$. Let $m_s(U)=(\|U_{ij}\|_s)_{ij}$. Compression at $q\ge2$ and the triangle inequality bound the combined norm by $\|\Phi_1(m_q(W))\|_q$. The induction bounds the entries of $m_q(W)$ by $2^{(n-1)(1/q-1/p)}m_p(X)$. Both compressions are positive semidefinite with nonnegative entries by King's result and the definition of the compressions. Increasing their diagonals first increases them in positive semidefinite order. Then increasing the nonnegative off-diagonal at fixed diagonals spreads the eigenvalues at fixed trace and increases the Schatten norm. The erased scalar is monotone in the diagonals. The one-site bound on $m_p(X)$ and King’s input compression at $p\le2$ give the factor $2^{n(1/q-1/p)}$, which is exactly normalized contraction. Tensoring a one-site witness with identities proves necessity. [Bao et al., Appendix D](https://arxiv.org/html/2311.14321v2#App4) · [Round 1, §5](public/CODEX_ROUND1.md#5--correction-of-the-crossing-range-base-case)

The Round 2 review also identifies a distinct defect in Lemma D.2 as printed. The positive semidefinite matrices $X=\begin{pmatrix}1&-1\\-1&1\end{pmatrix}$ and $Y=I$ satisfy entrywise $X\le Y$, yet $\|X\|_2=2>\sqrt2=\|Y\|_2$ in ordinary Schatten norms. The monotonicity argument above requires nonnegative entries, a condition met by the compressed matrices. [Round 2 AI review](public/REVIEW_of_CODEX_ROUND2.md)

## Two-qubit theorem

For $n=2$ and every $1<p\le q<\infty$, the admissible retention parameters are exactly those of the classical uniform bit. In particular (1) holds at $(p,q,r)=(3,6,2/5)$ for every complex $4\times4$ input.

For $X\succeq0$ with eigenvalues $\lambda_1\ge\cdots\ge\lambda_4$ and trace $s$, let $a,b$ be the top eigenvalues of its two unnormalized one-qubit marginals. Set $u=\lambda_1+\lambda_2$ and $v=\lambda_1+\lambda_3$. Then $u\ge v\ge s/2$. Each top marginal eigenvalue is the trace of $X$ against a lifted rank-two projector, so $a,b\le u$. The two lifted projectors commute and their sum is a rank-three projector plus a rank-one projector. Bounding the trace against a rank-$k$ projector by the sum of the $k$ largest eigenvalues gives $a+b\le u+v$. These are the marginal constraints inherited from Bravyi. Define $h(z)=z^q+(s-z)^q$, which is convex and increasing on $[s/2,s]$. If both $a,b\le v$, then $h(a)+h(b)\le h(u)+h(v)$. Otherwise take $a\ge b$ and bound by $h(a)+h(u+v-a)$, whose maximum on $[v,u]$ is at an endpoint. The sorted diagonal in the product basis realizes $(u,v)$ jointly. Thus it maximizes the sum of the equally weighted singleton moments at fixed spectrum, and the other terms in (1) are spectral invariants.

On that diagonal the erasure map is $K^{\otimes2}$. For a two-bit input, apply $K$ in the second bit to get $g(x,y')$. The first-bit contraction bounds the output norm by $\|g\|_{L^q_{y'}(L^p_x)}$. Minkowski bounds this by $\|g\|_{L^p_x(L^q_{y'})}$, and the second-bit contraction bounds the latter by the input norm. Positivity gives $|Kf|\le K|f|$. The polar-block extension proves the matrix statement and identity embedding gives necessity. At the specified point, for a nonnegative bit $(m+d,m-d)$ the right side minus the left side of (1) is exactly $d^4(15m^2-2d^2)/5\ge0$. [Round 1, §§2–3](public/CODEX_ROUND1.md#3--exact-certificate-for-all-two-qubit-inputs) · [Direct exact check](scripts/partial_trace_exact.py) · [Flagged exact check](scripts/flagged_exact.py)

## Failure of the exponent-one differential extrapolation

For $n=1$, $X=\operatorname{diag}(1,0)$, $q=6$ and $r=2/5$, substituting $c=1$ into Bao et al.’s Eq. (27) gives moment $M=67/320$. Its entropy side is $M\log(1/M)-(3/320)\log 64$ and its energy side is $(6/5)(2/5)(1/2-1/64)=93/400$. Since $M<1/4$, the entropy is greater than $(29/80)\log2>29/120$, using strict Jensen on $\int_1^2 dx/x$. The excess is greater than $11/1200$. This counterexample concerns the proposed extrapolation of the differential estimate. The two-qubit norm inequality at these exponents and retention holds by the theorem above. [Bao et al., Eq. (27)](https://arxiv.org/html/2311.14321v2#S3) · [Round 1, §4](public/CODEX_ROUND1.md#4--local-expansion-and-the-differential-route) · [Flagged exact check](scripts/flagged_exact.py)

## All-size sufficient retention bounds

For $Q>2$ define the exact classical $2\to Q$ threshold

$$
 R_2(Q)=\inf_{0<t\le1}\frac{(1+t^2)^{Q/2}-1}{\tfrac12((1+t)^Q+(1-t)^Q)-1}.
$$

The formula follows by normalizing a nonnegative bit to mean one. The denominator is positive for $t>0$. The quotient tends to $1/(Q-1)$ at zero, and Nair–Wang supply equality with that upper bound for $2<Q\le6$. The following explicit sufficient bounds hold for all $n$ and all complex inputs.

- For $2<p<q$, $r\le R_2(2q/p)$ suffices. For $q\le3p$ this is $r\le p/(2q-p)$, giving $r\le1/3$ at $(p,q)=(3,6)$.
- For $1<p<q<2$, $r\le q(p-1)/(pq+q-2p)$ suffices. Put $h=(p-1)/(q-1)$ and $v=q-1$. The new sufficient threshold is $h(1+v)/(2+hv-h)$, strictly between the published square bound $h^2$ and the classical threshold $h$. Indeed $1+v-h(2+hv-h)=(1-h)^2+v(1-h^2)>0$, and $(1+v)-(2+hv-h)=-(1-v)(1-h)<0$. At $(p,q)=(4/3,3/2)$ the three thresholds are $4/9<3/5<2/3$.

To see the exponent transfer, let $L$ be unital and completely positive between finite-dimensional tracial algebras. If $\|L\|_{a\to b}\le1$ and $s\ge1$, scalar Jensen in each eigenvector state of $LZ$ for $Z\succeq0$ gives $\|LZ\|_{sb}^s\le\|L(Z^s)\|_b$. Indeed, for a corresponding eigenvalue $\lambda$ and eigenvector $u$, $\lambda^{sb}\le\langle u,L(Z^s)u\rangle^b\le\langle u,(L(Z^s))^b u\rangle$ by two scalar Jensen steps. Summing with trace weights proves the comparison, so $\|LZ\|_{sb}^s\le\|Z\|_{sa}^s$. The polar block extends the estimate to all inputs. For the superquadratic bound apply this to the corrected crossing anchor $T:L^2\to L^{2q/p}$, with $s=p/2$.

For the subquadratic bound, write $p'=p/(p-1)$, $q'=q/(q-1)$, $b=2p'/q'>2$ and $b'=b/(b-1)$. Start with the crossing anchor $T:L^{b'}\to L^2$ at $r\le b'-1$. King’s depolarizing inequality gives the same anchor since $\|TX\|_2^2$ weights a squared Pauli coefficient on support $U$ by $r^{|U|}$, as does the squared output norm of product depolarization with amplitude $\sqrt r$. The trace adjoint $T^\dagger(Y)=\sum_R w_R(Y_R\otimes I_{R^c})$ is unital and completely positive. Dualize to $T^\dagger:L^2\to L^b$, transfer the exponents with $s=q'/2$, and dualize back. This yields $T:L^p\to L^q$ with $b'-1=q(p-1)/(pq+q-2p)$. These are explicit corollaries of the existing anchors and standard norm machinery. [Round 2, §1](public/CODEX_ROUND2.md#1--all-n-bounds-from-the-crossing-range) · [Exact checks at selected parameters](scripts/round2_exact.py)

## Local validity at the classical boundary

Fix $n$, $1<p<q\le2p+2$ and $r=(p-1)/(q-1)$. There is a neighborhood of $I$ in the positive definite slice $\tau X=1$ on which the gap $G(X)=\|X\|_{p,n}^q-F_{n,q,r}(X)$ is nonnegative, with equality only at $I$. The radius may depend on $n,p,q$. Homogeneity and the polar block extend the inequality to nonzero complex matrices with singular values sufficiently close to one after division by their mean.

Let $A_i$ be the singleton Pauli component of $X-I$, with one-qubit eigenvalues $\pm a_i$. Set $P=\prod_i(I+A_i)$, $W=X-P$ and $a=(\sum_i a_i^2)^{1/2}$. The scalar and singleton parts cancel in $W$. For a Hermitian direction $B=\sum_{|U|\ge2}B_U$ supported on higher Pauli levels, the quadratic expansion gives

$$
 \tfrac12D^2G(I)[B,B]=\tfrac{q(p-1)}2\sum_{|U|\ge2}(1-r^{|U|-1})\|B_U\|_2^2.
$$

Here $\|\cdot\|_2$ is the normalized Hilbert–Schmidt norm. Each component appears in the flag average with probability $r^{|U|}$, and the singleton coefficient is zero. At $(n,p,q,r)=(2,3,6,2/5)$ the right side reduces to $(18/5)\|B\|_2^2$. Continuity gives a uniform lower Hessian bound $\tfrac12D^2G(Y)[B,B]\ge c\|B\|_2^2$ in a sufficiently small ball around $I$, including the segment from $P$ to $X$.

Write $m_s(t)=((1+t)^s+(1-t)^s)/2$. The one-bit gap $g(t)=m_p(t)^{q/p}-r m_q(t)-(1-r)$ has no quadratic term on the boundary. Binomial expansion gives its fourth-order coefficient $q(p-1)(q-p)(2p+2-q)/24$. At $q=2p+2$ the sixth-order coefficient is $p(p-1)(p+1)^2(p+2)/90>0$. Thus $g(t)$ has positive leading term of order $2k$, with $k=2$ in the strict range and $k=3$ at the endpoint. Both global moments factor on $P$, so telescoping gives $G(P)\ge c_1\sum_i a_i^{2k}\ge c_2 a^{2k}$ near $I$.

The gradient at $P$ is small in every matrix direction, including directions that do not commute with $P$. Its two trace gradients, divided by $q$, are the tensor products of the respective factors $U_i=m_p(a_i)^{q/p-1}(I+A_i)^{p-1}$ and $V_i=r(I+A_i)^{q-1}+(1-r)I$. This follows by differentiating the trace powers and using self-adjointness of $E_R$) in the trace pairing. In the basis $I,Z_i$, with $A_i=a_i Z_i$ and $Z_i$ a traceless involution, the $Z_i$ coefficient of $U_i-V_i$ is $g'(a_i)/q$ by differentiation, and the identity coefficient is $g(a_i)-a_i g'(a_i)/q$ by homogeneity. This gives $\|U_i-V_i\|_\infty=O(a_i^{2k-1})$, including $a_i=0$ where $U_i=V_i$. Tensor telescoping bounds $|DG(P)[W]|\le C a^{2k-1}\|W\|_2$. Taylor’s formula and Young’s inequality give

$$
 G(X)\ge c_2 a^{2k}-C' a^{4k-2}+\tfrac c2\|W\|_2^2.
$$

Since $4k-2>2k$, the bound is strict in a sufficiently small neighborhood unless $a=0$ and $W=0$. The argument controls noncommuting directions even at the sixth-order endpoint. [Round 1, §4](public/CODEX_ROUND1.md#4--local-expansion-and-the-differential-route) · [Round 2, §2](public/CODEX_ROUND2.md#2--local-validity-at-the-classical-boundary-including-q2p2) · [Exact polynomial checks](scripts/round2_exact.py) · [Round 2 AI review](public/REVIEW_of_CODEX_ROUND2.md)

## Open problems

Does classical one-bit admissibility imply (1) for $n\ge3$ outside $1<p\le2\le q$, including retention above the sufficient bounds here? In particular, the case $(n,p,q,r)=(3,3,6,2/5)$ remains open in this work. The local result allows the neighborhood to shrink with $n$. A matrix-valued estimate would be needed for the specific ancillary-algebra induction discussed in Round 1. The global question allows other approaches.

One reviewed variational observation concerns that global question. For $0<r<1$, a positive semidefinite maximizer of $F$ on $\tau(X^p)=1$ exists by compactness and is positive definite. Adding $t$ times a nonzero kernel projector increases the fully erased term to first order, while all other positive trace moments are nondecreasing. Renormalization costs only $O(t^p)$. Differentiating the constrained objective, then pairing with $X$ to fix the multiplier, gives $\sum_R w_R(E_R X)^{q-1}=F_{n,q,r}(X)X^{p-1}$. This condition leaves open the behavior of nonconstant critical points away from the neighborhood above. [Round 2, §3](public/CODEX_ROUND2.md#3--verification-and-remaining-global-step) · [Round 2 AI review](public/REVIEW_of_CODEX_ROUND2.md)

## Rerunning the exact checks

Run from the directory containing this note with Python 3.12. The scripts use only the standard library.

```sh
python3 -B scripts/partial_trace_exact.py
python3 -B scripts/flagged_exact.py
python3 -B scripts/round2_exact.py
```

The first two scripts reproduce the one-qubit gaps and agree on 4,357 two-qubit positive inputs and 256 additional sorted-diagonal evaluations. They share the inputs and the comparison evaluator. They compute the erasure moment separately by partial traces with normalization absorbed into integer coefficients and by an integer flagged matrix-unit construction. Both scripts also check rational bounds for the differential witness. The third script computes leading coefficients $936/5$ and $162760/147$ on two noncommuting three-qubit paths at $(p,q,r)=(3,6,2/5)$ and $(3,8,2/7)$, and checks 48 forward and 16 adjoint inequalities on finite samples. The reviews describe additional exact checks. These tests cover finite samples. The all-input conclusions follow from the analytic arguments. [Round 1 AI review](public/REVIEW_of_CODEX_ROUND1.md) · [Round 2 AI review](public/REVIEW_of_CODEX_ROUND2.md)

## AI use

This work was produced and checked with AI tools, including OpenAI Codex models gpt-6.2-astra and gpt-6.2-sol, and Anthropic Claude. The accompanying reviews are AI-generated. The work has not been reviewed by a human expert.

## References

- Y. Bao, Y. Dong, F. Ou and P. Yao. *Hypercontractivity for Quantum Erasure Channels via Variable Multipartite Log-Sobolev Inequality*. IEEE Transactions on Information Theory, 2025. [arXiv:2311.14321v2](https://arxiv.org/abs/2311.14321v2) · [Journal DOI](https://doi.org/10.1109/TIT.2025.3566485)
- C. Nair and Y. N. Wang. *Evaluating hypercontractivity parameters using information measures*. IEEE International Symposium on Information Theory, 2016. [Author copy](https://staff.ie.cuhk.edu.hk/~cnair/pub/papers/HC/BEC.pdf)
- S. Bravyi. *Requirements for compatibility between local and multipartite quantum states*. [arXiv:quant-ph/0301014](https://arxiv.org/abs/quant-ph/0301014)
- C. King. *Inequality for p-norms of positive matrices*. [arXiv:quant-ph/0302069](https://arxiv.org/abs/quant-ph/0302069)
- C. King. *Hypercontractivity for semigroups of unital qubit channels*. [arXiv:1210.8412](https://arxiv.org/abs/1210.8412)
- J. Antezana, P. Massey and D. Stojanoff. *Jensen's inequality and majorization*. [arXiv:math/0411442](https://arxiv.org/abs/math/0411442)
- S. Beigi. *Sandwiched Rényi divergence satisfies data processing inequality*. [arXiv:1306.5920](https://arxiv.org/abs/1306.5920)
- Y. Dong, L. Gao, F. Ou, P. Yao and H. Zhou. *Dimension-Free Approximate Tensorization of Quantum Hypercontractivity for Qudit Depolarizing Semigroups*. [arXiv:2606.17729](https://arxiv.org/abs/2606.17729)
- S. Kundu and O. Lalonde. *Non-local games and communication complexity with noisy entanglement*. [arXiv:2609.05122](https://arxiv.org/abs/2609.05122)
