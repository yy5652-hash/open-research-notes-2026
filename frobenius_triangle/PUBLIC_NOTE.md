# Frobenius triangle bounds for the arithmetic symmetric modulus

Yi Yu (New York University)

## Abstract

We study the Frobenius case of Zhang’s sharp triangle-constant problem for the arithmetic symmetric modulus.<br>
We independently reproduce Carptopus’s finite-exponent two-dimensional formula and characterize all extremal tuples there.<br>
In dimension three we prove sharp bounds on weighted permutation totals and exclude several full-rank regions for the candidate \(L=\sqrt{3\sqrt2/4}\).<br>
We give improved unrestricted upper bounds and prove that the optimal Frobenius denominator at a fixed total is attained by at most \(n\) rank-one summands.<br>
A rational two-summand example exceeds \(L\) in dimension four, where we also determine the sharp constant for weighted permutation totals.<br>
The unrestricted three-dimensional value remains open. The note supplies exact certificates and identifies the scope of the numerical checks.

## 1. Problem and prior work

For \(Z\in M_n(\mathbb C)\), set \(|Z|=(Z^*Z)^{1/2}\), \(S(Z)=(|Z|+|Z^*|)/2\), and \(\|Z\|_p=(\operatorname{tr}|Z|^p)^{1/p}\) for \(1\le p<\infty\). At \(p=\infty\) use the operator norm. Problem 1.17 of [1] asks for the least \(c_p^{\rm sym}(m,n)\) such that
\[
\left\|S\left(\sum_{j=1}^m A_j\right)\right\|_p
\le c_p^{\rm sym}(m,n)\left\|\sum_{j=1}^m S(A_j)\right\|_p
\qquad (A_j\in M_n(\mathbb C)).
\]
We consider \(m\ge2\), primarily at \(p=2\), where \(\|\cdot\|_2=\|\cdot\|_F\). Write \(T=\sum_j A_j\), \(D=\sum_j S(A_j)\), \(N(T)=\|S(T)\|_F\), \(\alpha=3\sqrt2/4\), and \(L=\sqrt\alpha\). A nonzero tuple has \(\operatorname{tr}D>0\), so its quotient is defined. A weighted permutation total means a matrix unitarily similar to a weighted permutation matrix, allowing zero weights.

- **Zhang [1], Theorem 8.1 and Example 8.2.** The source gives \(c_1^{\rm sym}=1\), \(c_\infty^{\rm sym}=\sqrt2\) for \(n\ge3\), the general upper bound \(\min\{2^{1-1/p},\sqrt2\}\), and a \(3\times3\) lower construction giving \(((2^{p/2}+2^{1-p/2})/3)^{1/p}\). Its \(2\times2\) Frobenius example gives a quotient of approximately \(1.01442618\), reproduced in the initial investigation. Bourin and Zhang [5] restate the problem as Problem 7.14.
- **Colbrook [2], MI-09.** The earlier GitHub result gives \(c_\infty^{\rm sym}(m,2)=\sqrt{6\sqrt3-9}\), also the sharp common constant over unitarily invariant norms on \(M_2\). The docket’s finite-exponent status predates [3].
- **Carptopus [3], Theorem 1.1 and Corollary 1.2.** The complete formula for \(1<p<\infty,\ n=2,\ m\ge2\), the sharp Frobenius value \(1.0178984906691398705\ldots\), its cubic parametrization, and attainment by two real rank-one summands are prior results. The argument in §2 and the separate Frobenius derivation in [the original proof draft](PROOF.md) are independent reproductions. Carptopus also gives the balanced positive-block representation, the zero-diagonal rotation that realizes a block by balanced columns, and a general \(2n\) bound on the number of terms needed to represent a feasible block.
- **Carptopus [3], Theorem 1.3 and §§6–7.** The sharp Frobenius bound \(L\) for totals of rank at most two in every ambient dimension \(n\ge3\), the equal-edge two-step chain with a two-summand witness, and the two-edge path analysis are prior results. The compressed Gram representation, weighted entry sum, two-index estimate and rank-two equality mechanism also come from this work. The rank-two equality classification in §3 below extracts the equality conditions from that proof. The invertible-cycle lower limit follows by adding a closing edge to the published witness. Our cycle result concerns the upper bound for arbitrary decompositions and strictness at nonzero edge weights.
- **Bourin and Lee [4], Theorem 3.4 at \(\beta=1/2\) and Corollary 3.7, and Bourin and Zhang [5], Theorem 7.12.** The constant-one norm inequality for actual tuples with polar-Hermitian total is prior work. Multiplication by a scalar phase extends it to a total with a polar unitary whose square is scalar. The extension to the relaxed block denominator below uses a separate argument.

Priority statements about the additions below are limited to the searches documented in the rounds and referee reports. Several indexes or direct retrievals were incomplete. The Carptopus source is a public-beta preprint.

## 2. Dimension two and a dual denominator

For \(W\succeq0\), an SVD into balanced outer products gives
\[
\operatorname{tr}(W S(X))\ge \|W^{1/2}XW^{1/2}\|_1 .
\]
Each balanced product \(xy^*\) contributes \((x^*Wx+y^*Wy)/2\) to the trace, at least the geometric mean that gives its sandwiched trace norm. Summing and applying the trace-norm triangle inequality gives \(\|D\|_p\ge\|W^{1/2}TW^{1/2}\|_1\) if \(\|W\|_{p/(p-1)}=1\).

