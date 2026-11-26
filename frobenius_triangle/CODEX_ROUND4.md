PARTIAL RESULT
For a fixed total the optimal denominator is attained by at most n summands, and n is necessary in some cases. In dimension three there is an exact two-summand criterion and a polar spectral region satisfying the proposed sharp bound.
The unrestricted three-dimensional constant and the sharp higher-dimensional constants remain open.

# Frobenius triangle constant for the arithmetic symmetric modulus, round 4

26 November 2026. Write \(S(T)=(|T|+|T^*|)/2\), \(N(T)=\|S(T)\|_F\), and \(L=\sqrt{3\sqrt2/4}\). The Frobenius case of Zhang's Problem 1.17 asks for the supremum of \(N(\sum_j A_j)/\|\sum_j S(A_j)\|_F\). Carptopus gives the dimension-two answer and the sharp rank-at-most-two bound \(L\) for \(n\ge3\). The unrestricted three-dimensional interval from Round 3 is still \(L\le c_2^{\rm sym}(m,3)\le\sqrt{2(\sqrt7-1)/3}\) for \(m\ge2\). This round changes method from optimizing a relaxed block to imposing the equal-trace constraint of actual decompositions. Only \(m=2\) and \(m=3\) now need separate consideration in dimension three. [Zhang, Problem 1.17](https://arxiv.org/html/2603.01046v1) · [Carptopus, Proposition 2.1 and Theorem 1.3](https://doi.org/10.5281/zenodo.23395582)

## 1. Exact denominator for \(m\ge n\)

For fixed \(T\in M_n(\mathbb C)\), define
\[
 b_m(T)=\min_{\sum_j A_j=T}\big\|\sum_{j=1}^{m}S(A_j)\big\|_F,\quad
 b_*(T)=\min_{\substack{\mathcal K\succeq0\\ \operatorname{tr}P=\operatorname{tr}E}}\|D\|_F,\qquad
 \mathcal K=\begin{pmatrix}P&T\\T^*&E\end{pmatrix},\quad D=(P+E)/2 .
\]
Write \(B_0\) for Round 3's minimum without trace equality. Each canonical block with margins \(|A_j^*|,|A_j|\) is positive by SVD and has equal margin traces, so \(B_0\le b_*\le b_m\). The block minimum exists since \(0\preceq P,E\preceq2D\) bounds the sublevels. The tuple minimum exists since \(\|S(A_j)\|_F\le\|\sum_iS(A_i)\|_F\) for positive summands and \(\|A_j\|_F\le\sqrt2\|S(A_j)\|_F\) by expanding the square.

**Dual formula.** For every total,
\[
 b_*(T)=\max_{\substack{\|W\|_F\le1,\ \lambda\in\mathbb R\\W\pm\lambda I\succeq0}}
       \|(W+\lambda I)^{1/2}T(W-\lambda I)^{1/2}\|_1.                    \tag{1}
\]
Let \(D_*\) be the optimal balanced average for \(T\ne0\). Projection onto the convex set of averages gives \(\operatorname{tr}W D\ge b_*(T)\) for all balanced blocks, with \(W=D_*/b_*(T)\). Define \(v(s)\) as the infimum of \(\operatorname{tr}WD\) over positive blocks with \(s=\operatorname{tr}(P-E)/2\). The function is convex, bounded below by zero, and finite at every \(s\) by taking sufficiently large scalar margins of the prescribed difference. A subgradient \(-\lambda\) at zero gives
\(\operatorname{tr}WD+\lambda\operatorname{tr}(P-E)/2\ge v(0)=b_*(T)\) for all positive blocks. Increasing either margin by an arbitrary positive rank-one matrix shows \(A=W+\lambda I\succeq0,\ B=W-\lambda I\succeq0\).

