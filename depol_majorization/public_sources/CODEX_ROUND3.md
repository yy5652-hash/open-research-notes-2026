# Codex round 3 — PARTIAL RESULT

> Public edition with scope and attribution corrections. See the [public note](../PUBLIC_NOTE.md) and the [AI review](REVIEW_of_CODEX_ROUND3.md).

PARTIAL RESULT
Exact product-output majorization holds on an explicit two-sided interval about complete depolarization for every fixed finite n and d, uniformly over inputs and Ky Fan ranks.
The full parameter range for unrestricted four-qubit inputs and the general conjecture outside the certified interval remain unresolved here.

## Referee corrections and change of method

The round-two novelty finding is withdrawn. For $r=1-p\ge0$, write $R_j(\rho)=\sum_{|S|=j}\rho_S\otimes I_{S^c}$. The layers at $n=3$ are covered by the constant layer, convexity of the singleton layer, Song–Chen Proposition 3 for the pair layer, and the rank-one reference for the full layer. In the product basis at excitation number $w$, each reference layer has value $\binom{3-w}{j}$, in the same decreasing order. Ky Fan subadditivity with the nonnegative channel weights $r^j((1-r)/2)^{3-j}$ gives the positive-retention theorem. Qubit spin flip on the whole input extends it to the negative CPTP interval as in round two. The Wang Zenodo manuscript and the GitHub manuscript's depolarizing corollary independently cover the positive-retention theorem. The precise $7/16$ certificate in round two remains a local alternative derivation with priority undetermined. [Referee report](REVIEW_of_CODEX_ROUND2.md) · [Song–Chen Proposition 3](https://arxiv.org/html/2603.25410v1#S3) · [Wang Zenodo manuscript](https://doi.org/10.5281/zenodo.23253915) · [GitHub corollary](https://github.com/Steve11ex/compatible-spin-alignment/blob/83ebc86e8da0b02e2aec902b83914976d8cd87f6/paper/main.tex#L123-L128)