**Reproduction of the sharp value.** In dimension two normalize \(\|T\|_1=1\) and diagonalize \(S(T)\) with eigenvalues \((1+r)/2,(1-r)/2\) in descending order. For \(W=\operatorname{diag}(u,v)\), the \(2\times2\) square-root and trace-norm identities give
\[
\|W^{1/2}TW^{1/2}\|_1^2=ru^2+(1-r)uv+|T_{22}|^2(u-v)^2 .
\]
In the equivalent normalization \(\|T\|_1=2\), take
\[
T_r=\begin{pmatrix}2\sqrt r&\sqrt{1-r}\\-\sqrt{1-r}&0\end{pmatrix},
\qquad D_r(t)=\operatorname{diag}(t^{-1}+rt,(1-r)t).
\]
For \(0<r<1\), write \(b_\pm=(\sqrt r,\pm\sqrt{1-r})^t\). Multiplying the two column matrices \([e_1/\sqrt t,\sqrt t\,b_-]\) and \([\sqrt t\,b_+,e_1/\sqrt t]\) on the right by the normalized Hadamard matrix balances their columns. The resulting two outer products realize \(T_r,D_r(t)\). The unique minimizer \(t_0\) of \(\|D_r(t)\|_p\) lies in \((1,1/\sqrt r)\) by strict convexity and derivative signs. The diagonal norming weight for \(D_r(t_0)\) has \(u>v\) and \(t_0^2=u/(ru+(1-r)v)\), so the dual lower bound is attained at every interior gap. The endpoint gaps have quotient at most one by testing with the identity or top eigenprojection.

Putting \(y=(1-r)t_0/(t_0^{-1}+rt_0)\) gives \(2ry=(1-r)(1-y^p)\) and the reproduced formula
\[
c_p^{\rm sym}(m,2)=\max_{0\le y\le1}
\frac{[(1+y-y^p)^p+y^p]^{1/p}(1+y^p)^{1/2-1/p}}{\sqrt{1+2y-y^p}} .
\]
At \(p=2\) the squared quotient is \((1+r^2)/(r+\sqrt{r^2+(1-r)^2})\). Its derivative changes sign at the unique root \(\rho\in(0,1)\) of \(\rho^3-3\rho^2-\rho+1=0\). Substitution gives the squared sharp value \(y_*\), the unique positive root of \(y_*^3+16y_*^2-8y_*-10=0\).

**Classification of all extremal tuples.** After a common positive scaling, scalar phase and unitary conjugation, the total is \(T_r\) for a maximizing gap and the denominator is \(D_r(t_0)\). Equality after discarding the remainder \(|T_{22}|^2(u-v)^2\) forces \(T_{22}=0\). Diagonality of \(T^*T+TT^*\) and the trace normalization then give \(T_r\) up to the indicated transformations. Let \(Z\) be the polar unitary of \(W^{1/2}T_rW^{1/2}\), \(F=W^{-1/2}ZW^{1/2}\), and \(R=F^{-1}T_r\succ0\). The extremal tuples are exactly
\[
A_j=Fy_jy_j^*,\qquad \sum_j y_jy_j^*=R,\qquad \|Fy_j\|=\|y_j\|\quad\text{for all }j .
\]
Equality in the common polar supporting functional requires \(x=Fy\) for each balanced singular pair. A rank-two original summand would make \(F\) send an orthonormal basis to an orthonormal basis, hence force \(Z\) to commute with \(W\). The polar rotation of \(W^{1/2}T_rW^{1/2}\) has nonzero off-diagonal entries and \(u>v\). Thus each nonzero original summand has rank one. Conversely the displayed conditions give \(T_r\) and \(D_r(t_0)=(FRF^*+R)/2\), as for the constructed pair. [Round 2, §1](CODEX_ROUND2.md) · [Round 2 referee](public_sources/REVIEW_codex_astra_r2.md) · [Exact and 100-digit checks](scripts/codex_round2_verify.py)

**Proof corrections.** In [3], (1.5) is the optimized norm quotient, and the squared pre-maximization expression is in the proof of Corollary 1.2. In its §5 second branch \(4\sqrt r/(1+u)\) is \(\operatorname{tr}D\). The positive block has twice that trace. The optimized formula uses the correct value. A singular \(D\) in the two-dimensional argument confines all left and right singular directions to its support, where the scalar triangle inequality applies. Splitting input summands is allowed in an upper-bound argument. The two real rank-one terms restore sharpness for each prescribed \(m\).