For arbitrary positive weights \(A,B\), factor \(\mathcal K=\binom{X}{Y}\binom{X}{Y}^*\), and let \(Q\) be a unitary polar extension of \(M=A^{1/2}TB^{1/2}\). Then
\[
 \tfrac12(\operatorname{tr}AP+\operatorname{tr}BE)-\|M\|_1
   =\tfrac12\|A^{1/2}X-QB^{1/2}Y\|_F^2.                               \tag{2}
\]
The weighted trace attains this lower bound for positive definite weights by pulling back the canonical block of \(M\). At singular weights, the old infimum is at most the one with both weights increased by \(\varepsilon I\), and the latter converges to \(\|M\|_1\). Thus the subgradient weights attain the value in (1). Any admissible weights give a lower bound by (2) and Cauchy–Schwarz against \(D_*\). The zero total is immediate.

**Rank and uniqueness.** If \(T\) is invertible, \(X,Y\) have full row rank in every feasible block, \(P,E\succ0\), and the optimal \(W\succ0\). If one weight is singular the other is positive definite, so equality \(A^{1/2}X=QB^{1/2}Y\) in (2) is impossible by rank. For positive definite weights, equality gives block rank \(n\) and fixes the unique optimal margins
\[
 A^{1/2}P A^{1/2}=|M^*|,\qquad B^{1/2}E B^{1/2}=|M|.
\]
Here \(M=Q B^{1/2}YY^*B^{1/2}\), and the first identity follows by conjugation. Conversely every maximizing \(W\) is \(D_*/b_*\) by Cauchy–Schwarz. The maximizing \(\lambda\) is unique because the first identity, squared, gives \(P(W+\lambda I)P=T(W-\lambda I)T^*\). Subtracting two such identities would multiply \(P^2+TT^*\succ0\) by their difference.

**Realization.** In a rank-\(n\) factorization \(H=X^*X-Y^*Y\) has trace zero. An eigenbasis followed by the unitary Fourier matrix transforms \(H\) to a matrix with zero diagonal. The rotated columns of \(X,Y\) then have equal norms in pairs. Their \(n\) rank-one outer products realize \(T,D_*\), by the balanced-column argument in Carptopus Proposition 2.1. The improvement is rank \(n\) of the *minimizing* block. For a singular total, \(b_*\) is a norm by addition and scaling of balanced blocks and the scalar test \(W=I/\sqrt n,\lambda=0\) in (1). It satisfies \(b_*\le N\le\|\cdot\|_F\) and is continuous. Approximate the total by invertible matrices and pass to a convergent subsequence of optimal rank-one tuples using boundedness of the sublevels. The limiting summands have rank at most one and attain the limiting optimum. Thus
\[
 \boxed{\,b_m(T)=b_*(T)\ (m\ge n),\qquad
 c_2^{\rm sym}(m,n)=c_2^{\rm sym}(n,n)\ (m\ge n).\,}                     \tag{3}
\]

## 2. Pointwise sharpness of the threshold \(n\)

For an invertible total every optimal tuple attaining \(b_*\), after SVD of its individual summands, gives a column factorization of the unique optimal block. Each stacked column therefore equals \(\binom{X}{Y}u\) for a coefficient \(u\) in the rank-\(n\) factorization. Within any one summand, orthogonality of its separate left and right singular columns and equality of their paired lengths imply that \(H=X^*X-Y^*Y\) vanishes as a Hermitian form on the coefficient span. The dimension of this span is the rank of the summand. If \(H\) has one positive eigenvalue, \(n-1\) negative eigenvalues and no zero eigenvalue, every subspace on which it vanishes has dimension at most one. Projection onto the positive line is injective there. Every optimal summand then has rank at most one, so an invertible total requires \(n\) summands and \(b_{n-1}>b_*\).