The four-qubit pair layer is also prior work. The four-site Pauli expansion, in units of $16D^{\otimes4}$, gives
$$
(1-r^4)I+(r-r^3)T_1+(r^2-r^4)T_2+8(r^4+r^3)\rho+8(r^4-r^3)\widetilde\rho .
$$
This follows by adding and subtracting the even and odd Pauli weights of $\rho,\widetilde\rho$. The flip coefficient is negative at $0<r<1$, as the referee noted. After two rounds on local three-qubit stop-loss bounds, this round changes method. The main argument controls off-diagonal entries by the diagonal deficit of the Ky Fan test projection. The remaining four-qubit triple layer is treated separately using Gram matrices. [Four-qubit pair theorem and remaining symmetric problem](https://github.com/Steve11ex/compatible-spin-alignment/blob/83ebc86e8da0b02e2aec902b83914976d8cd87f6/paper/main.tex#L130-L196)

## Exact interval in every finite dimension and blocklength

Let $n,d\ge2$, $r=1-p$, $b=(1-r)/d$, $x=r/b$, and $t=|x|$. For $r=0$ the output is constant. For $0<t<1$ a sufficient condition for the conjecture is
$$
\boxed{\quad C_{n,d}(t):=\sum_{j=2}^n\binom nj(d^j-1)t^{j-1}\ \le\ (1-t)^{n-1}.\quad} \tag{1}
$$
The left side is strictly increasing from zero and the right side strictly decreases from one on $[0,1]$, so there is one positive endpoint in the $t$-coordinate. The criterion implies $(d^2-1)t\le 1-t$, hence $t\le d^{-2}$ and the resulting two-sided interval lies in the CPTP range. For $n=1$ pure inputs have identical output spectra and Ky Fan convexity covers all inputs.

### Diagonal deficit

Use the linear normalization
$$
H_x(X)=\big(b^{-n}D_{p,d}^{\otimes n}(X)-(\operatorname{Tr}X)I\big)/x .
$$
Majorization is invariant under a common scalar shift and under multiplying by any nonzero real constant. For the negative multiplier this follows from $K_k(-H)=K_{d^n-k}(H)-\operatorname{Tr}H$ and equal traces. All $H_x$ here have the same trace because the original outputs do. It therefore suffices to maximize the Ky Fan tests on $H_x$ for either sign.

Choose a product basis in which each one-site marginal of $\rho$ is diagonal. Write $p_u=\rho_{uu}$ for a basis string $u$, $L_u(z)=|\{i:z_i=u_i\}|$ for the match count with $z$, and $f_x(l)=((1+x)^l-1)/x$. The product input at $u$ gives the diagonal $f_x(L_u(z))$, with spectrum independent of $u$. Indeed, after scaling, a match contributes $1+x$ and a mismatch contributes $1$. Let $E$ be any rank-$k$ projection, and let $m$ be the $k$-th largest match count, which is independent of $u$. The deficit $\delta_u$ for testing the linear match score is
$$
\delta_u=\sum_{L_u(z)>m}(L_u(z)-m)(1-E_{zz})
        +\sum_{L_u(z)<m}(m-L_u(z))E_{zz}.
$$
Subtract $km$ from both the optimal and tested sums to obtain this formula, which includes partial shells. For the product output, the same formula holds with each integer gap replaced by the gap of $f_x$. Since $f_x(l+1)-f_x(l)=(1+x)^l\ge g:=(1-t)^{n-1}$, the deficit for the diagonal part $\sum_u p_u H_x(|u\rangle\langle u|)$ is at least $g\Delta$, where $\Delta=\sum_u p_u\delta_u$.

### Off-diagonal estimate

For an ordered pair $u\ne v$ let $S=\{i:u_i\ne v_i\}$ and $h=|S|$. An output pair $z,w$ from this input matrix unit has $z_S=u_S,\ w_S=v_S$ and identical values on $S^c$. Put $c=|\{i\notin S:z_i=u_i\}|$. In $H_x$, the input entry $\rho_{uv}$ contributes with coefficient $x^{h-1}(1+x)^c$. To see this, the scaled local map on an unequal matrix unit has coefficient $x$, and on an equal matrix unit has diagonal $1+x$ at its input level and $1$ elsewhere.

When $h=1$, for a **fixed output pair** $z,w$ the sum of $\rho_{uv}$ over the shared input coordinates is the off-diagonal entry of the one-site marginal at the differing site, hence zero. We may subtract $1$ from the coefficient for every such term before regrouping the finite sum by $u,v$. The absolute coefficients after this subtraction are bounded by
$$
a_1(t)=(1+t)^{n-1}-1,\qquad
a_h(t)=t^{h-1}(1+t)^{n-h}\quad(h\ge2).
$$
The first bound uses the binomial expansion of $(1+x)^c-1$.

The four relevant match counts are $L_u(z)=L_v(w)=c+h$ and $L_u(w)=L_v(z)=c$. If $c+h>m$, positivity of $I-E$ and $\rho$ gives
$$
|\rho_{uv}E_{wz}|\le
\tfrac12\big[p_u(1-E_{zz})+p_v(1-E_{ww})\big].
$$
The two terms on the right are charged to high-shell deficits for $u,v$, whose integer gaps are at least one. If $c+h\le m$, then $c<m$. Positivity of $E$ and $\rho$ gives instead $\tfrac12(p_u E_{ww}+p_v E_{zz})$, charged to low-shell deficits. These are Cauchy–Schwarz on the two principal entries followed by the arithmetic–geometric mean inequality, using $(I-E)_{wz}=-E_{wz}$. For a fixed $u,v$, as the shared output coordinates vary, the charged coordinate on **each** side contains that very shared string. Each side therefore uses distinct diagonal deficit entries, including when the branch changes. Summing over the shared outputs costs at most $a_h(t)(p_u\delta_u+p_v\delta_v)/2$.

There are $\binom nh(d-1)^h$ choices of $v$ at distance $h$ from each $u$, and the same count with $v$ fixed. The full off-diagonal trace is bounded in magnitude by
$$
\Delta\sum_{h=1}^n\binom nh(d-1)^h a_h(t)
=\Delta\left[\frac{(1+dt)^n-(1+t)^n}{t}-n(d-1)\right]
=C_{n,d}(t)\Delta .
$$
Consequently $\operatorname{Tr}(E H_x(\rho))\le K_k(H_x(|0\rangle\langle0|^{\otimes n}))-(g-C_{n,d}(t))\Delta$. Maximizing over $E$ and undoing the normalization proves (1) for every input, including mixed states. The proof uses exact inequalities, including when $\Delta=0$.

For $n=4,d=2$, the polynomial is $18t+28t^2+15t^3$. At $t=1/23$ its numerator over $23^3$ is $10181$, below $22^3=10648$ for the right side. Thus the original $p$ interval includes $[46/47,46/45]$, since $r=x/(d+x)$.

## Exact sufficient conditions for the four-qubit triple layer

For qubits let $W_n(\rho)=\sum_{i=1}^n\rho_{\bar i}\otimes I_i$. Its product reference is $n,1^{[n]},0^{[2^n-n-1]}$, with trace $2n$. Positivity, the trace, and $\operatorname{Tr}(W_n-I)_+\le n-1$ suffice for all ranks, since $K_k(W_n)-k\le\operatorname{Tr}(W_n-I)_+$. For $n=4$, where the other uniform layers are settled, any condition below yields the full depolarizing parameter range for the indicated input. Use the common product order of the layers for $r\ge0$. For $r<0$, qubit spin flip of the whole input maps the channel to retention $-r$ and preserves each layer's spectrum, since it commutes with taking embedded marginals. Convexity also covers convex combinations of the indicated pure inputs.

### A strict neighborhood of products for every qubit blocklength

For $n\ge2$ choose a maximizing product vector for the pure input overlap, and take it to be $|0^n\rangle$ by local unitaries. Stationarity under complex variations of a single factor eliminates every single-excitation amplitude. Write the state as $\sqrt{1-\epsilon^2}|0^n\rangle+\epsilon u$ with $u$ unit and supported on weights $w\ge2$. Put $u_w=\Pi_w u$ and $q_w=\|u_w\|^2$. At $\epsilon=0$, the three eigenspaces of $W_n$ are the vacuum, single excitations, and weights at least two, with eigenvalues $n,1,0$. The expansion is $W_0+\epsilon C+\epsilon^2 D+O(\epsilon^3)$, where $C=W_n(|u\rangle\langle0^n|+\mathrm{h.c.})$ and $D=W_n(|u\rangle\langle u|-|0^n\rangle\langle0^n|)$.

On the cross terms, discarding an excitation of $u$ kills the term. Otherwise the same replacement bit appears in both output strings. Thus $C$ couples the vacuum to an excitation support $S$ by $(n-|S|)u_S$, and a singleton $i$ to $T\ni i$, $|T|\ge3$, by $u_{T\setminus\{i\}}$. All diagonal blocks of $C$ vanish. For unperturbed block eigenvalues $\lambda_a$, choose the anti-Hermitian generator $J_{ab}=-C_{ab}/(\lambda_a-\lambda_b)$ off diagonal and zero on diagonal. Conjugation by $e^{-\epsilon J}$ on the left removes the first-order term. The second-order diagonal block is
$$
D_{aa}+\sum_{b\ne a}\frac{C_{ab}C_{ba}}{\lambda_a-\lambda_b}.
$$
A second rotation of order $\epsilon^2$ by the same block construction removes the off-diagonal second-order term. The residual is $O(\epsilon^3)$ in operator norm uniformly over $u$, since the coefficients and generators are bounded on the unit sphere for fixed $n$. The positive trace is Lipschitz in this norm with constant $2^n$ by its variational formula.

The vacuum block coefficient is $-\gamma=-\sum_{w\ge2}(2w-w^2/n)q_w$, since $D_{00}=-n$ and the vacuum couplings have squared norm $\sum_w(n-w)^2q_w$. For a fixed weight $w$, let $F_w$ have rows $i$ and columns $T$ of size $w-1$, with entry $u_{T\cup\{i\}}$ if $i\notin T$ and zero otherwise. Set $Q_w=F_wF_w^\dagger$, $D_w=\operatorname{diag}(Q_w)$. The direct second-order singleton block is $Q_2-I$, since only discarding a bit of a double excitation can leave a singleton. Let $G_w$ have rows $U$ of size $w+1$ and columns $i$, with entry $u_{U\setminus\{i\}}$ if $i\in U$, zero otherwise. Then
$$
G_w^\dagger G_w=q_w I+Q_w-2D_w .
$$
The $i$-th diagonal is $q_w-(D_w)_{ii}$. For $i\ne j$ the entries in both Gram matrices are $\sum_{T\cap\{i,j\}=\varnothing,\ |T|=w-1}u_{T\cup\{i\}}\overline{u_{T\cup\{j\}}}$. The singleton second-order coefficient is therefore
$$
B=2(Q_2-D_2)+\sum_{w=3}^n(Q_w-2D_w).
$$
Every column of $F_2$ has at most $n-1$ nonzero entries. Cauchy–Schwarz column by column gives $Q_2\preceq(n-1)D_2$. Also $\operatorname{Tr}Q_w=wq_w$, and $Q_n=D_n$. By monotonicity and subadditivity of the positive trace, $\operatorname{Tr}B_+\le 4(1-1/(n-1))q_2+\sum_{w=3}^{n-1}wq_w$. For $w=2$ the gap between its coefficient in $\gamma$ and this bound is $4/[n(n-1)]$. For $3\le w<n$ it is $w(n-w)/n\ge4/[n(n-1)]$, and for $w=n\ge3$ it is $n$. This includes $n=2$ through the $w=2$ case. The high block stays below $1$ for small $\epsilon$. Hence
$$
\operatorname{Tr}(W_n-I)_+ \le n-1-\frac{4\epsilon^2}{n(n-1)}+O(\epsilon^3).
$$
The uniform remainder proves strictness for $0<\epsilon<\epsilon_n$, where $\epsilon$ is the distance defined by the maximum product overlap above and $\epsilon_n>0$ depends only on $n$. All pure product states have equality. No explicit radius is asserted for this auxiliary result.

### Single-excitation states

For $\psi=\sum_i v_i|i\rangle$, let $q_i=|v_i|^2$, $D=\operatorname{diag}(q_i)$, and $s=\max q_i$. The vacuum entry of $W_n$ is one and the weight-one block is $(n-2)vv^\dagger+2D$: unequal singletons survive $n-2$ discards and diagonal entries are $nq_i$. The weight-two block is $G_1G_1^\dagger$ with the incidence matrix just defined. Its eigenvalues above one are obtained from $G_1^\dagger G_1=I+vv^\dagger-2D$. All remaining blocks vanish.

The matrices $A=(n-2)vv^\dagger+2D-I$ and $B=vv^\dagger-2D$ have at most one positive eigenvalue each. For $B$ restrict to $v^\perp$. For a unit $z\perp v$, $z^\dagger D z\le1/2$ if $s\le1/2$. If $s>1/2$, at a maximizing site $i$ one has $|z_i|^2\le1-s$ and all other $q_j\le1-s$, giving $z^\dagger D z\le 2s(1-s)\le1/2$. Thus $A$ is likewise nonpositive on $v^\perp$. Now $A\preceq(n-3+2s)I$, with nonnegative right-side coefficient. For $s<1$, at a maximizing site the term in $\sum_i q_i/[2(1-s)+2q_i]$ is $s/2$, and the sum of the others is at most $1/2$. Weighted Cauchy–Schwarz gives $B\preceq 2(1-s)I$, which also holds directly at $s=1$. The two positive traces sum to at most $n-1$.

### A Schmidt-spectrum condition

For pure four-qubit $\rho$, choose any split $A|B$ into two pairs. Write $W_4=2\rho+Z_A+Z_B$ with $Z_A=\sum_{i\in A}\rho_{\bar i}\otimes I_i-\rho$ and $Z_B$ defined on the other pair. The product of the two qubit reduction maps on $A$, $X\mapsto(\operatorname{Tr}X)I-X=\sigma_y X^{\mathsf T}\sigma_y$ on each site, gives $Z_A=I_A\otimes\rho_B-U_A\rho^{T_A}U_A^\dagger$, $U_A=\sigma_y\otimes\sigma_y$. If $\lambda_1,\ldots,\lambda_4$ are the squared Schmidt coefficients, the spectrum of $Z_A$ consists of the six pair sums $\lambda_i+\lambda_j$ and zeros. In the partially conjugated Schmidt basis, each off-diagonal two-dimensional block before conjugating by $U_A$ has diagonal $\lambda_i,\lambda_j$ in some order and off-diagonal $-\sqrt{\lambda_i\lambda_j}$, and the four diagonal positions vanish. The same holds for $Z_B$.

By subadditivity,
$$
\operatorname{Tr}(Z_A+Z_B-I)_+\le 2\sum_{i<j}(\lambda_i+\lambda_j-1/2)_+.
$$
For the four coefficients $a\ge b\ge c\ge e$, complementary pair sums give $4a-1$ when $a+e\ge1/2$, and $1-4e$ otherwise. Thus if some two-pair split has $a\le1/2$, this bound is at most one and $\operatorname{Tr}(W_4-I)_+\le3$. The global triple-layer inequality remains the next target. The stronger sufficient inequality $\operatorname{Tr}(W_4-2\rho-I)_+\le1$ for arbitrary pure $\rho$ is unproved here.

## Checks and novelty recheck

- The specified local Python ran [scripts/check_round3.py](../scripts/check_round3.py) without a priority adjustment. The script checked the signed coefficient regrouping and bound in exact rational arithmetic at all ranks for two rational states, two signs and a dense rational projection at each rank, 50 checks total. Separate floating-point implementations checked the channel normalization on six $(n,d)$ settings, 320 local triple-layer directions, 1,563 single-excitation inputs, and 1,024 pair-cut spectra. The 8,192 four-qubit inputs and alternating rank optimization for $W_4$ and $W_4-2\rho$ gave no excess above $1.24\times10^{-14}$. These searches carry no universal implication. NumPy 2.5.5 was used. Context7 reported a quota error, so the spectral and trace interfaces were checked against the official manual. [NumPy eigenvalues](https://numpy.org/doc/2.5/reference/generated/numpy.linalg.eigvalsh.html) · [NumPy trace](https://numpy.org/doc/2.5/reference/generated/numpy.trace.html)
- The prescribed Astra CLI failed during process initialization with “Operation not permitted.” A separate in-session mathematical attack starting from the public conjecture proposed the diagonal-deficit comparison. The complement grouping refined the coefficient, and the independent reader checked its injectivity, the signed transformation, and the one-site cancellation. A separate compactness/perturbation argument also led to the high-noise interval qualitatively, with the direct bound above giving the explicit certificate.
- On 2026-11-26, title and identifier queries for arXiv:2609.37240 and searches pairing “depolarizing” and “majorization” with “high noise,” “complete depolarization,” “small retention,” and “product,” and “compatible-marginal spin alignment” with “three-body,” “single-excitation,” and “near product,” found no matching explicit two-sided bound or the triple-layer conditions above in the checked primary sources. The audit included arXiv 2024–2026, citing/title results, Zenodo, GitHub including OpenAI Math, Preprints.org, OpenReview, Hexagon Math, ResearchGate, and author pages. Scholar returned HTTP 403, the OpenAI Math tree response was truncated, and the Zenodo depolarizing/majorization keyword API returned zero even though compatible-marginal search located Wang's separate paper. The original arXiv v2 and AIM 1040 continue to state the general exact problem as open or partial. [Original equation (2)](https://arxiv.org/html/2609.37240v2#S1) · [AIM 1040](https://raw.githubusercontent.com/MColbrook/AIM/main/problems/1040-exact-majorization-of-depolarizing-channel-outputs.md) · [Author publications](https://marcotom.info/publications/)
- The GitHub note explicitly isolates the unrestricted four-qubit triple-layer inequality and gives biseparable and small-local-Bloch-vector sufficient conditions. The Zhang note's uniform-weight statement uses a clipped complementary-pair tail and leaves the support of its uniform measure unspecified. Its text supplies no derivation of $W_4$'s positive-part bound. Wang's general restrictions are fully PPT and convex combinations of locally rotated stabilizer inputs in prime local dimension. These precedents and the bounded search leave priority for this round's claims provisional. [GitHub symmetric problem and bounds](https://github.com/Steve11ex/compatible-spin-alignment/blob/83ebc86e8da0b02e2aec902b83914976d8cd87f6/paper/main.tex#L165-L196) · [Zhang note](https://yuxuanzhang1995.github.io/agentic-research/songchen-n4/) · [Wang TeX](https://zenodo.org/api/records/23253915/files/compatible_marginal_spin_alignment.tex/content)