In the original Frobenius proof, L1 uses the adjoint of the polar unitary in \(|\operatorname{tr}(UM)|\). L4 has signed off-diagonal \(\Delta/2\). A basis sign change gives \(|\Delta|/2\). In the witness, the positive difference written \(\alpha-a\) there equals \((b^2-a\gamma)^2/(4b^2\gamma)\), and the radical in that construction exceeds its gap parameter since their difference is \(p(1-p)>0\) at the maximizing gap \(p=\rho\). For L6, reduction modulo the gap cubic gives \(y_*=1+\rho-2\rho^2<2\) and the factorization
\[
f(x)=-(x-\rho)^2[x^2+(4\rho^2-2)x+1-2\rho-2\rho^2] .
\]
The convex bracket is strictly negative at both endpoints because \(2/5<\rho<1/2\). The expression \(1+x^2-y_*x\) is positive on \([0,1]\), which justifies squaring the scalar inequality. The legacy executable division in \(\texttt{exact\_R.py}\) is withdrawn because of a SymPy generator collision. The replacement works in polynomial arithmetic over the rationals. [Round 4, referee corrections](CODEX_ROUND4.md#referee-corrections-to-round-3) · [Round 5 referee](public_sources/REVIEW_of_CODEX_ROUND5.md) · [Replacement exact check](scripts/codex_round4_exact.py)

**Block denominators.** Use \(B_0(T)\) for the minimum of \(\|(P+E)/2\|_F\) over
\[
\mathcal K=\begin{pmatrix}P&T\\T^*&E\end{pmatrix}\succeq0 .
\]
Use \(b_*(T)\) for the same minimum with \(\operatorname{tr}P=\operatorname{tr}E\) and \(b_m(T)\) for the true minimum over \(m\)-term decompositions. The canonical positive block of each summand has margins \(|A_j^*|,|A_j|\) with equal trace, giving \(B_0\le b_*\le b_m\). All minima are attained by compact sublevels. Projection onto the convex set of feasible averages gives the supporting positive test \(W\) proportional to the minimizing average for \(B_0\). The minimum of \(\operatorname{tr}(W(P+E)/2)\) over blocks is \(\|W^{1/2}TW^{1/2}\|_1\), by congruence and the canonical block for positive \(W\), with singular tests handled by regularization. Thus \(B_0(T)\) is the maximum sandwiched trace norm over \(W\succeq0,\|W\|_F\le1\). This dual formula is a reformulation of the block method. [Round 3, §1](CODEX_ROUND3.md) · [Round 3 referee](public_sources/REVIEW_of_CODEX_ROUND3.md)

## 3. Frobenius bounds in dimension three and in general

**Weighted permutation totals in dimension three.** For a directed cycle with edge magnitudes \(a_{ij}\), \(N(T)=\frac12\|(\sum_{j\sim i}a_{ij})_i\|_2\), with each edge counted at both ends. The diagonal tests give \(B_0(T)\ge B_{\rm diag}:=\max_{w\ge0,\ \sum w_i^2=1}\sum_{ij}a_{ij}\sqrt{w_iw_j}\). Independently rescaled tests combine by Euclidean duality on disjoint blocks, even for summands that mix those blocks. On a scalar block or weighted swap they attain \(N\).

For a three-cycle order the edges \(1,b,c\), \(0\le c\le b\le1\), let \(t=b^{1/3}\), and put \(g=(1+t^4)^{1/4}\). At the vertex joining weights \(1,b\), place the first coordinate of each test. With the other coordinates ordered by their incident edge \(1\) or \(b\), normalized tests proportional to \((g^2,1,t^2)\) and \((1,1,t^2)\) give
\[
\ell_0=\frac{g^5+ct}{\sqrt{2(1+t^4)}},
\qquad \ell_1=\frac{1+(b+c)t}{\sqrt{2+t^4}}.
\]
Convexity of \(N=\|(1+b,1+c,b+c)\|_2/2\) in \(c\) reduces \(N\le L\ell_0\) on \([0,b/2]\) and \(N\le L\ell_1\) on \([b/2,b]\) to endpoint checks. At \(c=0\) the cleared squared comparison factors as \((1-t)^4(1+4t+10t^2+4t^3-2t^4+4t^5+10t^6+4t^7+t^8)\), with positive second factor on \([0,1]\). The other checks are strict by the rational interval certificate in the referee report, using \(53/50<\alpha\) and \(g^5\ge1+5t^4/4+9t^8/100\).

Thus the three-dimensional weighted permutation supremum is \(L\) for every \(m\ge2\), with strict bound at each invertible total. Equality is attained by the published equal-edge path. For an explicit pair, take the half-outer-products of \(d_1e_1\pm d_2e_2\) and \(d_2e_2\pm d_1e_3\), with \(d_1=2^{1/8},d_2=d_1^{-1}\). These sum to \(J_0=e_{12}+e_{23}\) and have \(D_0=\operatorname{diag}(d/2,1/d,d/2)\), \(d=2^{1/4}\). Add \(\varepsilon e_{31}\) to one summand to obtain the invertible-cycle limit. More generally, if a \(3\times3\) total unitarily reduces as \(T_2\oplus z\), combining the dimension-two and scalar tests gives the sharp dimension-two bound on this class. [Round 2, §3](CODEX_ROUND2.md) · [Round 2 referee and exact interval checker](public_sources/REVIEW_codex_astra_r2.md) · [Round 2 verifier](scripts/codex_round2_verify.py)

**Rank-two equality and a strict band near singular totals.** For \(B_0\), equality at a nonzero rank-at-most-two total in ambient dimension three occurs precisely on the scaled unitary orbit of \(J_0\). In [3, §6], equality in the sharp comparison forces zero off-diagonal entry of the singular-value matrix in the scaling basis, scaling ratio \(\sqrt2\), and equal nonzero singular values. Specifically, the strict derivative in (6.20) forces the off-diagonal parameter \(H_0=0\) and the endpoint factors in (6.21)–(6.22) force the ratio \(\sqrt2\). The minimizing quadratic has its vertex at \(q/s+s/q=2\). The overlap between singular frames then has one off-diagonal entry of modulus one and all other entries zero, giving precisely the chain. Rank one has \(B_0=N\).

There exists \(\delta>0\) such that \(\sigma_3(T)\le\delta\|T\|_F\) implies \(N(T)\le L B_0(T)\), strictly for invertible \(T\) in the band. To see this, near \(J_0\) split \(T=R+suv^*\) by SVD truncation with \(s=\sigma_3(T)\). The unique supporting weight at \(J_0\) is \(W_0=D_0/\|D_0\|_F\), by Cauchy–Schwarz and the diagonal test. Maximizing weights at \(R\) converge to \(W_0\) by compactness. The directional nuclear-norm slope of the corresponding sandwich tends to \(1/2\), from the null-to-null block \(e_{31}/2\) up to phase. The positive singular block contributes zero in the limit. The SVD gives the exact increment \(s(uu^*+vv^*)/2\) to \(S(R)\), so the upper estimate for \(N(T)^2-L^2B_0(T)^2\) has a nonpositive constant term, linear coefficient tending to \(1-L^2d<0\) and bounded quadratic term. After normalizing \(\|T\|_F=1\), compactness and the equality classification extend the strict estimate to a band around the singular set. Its supremum is \(L\) even among invertible totals outside the weighted permutation class. Adding \(\varepsilon(e_{31}+e_{11})\) to one witness summand gives determinant \(\varepsilon\) and \([T^*T,TT^*]_{23}=\varepsilon^3\), which excludes weighted permutation similarity.

At the other end of the conditioning range, if \(\rho=\sigma_3/\sigma_1\), \(W=I/\sqrt3\) and \(N\le\|T\|_F\) give a squared bound \(1+2[(1-\rho)/(1+2\rho)]^2\). Indeed the upper estimate \(3(1+x^2+\rho^2)/(1+x+\rho)^2\) is maximized at \(x=\rho\) on \([\rho,1]\). Consequently \(\rho\ge(1-b)/(1+2b)\), \(b=\sqrt{(\alpha-1)/2}\), suffices for \(L\). The near-singular band has no explicit width here. [Round 3, §2](CODEX_ROUND3.md) · [Round 3 referee](public_sources/REVIEW_of_CODEX_ROUND3.md) · [Round 3 numerical verifier](scripts/codex_round3_verify.py)

**Unrestricted upper bounds.** For a polar extension \(T=V A\), \(A=|T|\), use \(C=V^*PV\), \(O(X)=VXV^*\), \(a=\|A\|_F^2\), \(z=\langle A,OA\rangle\), \(x=\langle C,O^{-1}E\rangle\) and \(y=\langle C,OE\rangle\), with Frobenius pairing. The block gives \(A=C^{1/2}J E^{1/2}\) for a contraction \(J\), including singular margins by regularization. Frobenius Cauchy–Schwarz on the two factored copies of \(A\) gives \(z\le\sqrt{xy}\). The same trace calculation with \(V=I\) and \(C,E,J\) held fixed gives \(a\le\langle C,E\rangle\). Hence for \(u>0\), \(k_0=u+1/(4u)\) and \(K=I+u(O-O^{-1})\),
\[
a+z\le k_0 x+\langle C,KE\rangle,\qquad
N^2=(a+z)/2,\qquad
\|(P+E)/2\|_F^2\ge(\|C\|_F\|E\|_F+x)/2 .
\]
The Round 2 estimate follows by taking \(u=\sqrt{(\sqrt2-1)/4}\), so \(k_0=\sqrt{1+2u^2}\). In fact \(O-O^{-1}\) is skew-adjoint and \(\|(O-O^{-1})E\|_F^2\le2\|E\|_F^2\) for \(E\succeq0\), since \(\langle OE,O^{-1}E\rangle\ge0\). This gives \(c_2^{\rm sym}(m,n)\le ((1+\sqrt2)/2)^{1/4}\).

The improved argument uses normality of \(K\) to bound \(|\langle C,KE\rangle|\) by \(\langle C,|K|C\rangle^{1/2}\langle E,|K|E\rangle^{1/2}\). For \(F\succeq0,\|F\|_F=1\), its quadratic form is the mean of \(\sqrt{1+u^2 X}\) over \(X_{ij}=4\sin^2(\theta_i-\theta_j)\) with weights \(|F_{ij}|^2\) in a \(V\)-eigenbasis. Positivity gives \(\mathbb E X=2-2\langle F,O^2F\rangle\le2\) and the zero mass is at least \(1/n\). Removing mass \(1/n\) at zero and applying Jensen bounds the form by \(1/n+(1-1/n)\sqrt{1+2u^2/(1-1/n)}\) for \(n\ge2\). At \(n=3,\ u=(\sqrt7-2)/2\), this equals \(k_0\), giving
\[
 L\le c_2^{\rm sym}(m,3)\le \sqrt{2(\sqrt7-1)/3} .
\]
For a bound uniform in \(n\), write \(|K|=\sqrt{1+2u^2}(I-vH)^{1/2}\), with \(H=(O^2+O^{-2})/2\) and \(v=2u^2/(1+2u^2)\). All nonconstant binomial coefficients are negative. Every conjugation term paired with \(F\succeq0\) contributes a nonnegative inner product before multiplication by its coefficient. Keeping the identity coefficient at order two alone bounds the form by \(\sqrt{1+2u^2}(1-v^2/16)\). At \(u=32283/100000\), this and \(k_0\) are strictly below \((419/400)^2\) by a rational square comparison. Keeping all even central coefficients yields the stronger bound
\[
c_2^{\rm sym}(m,n)\le \inf_{u>0}\sqrt{\max\!\left(k_0,\frac1{2\pi}\int_0^{2\pi}\sqrt{1+4u^2\sin^2 t}\,dt\right)}
\simeq1.04748814843880 .
\]
The integral bound has the displayed decimal value. The exact comparison gives the strict rational upper bound \(419/400\). [Round 2, §2](CODEX_ROUND2.md) · [Round 3, §3](CODEX_ROUND3.md) · [Round 3 exact checker](scripts/codex_round3_exact.py)

**Further three-dimensional exclusions.** In the spectral argument let \(\nu\) be the distance from zero to the convex hull of \(\operatorname{spec}(V^2)\). In an eigenbasis of \(F\succeq0\), the diagonal terms in \(\langle F,O^2F\rangle\) give at least \(\nu^2\|F\|_F^2\). With \(u=1/(2\sqrt2)\) the two squared bounds are \(\alpha\) and \(1/3+(2/3)\sqrt{1+3(1-\nu^2)/8}\). Thus \(\nu^2\ge 3\sqrt2-15/4\) implies \(N\le L B_0\). If \(V^2\) is scalar, \(O=O^{-1}\) and \(u=1/2\) in the same estimate gives \(B_0=N\) using the canonical block for the reverse inequality. This proves the relaxed statement separately from the actual-tuple theorem of Bourin and Lee [4, Corollary 3.7] and Bourin and Zhang [5, Theorem 7.12].

Another case is when either margin commutes with the corresponding modulus, \(P\) with \(|T^*|\) or \(E\) with \(|T|\). For invertible \(T\), keeping the commuting margin fixed and saturating the other by Schur complement can only reduce the denominator. Simultaneous diagonalization in the associated singular basis then makes the two squared norms affine in the squared moduli of the polar unitary’s entries. Birkhoff decomposition reduces their comparison to weighted permutations.

If \(|T|\) and \(|T^*|\) commute, the bound holds for arbitrary margins. With simple singular spectrum the total is a weighted permutation. For repeated spectrum \(s,s,t>0\) with \(s\ne t\), the two exceptional singular lines coincide or are orthogonal, since their projections commute. Coincidence gives a normal total. In the orthogonal case put weight \(u\) on the two lines and \(v\) on their complement, with \(2u^2+v^2=1\). The sandwich has a scalar singular block of norm \(tu\) and a two-dimensional block of determinant modulus \(s^2uv\), so its trace norm is at least \(tu+2s\sqrt{uv}\). Maximizing this test gives the three-cycle comparison for edges \((s,s,t)\). Normal totals, including the all-equal singular-value case, have \(B_0=N\) by testing with \(|T|/\|T\|_F\). [Round 3, §3](CODEX_ROUND3.md) · [Round 4, §5](CODEX_ROUND4.md) · [Round 4 referee](REVIEW_of_CODEX_ROUND4.md) · [Exact spectral check](scripts/codex_round4_exact.py)

## 4. Higher-dimensional witnesses and the sharp four-dimensional weighted permutation bound

Let \(x_\pm=5e_1\pm3e_3\), \(y_\pm=3e_2\pm5e_4\), \(A_+=x_+y_+^*/30+4e_{23}\), and \(A_-=x_-y_-^*/30\). The central edge is orthogonal to its partner on both singular sides. The pair has total \(e_{12}+4e_{23}+e_{34}\), numerator squared \(13\), and \(D=\operatorname{diag}(5/6,23/10,23/10,5/6)\). The squared quotient is \(2925/2693>\alpha\), since \(8\cdot2925^2-9\cdot2693^2=3174759>0\). This disproves a dimension-independent bound \(L\) for every \(m\ge2,n\ge4\) by padding.

**Exact four-dimensional weighted permutation constant.** Let \(h_*>1\) be the unique root there of \(h^4-h^3-h^2+h-2=0\). For every \(m\ge2\) the sharp constant on the four-dimensional weighted permutation class is
\[
C_4=\sqrt{\frac{h_*^2+(h_*^4+h_*-1)^2}{h_*^4+h_*^8}}
\simeq 1.04218832849256 .
\]
The diagonal test from §3 applies to each path or cycle. At a positive stationary point for the edge weights, uniqueness of the maximizing diagonal test follows by concavity and strict convexity of its unit ball. Differentiation yields \(\sqrt{w_iw_j}\propto s_i+s_j\) and \(w_i^2\propto\sum_{j\sim i}a_{ij}(s_i+s_j)\), where \(s_i\) is half the sum of incident weights. For a path \((a,1,c)\) these equations exclude \(a\ne c\). With \(q=a+c,r=ac\), the resultant forces \(0<q<1\), and the remaining equation gives
\[
(8q^2+16q+4)(4r-q^2)=-4q^4-16q^3-12q^2+24q+28>0 ,
\]
contrary to \(4ac\le(a+c)^2\). On the symmetric path write \(a=h/(h^4-1)\). The two half-outer-products built from \(\sqrt{ah}\,e_1\pm\sqrt{a/h}\,e_3\) and \(\sqrt{a/h}\,e_2\pm\sqrt{ah}\,e_4\), with \(e_{23}\) added to one, attain \(\operatorname{diag}(ah,1+a/h,1+a/h,ah)/2\) as denominator matrix. The diagonal test proportional to this matrix certifies its norm by equality on each edge. Differentiating this quotient gives the stated quartic for \(h_*\). At a positive four-cycle maximum the products of opposite edge test factors coincide, forcing \(s_1=s_3\) after cyclic relabeling. Restricting the test to \(w_1=w_3\) and using Hölder gives the squared bound \((3+2t^3+3t^6)/(2\sqrt2(1+t^4)^{3/2})\), \(t=(s_4/s_2)^{1/3}\). It is maximal when \(t+t^{-1}=3\), giving a fourth-power bound \(8/7<(2925/2693)^2\). Boundaries and smaller components reduce to the three-edge path or the lower-dimensional tests. Closing the sharp path with a small edge gives the same supremum among invertible four-cycles.

**A larger six-dimensional quotient.** Take a path with weights \(a_i=(1/100,1/4,1,1/4,1/100)\) and scales \(h_i=(7/2,5/3,1,3/5,2/7)\). For each mirror pair \(i,j\), use the two signed half-outer-products of \(\sqrt{a_i h_i}e_i\pm\sqrt{a_j h_j}e_j\) and \(\sqrt{a_i/h_i}e_{i+1}\pm\sqrt{a_j/h_j}e_{j+1}\). Group the plus terms and central unit edge into one summand and the minus terms into the other. Orthogonality on both singular sides within each summand makes its moduli additive. The squared quotient is \(28756728/26455153\), and a rational enclosure of \(h_*\) shows it exceeds \(C_4^2\). The lower bound extends to all \(n\ge6\). [Round 3, §4](CODEX_ROUND3.md) · [Round 3 referee](public_sources/REVIEW_of_CODEX_ROUND3.md) · [Exact certificates](scripts/codex_round3_exact.py) · [Independent high-precision matrix checks](scripts/codex_round3_verify.py)

## 5. The exact balanced denominator and its dependence on summand count

**Attainment and stabilization.** The balanced dual formula is
\[
b_*(T)=\max_{\substack{\|W\|_F\le1,\ W\pm\lambda I\succeq0\\\lambda\in\mathbb R}}
 \|(W+\lambda I)^{1/2}T(W-\lambda I)^{1/2}\|_1 .
\]
Projection gives the supporting \(W=D_*/b_*(T)\) at the minimizing average \(D_*\) for \(T\ne0\). The minimum weighted trace as a function of the margin trace difference is convex and finite on the real line. A subgradient at zero gives \(-\lambda\) and the two positive weights \(A=W+\lambda I,B=W-\lambda I\). For a factorization \(P=XX^*,\ E=YY^*,\ T=XY^*\), let \(Q\) be a polar unitary extension of \(M=A^{1/2}TB^{1/2}\). The dual gap for the weighted trace is exactly \(\|A^{1/2}X-QB^{1/2}Y\|_F^2/2\). Congruence of the canonical block attains the weighted infimum for positive definite weights, and monotone regularization treats singular weights.

For invertible \(T\), both factors have full row rank. If one weight were singular, the other would be positive definite and equality in the square identity would contradict the ranks. Equality then fixes the unique margins by \(A^{1/2}P A^{1/2}=|M^*|\), \(B^{1/2}E B^{1/2}=|M|\), and forces block rank \(n\). The maximizing multiplier is unique by subtracting \(P(W+\lambda I)P=T(W-\lambda I)T^*\) for two putative values. In the rank-\(n\) factorization, make the diagonal of \(H=X^*X-Y^*Y\) zero by an eigenbasis and Fourier rotation. The corresponding \(n\) balanced columns realize the optimal block by rank-one summands. For singular \(T\) use continuity of the norm \(b_*\) and compactness of the resulting tuples to pass to a limit. Consequently \(b_m(T)=b_*(T)\) for \(m\ge n\) and \(c_2^{\rm sym}(m,n)=c_2^{\rm sym}(n,n)\) in that range. The rank-\(n\) assertion concerns the minimizing block. The balanced-column realization is due to [3].

**Pointwise sharpness and the two-summand test.** The coefficient space of the singular pairs of each summand of an optimal tuple has zero compression of \(H\), because the left and right column Grams agree within that summand. If \(H\) has inertia \((1,n-1,0)\) or its negative, the compression space has dimension at most one, by injectivity of its projection to the exceptional line. An invertible total then needs at least \(n\) optimal summands. Such examples in every dimension \(n\ge2\) follow by taking \(D=I+\varepsilon Z\), \(Z=\operatorname{diag}(1,\ldots,n)\), and a small eigenangle perturbation \(Q\) of the cyclic shift so that \(I+\operatorname{Ad}_Q\) is invertible. Solve for positive \(E\) and scalar \(\mu\) from
\[
F=(D+\mu I)^{-1/2}Q(D-\mu I)^{1/2},\qquad E+FEF^*=2D,\qquad \operatorname{tr}E=\operatorname{tr}D .
\]
The first equation for \(E\) is invertible near the origin. The trace equation has derivative \(n\) in \(\mu\) there and gives \(\mu= o(\varepsilon)\). Taking \(P=FEF^*,T=FE\) saturates the dual gap. The first-order term of \(F^*F-I\) is \(\varepsilon(Z-Q^*ZQ)\), of the required inertia. This proves \(b_{n-1}(T)>b_*(T)\) at some fixed totals.

For invertible \(T\in M_3(\mathbb C)\), the exact condition \(b_2(T)=b_*(T)\) is \(\det H=0\) for a rank-three factorization of the optimum. A nonsingular traceless \(H\) has the preceding obstruction. A singular traceless \(H\) has a plane with zero compression. Diagonalizing the common column Gram on that plane yields one summand with orthogonal left and right singular pairs. Its orthogonal complement supplies the second balanced pair.

For an explicit gap take \(d=(4,5,6)\) and \(\mu\in(-1/10,-9/100)\) the root of \(3\mu^3+20\mu+2=0\). Set
\[
p=\frac{((5-\mu)(\mu^2+\mu+2),(6-\mu)(\mu^2+\mu+12),(4-\mu)(\mu^2-2\mu+9))}{\mu^2+8},
\qquad q_i=2d_i-p_i .
\]
Use \(P=\operatorname{diag}p\), \(E=\operatorname{diag}q\) and \(T_{i,i+1}=\sqrt{p_iq_{i+1}}\) cyclically. The margins are positive and the identity \((d_i+\mu)p_i=(d_{i+1}-\mu)q_{i+1}\) certifies the balanced optimizer. The entries \(p_i-q_{i+1}\) of the coefficient Gram difference have signs \(+,+,-\). Its optimum cannot be unbalanced-optimal, since the edge identities at \(\mu=0\) would contradict \(\mu\ne0\). Thus \(B_0(T)<b_3(T)=\sqrt{77}<b_2(T)\). Compactness and continuity of the minima preserve both gaps under small perturbations. Adding \(\varepsilon e_{11}\) keeps the determinant \(abc>0\) and gives the commutator entry \(ac\varepsilon^2\), for first and third edge magnitudes \(a,c\).

**Interior equations.** The displayed system in \(D,E,\mu,Q\) is also necessary at an invertible balanced optimum by the square identity. Write \(A_0=|T|,C_0=|T^*|\), and solve \(A_0J_A+J_AA_0=S(T)\), \(C_0J_C+J_CC_0=S(T)\). At a stationary squared quotient \(\kappa=N^2/b_*^2\),
\[
TJ_A+J_CT=\kappa(D+\mu I)^{1/2}Q(D-\mu I)^{1/2}.
\]
Differentiating the squared moduli gives the left gradient up to a factor two. The unique maximizing dual weights and compactness squeeze the derivative of \(b_*\) by the old and new supporting tests, yielding the right gradient after normalization. [Round 4, §§1–4](CODEX_ROUND4.md) · [Round 4 referee](REVIEW_of_CODEX_ROUND4.md) · [Exact checks](scripts/codex_round4_exact.py) · [Independent 76-digit checks](scripts/codex_round4_verify.py)

## 6. Gram conditions and the remaining full-rank problem

At any saturated invertible block, write \(T=V\Sigma\), \(\Sigma=|T|\succ0\), with \(V^*PV=\Sigma^{1/2}H\Sigma^{1/2}\) and \(E=\Sigma^{1/2}H^{-1}\Sigma^{1/2}\). This covers both minimizers. Diagonalize \(H=\operatorname{diag}(h_i)\), put \(J=\Sigma^{1/2}V^*\Sigma^{1/2}\), and define
\[
a=\|\Sigma\|_F^2,\quad z=\|J\|_F^2,\quad
A=\sum_{ij}h_i h_j|\Sigma_{ij}|^2,\quad B=\sum_{ij}(h_i h_j)^{-1}|\Sigma_{ij}|^2,\quad
x=\sum_{ij}(h_i/h_j)|J_{ij}|^2.
\]
The squared quotient is \(2(a+z)/(A+B+2x)\). The stronger estimate \(a+z\le\alpha(\sqrt{AB}+x)\) is equivalent to a nonnegative sum of the scalar costs \(c_t(h_i h_j)|\Sigma_{ij}|^2\) and overlap terms \((\alpha h_i/h_j-1)|J_{ij}|^2\) for every \(t>0\), where \(c_t(v)=\alpha(tv+(tv)^{-1})/2-1>0\).

**One active row or column and two scales.** Call an entry active when \(h_j/h_i>\alpha\). For \(p,q,t>0\),
\[
2\sqrt{c_t(p^2)c_t(q^2)}\ge(1-\alpha q/p)_+ .
\]
For \(k=p/q>\alpha\), the product under the root becomes \((\alpha v-r)^2+(\alpha^2-1)(r^2-1)\), \(r=(k+1/k)/2,\ v=\cosh(\log(tpq))\ge1\). Minimizing in \(v\) proves the inequality by \(k+2/k\ge2\sqrt2\) or \((k-\sqrt2)^2\ge0\), with equality possible at \(k=\sqrt2,\ tpq=1\).

In a single active column \(j\), the negative terms have total magnitude at most \(\Sigma_{jj}\|G^{1/2}QG^{1/2}\|_F\), where \(Q\) is the principal Gram matrix on active rows and \(G\) is diagonal with entries \(g_i=1-\alpha h_i/h_j\). This follows by first bounding with the operator norm using the column’s length. The scalar estimate at \(p=h_j,q=\sqrt{h_i h_k}\), together with \(1-\alpha\sqrt{h_i h_k}/h_j\ge\sqrt{g_i g_k}\), pays that cost using entry \((j,j)\) and the active-row principal block. Adjoint and scale inversion give the row case. With two scaling values the active rectangle has a common weight. Its overlap is bounded by the product of Frobenius norms of the two principal Gram blocks by compressing the unitary between isometries and applying Cauchy–Schwarz. The two principal-block costs again suffice by the scalar estimate.

These bounds are sharp as suprema for unitary data in dimensions \(n\ge3\). In \(n=3\) use \(\Sigma=\operatorname{diag}(1,1,s)\), \(H=\operatorname{diag}(2^{1/4},2^{-1/4},2^{-1/4})\) and \(V^*=e_{21}+e_{32}+e_{13}\). As \(s\downarrow0\), \(a+z\to3,\ A,B\to\sqrt2+1/\sqrt2,\ x\to1/\sqrt2\). The squared quotient tends to \(\alpha\) also after trace balancing. Extra small singular values at the lower scale give the higher-dimensional limit, and adjunction and inversion give the row version. In dimension two §2 gives the smaller bound for \(N/B_0\). For full-rank three-dimensional data with either adjacent scaling ratio at most \(\alpha\), active entries are confined to one row or column. The bound is strict: with at most one active entry there is spare positive diagonal cost, and with two the active Gram block has rank two, so its operator norm is less than its Frobenius norm. A violating optimizer must have both adjacent ratios greater than \(\alpha\).

**A quantitative commuting neighborhood.** In dimension three, if \(H\) commutes with \(\Sigma\), the cost depends affinely on \((|V_{ij}|^2)\). Its minimum over the six permutation vertices is positive for full-rank data by the strict cycle result and the scalar and swap tests. This commuting exclusion already follows from Round 3. For simple scales and general \(\Sigma\), let \(Q=\operatorname{diag}(\Sigma_{ii})\) in the scale eigenbasis, let \(\eta>0\) be the minimum over the six permutation tests of \(\alpha\sqrt{AB}-a+\sum_{ij}(\alpha h_i/h_j-1)|J_{ij}|^2\) for \(Q\) in place of \(\Sigma\), and set \(b=\max_{ij}|\alpha h_i/h_j-1|\). A sufficient condition for strictness is
\[
b(\|\Sigma\|_F+\|Q\|_F)\,\|\Sigma-Q\|_F
\frac{\sqrt{\lambda_{\max}(\Sigma)}+\sqrt{\lambda_{\max}(Q)}}
{\sqrt{\lambda_{\min}(\Sigma)}+\sqrt{\lambda_{\min}(Q)}}<\eta .
\]
Deleting the off-diagonal entries of \(\Sigma\) only reduces the scalar cost for each \(t\). For the change in overlap, Frobenius Cauchy–Schwarz and the Sylvester equation for \(\Sigma^{1/2}-Q^{1/2}\) give the displayed upper bound. The example of cyclic margins \(p=(14/25,36/25,6/5)\), \(q=(36/25,14/25,6/5)\) satisfies the \(B_0\) edge equations with \(D=\operatorname{diag}(1,1,6/5)\). Its adjacent scale ratios are \(\sqrt{6/5}>\alpha\), and \(\sigma_{\min}/\sigma_{\max}<1/2\). The polar square has the cube roots of unity as eigenvalues. The unbalanced minimizer is unique and continuous on invertible totals, since its average is unique and \(PDP=TDT^*\) fixes \(P\) by the positive square root. Thus the strict bound and the two gaps persist for small perturbations, including \(\varepsilon e_{11}\) which makes the squared moduli fail to commute. This provides full-rank examples outside the well-conditioned and polar spectral exclusions.

**Exact rational criterion.** Set \(r_\pm=\sum_i h_i^{\pm1}\Sigma_{ii}\) and \(Y=(r_-/r_+)A+(r_+/r_-)B+2x>0\). Scaling \(H\) by \(\sqrt{r_-/r_+}\) gives a trace-balanced block, with squared quotient \(2(a+z)/Y\). In dimension three, for every \(m\ge3\), a violation exists exactly when full-rank data satisfy
\[
J\Sigma^{-1}J^*=\Sigma,\qquad 32(a+z)^2>9Y^2 .
\]
The unitary constraint follows from conjugating by \(\Sigma^{-1/2}\). The balanced realization gives an actual triple, and a violating triple has a full-rank balanced optimizer by the rank-two theorem. One may order and scale to \(h_1>h_2=1>h_3\) with \(h_1,1/h_3>\alpha\), and exclude the commuting neighborhood. To obtain rational data for a strict violation, choose Gaussian rational approximations for \(F,K\), where \(\Sigma=F^*F\), \(J=F^*UF\), \(U=(I-K)^{-1}(I+K)\), \(K^*=-K\). If \(F=W\Sigma^{1/2}\) then the corresponding unitary in \(J\) is \(W^*UW\). A scalar phase leaves \(x,z\) unchanged and removes eigenvalue \(-1\) before taking the inverse Cayley map. Also approximate both free positive scales by rationals. Continuity preserves strictness. For \(m=2\), adding \(\det(H_b\Sigma H_b-\Sigma)=0\), with \(H_b=\sqrt{r_-/r_+}\,H\), suffices for realization by the plane criterion. Rational density on this determinant-constrained set is open here.

**Limits of two relaxations.** For the unbalanced problem a change of variable \(D_*= (P+E)/2,\ M=D_*^{1/2}TD_*^{1/2}\) gives \(S(M)=D_*^2,\ B_0(T)^2=\|M\|_1\), by the stationarity of the saturated margin and the supporting test. Conversely, the canonical block of \(M\) conjugated by \(S(M)^{-1/4}\) on both sides is minimizing by the same test. Thus \(N(S(M)^{-1/4}M S(M)^{-1/4})^2\le\alpha\|M\|_1\) for all invertible \(M\) would suffice. A relaxed violation would require additional tuple realization because the minimizing margins can have unequal traces. Also, replacing \(a,z\) in §3 by \(\langle C,E\rangle,\sqrt{xy}\) gives a quotient exceeding \(\alpha\) for \(C=\operatorname{diag}(0,1,2)\), \(E=\operatorname{diag}(1,1,5)\) and an oriented cycle with \(x=3,y=7\), since \((11+\sqrt{21})/(3+\sqrt{135})>\alpha\). Finally replacing \(V^*\) by the contraction \(e_{21}+e_{32}\) in the Gram criterion, with \(\Sigma=\operatorname{diag}(1,4,1), H=\operatorname{diag}(5/3,1,3/5)\), gives squared quotient \(2925/2693>\alpha\). This compresses the four-dimensional witness. Completing the contraction to a unitary cycle gives \(6075/6011<\alpha\). Both obstructions concern intermediate estimates. [Round 3, §5](CODEX_ROUND3.md) · [Round 5, §§1–4](CODEX_ROUND5.md) · [Round 5 referee](public_sources/REVIEW_of_CODEX_ROUND5.md) · [Gram checker](scripts/codex_round5_check.py)

## 7. Open problems

The exact unrestricted \(c_2^{\rm sym}(m,3)\) remains undetermined, including whether it equals \(L\) at both \(m=2\) and \(m=3\). The result for \(m\ge3\) stabilizes at \(m=3\). A proof excluding the strict rational feasibility test of §6 would establish \(L\) also for \(m=2\) by padding and the two-term chain witness. The remaining region includes invertible, irreducible totals with noncommuting optimal scaling data. In dimensions \(n\ge4\), the exact unrestricted constants and whether the pointwise summand obstructions yield a strict change in the global supremum as \(m\) varies remain open here.

## 8. Reproduction

From the bundle root use Python 3.12. The replay environment used NumPy 2.5.5, SciPy 1.18.1, SymPy 1.14.0 and mpmath 1.3.0. The scripts have no required data downloads.

~~~sh
python -B scripts/codex_round2_verify.py
python -B scripts/codex_round3_exact.py
python -B scripts/codex_round3_verify.py
python -B scripts/codex_round4_exact.py
python -B scripts/codex_round4_verify.py
python -B scripts/codex_round5_check.py
python -B scripts/exact_extremiser.py
python -B scripts/verify_lemmas.py
~~~

The exact scripts check the algebraic certificates. The Round 2 and Round 3–4 matrix checks also use high-precision arithmetic, and the lemma sampler and Round 5 SVD samples use floating point. To rerun the independent cycle certificate, copy the Python block in the [Round 2 referee report](public_sources/REVIEW_codex_astra_r2.md) into Python. The retained script [exact_extremiser.py](scripts/exact_extremiser.py) runs one symbolic minimal-polynomial comparison and a separate numerical matrix reconstruction. In the Round 5 script’s witness check the second conjunct of the scale-gap assertion is redundant. The exact comparison is \(6/5>9/8\) for the squared adjacent scale ratios. The 2,400 samples use supplied Gram scales and trace rescalings, with no fixed-total minimization. In the public referee copies only the machine-specific interpreter location is replaced. Paths discussed in the reports are relative to the bundle root.

Optional numerical exploration runs with the following commands.

~~~sh
python -B scripts/codex_round2_search.py
python -B scripts/codex_round3_search.py
~~~

Round 3 uses 48 complex starts with each \(\log h_i\) bounded to \([-8,8]\) and no positive singular-value-ratio cutoff in that batch. It also runs a separate constrained eight-parameter profile. The historical description of the starts as unconstrained is withdrawn. Finite search results provide numerical evidence only.

## AI use

This work was produced and checked with AI tools, including OpenAI Codex models gpt-6.2-astra and gpt-6.2-sol and Anthropic Claude. The accompanying referee reports are AI-generated checks. The work has not been reviewed by a human expert.

## References

[1] Teng Zhang, *Operator symmetric moduli and sharp triangle inequalities*. Problem 1.17, Theorem 8.1 and Example 8.2. [arXiv:2603.01046v1](https://arxiv.org/abs/2603.01046v1) · [Journal of the London Mathematical Society, DOI 10.1112/jlms.70672](https://doi.org/10.1112/jlms.70672)

[2] M. J. Colbrook, *MI-09 — Sharp Schatten triangle constants for the arithmetic symmetric modulus*, OpenProblemsInNLA, 11 September 2026. [Problem docket](https://github.com/ajt60gaibb/OpenProblemsInNLA/blob/main/matrix-inequalities-and-norms/MI-09/README.md)

[3] Carptopus, *Sharp Schatten constants for the arithmetic symmetric modulus: dimension two and rank-two strata*, v0.1-beta, 15 October 2026. [Zenodo DOI 10.5281/zenodo.23395582](https://doi.org/10.5281/zenodo.23395582) · [DataCite metadata](https://api.datacite.org/dois/10.5281/zenodo.23395582)

[4] Jean-Christophe Bourin and Eun-Young Lee, *Triangle inequalities for the operator symmetric modulus*. [arXiv:2602.19607v1](https://arxiv.org/abs/2602.19607v1)

[5] Jean-Christophe Bourin and Teng Zhang, *Matrix Triangle Inequalities: Past, Present, and Future*. [arXiv:2610.30538v1](https://arxiv.org/abs/2610.30538v1)
