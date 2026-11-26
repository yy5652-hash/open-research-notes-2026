# Codex round 2 — PARTIAL RESULT

> Public edition with scope and attribution corrections. See the [public note](../PUBLIC_NOTE.md) and the [AI review](REVIEW_of_CODEX_ROUND2.md).

PARTIAL RESULT
Exact output majorization holds for three qubits at every completely positive depolarizing parameter, including the previously missing upper knot for 0 < p < 1/2.
The general conjecture remains open here for larger qubit blocklengths and in higher local dimension beyond the known cases.

## Proof for three qubits

Set $r=1-p$, $A=8D_{p,2}^{\otimes3}(\rho)$, and $F_t(A)=\operatorname{Tr}(A-tI)_+$. For any Hermitian $B$, $\operatorname{Tr}B_+=\max_{0\preceq E\preceq I}\operatorname{Tr}EB$. Thus $F_t$ is convex, and the unshifted positive trace is both subadditive and monotone in operator order. It suffices to bound $F_t$ on pure inputs. All matrices below use the scaled convention $\operatorname{Tr}A=8$.

Take $0<r<1$ and $\rho=|\psi\rangle\langle\psi|$. Write the Pauli expansion as $8\rho=I+T_1+T_2+T_3$, grouped by weight. The spin flip $\widetilde\psi=\sigma_y^{\otimes3}\overline\psi$ multiplies a weight-$j$ Pauli coefficient by $(-1)^j$. With $\widetilde\rho=|\widetilde\psi\rangle\langle\widetilde\psi|$, addition and subtraction give $T_2=4(\rho+\widetilde\rho)-I$ and $T_3=4(\rho-\widetilde\rho)-T_1$. The channel multiplies each weight-$j$ term by $r^j$, so
$$
A=cI+hT_1+u\rho+v\widetilde\rho,\qquad
c=1-r^2,\quad h=r(1-r^2),\quad u=4r^2(1+r),\quad v=4r^2(1-r).
$$
In the local marginal eigenbases, label the larger eigenvector $0$, the smaller $1$, and write $m_i$ for the smaller eigenvalue at site $i$. Put $a_i=1-2m_i$, $s=\sum_i a_i$, and $M=\sum_i m_i$. The diagonal of $T_1$ is $t_x=\sum_i(-1)^{x_i}a_i$, indexed by $x\in\{0,1\}^3$. The six entries other than those at $000$ and $111$ lie in $[-1,1]$. Indeed, the probability of $00$ on sites $ij$ is at least $1-m_i-m_j$ by the union bound and at most $1-m_k$ by the Schmidt spectrum across $ij|k$. Thus $m_k\le m_i+m_j$, giving $a_i+a_j-a_k\le1$. The opposite bound $a_i+a_j-a_k\ge-1$ follows from $0\le a_i\le1$. The argument permits any orthonormal eigenbasis at a degeneracy.

### Upper knot

The upper interior reference knot is $H=c+h=(1+r)^2(1-r)$, and its positive trace is $2h+u=(1+r)^3-H$. Since $v/h=4r/(1+r)<2$, if $s\le1$ then $T_1\preceq I$ and $F_H(A)\le u+v\le u+2h$. If $s=3$, all $m_i=0$, which forces $\psi$ to be product.

For $1<s<3$, let $L=h(3-s)=2hM>0$, $P_+=|000\rangle\langle000|$, and $Q=(I-T_1)_+$. Keep the full negative diagonal in
$$
A-HI=h(s-1)P_++u\rho+C,\qquad C=v\widetilde\rho-hQ .
$$
It is enough to show $C\preceq LI$. The form of $C$ is nonpositive on $\widetilde\psi^\perp$, so this implies $\operatorname{Tr}C_+\le L$, which gives $F_H(A)\le h(s-1)+u+L=2h+u$.

