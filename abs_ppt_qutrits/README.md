# Absolute PPT and absolute separability for two qutrits

Yi Yu (New York University)

## Abstract

We study the two-qutrit case of whether absolute positivity under partial transpose implies absolute separability.  
In equal local dimensions, we give an explicit separable decomposition for APPT states with singular partial transpose and prove separability of every orbit minimizer of the least partial-transpose eigenvalue.  
For full-rank two-qutrit APPT states with singular partial transpose, we show that every sufficiently close PPT state is separable.  
An orbit argument extends this conclusion to spectra near two known absolutely separable spectra, including end segments of a published APPT boundary arc.  
Subtracting two product projectors gives a spectral separability test that covers $I+tP$ for every rank-two projection $P$ up to $t=(1+\sqrt{57})/8$.  
We also give exact bounds for Sacchi and diagonally filtered Choi witnesses. The full conjecture remains open.

## Problem and notation

Fix $H=\mathbb C^3\otimes\mathbb C^3$ and let $\Gamma=\mathrm{id}\otimes T$ transpose the second factor in a fixed orthonormal basis. A state is a positive semidefinite trace-one operator. A separable state is a finite convex combination of projectors onto unit product vectors. An unnormalized positive operator is separable if it is a nonnegative sum of such projectors. A state is PPT if $\rho^\Gamma\succeq0$.

Let $\lambda_1\ge\cdots\ge\lambda_9\ge0$ with $\sum_i\lambda_i=1$ and let $D_\lambda=\operatorname{diag}(\lambda)$. Is it true for **every** such spectrum that

$$
\bigl[\forall U\in U(9),\ (UD_\lambda U^*)^\Gamma\succeq0\bigr]
\quad\Longrightarrow\quad
\bigl[\forall U\in U(9),\ UD_\lambda U^*\text{ is separable}\bigr]?
$$

