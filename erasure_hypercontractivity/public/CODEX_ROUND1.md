# Codex round 1 · Qubit erasure hypercontractivity · 2026-11-26

**COUNTEREXAMPLE FOUND.** The universal curve in candidate 4 fails already at one qubit. Nair–Wang give the underlying classical obstruction. At the specified two-qubit point \((p,q,\varepsilon)=(3,6,3/5)\), the inequality holds for every complex \(4\times4\) matrix by the exact argument below.

## 1 · Exact witnesses and literature status

Use \([n]\), \(\tau_S\), the normalized input Schatten norms and \(F_{n,q,r}\) as in [the problem statement](../PUBLIC_NOTE.md#problem). Write \(r=1-\varepsilon\), and let the gap in this table be LHS minus RHS, with both sides raised to power \(q\) as in the scout report.

| \(n,p,q,r\) | \(X\) | \(F_{n,q,r}(X)\) | \(\|X\|_{p,n}^q\) | Gap |
|---|---|---:|---:|---:|
| \(1,3,9,1/4\) | \(\operatorname{diag}(2,0)\) | \(259/4\) | \(64\) | \(3/4\) |
| \(1,3/2,6,1/10\) | \(\operatorname{diag}(4,0)\) | \(1312/5\) | \(256\) | \(32/5\) |

For \(X=\operatorname{diag}(x,0)\) the terms are \(r x^q/2+(1-r)(x/2)^q\) and \((x^p/2)^{q/p}\), respectively. Both rows lie on \(r=(p-1)/(q-1)\). The second row lies strictly inside \(1<p<2<q\), so it also contradicts the printed Case 1 of Theorem 3.2 in the accessible manuscripts. Appendix D, Lemma D.3 invokes Nair–Wang for its \(n=1\) base case without their extra boundary condition. Under Hölder duality that condition is \(q\le 2p+2\), and both rows have \(q>2p+2\). This is a local check of a previously characterized obstruction. [Bao et al., arXiv:2311.14321v2, Eq. (10), Thm 3.2, Appendix D](https://arxiv.org/html/2311.14321v2) · [CWI author manuscript](https://ir.cwi.nl/pub/35176/35176.pdf) · [Nair–Wang, Thm 3](https://staff.ie.cuhk.edu.hk/~cnair/pub/papers/HC/BEC.pdf) · [Literature context](../PUBLIC_NOTE.md#prior-work-and-exact-reproductions)

## 2 · Exact evaluations at the prescribed two-site point

The seeded inputs are \(X=LL^*\) with Gaussian-integer factors, a subset of the requested Gaussian-rational factors. Homogeneity of degree twelve in \(L\) gives the corresponding rational values for factors with a common denominator. The cases are zero, identity, a correlated diagonal, a product, a Bell projector times two, 4,096 seeded factors with one to four columns, and 256 conjugation tests with an integer multiple of a Householder reflection. The latter have explicit sorted spectra and allow exact isospectral comparisons.

With \(A=\operatorname{Tr}_2 X\) and \(B=\operatorname{Tr}_1 X\) unnormalized, the direct integer check is

\[
102400\big(\|X\|_{3,2}^{6}-F_{2,6,2/5}(X)\big)
=6400(\operatorname{Tr}X^3)^2-4096\operatorname{Tr}X^6
-192(\operatorname{Tr}A^6+\operatorname{Tr}B^6)-9(\operatorname{Tr}X)^6 .
\]

The second implementation constructs \(4D^{\otimes2}(X)\) on nine complex dimensions, by mapping each \(E_{ij}\) through \(2D(E_{ij})=2E_{ij}+\delta_{ij}E_{22}\) at each site (indices \(0,1,2\) with flag \(2\)). It uses realification for integer matrix multiplication, accounts for the doubled real trace, and evaluates the weighted trace with \(\Pi=\operatorname{diag}(2,2,6)/5\) and normalization \(1/4\). It agrees exactly on 4,357 inputs and the 256 sorted diagonals. No sampled gap had the violating sign. Both evaluators also verify the one-qubit witnesses. These finite checks are separate from the argument for all inputs.

Run from this directory with the project Python:

~~~sh
python3 -B scripts/partial_trace_exact.py
python3 -B scripts/flagged_exact.py
~~~

## 3 · Exact certificate for all two-qubit inputs

**Spectral reduction.** Let \(X\succeq0\) have eigenvalues \(\lambda_1\ge\lambda_2\ge\lambda_3\ge\lambda_4\) and trace \(T\). Write \(a,b\) for the largest eigenvalues of \(A,B\) from §2. Set \(u=\lambda_1+\lambda_2\) and \(v=\lambda_1+\lambda_3\), so \(u\ge v\ge T/2\). Each of \(a,b\) is the trace of \(X\) against a rank-two projection, obtained by lifting a maximal-eigenvalue rank-one projector of its marginal. Thus \(a,b\le u\). With both projectors \(P,Q\), \(a+b=\operatorname{Tr}X(P\otimes I+I\otimes Q)\). The operator in parentheses is the sum of a rank-three and a rank-one projection by its spectrum \((2,1,1,0)\). The trace against a rank-\(k\) projection is at most \(\sum_{i=1}^k\lambda_i\), by writing its diagonal in an eigenbasis of \(X\). Hence \(a+b\le 2\lambda_1+\lambda_2+\lambda_3=u+v\).

For \(q\ge1\), \(h(z)=z^q+(T-z)^q\) is convex and nondecreasing on \([T/2,T]\). Assume \(a\ge b\), exchanging the sites if needed. If \(a\le v\) then \(h(a)+h(b)\le 2h(v)\le h(u)+h(v)\). Otherwise \(a\in[v,u]\) and \(b\le u+v-a\), so \(h(a)+h(b)\le h(a)+h(u+v-a)\le h(u)+h(v)\) by convexity on that interval. The diagonal matrix \(Y=\operatorname{diag}(\lambda_1,\lambda_2,\lambda_3,\lambda_4)\) in product order has marginal maxima exactly \(u,v\). Thus \(F_{2,q,r}(X)\le F_{2,q,r}(Y)\), since the full and fully erased terms depend only on the spectrum and both single-erasure terms have the same weight and trace normalization. Also \(\|X\|_{p,2}=\|Y\|_{p,2}\). These marginal constraints are consistent with Bravyi's full two-qubit characterization. [Bravyi, arXiv:quant-ph/0301014](https://arxiv.org/abs/quant-ph/0301014)

**Classical certificate at \(p=3,q=6\).** For a nonnegative bit input \(f=(m+d,m-d)\) with \(m\ge |d|\), direct expansion at \(r=2/5\) gives

\[
\left(\tfrac{f_0^3+f_1^3}{2}\right)^2
-\tfrac25\,\tfrac{f_0^6+f_1^6}{2}-\tfrac35m^6
=\tfrac{d^4}{5}(15m^2-2d^2)\ge0 .
\]

Write \(K f=(f_0,f_1,(f_0+f_1)/2)\) with output weights \((r/2,r/2,1-r)\). The inequality on nonnegative functions gives \(\|Kf\|_q\le\|f\|_p\) on all complex functions by \(|Kf|\le K|f|\). For a two-bit function apply \(K\) to the second bit to get \(g(x,y')\). Applying the first-bit bound at each \(y'\) bounds the output norm by \(\|g\|_{L^q_{y'}(L^p_x)}\). Minkowski's inequality with exponent \(q/p\) bounds this by \(\|g\|_{L^p_x(L^q_{y'})}\), which by the second-bit bound is at most the input \(L^p\) norm. This proves the diagonal case and, by spectral reduction, the PSD case. The same proof with the classical one-bit criterion in place of the polynomial shows the two-qubit PSD estimate for every classically admissible triple \((p,q,r)\).

**Extension to all matrices.** Use the completely positive map
\(\Phi_n(X)=(\Pi^{1/(2q)})^{\otimes n}D^{\otimes n}(X)(\Pi^{1/(2q)})^{\otimes n}\).
Its normalized \(q\)-norm with trace scaled by \(2^{-n}\) equals \(F_{n,q,r}(X)^{1/q}\), since \(\Pi^{\otimes n}\) is scalar on each flag block. If \(X=U|X|\) with a unitary polar factor, the matrix with diagonal blocks \(U|X|U^*, |X|\) and off-diagonal blocks \(X,X^*\) is PSD by factorization. Applying \(\Phi_n\) blockwise preserves positivity. For a PSD block matrix \(\left(\begin{smallmatrix}C&Z\\Z^*&E\end{smallmatrix}\right)\), the bound \(\|Z\|_q\le\|C\|_q^{1/2}\|E\|_q^{1/2}\) follows by factoring \(Z=C^{1/2}WE^{1/2}\) with \(\|W\|_\infty\le1\) and applying Schatten Hölder. The contraction follows from the Schur complement for invertible \(C,E\), with a positive diagonal regularization and a limit for singular blocks. The bound is unchanged by scaling the trace. The PSD input bound therefore gives the arbitrary-matrix bound, since both PSD inputs have the same \(p\)-norm as \(X\). Conversely, embedding a failing one-bit input as \(X\otimes I\) preserves both sides. This proves that for \(n=2\) the admissible parameters coincide with those for the classical uniform bit.

## 4 · Local expansion and the differential route

For \(X=I+tZ\) on one site, with \(Z=\operatorname{diag}(1,-1)\) and \(|t|<1\), the coefficient of \(t^2\) in RHS minus LHS is \(q[(p-1)-r(q-1)]/2\). On the boundary it vanishes and the \(t^4\) coefficient, by the binomial expansions, is \(q(p-1)(q-p)(2p+2-q)/24\). In the two-site experiment let \(H\) be traceless Hermitian and \(X=I+tH\) for small real \(t\). With \(H_A=\tau_{\{2\}}H,\ H_B=\tau_{\{1\}}H\), let \(C=H-H_A\otimes I-I\otimes H_B\). The quadratic coefficient of RHS minus LHS is
\((18/5)(\tau(H^2)-\tau(H_A^2)-\tau(H_B^2))=(18/5)\tau(C^2)\); each trace is normalized on its space, and the three summands of \(H\) are orthogonal in normalized Hilbert–Schmidt inner product.

The proposed exponent-one extension of the differential estimate already fails before a noncommuting term is needed. In Eq. (27), put \(c=1,q=6,r=2/5,n=1,X=\operatorname{diag}(1,0)\). The moment is \(M=67/320\) and the entropy is \(M\log(1/M)-(3/320)\log64\). The right side of (27) is \(93/400\). Since \(M<1/4\), the entropy is greater than \((29/80)\log2>29/120\), using \(\log2=\int_1^2 dx/x>2/3\) by strict convexity. Thus entropy minus the right side is greater than \(11/1200\). The flagged script checks a second rational bound from the series for \(\log[(1+t)/(1-t)]\). This is a failure of extrapolating the estimate to \(c=1\) at the requested \(q,r\). The original proof uses Eq. (27) in Case 2. [Bao et al., Eq. (27) and proof of Thm 3.2](https://arxiv.org/html/2311.14321v2#S3)

## 5 · Correction of the crossing-range base case

For \(1<p\le2\le q\), the one-bit classical contraction suffices for every \(n\), by the induction in Appendix D with that precise hypothesis. To verify the step, write \(\Phi_{n-1}(X_{ij})=W_{ij}\) for the \(2\times2\) blocks of a PSD input, with unnormalized norms in this paragraph. Let \(m_s(Z)\) be the matrix of \(s\)-norms of the blocks of a PSD matrix \(Z\). King's compression inequalities give \(\|Z\|_s\ge\|m_s(Z)\|_s\) for \(s\le2\), and the reverse for \(s\ge2\); \(m_s(Z)\) is PSD. The two output blocks for site one are \(r^{1/q}W\) and \((2(1-r))^{1/q}(W_{11}+W_{22})/2\). Compression at \(q\) and the triangle inequality bound their combined norm by \(\|\Phi_1(m_q(W))\|_q\). By induction entrywise, \(m_q(W)\le 2^{(n-1)(1/q-1/p)}m_p(X)\) entrywise. These matrices are PSD with nonnegative entries, the hypothesis needed to repair the entrywise comparison in printed Lemma D.2. On such \(2\times2\) matrices entrywise increases preserve monotonicity of the \(q\)-norm: increasing diagonals is PSD order, then increasing the off-diagonal at fixed diagonals spreads the two eigenvalues at fixed trace. This applies also to the scalar erased block of \(\Phi_1\). The one-site bound on \(m_p(X)\) contributes \(2^{1/q-1/p}\), since on PSD qubit matrices diagonalization reduces it to the uniform bit. Compression at \(p\) bounds \(\|m_p(X)\|_p\) by \(\|X\|_p\), yielding the required \(2^{n(1/q-1/p)}\) factor. The polar-block extension in §3 gives the induction hypothesis for all \(X_{ij}\), and again extends the \(n\)-site bound. Necessity for every \(n\) follows by tensoring with identities. [Bao et al., Appendix D](https://arxiv.org/html/2311.14321v2#App4) · [King, arXiv:quant-ph/0302069](https://arxiv.org/abs/quant-ph/0302069)

In particular, the corrected boundary in the crossing range holds whenever \(q\le2p+2\). Smaller retention with the same exponents preserves one-bit contraction because \(F_{1,q,r}(f)\) is nondecreasing in \(r\) by convexity. For quantum \(n\ge3\) in the classically admissible \(2<p\le q\) or \(p\le q<2\) regions, the scope of the two-site certificate ends at \(n=2\). The proposed matrix-valued induction would need a bound that handles a genuine ancillary matrix algebra. Other routes to an all-input theorem for three or more sites remain possible.