Define the positive diagonal $B=LI+hQ$. Let $q_x=|\langle x|\psi\rangle|^2$, and let $S(x)=\{i:x_i=1\}$. The spin flip sends each local eigenvector to its orthogonal partner up to phase. Hence the probability of $\bar x$, the bitwise complement of $x$, in $\widetilde\psi$ is $q_x$. The diagonal of $B/h$ at $\bar x$ is $g_x=2M+(1+t_x)_+$. Using the six signed-entry bounds and $t_{111}=-s<-1$, one obtains
$$
g_x=
\begin{cases}
4 & S(x)=\varnothing,\\
2+4m_i & S(x)=\{i\},\\
4(m_i+m_j) & S(x)=\{i,j\},\\
2M & S(x)=\{1,2,3\}.
\end{cases}
$$
For every $x$ with $q_x>0$, the $m_i$ for $i\in S(x)$ are positive. The following per-coordinate estimate holds:
$$
\frac1{g_x}\le \frac14+\sum_{i\in S(x)}\frac1{16m_i}.
$$
For the empty support this is equality. For a singleton, $1/[4(m_i+1/2)]\le(1/m_i+2)/16$ by $(b+d)(1/b+1/d)\ge4$ for positive $b,d$. For a pair, the same inequality gives $1/[4(m_i+m_j)]\le(1/m_i+1/m_j)/16$. For the triple, Cauchy–Schwarz gives $1/(2M)\le\sum_i 1/(18m_i)$. Multiplying by $q_x$ and summing uses the exact marginal identities $\sum_{x:i\in S(x)}q_x=m_i$. Consequently
$$
h\langle\widetilde\psi|B^{-1}|\widetilde\psi\rangle
=\sum_x\frac{q_x}{g_x}
\le \frac14+\frac{\#\{i:m_i>0\}}{16}\le\frac7{16}.
$$
For every vector $z$, weighted Cauchy–Schwarz yields
$$
v|\langle\widetilde\psi,z\rangle|^2
\le v\langle\widetilde\psi|B^{-1}|\widetilde\psi\rangle\langle z,Bz\rangle
\le\tfrac78\langle z,Bz\rangle.
$$
Thus $v\widetilde\rho\preceq B$, proving $C\preceq LI$. This controls the upper knot for the full positive-retention range.

### Lower knot, all ranks and parameter endpoints

The retained-subset expansion of $A$ has positive terms with coefficients $(2r)^{|S|}(1-r)^{3-|S|}$, each multiplying an input marginal on $S$ tensored with identity. The empty term gives $A\succeq(1-r)^3I$. Each marginal is bounded by identity, so summing the coefficients gives $A\preceq(1+r)^3I$. At the lower interior knot $\ell=c-h=(1+r)(1-r)^2$, the diagonal $cI+hT_1$ has at most one entry below $\ell$. Adding $u\rho+v\widetilde\rho\succeq0$ preserves this bound on the count. It follows that $\operatorname{Tr}(\ell I-A)_+\le\ell-(1-r)^3$, the reference value. Equal trace converts this into the bound on $F_\ell(A)$.

The scaled reference eigenvalues are $(1+r)^3,H,H,H,\ell,\ell,\ell,(1-r)^3$. At the outer knots its $F_t$ agrees with that of $A$ by the spectral bounds and equal traces. The reference $F_t$ is affine between its knots, whereas $F_t(A)$ is convex in $t$, so the four knot bounds give the comparison for every $t$. Outside the outer knots the functions agree by the same spectral bounds. The identity $K_k(A)=\min_t\{kt+F_t(A)\}$, obtained by taking $t$ between the $k$-th and $(k+1)$-st eigenvalues, gives every nontrivial rank. The last rank is the trace. Convexity in $\rho$ carries the stop-loss comparison to mixed inputs.

For $r=0$ the output is constant, and for $r=1$ the product output is pure. For $-1/3\le r<0$, apply global transpose followed by conjugation by $\sigma_y^{\otimes3}$ to the input. This maps density matrices to density matrices and product pure states to product pure states. Each Pauli weight $j$ acquires the factor $(-1)^j$, so applying the channel with retention $-r$ to the transformed input gives the output with retention $r$ on the original input. Local covariance equates the spectra of all pure product references. This completes $d=2,n=3,0\le p\le4/3$.

## Referee follow-up and checks

- The referee’s relaxed parameters $r=3/4$, $L=h/2$, $\delta=1/4$ give $q(L)/h^2=-5/14$ in the round-one quadratic. The new certificate keeps all diagonal penalties and uses three marginal identities in place of a bound on the combined overlap loss. [Round-one review](REVIEW_of_CODEX_ROUND1.md)
- The prescribed Python ran [scripts/check_round2.py](../scripts/check_round2.py) locally. The rational checks verified the diagonal and per-coordinate bounds on 249 grid vectors, with maximum score $37/96$, and reproduced the referee obstruction. The continuous certificate is the inequality above. The separate Pauli-conjugation calculation used 6,148 pure inputs, including 2,048 near-product perturbations, at eight retentions in $(1/2,1)$. The largest numerical excess was $1.78\times10^{-15}$ at the upper knot and $1.29\times10^{-14}$ across ranks in the scaled convention. The test used NumPy 2.5.5. Context7 returned a quota error, so the batched spectral calls were checked against the official manual. [eigh](https://numpy.org/doc/2.5/reference/generated/numpy.linalg.eigh.html) · [eigvalsh](https://numpy.org/doc/2.5/reference/generated/numpy.linalg.eigvalsh.html)

## Prior work and scope

- Song et al. state the general conjecture in arXiv:2609.37240v2, Eq. (2), and credit Fujiwara–Hashizumé for two uses at nonnegative retention. Song–Chen Proposition 3 gives the three-qubit channel theorem by summing layers in their shared reference order and applying qubit reflection. The stronger Wang and GitHub results also cover the nonnegative-retention channel theorem. [Public attribution](../PUBLIC_NOTE.md#prior-work-and-reproductions)
- AIM 1040’s raw entry is accessible and marks the general problem **PARTIAL**. Its review records approximate majorization, shifted determinants and the scope of the open question. It contains neither the three-qubit theorem nor an upper-knot certificate. This updates the accessibility and scope in round one. [AIM 1040](https://raw.githubusercontent.com/MColbrook/AIM/main/problems/1040-exact-majorization-of-depolarizing-channel-outputs.md)
- The original novelty claim for the channel theorem is withdrawn. The new step relative to Round 1 is the direct upper-knot estimate. Priority for the separate $7/16$ rank-one certificate is undetermined. [Round 2 review](REVIEW_of_CODEX_ROUND2.md)

The next unresolved qubit case is $n=4$. The three-qubit identity reduces all weights above one to two rank-one terms. At four qubits the parity split can eliminate weights three and four, with a weight-two operator still present. A next step is to bound that operator jointly with the other terms at one of the three interior product knots using compatibility of overlapping two-qubit marginals.
