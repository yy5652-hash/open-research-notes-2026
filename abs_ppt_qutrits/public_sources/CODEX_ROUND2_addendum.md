PARTIAL RESULT
Every two-qutrit APPT spectrum sufficiently close to either (3,1^8)/11 or (2^3,1^6)/12 is absolutely separable. An explicit spectral test also certifies the full rank-two projection orbit up to t=(1+sqrt(57))/8 in I+tP.
The neighborhood radii are not quantified. The rank-two APPT endpoint t=sqrt(2) and the full conjecture remain open.

## 1. From individual contacts to entire orbits

This addendum continues the already hashed [round 2](CODEX_ROUND2.md). Its argument uses supporting witnesses and compactness to control entire orbits, alongside a separate construction that subtracts two product projectors before applying the separable ball. The target is the two-qutrit case of APPT versus absolute separability. [Statement](../PUBLIC_NOTE.md#problem-and-notation) · [Vienna Problem 15](https://oqp.iqoqi.oeaw.ac.at/separability-from-spectrum)

Write $\zeta_1=(3,1^{[8]})/11$ and $\zeta_3=(2^{[3]},1^{[6]})/12$ as in Song–Chen, Corollary 16. Both spectra were already known to be absolutely separable. We show that each has a whole-orbit neighborhood in which every PPT state is separable. We use [round 2, §2](CODEX_ROUND2.md#2-local-stability-at-full-rank-two-qutrit-contacts): each full-rank APPT state whose partial transpose is singular has a neighborhood in which every PPT state is separable. [Song–Chen, Corollary 16](https://arxiv.org/html/2409.14347)

**The orbit of $\zeta_1$.** Let $\rho=(I+2|\psi\rangle\langle\psi|)/11$. Use Schmidt coordinates $|\psi\rangle=\sum_i s_i|ii\rangle$ with $\sum_i s_i^2=1$. The operator

$$
K=|\psi\rangle\langle\psi|+\sum_{i\ne j}s_i s_j|ij\rangle\langle ij|
$$

is separable. In fact, twirl the product projector of $(\sum_i\sqrt{s_i}\,e_i)\otimes(\sum_i\sqrt{s_i}\,e_i)$ over $D\otimes\overline D$, with the diagonal entries of $D$ independent fourth roots of unity. Put $m=\max_{i<j}s_is_j$. If $m<1/2$, then $I+2|\psi\rangle\langle\psi|$ is the sum of $2K$, a nonnegative combination of diagonal product projectors, and $(1-2m)I$. The last term is interior to the separable cone by the Gurvits–Barnum ball, so $\rho$ is interior as well. If $m=1/2$, the pure partial transpose has eigenvalue $-1/2$ and $\rho^\Gamma$ is singular. The round-2 local theorem applies in this case. [Gurvits–Barnum](https://arxiv.org/abs/quant-ph/0204159) · [Song–Chen, rank-one noise and Corollary 16](https://arxiv.org/html/2409.14347)

**The orbit of $\zeta_3$.** Let $\rho=(I+P)/12$ for a rank-three orthogonal projection $P$, and set $Y=2P-I$. Then $\rho=(3I+Y)/24$ and $\|Y\|_F=3$. The separable ball implies $\|W\|_F\le\operatorname{Tr}W$ for every Hermitian block-positive $W$, by applying $W$ to $I-W/\|W\|_F$ when $W\ne0$. If $\rho$ lies on the boundary of the separable cone, there is a nonzero block-positive supporting $W$ with $\operatorname{Tr}(W\rho)=0$. The separable cone is closed, since its trace-one slice is the convex hull of a compact set of product projectors, and it has interior by the same ball. The two inequalities

$$
3\operatorname{Tr}W=-\operatorname{Tr}(WY)\le 3\|W\|_F\le 3\operatorname{Tr}W
$$

are equalities. Hence the trace-one supporting witness is $(I-2P)/3$.

Song–Chen's proof of Theorem 11(viii) characterizes this equality case. The three-dimensional range of $P$ is locally unitarily equivalent to the antisymmetric space. For a second derivation in this case, block positivity gives $\|M\|_{\rm op}^2\le\|M\|_F^2/2$ for every coefficient matrix $M$ in that range, because the squared maximum product overlap of a vector is its largest squared Schmidt coefficient. The following elementary argument proves the required classification. [Song–Chen, Theorem 11(viii) and the discussion of Conjecture 13](https://arxiv.org/html/2508.11308)

1. The determinant on a two-dimensional matrix pencil is a homogeneous binary cubic, so the range contains a nonzero singular matrix. The norm bound forces it to have rank two with equal singular values. By left and right unitaries and rescaling this matrix becomes $B=\operatorname{diag}(1,1,0)$.
2. For every $C$ in the subspace, put $H(M)=\|M\|_F^2 I/2-MM^*$. The top-left block of $H(B)$ is zero. Positivity of $H(B+tC)$ forces the first variation of that block to vanish for both real and imaginary $t$, by testing its quadratic forms at positive and negative parameters. If $A$ is the top-left $2\times2$ block of $C$, the linear term is $\operatorname{Re}(t\operatorname{Tr} A)I-tA-\bar t A^*$. It vanishes in both directions only if $A=(\operatorname{Tr} A)I/2$.
3. The zero-scalar subspace has dimension two. Write its matrices as $C=\left(\begin{smallmatrix}0&u\\v^T&d\end{smallmatrix}\right)$ with column vectors $u,v\in\mathbb C^2$. Every nonzero such $C$ is singular, hence has rank two with equal singular values. In particular $u,v\ne0$. On the range of $CC^*$, the orthonormal frame $(u/\|u\|,0),(0,0,1)$ gives diagonal entries $\|u\|^2$ and $\|v\|^2+|d|^2$ and off-diagonal $\|u\|\bar d$. Equality of the singular values therefore gives $d=0$ and $\|u\|=\|v\|$. Now the top-left block of $H(B+C)$ is $\|u\|^2I-uu^*$, so $(u,0)$ has zero quadratic form. Positivity implies $H(B+C)(u,0)=0$. Its last entry gives $v^T u=0$.
4. The map $C\mapsto u$ is a complex-linear isomorphism on this two-dimensional subspace. Thus $v=Lu$ for a linear map $L$ with $u^TLu=0$ and $\|Lu\|=\|u\|$ for all $u$. It follows that $L=\alpha J$ where $J=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$ and $|\alpha|=1$. Right multiplication by the unitary $\operatorname{diag}(J,-\alpha)$ sends every matrix in the full subspace to a skew-symmetric one. Both spaces have dimension three, so this identifies the range with the antisymmetric space. Right multiplication is a local unitary action in the coefficient-matrix representation.

In these local bases $P=(I-F)/2$, with $F$ the swap, and $\rho^\Gamma=(I-|\Omega\rangle\langle\Omega|)/8$ for the unit vector $\Omega=\sum_i|ii\rangle/\sqrt{3}$. Thus each conjugate of $\zeta_3$ either is interior to the separable cone or has singular partial transpose. The round-2 theorem covers the latter case.

**Uniformity.** Every point on each compact orbit now has an ambient open neighborhood whose PPT states are separable. The union contains a positive-radius neighborhood of the whole orbit, since the distance from a compact set to a disjoint closed set is positive whenever the latter is nonempty. If an ordered APPT spectrum $\lambda$ is within that radius in Euclidean norm of $\zeta_j$, then every $U D_\lambda U^*$ is PPT and is within the same distance in Frobenius norm of $U D_{\zeta_j}U^*$. This proves absolute separability near both endpoints.

**New boundary coverage.** Consider the published $\nu_{1,2,6}$ family in the parameter $u\in[0,1]$,

$$
\lambda(u)=\frac{(3-u^2,1+u,1+u,1^{[6]})}{11+2u-u^2}.
$$

Its endpoints are $\zeta_1$ and $\zeta_3$. The two unnormalized Hildebrand matrices coincide. Their diagonal entries are $2$ and their off-diagonal entries are $u^2-2,-u,-u$. They annihilate $(1,1,u)^T$ and all their principal minors are nonnegative. For $0<u<1$, the spectrum is extreme in the ordered APPT set. In a convex decomposition, the equal-coordinate groups persist by ordering. Each summand's positive semidefinite Hildebrand matrix must annihilate $(1,1,u)^T$ as well, forcing its high and middle entries to be $3-u^2$ and $1+u$ times its bottom entry. Trace one fixes the spectrum. This also verifies the published extreme-point claim on this arc directly. [Wang–Chen–Song, Eqs. (49)–(57)](https://arxiv.org/html/2603.20717v1)

For $0<u<1$, eight times the unnormalized sum of squares minus the unnormalized trace squared is $(1-u)^2(7u^2+18u+15)>0$. The unnormalized top-two sum exceeds $2\lambda_9+\lambda_8+\lambda_7$ in the same units by $u(1-u)>0$. Thus the arc lies outside both the Gurvits–Barnum ball and Tran's inner polytope. The neighborhood theorem certifies open end segments of this APPT boundary arc. It gives no explicit lengths for the segments and does not certify the middle of the arc. [Gurvits–Barnum](https://arxiv.org/abs/quant-ph/0204159) · [Tran, Theorem C](https://arxiv.org/html/2611.01492)

## 2. A spectral test from two product projectors

Let $A\succeq0$ be a nonzero two-qutrit operator with descending eigenvalues $\lambda_i$ and trace $T$. In the span of any two leading eigenvectors, the determinant pencil argument above gives a unit vector of Schmidt rank at most two. Let $D$ project onto its two Schmidt product vectors, padding by a second orthogonal Schmidt product vector if its rank is one. Then $D$ is separable, $\operatorname{Tr}D=2$, and $\operatorname{Tr}(P_2 D)\ge1$, since both projections contain that vector. Here $P_2$ projects onto the chosen leading eigenspace. From $A\succeq\lambda_9 I+(\lambda_2-\lambda_9)P_2$, we obtain $\operatorname{Tr}(AD)\ge\lambda_2+\lambda_9$.

For $0\le x\le\lambda_9$, $R=A-xD$ is positive and has positive trace. The ball slack of $R$ obeys

$$
(\operatorname{Tr}R)^2-8\operatorname{Tr}(R^2)
\ \ge\ T^2-8\operatorname{Tr}(A^2)+\bigl[16(\lambda_2+\lambda_9)-4T\bigr]x-12x^2.
$$

If the right-hand side is nonnegative, $R$ lies in the separable ball after normalization. Adding $xD$ proves separability. The test depends only on the spectrum, so it certifies absolute separability. The optimal $x$ for this bound is $[16(\lambda_2+\lambda_9)-4T]/24$ clipped to $[0,\lambda_9]$. This is a sufficient criterion. [Gurvits–Barnum](https://arxiv.org/abs/quant-ph/0204159)

For $A=I+tP_2$ with $t\ge0$, its original ball slack is $9+4t-12t^2$. For $1/2\le t\le(1+\sqrt{57})/8$, choosing $x=(2t-1)/6$ gives the lower bound $(28+8t-32t^2)/3\ge0$. Smaller $t$ is already within the ball. The resulting full-orbit bound $(1+\sqrt{57})/8\approx1.06873$ improves the direct ball threshold $(1+2\sqrt7)/6\approx1.04858$. The APPT endpoint is $\sqrt2$. For example, if $P_2$ projects onto the span of the antisymmetric pairs $12$ and $13$, the partial transpose has an eigenvalue $1-t/\sqrt2$ before normalization. The remaining interval to the APPT endpoint is open for this argument. [Song–Chen, Corollary 16](https://arxiv.org/html/2409.14347)

## 3. Exact replay, referee fixes and novelty

- [New exact replay](../scripts/verify_orbit_neighborhood.py) passed with the prescribed Python and no priority adjustment. It independently verifies the antisymmetric partial transpose, the rational boundary identities for 860 parameter samples, and an instance at $t=16/15$ with ball slack $-29/75$ before subtraction and $28/675$ after. Its falsification control gives partial-transpose expectation $-1$ at $t=3/2$ on an unnormalized probe for the antisymmetric rank-two example. The general claims use the analytic proofs above.
- The [round 1 referee report](REVIEW_of_CODEX_ROUND1.md) documents the round 1 fixes. Its fixes remain incorporated in [round 2, §4](CODEX_ROUND2.md#4-referee-fixes-to-round-1). These are Sacchi's Propositions 5 and 6 and the zero-expectation spanning condition, the adjoint and cyclic-orientation identification in the one-sided AJR exclusion, the referee's $r/45$ diagonal-filter bound, and the trace normalization of Wang–Chen–Song's printed $\nu_{2,5,2}$ parameter. The [round-2 exact replay](../scripts/verify_ppt_contact.py) passed again. The [round 2 referee report](REVIEW_of_CODEX_ROUND2.md) checks the singular-contact and local PPT theorems. The addendum has no separate referee report.
- On 2026-11-26, I checked the original Hildebrand and Vienna problem references, Song–Chen's 2025 extreme-state paper and 2026 witness paper, Wang–Chen–Song's 2026 three-level classification, and recent work on Bell eigenbases and spectral purity. Search combinations included “absolutely separable”, “two-qutrit”, “PPT neighborhood”, “rank-two projection”, “Gurvits Barnum”, “antisymmetric” and “$\nu_{1,2,6}$”. Indexed searches also covered Zenodo, GitHub including OpenAI's math repository, Preprints.org, OpenReview, Hexagon Math, ResearchGate, Scholar, and author pages. Those indexed checks were limited. The subspace classification and APPT boundary arc are published. The candidate additions are the full-orbit neighborhoods and the explicit two-product-projector test. I found no matching statement of those additions or a full resolution in the sources checked. No priority is asserted. [Hildebrand](https://arxiv.org/abs/quant-ph/0502170) · [Song–Chen](https://arxiv.org/html/2508.11308) · [Wang–Chen–Song](https://arxiv.org/html/2603.20717v1) · [Patra–Hiesmayr](https://arxiv.org/abs/2610.12000) · [Tran](https://arxiv.org/html/2611.01492) · [Formalization issue](https://github.com/google-deepmind/formal-conjectures/issues/3421)

The next open case is the full orbit at $t=\sqrt2$. The two-product-projector construction isolates a PSD remainder and has a strict margin at $16/15$. The unresolved step is to exploit the rank-two plane's geometry sufficiently to cover the remaining interval. The new proof has not undergone external review.
