# Codex round 1 — PARTIAL RESULT

> Public edition with scope and attribution corrections. See the [public note](../PUBLIC_NOTE.md) and the [AI review](REVIEW_of_CODEX_ROUND1.md).


For $d=2,n=3$, the product output majorizes every output at the scout's $p=1/2$, including all mixed inputs and every Ky Fan rank. The same certificate gives all ranks for $1/2\le p\le4/3$. For $0<p<1/2$ it gives the lower interior stop-loss knot. The upper interior knot on that interval and the general $d,n$ conjecture remain open in this round.

## First experiment

Use the [Acín form](https://arxiv.org/abs/quant-ph/0003050) with support $000,100,101,110,111$, nonnegative amplitudes, and phase in $[0,\pi]$ on $100$. Covariance of local depolarization permits local-unitary reduction. The seeded numerical run swept all three biseparable cuts at 513 Schmidt weights each, then sampled 190,464 points using three Dirichlet concentrations on each of the 31 nonempty supports. It included both phase endpoints and continuous phases. The product control gives gaps $(0,0)$ and each Bell-times-pure control gives $(-2,-6)$, in units of $1/64$. The full-support maxima were $(-3.45\times10^{-9},-1.04\times10^{-8})$. The proper-face maxima $(5.68\times10^{-14},4.26\times10^{-14})$ are at floating-point precision. These are numerical observations. The proof below covers the continuous domain.

## Exact certificate

Write $r=1-p$, $D_r(X)=rX+(1-r)\operatorname{Tr}(X)I/2$, and $A=8D_r^{\otimes3}(\rho)$. First take $0<r<1$. Put $F_x(H)=\operatorname{Tr}(H-xI)_+$. The identity $F_x(H)=\max_{0\preceq Q\preceq I}\operatorname{Tr}Q(H-xI)$ gives convexity in the input. For Hermitian $B$, $F_0(B)$ is monotone in Loewner order and subadditive, by the same identity. It suffices to prove the bounds for a pure $\rho=|\psi\rangle\langle\psi|$.

The channel expansion over retained subsets gives $(1-r)^3 I\preceq A\preceq(1+r)^3 I$. The empty subset gives the lower bound, and each retained density matrix, tensored with identity on its complement, is bounded by $I$. The coefficients of the expansion are $(2r)^{|S|}(1-r)^{3-|S|}$, which sum to the upper bound. The scaled reference eigenvalues from largest to smallest are $(1+r)^3,\ (1+r)^2(1-r)$ three times, $(1+r)(1-r)^2$ three times, and $(1-r)^3$. The two outer stop-loss knots follow from the operator bounds and equal trace. Between reference knots, the reference stop-loss is affine in $x$ and $F_x(A)$ is convex. Outside them the stop-loss functions agree. Hence both interior knots suffice for every $x$. For each $k$, the leading sum is $\min_x \{kx+F_x(A)\}$, with a minimum between the $k$-th and $(k+1)$-st eigenvalues (the endpoints $k=0,8$ follow directly).

### Spin flip and one-qubit marginals

Let $\widetilde\psi=\sigma_y^{\otimes3}\overline\psi$, $\widetilde\rho=|\widetilde\psi\rangle\langle\widetilde\psi|$, and write $8\rho=I+T_1+T_2+T_3$ by Pauli weight. Spin flip multiplies the weight-$j$ term by $(-1)^j$, since $\sigma_y P^T\sigma_y=-P$ for each nonidentity Pauli $P$. Thus $T_2=4(\rho+\widetilde\rho)-I$ and $T_3=4(\rho-\widetilde\rho)-T_1$. Substituting into $A=I+rT_1+r^2T_2+r^3T_3$ gives
$$
 A=cI+hT_1+u\rho+v\widetilde\rho,\qquad
 c=1-r^2,\quad h=r(1-r^2),\quad
 u=4r^2(1+r),\quad v=4r^2(1-r).
$$
At $r=1/2$, this is $64Y=6I+3T_1+12\rho+4\widetilde\rho$, where $Y=D_r^{\otimes3}(\rho)$.

In the eigenbases of the three marginals, $T_1$ is diagonal with values $\pm a_1\pm a_2\pm a_3$, where $a_i=1-2m_i$ and $m_i$ is the smaller eigenvalue of the $i$-th marginal. Let $s=a_1+a_2+a_3$. Denote by $e_+$ the product of the three larger-eigenvalue eigenvectors and by $e_-$ the product of their complements. Their entries in $T_1$ are $s$ and $-s$. The other six entries belong to $[-1,1]$. Indeed, $m_k\le m_i+m_j$ by the [polygon inequalities](https://arxiv.org/abs/quant-ph/0209085). Directly, the projection onto the joint larger-eigenvalue vector on $ij$ has failure probability at most $m_i+m_j$ by the union bound for commuting projections. Its success probability is at most $\lambda_{\max}(\rho_{ij})=1-m_k$ by the pure-state Schmidt spectra across $ij|k$. Hence $a_i+a_j-a_k\le1$. It is also at least $-1$ since $0\le a_i\le1$. These are the six signed values and their negatives. Degenerate marginal eigenvalues allow any orthonormal eigenbasis.

### Lower interior knot

Let $\ell=c-h=(1+r)(1-r)^2$. The diagonal operator $cI+hT_1$ has at most one eigenvalue below $\ell$. The positive semidefinite updates $u\rho+v\widetilde\rho$ preserve that upper bound on the count, by ordered eigenvalue monotonicity. Therefore
$$
 \operatorname{Tr}(\ell I-A)_+\le \ell-(1-r)^3=2r(1-r)^2 .
$$
The product spectrum attains this value. Equal trace transfers the inequality to $F_\ell$, since $F_\ell(A)-\operatorname{Tr}(\ell I-A)_+=8-8\ell$. At $p=1/2$, in the scout's normalization $A'=64Y$, this is $\operatorname{Tr}(A'-3I)_+\le42$.

### Upper interior knot

Let $H=c+h=(1+r)^2(1-r)$ and now take $0<r\le1/2$. Its reference bound is $(1+r)^3-H=2h+u$. If $s\le1$, then $h(T_1-I)\preceq0$ and $F_H(A)\le u+v\le u+2h$. Here $3v\le4h$ follows from $4h-3v=4r(1-r)(1-2r)\ge0$.

For $s>1$ write $L=h(3-s)$, $b=h(s+1)=4h-L$, $P_\pm=|e_\pm\rangle\langle e_\pm|$. The six middle entries give
$$
 h(T_1-I)\preceq h(s-1)P_+-bP_- .
$$
Set $C=v\widetilde\rho-bP_-$ and $\delta=1-|\langle e_-|\widetilde\psi\rangle|^2$. Single-qubit spin flip interchanges a unit vector and its orthogonal complement up to phase. Thus $\delta=1-|\langle e_+|\psi\rangle|^2\le\sum_i m_i=(3-s)/2=L/(2h)$, again by the commuting-projection union bound.

The matrix $C$ has at most one positive eigenvalue because its quadratic form is nonpositive on the orthogonal complement of $\widetilde\psi$. The nonzero block fits in a two-dimensional span containing $e_-$ and $\widetilde\psi$. Its characteristic polynomial is
$$
 q(z)=z^2+(b-v)z-bv\delta.
$$
This follows using diagonal entries $v(1-\delta)-b$, $v\delta$, and off-diagonal modulus $v\sqrt{\delta(1-\delta)}$. For $\delta=0$ an arbitrary orthogonal vector completes the span. The polynomial is strictly increasing on $z\ge0$, since $b>2h\ge v$, and $q(0)\le0$. The following identity certifies $q(L)\ge0$ uniformly:
$$
 2h\,q(L)=2h(4h-3v)L+vL^2+bv(L-2h\delta)\ge0 .
$$
It follows that $F_0(C)\le L$, including the zero-slack case $L=0$. Equivalently, for $L>0$, $C\preceq LI$ follows by sandwiching $v\widetilde\rho$ with $(LI+bP_-)^{-1/2}$. The resulting rank-one matrix has eigenvalue $v[(1-\delta)/(4h)+\delta/L]\le3v/(4h)\le1$. If $L=0$, then $\delta=0$ and $C\preceq0$ directly. These bounds apply to every test projection in the stop-loss variational formula.

Subadditivity now gives $F_H(A)\le h(s-1)+u+L=2h+u$. At $p=1/2$ this is $\operatorname{Tr}(A'-9I)_+\le18$. The product reference attains both bounds.

### Parameter endpoints and reflection

At $r=0$ the outputs are all maximally mixed. At $r=1$ the product reference is pure and majorizes all inputs. For $-1/3\le r<0$, flipping all three qubits after transpose sends every density matrix to a density matrix. The Pauli weight formula gives $D_r^{\otimes3}(\rho)=D_{-r}^{\otimes3}(\widetilde\rho)$. The reflected product input is a pure product, whose positive-retention output has the same spectrum as the positive-retention reference by local covariance. Since $0<-r\le1/3$, the positive-retention certificate applies. Thus both knots, and all ranks, hold for $1/2\le p\le4/3$.

## Reproduction and scope

- `scripts/search_canonical.py` is the floating-point counterexample search. It uses NumPy 2.5.5. Context7 returned a quota error, so the Hermitian batched eigensolver was checked against the [NumPy 2.5 manual](https://numpy.org/doc/2.5/reference/generated/numpy.linalg.eigvalsh.html).
- `scripts/verify_exact.py` uses integers and fractions. It compares the marginal expansion and spin-flip formula with tensor products of channel images on all 64 matrix units. Four retention values certify the polynomial identities of degree at most three. It also checks the scalar certificate identity by exact interpolation and the product, GHZ and three Bell-times-pure spectra by Newton identities. The analytic inequalities supply the uniform domain and all boundary cases.
- The two scripts use Python 3.12. The proof audit used an independent exact implementation and the separate rank-one PSD bound above.
- The original paper credits Fujiwara–Hashizumé for the two-use result at nonnegative retention. Song–Chen Proposition 3 and the Wang and GitHub manuscripts already imply the three-qubit channel theorem. Round 1 reproduces a subrange by an alternative certificate. AIM 1040 is accessible and records the general conjecture and approximate and log-determinant results. [Public attribution](../PUBLIC_NOTE.md#prior-work-and-reproductions)

The remaining three-qubit task is to control the upper knot for $0<p<1/2$, where $4h-3v$ changes sign. The present bound needs additional control of the one-qubit-basis overlap or of both rank-one updates together.