The two properties are called absolutely PPT (APPT) and absolutely separable (AS), respectively. The reverse implication holds because partial transpose sends a product projector to a product projector. This is the two-qutrit specialization of the question of Arunachalam, Johnston and Russo (AJR), arXiv:1405.5853, *Quantum Information & Computation* **15**, 694–720 (2015), and is part of Vienna Open Quantum Problem 15. [AJR](https://arxiv.org/html/1405.5853v3) · [Vienna Problem 15](https://oqp.iqoqi.oeaw.ac.at/separability-from-spectrum)

Hildebrand's criterion in this dimension is $L_1(\lambda),L_2(\lambda)\succeq0$, where

$$
L_1=\begin{pmatrix}
2\lambda_9&\lambda_8-\lambda_1&\lambda_6-\lambda_2\\
\lambda_8-\lambda_1&2\lambda_7&\lambda_5-\lambda_3\\
\lambda_6-\lambda_2&\lambda_5-\lambda_3&2\lambda_4
\end{pmatrix},\qquad
L_2=\begin{pmatrix}
2\lambda_9&\lambda_8-\lambda_1&\lambda_7-\lambda_2\\
\lambda_8-\lambda_1&2\lambda_6&\lambda_5-\lambda_3\\
\lambda_7-\lambda_2&\lambda_5-\lambda_3&2\lambda_4
\end{pmatrix}.
$$

Here and below, $a^{[k]}$ denotes $k$ entries equal to $a$. We reproduce the two LMIs and exact boundary checks, including the rank-deficient case, for which the same criterion applies. [Hildebrand](https://arxiv.org/abs/quant-ph/0502170) · [Wang–Chen–Song, Eqs. (7)–(10)](https://arxiv.org/html/2603.20717v1#S2) · [Exact replay](scripts/certify_appt.py)

## Prior work and reproductions

- Gurvits and Barnum give the separable Frobenius ball. For two qutrits, trace-one states with $\operatorname{Tr}(\rho^2)\le1/8$ lie in it. In the unnormalized cone, $\|A-I\|_F\le1$ suffices for separability. Johnston proves APPT equals AS on every $2\otimes n$. AJR proves the isotropic case and records the rank-deficient APPT case. In $3\otimes3$, $\lambda_9=0$ forces $\lambda_1=\lambda_8$ from $L_1$, giving $(1^{[8]},0)/8$ on the separable ball. [Gurvits–Barnum](https://arxiv.org/abs/quant-ph/0204159) · [Johnston](https://arxiv.org/abs/1309.2006) · [AJR, §4](https://arxiv.org/html/1405.5853v3#S4)
- AJR gives the spectral semidefinite program, the witness exclusion based on the maximum eigenvalue and negative eigenvalue sum (Lemma 2), the range and realignment exclusions, and Choi-map non-detection (Theorem 2), with Theorem 3 covering a specified convex region of the generalized Choi family. TruReTuring subsequently reports a formal proof of non-detection for the whole AJR generalized Choi family. Sacchi supplies the anisotropic two-parameter witness square, its endpoint and the optimal refinement. Propositions 5 and 6 of Sacchi establish positivity of the refined map and optimality of its witness. The qualitative Sacchi exclusions already follow by applying AJR Lemma 2 to the trace-normalized spectra below, since their maximum eigenvalues are at most $1/2$ and the lemma's threshold is at least $1/2$. [AJR, §§5–6](https://arxiv.org/html/1405.5853v3) · [TruReTuring result](https://www.trureturing.org/research/arunachalam-johnston-russo-2015-generalized-choi-absolutely-ppt/) · [Sacchi](https://arxiv.org/html/2607.12470v1)
- Johnston and MacLean prove separability of the canonical opposite-order Hildebrand test conjugates whenever those conjugates are PPT, using their comparison-matrix criterion for conjugate local diagonal unitary invariant states. The separability of these canonical representatives is prior work. Chen and Đoković give the fixed-kernel induced-face dimension, $63$ on the trace-one slice for the entangled kernel vectors used here, equivalently a real projector span of dimension $64$. The explicit charts below reproduce this span and let the kernel move. [Johnston–MacLean, §6 and Corollary 2](https://arxiv.org/abs/1807.06897) · [Chen–Đoković, Corollary 7 and Example 9](https://arxiv.org/abs/1501.00745)
- Song and Chen classify the two-level APPT extremes, including $(3,1^{[8]})/11$, $(2^{[3]},1^{[6]})/12$ and the rank-two endpoint at $t=\sqrt2$ discussed below. The first two spectra were already known to be AS, by the rank-one white-noise criterion and the Gurvits–Barnum ball, respectively. The characterization of the three-dimensional subspace with all squared Schmidt maxima $\le1/2$ as locally equivalent to the antisymmetric subspace also appears in Song and Chen's witness work. The addendum gives another derivation of that $3\otimes3$ case. [Vidal–Tarrach](https://arxiv.org/abs/quant-ph/9806094) · [Song–Chen, Corollary 16 and §III](https://arxiv.org/html/2409.14347) · [Song–Chen, Theorem 11(viii) and Conjecture 13](https://arxiv.org/html/2508.11308)
- Wang, Chen and Song classify the full-rank three-level APPT extreme spectra. Our examples $(11,6,6,4^{[6]})/47$ and $(13,11,5^{[7]})/59$, the $\nu_{1,2,6}$ arc and its extremality, and the $\nu_{2,5,2}$ and $\nu_{2,6,1}$ families used in the witness optimization are reproductions of that work. The $\nu_{2,5,2}$ expression for $a$ in Table 2 and Eq. (248) should have denominator $74$, as follows from $2a=1-5b-2c$ in Eq. (245). The $\nu_{2,6,1}$ example comes from $c=1/21$ in Eq. (254). The optimizers below are normalized directly. [Wang–Chen–Song](https://arxiv.org/html/2603.20717v1) · [Round 1 review](public_sources/REVIEW_of_CODEX_ROUND1.md) · [Round 2 review](public_sources/REVIEW_of_CODEX_ROUND2.md)
- Patra and Hiesmayr give exact decompositions of APPT states diagonal in the standard two-qutrit Weyl–Heisenberg Bell basis. Tran gives the common maximum purity of AS and APPT qutrit–qudit states, equal to $17/121$ at $(3,1^{[8]})/11$ for two qutrits. Jivulescu, Lupa, Nechita and Reeb introduced the Gershgorin inner APPT polytope. Ahiable, Kothakonda and Winter give its head–tail characterization, and Tran proves absolute separability throughout it. TruReTuring also reports an inner-polytope proof. Tran's higher-dimensional counterexamples concern a conjectured maximum-purity formula. Louvet, Serrano-Ensástiga, Bastin and Martin obtain non-equivalence for a symmetry-restricted unitary group and subsystem setting. [Patra–Hiesmayr](https://arxiv.org/abs/2610.12000) · [Tran, purity](https://arxiv.org/abs/2611.01306) · [Jivulescu et al.](https://arxiv.org/abs/1406.1277) · [Ahiable–Kothakonda–Winter](https://arxiv.org/abs/2608.03390) · [Tran, inner polytope](https://arxiv.org/html/2611.01492v1) · [TruReTuring inner polytope](https://www.trureturing.org/research/ahiable-kothakonda-winter-2026-eq31-absolute-separability/) · [Louvet et al.](https://doi.org/10.1103/PhysRevA.111.042418)

The literature checks covered arXiv and citing primary sources, with limited searches of Zenodo, GitHub, OpenReview, Preprints.org, Hexagon Math, ResearchGate, indexed Scholar pages and author pages. A nearby Zenodo and GitHub record concerns a specific PPT state and real witnesses with local filters. The GitHub formalization request and QETLAB implementation concern the full question and the known spectral criterion, respectively. The TruReTuring sharp six-level bound concerns APPT extremality. No full-orbit resolution or matching statement of the contributions below was found in the sources checked. Priority is undetermined. [Nearby deposit](https://zenodo.org/records/24540619) · [Formalization request](https://github.com/google-deepmind/formal-conjectures/issues/3421) · [QETLAB](https://github.com/nathanieljohnston/QETLAB) · [Six-level bound](https://www.trureturing.org/research/wang-chen-song-2026-appt-extreme-six-levels/)

## Results from rounds 1 and 2

The proofs in this section were checked in the two accompanying AI referee reports. They incorporate the reports' corrections. [Round 1 review](public_sources/REVIEW_of_CODEX_ROUND1.md) · [Round 2 review](public_sources/REVIEW_of_CODEX_ROUND2.md)

### Sharp Sacchi bounds and an exact Choi bracket

For a trace-one witness $W$ with eigenvalues $w_1\le\cdots\le w_9$, the minimum expectation over the orbit of $\lambda$ is $w\cdot\lambda$, by trace rearrangement. Sacchi's endpoint $w=z=2/3$ and the refined witness have ordered trace-one spectra $(-1,-1,1^{[5]},3,3)/9$ and $(-1,-1,1^{[6]},3)/7$. Their exact minima over APPT states are $(1-4y)/9=0.053721344496\ldots$, where $y=(-18+2\sqrt{483})/201$, and $1/21$, respectively. The unfiltered trace-normalized Choi witness has ordered spectrum $(-1,0,0,0,1,1,1,2,2)/6$. Its APPT minimum lies in the exact interval $[52681/10^6,316097/6000000]$. [Sacchi](https://arxiv.org/html/2607.12470v1) · [Round 1](public_sources/CODEX_ROUND1.md#exact-sdp-certificates) · [Exact replay](scripts/certify_appt.py)

For the lower bounds, put $z_0=(1,u,v)^T$, let $h_i$ be the coefficients of $z_0^TL_1(\lambda)z_0$, and set $\beta_k=\sum_{i=1}^k(w_i-\gamma-\alpha h_i)$. Then

$$
w\cdot\lambda-\gamma
=\alpha z_0^T L_1(\lambda)z_0+\sum_{k=1}^9\beta_k(\lambda_k-\lambda_{k+1}),\qquad \lambda_{10}=0.
$$

For the endpoint, take $c=(19-83y)/161,\ a=c+y,\ b=(1-2a-2c)/5$, and use the feasible spectrum $(a,a,b^{[5]},c,c)$. The certificate has $u=(a-c)/(2b),\ v=(a-b)/(2b)$, and $\alpha=(\gamma+1/9)/(u+v)$. For the refinement take $(4,4,2^{[6]},1)/21,\ (u,v)=(1/2,1/2)$, and $\alpha=4/21$. The round gives the corresponding rational parameters and trial spectrum for the Choi bracket. The exact replay checks nonnegativity of the coefficients, feasibility under both LMIs and the trial objective values. The two Sacchi trial objectives equal their lower bounds. [Round 1](public_sources/CODEX_ROUND1.md#exact-sdp-certificates) · [Exact replay](scripts/certify_appt.py)

On the square $0\le w,z\le2/3$, sorting the eigenvalues $1/3\pm w,1/3\pm z,(1/3)^{[5]}$ before dividing by trace $3$ gives the least pairing
$1/9-[\max(w,z)(\lambda_1-\lambda_9)+\min(w,z)(\lambda_2-\lambda_8)]/3$.
Both gaps are nonnegative, so the endpoint minimizes it for every spectrum. Its sharp APPT lower bound therefore holds uniformly on the square. On the raw endpoint-to-refinement segment, trace normalization produces convex combinations of the trace-normalized ends. The sharp common lower bound is $1/21$, attained at the refinement. [Round 1](public_sources/CODEX_ROUND1.md#exact-sdp-certificates) · [Exact endpoint replay](scripts/certify_appt.py)

**Referee correction to the spanning argument.** The literal annihilation claim after Sacchi Eq. (104) in arXiv v1, also present in v2, is false. For instance, $\widetilde W e_4=e_2/3$ in the lexicographic product basis. The Choi pairing with a kernel vector of the positive map output gives the required zero **expectation** on the product. The accompanying script checks zero expectation and spanning on nine Gaussian-integer product vectors. This is the spanning condition for optimality. [Sacchi, Propositions 5–6](https://arxiv.org/html/2607.12470v1#S7) · [Round 2, referee fixes](public_sources/CODEX_ROUND2.md#4-referee-fixes-to-round-1) · [Exact replay](scripts/verify_ppt_contact.py)

### Quantitative exclusion for two-sided positive diagonal Choi filters

Let $W_0$ have the block $2I_3-J_3$ on $\{|ii\rangle\}$, where $J_3$ is the all-ones matrix, ones on $|i,i+1\rangle$ with cyclic indices, and zeros on the remaining three coordinates. In AJR's convention $W_0=2(\mathrm{id}\otimes\Phi_C^\dagger)(\Omega\Omega^*)$ for $\Omega=\sum_i |ii\rangle$. Theorem 2 and Eq. (9) already allow any $v=(A\otimes I)\Omega$, giving first-factor congruences. Swapping factors and reversing the cyclic labeling simultaneously on both factors gives second-factor congruences by APPT invariance. For the independent two-sided result, let $F=\operatorname{diag}(\sqrt{a_i})\otimes\operatorname{diag}(\sqrt{b_i})$ with $a_i,b_i>0$, and $W=FW_0F$. If $-r$ is the unique negative eigenvalue of $W$, then for every trace-one two-qutrit APPT state,

$$ \operatorname{Tr}(W\rho)\ge r/45. $$

The trace-normalized bound is $r/(45\operatorname{Tr}W)$. The first round gave $r/49$. The stronger $r/45$ argument is due to the round 1 AI referee. [AJR, §5.2](https://arxiv.org/html/1405.5853v3#S5.SS2) · [Round 1](public_sources/CODEX_ROUND1.md#strict-exclusion-for-all-two-sided-positive-diagonal-choi-filters) · [Round 1 review](public_sources/REVIEW_of_CODEX_ROUND1.md) · [Exact interval checks](scripts/verify_filtered_choi.py)

Indeed, set $x_i=a_i b_i,\ q_i=a_i b_{i+1}$, $S=\sum_i x_i,\ Q=\sum_i q_i,\ T=S+Q$. The block on $\{|ii\rangle\}$ is $2\operatorname{diag}(x)-vv^T$ with $v_i=\sqrt{x_i}$. Its two-by-two principal minors vanish and its determinant is $-4\prod_i x_i$. Thus $r^2(r+S)=4\prod_i x_i$, and AM–GM, using $\prod_i x_i=\prod_i q_i$, gives $S,Q\ge3r$. The two positive block eigenvalues $p_1,p_2$ satisfy $r=p_1p_2/(p_1+p_2)<\min(p_1,p_2)$, so $S=p_1+p_2-r>\max(p_1,p_2)$. The largest eigenvalue $m$ of $W$ is either one of the $p_i$ or one of the $q_i$, hence $T-m\ge3r$ and $T\ge6r$. Rearrangement gives

$$
\operatorname{Tr}(W\rho)\ge-r\lambda_1+(T+r)\lambda_9+(T+r-m)(\lambda_8-\lambda_9)
\ge r(-\lambda_1+4\lambda_8+3\lambda_9).
$$

Testing $L_1$ at $(1,2/5,0)^T$ yields $2\lambda_8+5\lambda_9\ge2\lambda_1-4\lambda_7/5\ge6\lambda_1/5$. Since $\lambda_8\ge\lambda_9$ and $\lambda_1\ge1/9$, the final lower bound is at least $r/45$. The interval script checks the earlier $r/49$ shift argument on five rational filter choices with relative root brackets narrower than $10^{-55}$. The $r/45$ proof above treats the continuum. [Round 2, referee fixes](public_sources/CODEX_ROUND2.md#4-referee-fixes-to-round-1) · [Exact interval checks](scripts/verify_filtered_choi.py)

### Singular partial transpose and all orbit minimizers

**Theorem.** On $\mathbb C^d\otimes\mathbb C^d$, every APPT state with singular partial transpose is separable. More generally, for a fixed APPT spectrum every conjugate attaining the least possible value of $\lambda_{\min}(\rho^\Gamma)$ on its global orbit is separable.

Use local Schmidt coordinates for a nonzero kernel vector $v_s=\sum_i s_i|ii\rangle$ of $\rho^\Gamma$, with $s_i\ge0$. The matrices $B(t)=(v_tv_t^*)^\Gamma$, $t\in\mathbb R^d$, have a fixed eigenbasis consisting of $|ii\rangle$ and $(|ij\rangle\pm|ji\rangle)/\sqrt2$. The eigenvalue monomials are $t_i^2,\ \pm t_it_j$. APPT makes $\operatorname{Tr}(U\rho U^*B(t))\ge0$ for every $U,t$, and it is zero at $(I,s)$. Stationarity in $U$ gives $[\rho,B(s)]=0$. Within a tied block, put any two of its $\rho$-eigenvalues $a,b$ in two monomial slots $m_i,m_j$, then swap them. Both resulting quadratics are minimized at $s$, forcing $(a-b)\nabla(m_i-m_j)(s)=0$. In a nonzero tied block distinct monomials have distinct gradient supports. In the zero block a pair $\pm t_it_j$ with $s_i>0=s_j$ has opposite nonzero gradients. Therefore $\rho$ is scalar in every tied block. Unequal probe slots are in opposite order by the minimizing property.

In the product basis the remaining off-diagonal entries of $\rho$ are swap coherences $-c_{ij}\le0$ between $|ij\rangle$ and $|ji\rangle$, with $c_{ij}=0$ if $s_is_j=0$. Write $d_{ij}=\rho_{ij,ij}$. Positivity gives $d_{ij}d_{ji}\ge c_{ij}^2$, and the kernel equation is $Ms=0$ for the block $M$ of $\rho^\Gamma$ on $\{|ii\rangle\}$, with entries $M_{ii}=d_{ii}$ and $M_{ij}=-c_{ij}$. For an edge $c=c_{ij}>0$, allocate $a=cs_j/s_i$ and $b=cs_i/s_j$ to $ii,jj$ and put $p=d_{ij},\ q=c^2/p\le d_{ji}$. Averaging the projectors of $(\sqrt a\,e_i+\omega\sqrt q\,e_j)\otimes(e_i-\omega\sqrt{p/a}\,e_j)$ over $\omega\in\{1,-1,i,-i\}$ gives diagonals $(a,p,q,b)$ on $(ii,ij,ji,jj)$ and swap coherence $-c$. The equation $Ms=0$ accounts for all allocations at positive $s_i$. The diagonal remainders are nonnegative product projectors, completing the decomposition.

For an orbit minimum $\eta=\min_U\lambda_{\min}((U\rho U^*)^\Gamma)$, one has $0\le\eta\le\lambda_{\min}(\rho)$ by testing a conjugate with a least-eigenvalue product eigenvector. At every minimizing conjugate $\rho_*$, $\rho_*-\eta I$ is positive and APPT and has singular partial transpose. Apply the decomposition and restore the separable term $\eta I$. This proves the extension to all minimizers, including ties. [Round 2, §1](public_sources/CODEX_ROUND2.md#1-equality-in-the-partial-transpose-tests) · [Exact contact checks](scripts/verify_ppt_contact.py) · [Independent AI checks](public_sources/REVIEW_of_CODEX_ROUND2.md#script-replay-and-independent-check)

### A PPT neighborhood at each full-rank two-qutrit contact

**Theorem.** If a two-qutrit APPT state $\rho$ is positive definite and $\rho^\Gamma$ is singular, every PPT state in a sufficiently small Frobenius neighborhood of $\rho$ is separable.

Let $\sigma=\rho^\Gamma$, with kernel vector $v_s$ as above. Its Schmidt rank is at least two, since a product kernel vector would give a product vector of zero expectation for the positive definite $\rho$ after partial conjugation. Let $H_v=\{X=X^*:Xv_s=0\}$ and $C_v\subset H_v$ be the cone generated by product projectors orthogonal to $v_s$. For $s_1,s_2>0$, let $k=s_2/s_1,\ l=s_3/s_1$. The products $(1,a,b)^T\otimes(-kac-lbd,c,d)^T$ form a polynomial chart. After dropping coordinate $11$, the eight coordinate polynomials have distinct distinguishing monomials $c,d,a^2c,ac,ad,abc,bc,bd$. They span $v_s^\perp$. If a Hermitian form vanishes on every chart projector, its defining polynomial in the variables and their conjugates vanishes identically. Treating the variables and their conjugates as independent shows that all mixed matrix elements between chart vectors vanish. Thus chart projectors span $H_v$, and a sum with positive coefficients of any 64 independent ones is interior to $C_v$ in $H_v$.

Average such an interior point over $D\otimes\bar D$ for diagonal fourth-root matrices $D$, and over entrywise conjugation. The average remains interior and has a real block on $\{|ii\rangle\}$ and diagonal entries elsewhere. If $s_3=0$, averaging also over $\operatorname{diag}(1,1,-1)\otimes I$ removes edges incident on vertex 3. The $12$ edge of $M$ is present since $d_{11}>0$ and $Ms=0$. If $s_3>0$, each of the three vertices of $M$ has an incident edge by $d_{ii}>0$ and $Ms=0$. For its possible single missing edge $ij$, the product with $x=(1,1,1)^T,\ y_i=y_j=1,\ y_k=-(s_i+s_j)/s_k$ for the remaining index $k$ has an averaged projector with positive block entry at $ij$. Adding a sufficiently small positive multiple of the interior average to this projector supplies an interior $\tau$ with the required sign. In either case, $\sigma-\epsilon\tau$ remains positive definite after $\Gamma$ and has nonpositive off-diagonal block entries for small $\epsilon>0$. The edge decomposition above applies to its partial transpose, and hence $\sigma-\epsilon\tau$ is separable. Because it annihilates $v_s$, each positive product summand is supported on $v_s^\perp$. Adding $\epsilon\tau$ makes $\sigma$ interior to $C_v$.

The positive basis coefficients of an interior decomposition give room to adjust it continuously. At Schmidt rank two, the only product factors where the orthogonality equation has no nonzero coordinate coefficient are both multiples of $e_3$. Perturb the first factor by a small $e_1$ component at fixed kernel and correct the resulting matrix error using the basis while keeping its coefficients positive. Every summand can then follow a nearby kernel $v'$ by solving $x^T\overline{V'}y=0$ for a coordinate whose coefficient stays nonzero, where $V'$ is the coefficient matrix of $v'$. The moved 64-projector basis remains independent, so its coefficients can absorb a small error for any nearby matrix in $H_{v'}$.

The kernel is simple. At full Schmidt rank, $\operatorname{diag}(s)M\operatorname{diag}(s)$ is the Laplacian of a connected weighted graph. At rank two, the $12$ block of $M$ has rank one and $d_{33}>0$. The six diagonal entries outside $M$ are positive in either case. For a nearby PPT $\rho'$, continue the smallest eigenpair $(\mu',v')$ of $(\rho')^\Gamma$ and apply the moving-kernel argument to $(\rho')^\Gamma-\mu'I$. Restore $\mu'I$ and take $\Gamma$ to obtain separability. In particular, for every $\delta>0$ there is an existential $\epsilon(\delta)>0$ such that a trace-one two-qutrit APPT state with $\lambda_{\min}(\rho)\ge\delta$ and $\lambda_{\min}(\rho^\Gamma)<\epsilon(\delta)$ is separable, by compactness. [Round 2, §2](public_sources/CODEX_ROUND2.md#2-local-stability-at-full-rank-two-qutrit-contacts) · [Exact contact and projector-span checks](scripts/verify_ppt_contact.py) · [Round 2 review](public_sources/REVIEW_of_CODEX_ROUND2.md)

## Continuation results

The addendum gives the arguments summarized here. The two accompanying referee reports cover rounds 1 and 2 through the local PPT theorem. The addendum has local exact checks and has yet to receive a separate referee report. [Addendum](public_sources/CODEX_ROUND2_addendum.md) · [Exact replay](scripts/verify_orbit_neighborhood.py)

### Whole-orbit neighborhoods and coverage of a three-level arc

**Claim.** Every two-qutrit APPT spectrum sufficiently close to either $\zeta_1=(3,1^{[8]})/11$ or $\zeta_3=(2^{[3]},1^{[6]})/12$ is AS. The neighborhood radii are existential.

For $\zeta_1$, every conjugate has the form $(I+2|\psi\rangle\langle\psi|)/11$, with unit $\psi=\sum_i s_i|ii\rangle$ in local Schmidt bases. Averaging the projector of $(\sum_i\sqrt{s_i}e_i)\otimes(\sum_i\sqrt{s_i}e_i)$ over $D\otimes\bar D$ gives the separable operator $K=|\psi\rangle\langle\psi|+\sum_{i\ne j}s_is_j|ij\rangle\langle ij|$. If $m=\max_{i<j}s_is_j<1/2$, the original numerator is $2K$ plus nonnegative product diagonals and $(1-2m)I$. It is then in the interior of the separable cone. If $m=1/2$, the conjugate has singular partial transpose and the full-rank local theorem applies.

For $\zeta_3$, write $\rho=(I+P)/12=(3I+Y)/24$ for a rank-three orthogonal projection $P$, where $Y=2P-I$ and $\|Y\|_F=3$. A boundary point of the separable cone has a nonzero supporting block-positive $W$, meaning $\langle x\otimes y,W(x\otimes y)\rangle\ge0$ and $\operatorname{Tr}(W\rho)=0$. The separable ball gives $\|W\|_F\le\operatorname{Tr}W$ by evaluating on $I-W/\|W\|_F$. Thus $3\operatorname{Tr}W=-\operatorname{Tr}(WY)\le3\|W\|_F\le3\operatorname{Tr}W$. Equality forces the normalized supporting witness to be $(I-2P)/3$. Block positivity bounds the squared maximum product overlap with $\operatorname{ran}P$ by $1/2$. The published three-dimensional subspace classification, also derived in the addendum, identifies this range with the antisymmetric subspace up to local unitaries. In these bases $P=(I-F)/2$ for the swap $F$, and $\rho^\Gamma=(I-|\Omega\rangle\langle\Omega|)/8$ for unit $\Omega=\sum_i|ii\rangle/\sqrt3$. The full-rank local theorem therefore supplies a PPT neighborhood at every separable boundary point of the orbit. Interior points already have a separable neighborhood. [Song–Chen](https://arxiv.org/html/2508.11308) · [Addendum, §1](public_sources/CODEX_ROUND2_addendum.md#1-from-individual-contacts-to-entire-orbits)

In each case the orbit is compact, so the union of these neighborhoods contains a positive-radius neighborhood of the orbit. Conjugates of $D_\lambda$ and $D_{\zeta_j}$ by the same unitary have Frobenius distance $\|\lambda-\zeta_j\|_2$. This proves the claim. On the published $\nu_{1,2,6}$ arc

$$
\lambda(u)=\frac{(3-u^2,1+u,1+u,1^{[6]})}{11+2u-u^2},\quad 0\le u\le1,
$$

the endpoints are $\zeta_1,\zeta_3$. For $0<u<1$, eight times the sum of squares of the numerator entries minus the squared denominator is $(1-u)^2(7u^2+18u+15)>0$. The excess of the numerator's top-two sum over $2\lambda_9+\lambda_8+\lambda_7$ in numerator units is $u(1-u)>0$. Thus the open arc is outside both the Gurvits–Barnum ball and Tran's inner polytope. The claim certifies an open end segment at each end. [Wang–Chen–Song, Eqs. (49)–(57)](https://arxiv.org/html/2603.20717v1) · [Tran, Theorem C](https://arxiv.org/html/2611.01492v1) · [Addendum](public_sources/CODEX_ROUND2_addendum.md#1-from-individual-contacts-to-entire-orbits) · [Exact replay](scripts/verify_orbit_neighborhood.py)

### A spectral test using two product projectors

**Claim.** Let $A\succeq0$ be a nonzero two-qutrit operator with ordered spectrum $\lambda$ and trace $T$. If some $x\in[0,\lambda_9]$ gives

$$
T^2-8\operatorname{Tr}(A^2)+[16(\lambda_2+\lambda_9)-4T]x-12x^2\ge0,
$$

then $A$ is absolutely separable, in the unnormalized sense.

The span of any two leading eigenvectors contains a unit vector of Schmidt rank $\le2$, since the determinant of the corresponding $3\times3$ matrix pencil is a homogeneous binary cubic over $\mathbb C$ and has a projective zero. Let $D$ project onto the two orthogonal Schmidt product vectors, padding with an orthogonal product vector if necessary. The projection $P_2$ onto the leading eigenspace and $D$ share a unit vector. Hence $\operatorname{Tr}(P_2D)\ge1$, and $A\succeq\lambda_9 I+(\lambda_2-\lambda_9)P_2$ gives $\operatorname{Tr}(AD)\ge\lambda_2+\lambda_9$. For $R=A-xD\succeq0$, expanding $(\operatorname{Tr}R)^2-8\operatorname{Tr}(R^2)$ gives at least the displayed expression, since $D^2=D$ and $\operatorname{Tr}D=2$. The trace is positive. The ball criterion applied to $R/\operatorname{Tr}R$, followed by restoring $xD$, proves separability for every eigenbasis.

For $A=I+tP_2$, $t\ge0$, the original ball slack is $9+4t-12t^2$. For $1/2\le t\le(1+\sqrt{57})/8$, take $x=(2t-1)/6$, giving the lower bound $(28+8t-32t^2)/3\ge0$. The ball alone covers smaller $t$. The resulting full-orbit bound $(1+\sqrt{57})/8$ improves the direct ball threshold $(1+2\sqrt7)/6$. The exact replay checks the improvement at $t=16/15$. [Addendum, §2](public_sources/CODEX_ROUND2_addendum.md#2-a-spectral-test-from-two-product-projectors) · [Exact replay](scripts/verify_orbit_neighborhood.py)

## Open problems

- The implication for all two-qutrit APPT spectra remains open. On each fixed APPT orbit that could contain an entangled state, the entangled representatives would be a positive distance from the minimizing set. For full-rank orbits with $\eta=0$, use the local PPT neighborhoods and compactness. If $\eta>0$, every minimizer is interior to the separable cone by its decomposition with $\eta I$. The rank-deficient orbit is AS. A bound uniform over spectra approaching rank deficiency remains open.
- A hypothetical entangled APPT state can be pushed along its ray from $I/9$ to the APPT spectral boundary and remains entangled by convexity of the separable set. Its own partial transpose must be positive definite. It remains open how to control such strictly PPT representatives.
- The neighborhood radii and the lengths of the two certified arc segments are unquantified. The remaining part of the arc is unresolved here. For $I+tP_2$, absolute separability from $t>(1+\sqrt{57})/8$ through the APPT endpoint $t=\sqrt2$ remains open in this work. [Round 2 review](public_sources/REVIEW_of_CODEX_ROUND2.md) · [Song–Chen, Corollary 16](https://arxiv.org/html/2409.14347) · [Addendum](public_sources/CODEX_ROUND2_addendum.md)

## Reproduction

Run from the directory containing this note. The four exact checkers use the Python standard library and were replayed with Python 3.12.

~~~sh
python3 -B scripts/certify_appt.py
python3 -B scripts/verify_filtered_choi.py
python3 -B scripts/verify_ppt_contact.py
python3 -B scripts/verify_orbit_neighborhood.py
~~~

They check exact algebraic or rational certificates, rational intervals, finite contact and projector-span examples, and the addendum's sample identities and controls. The arbitrary-state and continuum assertions follow from the analytic arguments. The optional numerical screen was replayed with NumPy 2.5.5, CVXPY 1.9.3 and Clarabel 0.11.1. After installing those dependencies in a Python environment, run the screen.

~~~sh
python3 -B scripts/screen_appt.py
~~~

The numerical screen emitted a solver-accuracy warning in replay. Its grid and SDP values are numerical evidence only. The companion copies retain the proof and review text with portable paths and updated cross-references. [Round 1](public_sources/CODEX_ROUND1.md#replay) · [Round 2](public_sources/CODEX_ROUND2.md#3-exact-checks) · [Addendum](public_sources/CODEX_ROUND2_addendum.md#3-exact-replay-referee-fixes-and-novelty)

## AI use

This work was produced and checked with AI tools, including OpenAI Codex models gpt-6.2-astra / gpt-6.2-sol and Anthropic Claude. The accompanying referee reports are AI reviews. This work has not been reviewed by a human expert.

## References

1. S. Arunachalam, N. Johnston and V. Russo, *Is absolute separability determined by the partial transpose?* Quantum Inf. Comput. **15**, 694–720 (2015). [arXiv:1405.5853](https://arxiv.org/abs/1405.5853)
2. IQOQI Vienna, *Separability from spectrum*, Open Quantum Problem 15. [Problem statement](https://oqp.iqoqi.oeaw.ac.at/separability-from-spectrum)
3. R. Hildebrand, *PPT from spectra*, Phys. Rev. A **76**, 052325 (2007). [arXiv:quant-ph/0502170](https://arxiv.org/abs/quant-ph/0502170)
4. L. Gurvits and H. Barnum, *Largest separable balls around the maximally mixed bipartite quantum state*, Phys. Rev. A **66**, 062311 (2002). [arXiv:quant-ph/0204159](https://arxiv.org/abs/quant-ph/0204159)
5. N. Johnston, *Separability from spectrum for qubit–qudit states*, Phys. Rev. A **88**, 062330 (2013). [arXiv:1309.2006](https://arxiv.org/abs/1309.2006)
6. G. Vidal and R. Tarrach, *Robustness of entanglement*, Phys. Rev. A **59**, 141–155 (1999). [arXiv:quant-ph/9806094](https://arxiv.org/abs/quant-ph/9806094)
7. N. Johnston and O. MacLean, *Pairwise completely positive matrices and conjugate local diagonal unitary invariant quantum states*. [arXiv:1807.06897](https://arxiv.org/abs/1807.06897)
8. L. Chen and D. Ž. Đoković, *Dimension formula for induced maximal faces of separable states and genuine entanglement*. [arXiv:1501.00745](https://arxiv.org/abs/1501.00745)
9. Z. Song and L. Chen, *Extreme points of sets of absolutely separable and positive partial transpose states*, Phys. Rev. A **112**, 022409 (2025). [Journal](https://doi.org/10.1103/7pnp-qgrq) · [arXiv:2409.14347](https://arxiv.org/abs/2409.14347)
10. Z. Song and L. Chen, *Spectral characterizations of entanglement witnesses*. [arXiv:2508.11308](https://arxiv.org/abs/2508.11308)
11. N. Wang, L. Chen and Z. Song, *Extreme points of absolutely PPT states with exactly three distinct eigenvalues*. [arXiv:2603.20717](https://arxiv.org/abs/2603.20717)
12. M. F. Sacchi, *Sparse anisotropic positive maps for qutrit entanglement: exact indecomposability and PPT geometry*, Phys. Rev. A **114**, 042455 (2026). [arXiv:2607.12470](https://arxiv.org/abs/2607.12470) · [Journal](https://doi.org/10.1103/lbj6-bts5)
13. A. Patra and B. C. Hiesmayr, *On the separability of Bell-diagonal states with absolutely positive partial transposition*. [arXiv:2610.12000](https://arxiv.org/abs/2610.12000)
14. A. T. Tran, *Maximum purity of absolutely separable and absolutely PPT states in qutrit–qudit systems*. [arXiv:2611.01306](https://arxiv.org/abs/2611.01306)
15. A. T. Tran, *Purity maxima, absolute separability, and spectral volumes of absolutely PPT states*. [arXiv:2611.01492](https://arxiv.org/abs/2611.01492)
16. J. Ahiable, N. B. T. Kothakonda and A. Winter, *The geometry of absolute separability and other convex matrix properties from spectrum*, Eq. (31). [arXiv:2608.03390](https://arxiv.org/abs/2608.03390)
17. J. Louvet, E. Serrano-Ensástiga, T. Bastin and J. Martin, *Nonequivalence between absolute separability and positive partial transposition in the symmetric subspace*, Phys. Rev. A **111**, 042418 (2025). [Journal](https://doi.org/10.1103/PhysRevA.111.042418)
18. M. A. Jivulescu, N. Lupa, I. Nechita and D. Reeb, *Positive reduction from spectra*, Linear Algebra Appl. **469**, 276–304 (2015). [arXiv:1406.1277](https://arxiv.org/abs/1406.1277)