Construct such a block in each \(n\ge2\). Set \(Z=\operatorname{diag}(1,\ldots,n)\) and let \(Q_0e_j=e_{j+1}\) cyclically. Then \(Z-Q_0^*ZQ_0=\operatorname{diag}(-1,\ldots,-1,n-1)\). Perturb the eigenangles of \(Q_0\) slightly to get a unitary \(Q\) with no opposite eigenvalue pair, keeping this inertia. For \(D=I+\varepsilon Z\), solve
\[
 F=(D+\mu I)^{-1/2}Q(D-\mu I)^{1/2},\qquad E+FEF^*=2D.                 \tag{4}
\]
At the origin the linear operator on \(E\) is \(I+\operatorname{Ad}_Q\), invertible since no eigenvalue ratio is \(-1\). Hence \(E\) is a smooth Hermitian solution near the origin with \(E(0,0)=I\) and \(E\succ0\) nearby. There \(\mathrm dF=(Q\,\mathrm dD-\mathrm dD\,Q)/2-Q\,\mathrm d\mu\). Differentiating (4) and taking the trace gives \(\operatorname{tr}(\mathrm dE-\mathrm dD)=n\,\mathrm d\mu\). The implicit function theorem gives a smooth \(\mu(\varepsilon)\) with \(\operatorname{tr}E=\operatorname{tr}D\) and \(\mu(0)=\mu'(0)=0\).

Now put \(P=FEF^*,\ T=FE,\ Y=E^{1/2},\ X=FY\). The weights \(D\pm\mu I\) certify optimality after normalization, since the weighted total is \(Q(D-\mu I)^{1/2}E(D-\mu I)^{1/2}\) and (2) is an equality. The expansion \(F^*F-I=\varepsilon(Z-Q^*ZQ)+o(\varepsilon)\) and congruence by \(E^{1/2}\) give the required inertia of \(H\) for all sufficiently small positive \(\varepsilon\). This proves strictness at some fixed totals. Whether the corresponding global suprema ever differ remains open here.

## 3. Invertible \(3\times3\) totals and an algebraic separation

For invertible \(T\in M_3(\mathbb C)\), \(b_2(T)=b_*(T)\) holds exactly when \(\det H=0\). A nonsingular traceless \(H\) has one positive or one negative eigenvalue of multiplicity one, so the rank obstruction applies. If \(H\) is singular, it is zero or unitarily similar to \(\operatorname{diag}(h,-h,0)\), so it has a two-dimensional subspace with zero compression. Diagonalize the compression of \(X^*X\) on that plane, which equals the compression of \(Y^*Y\). The resulting first two column pairs are separately orthogonal and of paired equal norms. Their outer products form one summand with additive moduli. The orthogonal complement vector gives a balanced pair by \(\operatorname{tr}H=0\). Different rank-three factorizations conjugate \(H\) by a unitary.

For an explicit example take \(d=(4,5,6)\) and the unique real root \(\mu\in(-1/10,-9/100)\) of \(3\mu^3+20\mu+2=0\). Put
\[
 p=\frac{((5-\mu)(\mu^2+\mu+2),\ (6-\mu)(\mu^2+\mu+12),\ (4-\mu)(\mu^2-2\mu+9))}
             {\mu^2+8},\qquad q_i=2d_i-p_i.
\]
The numerators are positive on the interval. Upper bounds for \(p_i\) there are \(5.1(2.01)/8,\ 6.1(12.01)/8,\ 4.1(9.21)/8\), each below \(2d_i\). Set \(P=\operatorname{diag}p,\ E=\operatorname{diag}q\), and \(T_{i,i+1}=\sqrt{p_iq_{i+1}}\) cyclically, with other entries zero. The block is the sum of three positive stacked column outer products on the edges. Substitution gives
\[
 \sum_i(p_i-d_i)=-\frac{3\mu^3+20\mu+2}{\mu^2+8}=0,\qquad
 (d_i+\mu)p_i=(d_{i+1}-\mu)q_{i+1}.
\]
The latter equations certify equality in (2) with weights \(D\pm\mu I\), \(D=\operatorname{diag}d\). Thus \(b_3(T)=b_*(T)=\sqrt{77}\). The three diagonal entries \(p_i-q_{i+1}\) of the edge-factor \(H\) have the signs of \(d_{i+1}-d_i-2\mu\), all nonzero. This proves \(b_2(T)>\sqrt{77}\).

Also \(B_0(T)<\sqrt{77}\). Equality would make this block an unrestricted minimizer, supported by the single weight \(D/\sqrt{77}\) by projection. Its equations from (2) would give \(d_i p_i=d_{i+1}q_{i+1}\) on each edge. Subtraction gives \(\mu(p_i+q_{i+1})=0\), impossible. Both strict gaps persist for invertible nonmonomial totals. The functions \(B_0,b_*\) are norms. Each \(b_m\) is continuous by compactness of tuple sublevels for lower semicontinuity, and by adding the change of total to one of the optimizing summands for upper semicontinuity. For this cycle with edge magnitudes \(a,b,c\), adding \(\varepsilon e_{11}\) preserves determinant \(abc\) and gives the \((2,3)\) entry \(ac\varepsilon^2\) of \([T^*T,TT^*]\). A total unitarily similar to a weighted permutation has commuting squared moduli.

## 4. Interior equations for the sharp constant

For invertible \(T\) set \(\mu=b_*(T)\lambda\) for the maximizing pair in (1). Then (4), with \(D=D_*\), \(Q\) the polar unitary of the weighted total and \(T=FE\), is necessary and sufficient for a balanced optimal block with \(D\pm\mu I\succ0,\ E\succ0\) and \(\operatorname{tr}E=\operatorname{tr}D\). Indeed (2) gives \(X=FY\), and the converse is the optimality test in §2. This leaves a linear equation in \(E\) at fixed \(D,\mu,Q\), even where its linear operator is singular.

Define \(A_0=|T|,\ C_0=|T^*|\), and solve
\[
 A_0 J_A+J_A A_0=S(T),\qquad C_0 J_C+J_C C_0=S(T).
\]
A stationary squared quotient \(\kappa=N(T)^2/b_*(T)^2\) obeys
\[
 T J_A+J_C T=\kappa(D+\mu I)^{1/2}Q(D-\mu I)^{1/2}.                    \tag{5}
\]
Differentiating the squares of \(A_0,C_0\) gives \(\nabla N^2=2(TJ_A+J_C T)\) for the real Frobenius pairing. The compact feasible set of (1) and the unique maximizing weights at invertible \(T\) force maximizers for nearby totals to converge to those weights. Near that optimum both weights and the weighted total stay invertible. Bounds on the difference quotients using old and new maximizing pairs thus reduce differentiation to the trace norm at the fixed maximizing pair, with derivative \(\operatorname{Re}\operatorname{tr}Q^*\mathrm dM\). Multiplying the gradient of \(b_*\) by \(2b_*\) gives (5). Excluding stationary points with \(\kappa>L^2\) in dimension three would settle \(m\ge3\), and then \(m=2\) by padding and the rank-two witness.

## 5. A polar spectral exclusion at the sharp candidate

For an invertible three-dimensional total \(T=V|T|\), let \(\nu\) be the distance from zero to the convex hull of the eigenvalues of \(V^2\). Then
\[
 \nu^2\ge 3\sqrt2-15/4\quad\Longrightarrow\quad N(T)\le L B_0(T).      \tag{6}
\]
Use Round 3 equations (2)–(3) with \(O(F)=VFV^*\), \(K=I+u(O-O^{-1})\), and \(k_0=u+1/(4u)\). They bound the squared quotient by the maximum of \(k_0\) and \(\sup_{F\succeq0,\|F\|_F=1}\langle F,|K|F\rangle\). The latter quadratic form is the mean of \(\sqrt{1+u^2 X}\) over \(X=4\sin^2(\theta_i-\theta_j)\), with masses \(|F_{ij}|^2\) in a \(V\)-eigenbasis. Its zero mass is at least \(1/3\) and its mean \(X\) is \(2-2\langle F,O^2F\rangle\). For an eigenbasis \(x_i\) of \(F\) with eigenvalues \(f_i\ge0\),
\[
 \langle F,O^2F\rangle=\sum_{i,j}f_i f_j|x_i^*V^2x_j|^2
 \ge\sum_i f_i^2 |x_i^*V^2x_i|^2\ge\nu^2 .
\]
Remove mass \(1/3\) at zero and apply concavity. With \(u=1/(2\sqrt2)\) the resulting bounds are \(L^2\) and \(1/3+(2/3)\sqrt{1+3(1-\nu^2)/8}\), which gives (6). The case \(V^2\) scalar is already covered, after a scalar phase, by Bourin–Lee's stronger polar-Hermitian theorem. Equation (6) covers a neighborhood of this polar spectrum at every condition number. [Bourin–Lee](https://arxiv.org/abs/2602.19607) · [Zhang, survey Theorem 7.12](https://arxiv.org/html/2610.30538v1)

## Referee corrections to Round 3

- The band in Round 3 §2 supplies the **local upper bound** \(N(T)/\|D\|_F\le L\), strict for invertible \(T\), with supremum \(L\) even on invertible nonmonomial totals in the band. Add \(\varepsilon(e_{31}+e_{11})\) to one summand of the equal-edge chain witness. For real \(\varepsilon>0\) the total has determinant \(\varepsilon\), the \((2,3)\) entry of the commutator of squared moduli is \(\varepsilon^3\), and the actual two-summand quotient tends to \(L\).
- The 48 complex-coordinate L-BFGS-B starts used \(-8\le\log h_i\le8\) and imposed no positive lower cutoff on the singular-value ratio. The eight-parameter profile was a separate bounded and constrained run. The reported maxima are finite numerical evidence. The earlier report of an Astra review remains unverified by this replay.
- The hashed *scripts/exact_R.py* has a symbol collision between the CRootOf defining polynomial and the outer variable. The new exact check uses polynomial remainders. In *PROOF.md* L6 let \(p_*\in(2/5,1/2)\) solve \(p_*^3-3p_*^2-p_*+1=0\). Then \(r=2p_*-p_*^2\) gives the positive square root there, and \(y_*=1+p_*-2p_*^2>1\) solves the stated cubic for \(y_*\) and gives the stated quotient. The polynomial \(f(x)\) factors as
\[
 -(x-p_*)^2\big[x^2+(4p_*^2-2)x+1-2p_*-2p_*^2\big].
\]
The bracket is convex in \(x\), negative at zero by \(p_*>2/5\), and at one is \(2p_*(p_*-1)<0\). This repairs the exact replay for dimension two.
- The referee's trace-defect caveat is addressed in §§1–3. The dimension-three bound \(2(\sqrt7-1)/3\) in Round 3 §3 bounds the squared quotient.

## Verification and bounded novelty re-check

Both scripts ran with the requested local Python, without nice. *scripts/codex_round4_exact.py* checks the cycle, both determinant and commutator perturbations, the polar cutoff and the dimension-two repair. *scripts/codex_round4_verify.py* solves the edge equations directly in Decimal and verifies a real three-summand realization and its dual certificate to 76 decimal places. The same script checks (4) and both gradients in dimensions two through seven and the polar estimate on 180 positive matrices numerically. The local Astra reviewer exited during app-server initialization with “Operation not permitted”, so this round has no independent model verdict. [SymPy 1.14 polynomial reference](https://github.com/sympy/sympy/blob/1.14.0/doc/src/modules/polys/reference.rst) · [NumPy 2.5.5 linear algebra source](https://github.com/numpy/numpy/blob/v2.5.5/numpy/linalg/_linalg.py)

On 26 November 2026 I checked Zhang's original problem and newer survey, the MI-09 docket, and the DataCite record, author index, and §2 of the local Carptopus manuscript. Queries combined “arithmetic symmetric modulus” with “number of summands”, “balanced block”, “rank-one” and “Frobenius”, and “symmetric modulus” with “polar”, “numerical range” and “Frobenius”. Indexed site queries covered arXiv, Zenodo, GitHub including openai/math, Preprints.org, OpenReview, Hexagon Math, ResearchGate and Google Scholar. Carptopus already gives the balanced block representation and zero-diagonal argument. The rank-\(n\) *minimizer*, its pointwise sharpness, the three-dimensional criterion, the strict-gap example and the cutoff (6) were absent from the checked sources. Unindexed records and worldwide priority remain unverified. [Carptopus author index](https://github.com/Carptopus/MathExplore-Notes) · [DataCite](https://api.datacite.org/dois/10.5281/zenodo.23395582) · [MI-09](https://github.com/ajt60gaibb/OpenProblemsInNLA/tree/main/matrix-inequalities-and-norms/MI-09) · [Zhang's survey](https://arxiv.org/html/2610.30538v1)

The remaining three-dimensional region has full rank, intermediate conditioning and polar spectrum outside (6). For any candidate from (4)–(5) with quotient above \(L\), the optimal block gives three actual rank-one summands. The criterion in §3 decides whether the same denominator is attainable with two.
