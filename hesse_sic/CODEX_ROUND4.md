# A universal visibility of 33027/50000 for qutrit measurements

**PARTIAL RESULT.** Every finite-outcome qutrit POVM admits an ancilla-free, randomized projective simulation after depolarization at visibility $33027/50000$. A direct three-slot construction reaches $659/1000$. Merging repeated labels and a dual deletion argument give the stronger value. Together with the Hesse upper bound this gives
$$
         0.66054\ \leq v_3\ \leq\ h=(1+4\cos(\pi/9))/6=0.79312841\ldots .
$$
The construction applies directly to arbitrary ranks and numbers of labels. The direct protocol uses 65 pairs of rational positive-definite matrices. Two further pairs and six rational induction steps establish the final bound. A separate six-inequality certificate bounds the best possible visibility of the displayed seven-parameter formula by 0.65955. The global equality at $h$ remains open.

## Literature check, 26 November 2026

The noise throughout is $\Phi_t(E_a)=tE_a+(1-t)\operatorname{tr}(E_a)I/3$. Shared classical randomness and output postprocessing are allowed. Measurements act on the qutrit itself.

| Source | Relevant result |
|---|---|
| Oszmaniec, Guerini, Wittek and Acín | Lemma 1 gives $1/d$, hence $1/3$ here. Lemma 3 characterizes three unit-trace qutrit effects. Supplemental Eq. (70) reports 0.5559 for the **WH-covariant** qutrit optimization. [Paper and supplement](https://arxiv.org/pdf/1609.06139) |
| Guerini, Bavaresco, Terra Cunha and Acín | Their simulability framework distinguishes joint measurability, outcome-count restrictions and projective simulation. Guerini's thesis, Theorem 6, gives the same $1/d$ construction. [Paper](https://arxiv.org/abs/1705.06343) · [Thesis, chapter 5](https://www.mat.ufmg.br/posgrad/wp-content/uploads/TesesDissertacoes/Tese105.pdf) |
| Kotowski and Oszmaniec | Result 2 gives 0.02 in every dimension for the same depolarization. The postselected and auxiliary-qubit guarantees in the same paper concern different resources. [Result 2](https://arxiv.org/html/2501.09339v1) |
| Cobucci et al. | Eq. (9) bounds $v_3$ from above by the Hesse value. The unrestricted minimizing claim is a conjecture supported by numerical searches. [PRL](https://journals.aps.org/prl/abstract/10.1103/slt1-gfv6) |
| Brinster et al. | Their SDP hierarchy gives upper bounds for target measurements, including the Hesse and flagged SICs. An upper bound for an individual target cannot supply the universal lower bound. [Paper](https://arxiv.org/abs/2511.04446) |

I found neither an earlier all-qutrit half-visibility theorem nor a stronger universal value in the checked sources. Searches included “universal lower bound qutrit projective simulability visibility all POVMs”, “most non-projective qutrit Hesse lower bound”, citing work, and domain-filtered searches of arXiv, Zenodo, GitHub, OpenReview, Preprints.org, ResearchGate, Scholar and hexagonmath.org. Search-engine coverage of those sites is incomplete. No priority claim is made. The project's earlier results and the Hesse upper endpoint are detailed in CODEX_ROUND3.md, CODEX_ROUND.md and ROUND2.md.

## The three-slot protocol

Write $p_a=\operatorname{tr}E_a/3$, discard zero effects, and let $P_a=E_a/(3p_a)$. These density operators obey $\sum_a p_aP_a=I/3$. For three slots write $A,B,C$ for their density operators. Use the following seven rational coefficients.
$$
 (u_0,u_1,u_2,d_0,d_1,d_2,d_3)=
 (437731/225000,-22713/20000,171161/100000,
 567127/300000,1960223/1000000,-745547/1000000,-614057/1000000).
$$
Set $x_A=\operatorname{tr}(BC)$, define $x_B,x_C$ cyclically, and put
$$
 q=u_0+u_1(x_A+x_B+x_C)+u_2\operatorname{Re}\operatorname{tr}(ABC).
$$
For the first slot define
$$
 T_A=d_0 A+d_1(BC+CB)/2+d_2 x_A A+d_3(BAC+CAB)/2 .
$$
Define $T_B,T_C$ by cyclic rotation. With $D(X)=X-\operatorname{tr}(X)I/3$ set
$$
 F_A=qI/3+D\bigl(T_A-(T_A+T_B+T_C)/3\bigr),
$$
and likewise for the other slots. Each $F$ has trace $q$, and their sum is $qI$. The matrices are equivariant under permutations of slots and simultaneous unitary conjugation. Section “Positive branches” proves $F_A,F_B,F_C\succeq0$.

1. Select the ordered labels $(i,j,k)$ with probability $p_i p_j p_k q(P_i,P_j,P_k)$. These probabilities can be tabulated in advance. This is classical sampling without success conditioning on the input quantum state.
2. On the selected branch simulate the three unit-trace effects $F_A/q,F_B/q,F_C/q$ by a random qutrit basis. Output the label in the measured slot. Slots carrying the same label are added. Zero-mass branches are omitted.

Here is a finite way to carry out step 2. If a unit-trace effect has rank one, it is a projector. The other two sum to its orthogonal plane, commute there, and their complementary eigenvalues give the two probabilities for swapping the plane's basis labels. Otherwise all three ranks are at least two. The real vector spaces of traceless Hermitians supported on their ranges have total dimension at least nine. Their sum maps to the eight-dimensional traceless space, so a nonzero tuple of supported perturbations sums to zero. Move in both directions to the first PSD endpoints and mix them with the probabilities representing the starting point on the segment. Nonzero traceless components have both signs, so both endpoints are finite and each loses rank. Recursing terminates. This is the constructive form of the qutrit unit-trace lemma.

**Exact output.** On density matrices every displayed expression is affine separately in each slot. For the linear extension to arbitrary matrices insert the trace of each missing slot in every monomial, and replace the real triple trace by $\operatorname{tr}((AB+BA)C)/2$. Independence in the reference product law $p_i p_j p_k$ permits replacing any summed slot by $I/3$. In particular
$$
 \mathbb E q=q(I/3,I/3,I/3)=u_0+u_1+u_2/9=1 .
$$
With $B=C=I/3$ the four centered, traceless words multiplying the $d$'s are respectively $2D(A)/3,-2D(A)/9,2D(A)/9,0$. Thus $F_A(A,I/3,I/3)=I/3+tD(A)$, where
$$
 t=2d_0/3-2d_1/9+2d_2/9=659/1000.
$$
Each of the three slots contributes $p_a F_A(P_a,I/3,I/3)$ to label $a$. Their sum is exactly $\Phi_t(E_a)$. This proof includes mixed inputs by separate affinity and includes repeated labels. A separately implemented exact replay enumerates the labelled branches on complex rational frames with 3, 4, 5 and 9 labels and on a split frame with a zero effect. It checks mass, matrix positivity, and output marginals.

## Positive branches

It suffices to treat pure inputs by separate affinity. For two fixed unit vectors $b,c$, rephase so that their inner product is real and nonnegative. The normalized sum and difference are orthogonal. In a common unitary basis their projectors are represented by the unnormalized vectors $(1,x,0)$ and $(1,-x,0)$ with squared norm $1+x^2$, for $0\le x\le1$. Coincident and orthogonal rays are the endpoints. The first slot remains an arbitrary complex ray.

Write $L_x(A)$ for the *linear extension* of $F_A$ with the two unnormalized projectors in the other slots. The physical effect differs by the strictly positive divisor $(1+x^2)^2$. Form its Hermitian Choi matrix
$$
 M(x)=\sum_{ij}|i\rangle\langle j|\otimes L_x(|i\rangle\langle j|).
$$
Its entries are real polynomials of degree at most four. For any complex $a,v$, the expectation of $M(x)$ on $\bar a\otimes v$ equals $v^* L_x(aa^*)v$. If $M=H+Y^{\Gamma}$ with $H,Y\succeq0$ and $\Gamma$ transposition of the first factor, this expectation is nonnegative. Partial transposition simply conjugates that factor of the testing product vector. This is the dual cone certificate for positivity on PPT tests and suffices for product tests in particular.

Split $[0,1]$ into 16 equal, closed intervals. A quartic has five Bernstein controls on each interval. The verifier computes them by interpolating the exact integer matrices $18M(k)$, $k=0,1,2,3,4$, and polarizing each quartic Lagrange polynomial. The control with index $j$ evaluates the symmetric multi-affine polarization on $4-j$ left and $j$ right endpoints. At an intermediate point the matrix is a convex combination with the ordinary binomial weights. Adjacent intervals share one endpoint, leaving 65 controls. For every control $M_b$ the stored symmetric matrix $Y_b$ has entries in $2^{-30}\mathbb Z$. Exact rational Schur complements certify both $Y_b\succ0$ and $M_b-Y_b^\Gamma\succ0$. This proves positivity on the entire interval and for complex $a,v$. Cyclic permutation gives the other two effects. The pointwise proofs imply $q\ge0$.

**Limit of the formula.** If the seven coefficients above are left free, normalization is one linear equation and visibility is a linear objective. Each choice of three rays and one test vector gives a necessary homogeneous linear inequality from $v^* F_A v\ge0$. Six such tests with Gaussian-integer vector coordinates suffice. The ceiling checker normalizes all projectors exactly, then solves seven linear equations to express $U\,\mathrm{normalization}-\mathrm{visibility}$ as a positive sum of the six inequalities. It verifies $659/1000<U<65955/100000$. This uses only necessary product-vector tests and also bounds protocols of this form that might use a different proof of positivity. A second set of six tests restricts the input rays to the Hesse frame itself. It uses rational arithmetic in the basis $1,i\sqrt3$, tests the combined branch mass when all labels coincide, and tests only the singleton effect when the other two labels coincide. It bounds the unmodified formula on Hesse by $0.694$, even if the coefficients are selected for that frame. The Hesse visibility $h$ is higher. These ceilings concern the specified construction alone.

## Raising the bound to 33027/50000

The fixed formula leaves some classical noise visible when two sampled labels agree. Reassigning those branches gives a different protocol, to which the seven-parameter ceiling does not apply. A dual argument handles arbitrarily small outcome weights. Write $c=659/1000$ throughout this section.

**Extractable constant outcomes.** If the three labels are all $a$, their combined effect is $qI$. For any density matrix $A$,
$$
 q(A,A,A)=u_0+3u_1\operatorname{tr}(A^2)+u_2\operatorname{tr}(A^3)\ \geq\ 1/4.
$$
Indeed $u_0+3u_1+u_2\geq1/4$, $u_2\geq0$, and $-3u_1-3u_2/2\geq0$. Newton's identity gives $1-\operatorname{tr}(A^3)=3(1-\operatorname{tr}(A^2))/2-3\det A$.

If the labels are $(b,a,a)$, with $a\ne b$, the two combined effects are $F_B$ and $qI-F_B$, where $B$ occupies the singleton slot. If $qI-F_B\succeq\sigma I$, one can extract a constant outcome $a$ of unnormalized mass $\sigma$ and still simulate the remainder. The remaining pair is binary, so diagonalizing $F_B$ and classically postprocessing its eigenbasis suffices. The two additional rational certificates in codex_round4_gain.py prove
$$
 qI-F_B\succeq (44/1000)I \quad\text{for coincident pure repeated-slot rays},\qquad
 qI-F_B\succeq (20/1000)I \quad\text{for orthogonal pure repeated-slot rays}.
$$
The singleton density operator is arbitrary. In the pair chart these are $x=0,1$. For the Choi matrix of the complement, replace each $3\times3$ block $M_{ij}$ by $\operatorname{tr}(M_{ij})I-M_{ij}-\delta_{ij}\sigma(1+x^2)^2I$. The same exact partial-transpose certificate as above proves block positivity. For a repeated label of rank two, expand its density matrix twice in its eigenbasis. The two independent eigenvector choices coincide with probability $\operatorname{tr}(A^2)\geq1/2$. Otherwise they are orthogonal. Separate affinity therefore gives $\sigma=32/1000$ for rank at most two, and $\sigma=44/1000$ for rank one.

The available constant mass at $a$ is at least
$$
 s_a=p_a^3/4+3\sigma p_a^2(1-p_a).
$$
The two terms use disjoint ordered events. If every nonzero $p_a\ge m$, remove exactly $\lambda p_a$ constant mass at label $a$, with $\lambda=m^2/4+3\sigma m(1-m)$. This works because $s_a/p_a$ is increasing on $[0,1]$ at the stated values of $\sigma$. Renormalizing the remaining classical branches gives exactly $\Phi_{c/(1-\lambda)}(E)$. For example, nine equally weighted pure effects admit the explicit visibility $53379/79694>0.66979$, without any assumption on mutual overlaps.

**Small-label deletion in the dual.** Let $r$ be a universal visibility for *all* qutrit POVMs with at most $n-1$ labels, including mixed effects. For any Hermitian score tuple $W_a$ and target $t>0$, choose an extreme maximizing POVM $G$ for the scores $\Phi_t(W_a)$. The ordinary POVM SDP has a common optimal dual matrix $Y$, with slacks $Z_a=Y-\Phi_t(W_a)\succeq0$ and $Z_aG_a=0$. Strict feasibility gives strong duality. Put $L_a=Z_a-(1-t)\operatorname{tr}(Z_a)I/3$. As $\Phi_t^{-1}(Z_a)=L_a/t$, it suffices to construct a simulable measurement $M$ with $\sum_a\operatorname{tr}(L_aM_a)\leq0$. Its score under $W$ is then at least $\operatorname{tr}Y$, the optimum under the depolarized scores. Doing this for every $W$ proves universal inclusion by separation.

If some label $j$ has $p_j=\operatorname{tr}(G_j)/3\leq m<1/3$, delete it and whiten the others:
$$
 K=(I-G_j)^{-1/2},\qquad H_a=K G_a K\quad(a\ne j),\qquad H_j=0 .
$$
They sum to $I$. Apply $r$ to this $(n-1)$-label POVM. The eigenvalues of $K$ lie in $[1,b]$ with $b=(1-3m)^{-1/2}$. For every unit $v$, the squared sine of its angle with $Kv$ is at most $\rho^2=((b-1)/(b+1))^2$. To see this, set $z=v^*Kv$ and use $K^2\preceq (1+b)K-bI$. Then $z^2/((1+b)z-b)\ge 4b/(1+b)^2$ by a squared difference. For $v$ in the support of $G_a$, $Z_av=0$. Consequently $(Kv)^*Z_a(Kv)\leq\rho^2\|Kv\|^2\operatorname{tr}Z_a$. Summing a spectral decomposition of $G_a$ gives
$$
 \operatorname{tr}(Z_a\Phi_r(H_a))
 \leq [r\rho^2+(1-r)/3]\operatorname{tr}(H_a)\operatorname{tr}(Z_a).
$$
Thus $M=\Phi_r(H)$ passes the dual test whenever $t\leq r(1-3\rho^2)$. Deletion here is a way to satisfy every separating score. The deleted-label measurement alone does not reproduce the original target's deleted effect.

**Induction over the number of labels.** An extreme POVM obeys $\sum_a\mathrm{rank}(G_a)^2\leq9$, since any nonzero tuple of supported Hermitian perturbations summing to zero contradicts extremality. At most one positive effect can have rank two, since two planes intersect and one can transfer an intersection projector between them. A full-rank effect at an extreme point is the sole positive effect. With seven or more positive labels all effects have rank one. If the optimizing POVM has fewer than $n$ positive labels, the previous universal bound applies directly. Otherwise use the explicit repeated-label scheme on $G$ when all its probabilities are at least $m$, and use deletion when one is at most $m$.

Round 3 supplies the initial $r_3=5/6$ for three arbitrary-rank labels via its four-ray theorem. The local independent referee report on round 3, REVIEW_codex_astra.md, accepts this input. Each row certifies both $c/(1-\lambda)$ and $r_{n-1}(1-3\rho^2)$ strictly above the reported $r_n$.

| $n$ | cutoff $m$ | $\sigma$ | certified $r_n$ |
|---:|---:|---:|---:|
| 4 | 0.21312 | 0.032 | 0.677603 |
| 5 | 0.08874 | 0.032 | 0.665476 |
| 6 | 0.04883 | 0.032 | 0.662348 |
| 7 | 0.02730 | 0.044 | 0.661441 |
| 8 | 0.02135 | 0.044 | 0.660897 |
| 9 | 0.01740 | 0.044 | **0.660540** |

All table tests use rational bounds, including a downward integer-square-root bound for $\sqrt{1-3m}$. Extremal qutrit POVMs on any finite list have at most nine positive labels. Decomposition into extremals and relabelling therefore prove the same lower bound for every finite-outcome qutrit POVM. The weak-limit extension to standard Borel outcomes, when allowed, follows from round 3, §1.

**Recovering a projective mixture at the stronger value.** For any target the qutrit rank-vector feasibility SDP at $t=33027/50000$ now has a solution. Decompose its trace-one triples by the endpoint procedure above, and its binary branches by diagonalization. There is also a terminating, albeit expensive, construction that avoids selecting an exact SDP optimizer. All table tests have slack greater than $10^{-9}$ in visibility. Thus the target is simulable at $t+10^{-9}$. Dilution with the trivial measurement puts $\Phi_t(E)$ in the relative interior on its positive labels, by the binary perturbation ball in CODEX_ROUND3.md, §1. Enumerate rational complex unitary bases by Cayley transforms of Gaussian-rational skew-Hermitians, and all label assignments. These bases are dense by the Cayley chart and closure. The convex hull of this dense generator set contains the relative interior of the closed hull: surround an interior point with a simplex inside the hull, approximate its vertices by finite mixtures of generators, and use stability of strict barycentric coordinates. Consequently some finite library contains the target. Test membership by linear programming and sample the resulting mixture. For rational input the finite memberships and coefficients can be checked over the rationals. The three-slot protocol at $0.659$ has the much smaller direct sampling formula.

## The global branch-and-bound at the Hesse threshold

**Feasibility estimate made before the pilot.** The maximal-minor Cayley chart in round 3 has 28 real coordinates after continuous symmetries. Even four uniform intervals per coordinate give $4^{28}=2^{56}$ boxes before pruning. At a hypothetical million boxes per second this is over 2,200 years. This estimates a uniform grid only. The certified Hesse box has side $2^{-479}$ and certifies its own neighborhood. A global adaptive proof would need broad inequalities to remove most of the rest. Under the run limit I reused the exact previous frontier and tested two regions with different sources of dual slack.

**A lower bound on the support gap for every SDP witness.** Write $H(W)$ for the maximum score of a labelled projective measurement and $p_i>0$ for reference probabilities. Put $\bar W=\sum_i p_iW_i$, $B=\operatorname{tr}\bar W$, and $D=\sum_i p_i\|W_i-\bar W\|_1$. For the binary choice $i,j$ the dual optimum is $\operatorname{tr}(W_i+W_j+|W_i-W_j|)/2$; the corresponding binary spectral projector attains it. Sampling $i,j$ independently gives
$$
 H(W)-B\ \geq\ \tfrac12\sum_{ij}p_i p_j\|W_i-W_j\|_1\ \geq\ D/2.
$$
For two normalized effect tuples their score difference is unchanged by subtracting $\bar W$ from each score. Consequently an interval bound $\|\Delta_i\|_{\rm op}\leq \epsilon p_i$ bounds the absolute change in score by $\epsilon D$, uniformly over all qutrit rank-vector SDP witnesses. This sign is important: a single feasible dual witness for the visibility maximization supplies an upper bound. Here a feasible projective simulation at a reference point and support domination for **every** witness supply the box lower bound.

**Six varying axial coordinates.** Use the round-3 chart $V(X)=[(I+XX^*)^{-1}(I-XX^*)\mid 2(I+XX^*)^{-1}X]$. A reference $X_0$ keeps the real entry in row $\lfloor j/2\rfloor$ of extra column $j=0,\ldots,5$ and sets the other 22 real coordinates to zero. All reference effects are diagonal and are simulable in one basis. Vary the retained entries independently in $[1/8,3/8]$. One remaining coordinate ranges in $[-1/64,1/64]$ and the other 21 in $[-1/8192,1/8192]$. The Cayley resolvent identity gives $\|V(X)-V(X_0)\|_{\rm op}\leq2\|X-X_0\|_F=:d$. If the least retained entry is bounded below by $a$ and $K=2(\max |(X_0)_{ij}|)^2$, all reference column lengths are at least $\ell=\min(1-K,2a)/(1+K)>0$. For a column of length $l$, its effect perturbation has norm at most $2ld+d^2$. This also bounds the depolarized perturbation by contraction. If $d\leq\ell/64$ then $2d/l+(d/l)^2<1/30$. With $p_i=l_i^2/3$ the perturbation is therefore smaller than $(1-4/5)p_i/2$. The reference mixture at $4/5$ has dual margin $(1-4/5)D/2$, which certifies the whole box.

**An extremal, noncommuting nine-effect box.** A second region is centered at the rational chart point
$$
 20\,\mathrm{Re}\,X=
 \begin{pmatrix}3&4&3&2&4&3\\2&-4&-1&5&-2&3\\5&-2&4&2&1&-4\end{pmatrix},
 \qquad
 20\,\mathrm{Im}\,X=
 \begin{pmatrix}0&0&0&0&0&0\\0&2&1&-1&3&-1\\0&-1&2&2&-3&1\end{pmatrix}.
$$
The checker verifies $XX^*<I$, the Parseval identity, a strictly maximal core determinant among all 84 triples, unequal effect weights, and a positive determinant of the nine-projector Gram matrix using the weighted effects. Hence the central POVM is extreme: a supported Hermitian perturbation of a rank-one effect is a real multiple of it. Its nine nonzero effects also preclude projective simulability at visibility one.

At $s=41/50$ a numerical rank-vector SDP proposed 45 labelled triple branches. We store their dyadic weights and two traceless matrices per branch. Rational reconstruction defines the third by completeness. Every branch passes strict positive definiteness and the residual weight is nonnegative. Giving the residual weight to trivial outcomes in proportions $p_i=\operatorname{tr}(E_i^0)/3$ gives a simulable tuple within $p_i/10000$ in operator norm of each central target at $s$. This estimate is checked with exact row sums on the realification. Thus the numerical solver's accuracy warning has no role in acceptance.

Take all coordinates within $2^{-17}$ of this center, rounding the endpoints inward to units of $2^{-480}$. Write $t=4/5$. Dilute the stored simulation at weight $t/s$ with the trivial tuple. For a cell point the total per-label error relative to its central approximation is at most $(2d+d^2)+(t/s)p_i/10000$, where $d<11\cdot2^{-17}$. The verifier checks this is smaller than $(1-t/s)p_i/2$ for all nine labels. The interval support bound then proves $v^*\ge4/5>h$ throughout this full-dimensional box. All 28 coordinates vary, including complex and non-WH perturbations.

**Coverage accounting.** The script replays the earlier chart exclusions, the 113 earlier $4/5$ boxes and the Hesse theorem's dyadic cell at $h$. It intersects the two pilots with the 4,795 old unresolved boxes, partitions their complements, and checks exact integer volumes. The axial pilot met three old cells. It made 57 bisections and certified 18 pieces comprising exactly $11/128$ of **that pilot's** volume. Its full volume is $2^{-269}$ in raw coordinates, compared with root volume $2^{28}$. The separate extremal box was certified in one piece. The remaining 5,053 boxes consist of 5,011 pieces outside the pilots and 42 unresolved pieces inside the axial pilot. The frontier count grew through subdivision while its total volume decreased. The optional frontier command below prints its exact endpoints. No moduli-volume probability, exhaustive $h$ cover, or counterexample follows from this pilot.

## Reproduction and next step

Use the project Python with assertions enabled. The main verifier and the two supplemental dual checks replay stored rational data without solving an SDP. CVXPY 1.9.3 and SciPy 1.18.1 were used to propose witnesses; the optional search scripts perform floating-point optimization. SciPy's version-specific documentation was retrieved via Context7. The CVXPY query returned master snippets; the accepted computations depend on the exact rechecks. [SciPy 1.18.1 optimization tutorial](https://github.com/scipy/scipy/blob/v1.18.1/doc/source/tutorial/optimize.rst) · [CVXPY 1.9.3 source](https://github.com/cvxpy/cvxpy/tree/v1.9.3)

~~~sh
P='python3'
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
timeout 120s "$P" -B codex_round4_certificate.py
timeout 120s "$P" -B codex_round4_marginals.py
timeout 120s "$P" -B codex_round4_ceiling.py
timeout 120s "$P" -B codex_round4_gain.py
timeout 120s "$P" -B codex_round4_cover.py
# Add --frontier to the last command to print the outstanding rectangles.
~~~

The requested independent Astra CLI could not initialize its local app-server under the filesystem sandbox. Round 4 has no independent referee verdict. No data were published or sent to a recipient. The next protocol worth testing samples four labels and allows joint four-label decompositions. Merely retuning the seven coefficients cannot reach $h$ even on the Hesse frame. On the moduli side, a practical next target is the eight-real-dimensional five-ray stratum, followed by quantitative extension to its nearby faces.
