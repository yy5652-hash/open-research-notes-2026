PARTIAL RESULT
The bound L = sqrt(3 sqrt(2)/4) holds for saturated blocks with one active row or column, or two scaling eigenvalues. In dimension three it also holds for commuting scaling data and an explicit neighborhood.
The unrestricted three-dimensional value remains open. Any violation for three or more summands must pass a rational test in the remaining two-gap, noncommuting region.

# Arithmetic symmetric modulus, Frobenius round 5

26 November 2026. Let \(S(T)=(|T|+|T^*|)/2\), \(N(T)=\|S(T)\|_F\), \(\alpha=3\sqrt2/4\), and \(L=\sqrt\alpha\). Carptopus gives the sharp dimension-two value and the sharp bound \(L\) for totals of rank at most two in ambient dimension at least three. Round 4 identifies the exact trace-balanced denominator for \(m\ge n\). This round changes method from optimization over the denominator and polar-angle bounds to an entrywise Gram inequality. The standing unrestricted three-dimensional interval remains \(L\le c_2^{\rm sym}(m,3)\le\sqrt{2(\sqrt7-1)/3}\). [Zhang, Problem 1.17](https://arxiv.org/html/2603.01046v1) · [Carptopus, Theorem 1.3 and Lemma 6.1](https://doi.org/10.5281/zenodo.23395582)

## 1. Gram formulation

Write \(T=V\Sigma\) with \(V\) unitary and \(\Sigma=|T|\succ0\). For a positive block \(\left(\begin{smallmatrix}P&T\\T^*&E\end{smallmatrix}\right)\) with zero Schur complement set \(C=V^*PV\). Then \(E=\Sigma C^{-1}\Sigma\) and
\[
 C=\Sigma^{1/2}H\Sigma^{1/2},\qquad E=\Sigma^{1/2}H^{-1}\Sigma^{1/2},\qquad D=(P+E)/2.
\]
These blocks include the unbalanced minimizer for \(B_0(T)\), since reducing \(P\) to \(TE^{-1}T^*\) otherwise strictly reduces \(\|D\|_F\). They also include the balanced minimizer for \(b_*(T)\), by Round 4's rank-\(n\) theorem. In a basis diagonalizing \(H=\operatorname{diag}(h_i)\), define \(J=\Sigma^{1/2}V^*\Sigma^{1/2}\), \(a=\|\Sigma\|_F^2\), \(z=\|J\|_F^2\), \(A=\|C\|_F^2\), \(B=\|E\|_F^2\), and \(x=\operatorname{tr}PE\). Cyclicity of trace gives
\[
 A=\sum_{ij}h_i h_j|\Sigma_{ij}|^2,\quad
 B=\sum_{ij}(h_i h_j)^{-1}|\Sigma_{ij}|^2,\quad
 x=\sum_{ij}(h_i/h_j)|J_{ij}|^2,\quad
 \frac{N(T)^2}{\|D\|_F^2}=\frac{2(a+z)}{A+B+2x}.                     \tag{1}
\]
The stronger sufficient inequality is \(a+z\le\alpha(\sqrt{AB}+x)\). Scaling all \(h_i\) by a common factor keeps \(a,z,x\) fixed and can make \(A=B\), so this inequality for all data is equivalent to the \(B_0\) bound. Let \(w_{ij}=\alpha h_i/h_j-1\), and define the *active* positions by \(w_{ij}<0\). The stronger inequality is
\[
 \alpha\sqrt{AB}-a+\sum_{ij}w_{ij}|J_{ij}|^2\ge0,\qquad
 \alpha\sqrt{AB}-a=\min_{t>0}\sum_{ij} c_t(h_i h_j)|\Sigma_{ij}|^2,\quad
 c_t(v)=\frac{\alpha}{2}(tv+(tv)^{-1})-1 .                            \tag{2}
\]
The minimum follows from \(\min_{t>0}(tA+B/t)/2=\sqrt{AB}\). All \(c_t(v)\) are strictly positive.

## 2. Sharp threshold for one active row or column

**Scalar bound.** For \(p,q,t>0\),
\[
 2\sqrt{c_t(p^2)c_t(q^2)}\ \ge\ (1-\alpha q/p)_+.                     \tag{3}
\]
Only \(k=p/q>\alpha\) requires proof. Put \(y=\log k\), \(r=\cosh y\), \(v=\cosh(\log(tpq))\ge1\). The product on the left before the square root equals
\[
 (\alpha v-r)^2+(\alpha^2-1)(r^2-1).
\]
If \(r\le\alpha\) this is minimized at \(v=1\), giving \(2(\alpha r-1)\) after taking twice its square root. The desired comparison is \(\alpha(k+2/k)\ge3\), by arithmetic–geometric mean. If \(r\ge\alpha\) the minimum occurs at \(v=r/\alpha\). Twice its square root is \((k-1/k)/(2\sqrt2)\), and the comparison reduces to \((k-\sqrt2)^2\ge0\). Equality in the active case occurs at \(k=\sqrt2,\ tpq=1\).

**One active column.** Suppose all active positions are in column \(j\). Write \(q_j=\Sigma_{jj}\), let \(I\) be the active row indices, \(Q=\Sigma_{I,I}\), and \(G=\operatorname{diag}(g_i)_{i\in I}\) with \(g_i=1-\alpha h_i/h_j>0\). The columns \(\Sigma^{1/2}e_i\) for \(i\in I\) have Gram matrix \(Q\). Since \(V^*\) preserves the length of \(\Sigma^{1/2}e_j\),
\[
 \sum_{i\in I}g_i|J_{ij}|^2\ \le\ q_j\|G^{1/2}QG^{1/2}\|_{\rm op}
 \ \le\ q_j\|G^{1/2}QG^{1/2}\|_F .                                 \tag{4}
\]
For \(i,k\in I\), apply (3) with \(p=h_j,\ q=\sqrt{h_i h_k}\). The geometric-mean inequality gives
\[
 1-\alpha\sqrt{h_i h_k}/h_j\ \ge\ \sqrt{g_i g_k},\qquad
 4c_t(h_j^2)c_t(h_i h_k)\ge g_i g_k.
\]
The first comparison follows by squaring and using \(h_i+h_k\ge2\sqrt{h_i h_k}\). Therefore the terms of (2) on \((j,j)\) and \(I\times I\) alone are at least
\[
 c_t(h_j^2)q_j^2+\frac{\|G^{1/2}QG^{1/2}\|_F^2}{4c_t(h_j^2)}
 \ \ge\ q_j\|G^{1/2}QG^{1/2}\|_F .
\]
This proves (2) at every \(t\). An active row follows by replacing \(H\) by \(H^{-1}\) and \(J\) by \(J^*\), which preserves \(a,z,x,\sqrt{AB}\). The argument also works for \(J=\Sigma^{1/2}K\Sigma^{1/2}\) with \(K\) a contraction, since (4) only uses a length upper bound.

**Two scaling eigenvalues in any dimension.** For values \(p>q\), the active rectangle, if nonempty, joins the low row group to the high column group, with common weight \(g=1-\alpha q/p\). Let \(Q_L,Q_H\) be the two principal blocks of \(\Sigma\). Factoring the respective column matrices into isometries times \(Q_L^{1/2},Q_H^{1/2}\) writes the rectangle as \(Q_L^{1/2}K_0Q_H^{1/2}\) for a contraction \(K_0\). Its squared Frobenius norm is at most \(\|Q_L\|_F\|Q_H\|_F\), by Cauchy–Schwarz and \(\|K_0 Q_H K_0^*\|_F\le\|Q_H\|_F\). The two diagonal blocks in (2) have cost \(c_t(q^2)\|Q_L\|_F^2+c_t(p^2)\|Q_H\|_F^2\), at least \(g\|Q_L\|_F\|Q_H\|_F\) by (3).

In dimension three, order \(h_1\ge h_2\ge h_3\). If \(\min(h_1/h_2,h_2/h_3)\le\alpha\), the active positions are confined to one row or column. The result is strict for \(\Sigma\succ0\). With zero active entries the cost is positive. With one active entry, the unused diagonal term is positive. With two active entries, \(G^{1/2}QG^{1/2}\succ0\) has rank two, making the second comparison in (4) strict. Thus a counterexample requires **both adjacent ratios greater than \(\alpha\)** for its minimizing unbalanced scaling, and also for its minimizing balanced scaling.

## 3. Commuting data and a quantitative neighborhood

Suppose \([H,\Sigma]=0\) in dimension three. Simultaneously diagonalize them with diagonal \(q_i=\Sigma_{ii}\). In (2), \(|J_{ij}|^2=q_i q_j|V^*_{ij}|^2\). This makes the left side affine in the doubly stochastic matrix \((|V^*_{ij}|^2)\). By the Birkhoff decomposition it suffices to check the six permutations. A three-cycle gives exactly the Round 2 weighted-cycle case, with strict bound for positive weights. The identity and transpositions are direct sums of scalar blocks and possibly one weighted swap. On a weighted swap the scalar test \(I/\sqrt2\) attains \(N\), because the two entries of \(S(T)\) are equal. Combine such tests on disjoint blocks with weights proportional to their separate \(N\) values to obtain \(B_0(T)=N(T)\). Rescale \(H\) so that \(A=B\) in these permutation checks, which verifies the stronger inequality (2). Thus (2) is strict for full-rank commuting data.

For distinct \(h_i\) the following sufficient condition measures a neighborhood explicitly. Put \(Q=\operatorname{diag}(\Sigma_{ii})\) in the \(H\) eigenbasis. Let \(\eta>0\) be the minimum left side of (2) over the six permutations with \(Q\) substituted for \(\Sigma\), and put \(b=\max_{ij}|w_{ij}|\). Then (2) is strict if
\[
 b\,(\|\Sigma\|_F+\|Q\|_F)
 \frac{\sqrt{\lambda_{\max}(\Sigma)}+\sqrt{\lambda_{\max}(Q)}}
      {\sqrt{\lambda_{\min}(\Sigma)}+\sqrt{\lambda_{\min}(Q)}}
 \|\Sigma-Q\|_F <\eta .                                               \tag{5}
\]
Indeed (2)'s scalar cost increases on adding the off-diagonal terms. Put \(J_Q=Q^{1/2}V^*Q^{1/2}\). The change in the weighted overlap is bounded by \(b(\|J\|_F+\|J_Q\|_F)\|J-J_Q\|_F\), by entrywise Cauchy–Schwarz. The first two norms are bounded by \(\|\Sigma\|_F,\|Q\|_F\) using the trace formula for their squares. Expand \(J-J_Q\) by adding and subtracting \(\Sigma^{1/2}V^*Q^{1/2}\). The root difference is bounded by \(\|\Sigma-Q\|_F/(\sqrt{\lambda_{\min}(\Sigma)}+\sqrt{\lambda_{\min}(Q)})\) from the Sylvester equation with coefficients \(\Sigma^{1/2}\) on the left and \(Q^{1/2}\) on the right. These bounds give (5).

**An open family in the two-gap region.** For the unbalanced minimizer the margins are unique and continuous on invertible totals. In fact projection fixes the unique \(D\), then the equality in Round 4 (2) with \(\lambda=0\) gives \(PDP=TDT^*\), whose positive solution is unique by taking a positive square root. This fixes \(E=T^*P^{-1}T\). Compactness of minimizing blocks on bounded sublevels, continuity of the norm \(B_0\), and uniqueness give continuity. Taking determinants gives \(\det P=|\det T|\), hence \(\det H=1\).

Take the positive cycle \(T_{i,i+1}=\sqrt{p_i q_{i+1}}\) (cyclic indices) with \(d=(1,1,6/5)\), \(u_i=d_i^2+d_{i+1}^2-d_{i-1}^2\), \(p_i=u_i/d_i\), \(q_i=2d_i-p_i\). All margins are positive and \(d_i p_i=d_{i+1}q_{i+1}\). Thus the diagonal \(P,E,D\) attain the unbalanced minimum by the weighted trace equality on each edge, with test \(D/\|D\|_F\). The scaling eigenvalues are \(\sqrt{6/5},1,\sqrt{5/6}\), giving both adjacent ratios strictly larger than \(\alpha\). The squared singular values are \(196/625,216/125,216/125\), so \(\sigma_{\min}/\sigma_{\max}<1/2\) and the explicit well-conditioned region of Round 3 does not apply. The polar \(V^2\) has spectrum the third roots of unity, with zero strictly interior to the convex hull. Both spectral properties persist for small perturbations, as does (5), since the scales are simple and the unperturbed margin \(\eta\) is positive. In particular adding a small real \(\varepsilon e_{11}\) preserves the determinant and gives \([T^*T,TT^*]_{23}=ac\varepsilon^2\), where \(a,c\) are the first and third cyclic edge weights. These totals are not unitarily similar to weighted permutations, and they satisfy \(N(T)<LB_0(T)\).

## 4. Exact residual test and an obstruction

For the balanced problem, set \(r_+=\sum_i h_i\Sigma_{ii}\), \(r_-=\sum_i\Sigma_{ii}/h_i\) and replace \(H\) by \(\sqrt{r_-/r_+}\,H\) to impose equal margin traces. Then the actual squared quotient of the Gram data is \(2(a+z)/Y\), where
\[
 Y=(r_-/r_+)A+(r_+/r_-)B+2x.
\]
All such balanced blocks can be realized by at most \(n\) rank-one summands. For example factor with \(X=V\Sigma^{1/2}H_b^{1/2}\), \(Y_0=\Sigma^{1/2}H_b^{-1/2}\), where \(H_b\) is the rescaled \(H\), and use the zero-diagonal basis of \(X^*X-Y_0^*Y_0\) as in Round 4. Consequently, in dimension three and for any \(m\ge3\), a counterexample to \(L\) exists exactly if there are full-rank Gram data with
\[
               32(a+z)^2>9Y^2.                                      \tag{6}
\]
The forward implication uses the rank-three balanced minimizer and the known rank-two bound. The reverse uses the realization. The ordering \(h_1>h_2=1>h_3\) can be imposed in (6), with \(h_1>\alpha\) and \(1/h_3>\alpha\), by (2) and the common scaling invariance of \(Y\). The commuting region and (5) can also be excluded.

This is a rational search criterion. Use an invertible complex factor \(F\), \(\Sigma=F^*F\), and \(J=F^*UF\) with arbitrary unitary \(U\). The polar unitary of \(F\) conjugates \(U\) to the required \(V^*\), with \(\Sigma\) unchanged. Use Gaussian rational \(F\) and a rational Cayley unitary \(U=(I-K)^{-1}(I+K)\) with \(K^*=-K\) Gaussian rational. Rational \(K\) are dense in the skew-Hermitian matrices. A scalar phase avoids eigenvalue \(-1\) before taking the inverse Cayley map and leaves \(z,x\) invariant. Strictness and continuity then give rational data for any violation, with (6) checked by integer arithmetic. For two summands the realization carries over if \(\det(H_b\Sigma H_b-\Sigma)=0\), by the isotropic-plane argument in Round 4. This is a sufficient certificate for a two-summand violation. A proof excluding (6) would settle every \(m\ge2\) by padding.

**Why unitarity matters in the residual test.** If \(V^*\) in the three-dimensional Gram inequality is replaced by a general contraction, take \(\Sigma=\operatorname{diag}(1,4,1)\), \(H=\operatorname{diag}(5/3,1,3/5)\), \(K=e_{21}+e_{32}\). Then \(a+z=26,\ A=B=4306/225,\ x=24/5\). The squared quotient is \(2925/2693>\alpha\) by squaring positive rationals. This is the compression of the Round 3 four-vertex witness and is not a three-dimensional total counterexample. Completing \(K\) to the three-cycle adds \(1\) to \(z\) and \(25/9\) to \(x\), giving \(6075/6011<\alpha\). Discarding nonnegative overlap terms in (2) would miss this completion even for a unitary.

## 5. Referee corrections

- Round 4 §5's citation of Bourin–Lee and Zhang for polar-Hermitian totals gives constant \(1\) for actual tuples. For the stronger \(B_0\) endpoint, if \(V^2\) is scalar then \(O=\operatorname{Ad}_V=O^{-1}\), so \(K=I\) in Round 3 (2)–(3). With \(u=1/2\), \(k_0=1\), those estimates give \(N\le B_0\). The canonical block gives \(B_0\le N\). [Bourin–Lee, Corollary 3.6](https://arxiv.org/html/2602.19607v1) · [Zhang, Theorem 7.12](https://arxiv.org/html/2610.30538v1)
- In the hashed dimension-two proof, L1 uses the adjoint of the polar unitary as trace maximizer under its displayed trace convention. In L4 the off-diagonal is \(\Delta/2\) with the displayed basis. Negate its second vector when \(\Delta<0\) to get \(|\Delta|/2\). In the extremizer, the quantity written \(\alpha-a\) there equals \((b^2-a\gamma)^2/(4b^2\gamma)>0\), since \(r-p=p(1-p)>0\).
- The old *scripts/exact_R.py* remains an invalid replay because the generator coincides with the variable of the CRootOf polynomial. Use *scripts/codex_round4_exact.py*. For \(p\in(2/5,1/2)\) solving \(p^3-3p^2-p+1=0\), reduction modulo that cubic gives \(r=2p-p^2\) and \(y_*=1+p-2p^2\) in L6 and factors its \(f(x)\) as \(-(x-p)^2[x^2+(4p^2-2)x+1-2p-2p^2]\). The bracket is convex and negative at both endpoints, as Round 4 shows. The equivalence to the original scalar bound uses \(y_*<2\). The hashed files retain their historical text.

## Verification and novelty

The exact witness and the example margins were checked with fractions. *scripts/codex_round5_check.py* independently reconstructs the actual matrix moduli by SVD, compares them with (1), and tests 250 one-column, one-row or two-scale cases and 120 commuting cases. It samples 2,400 complex full-rank cases in the remaining two-gap region, half near the rank-two equality chain. The largest sampled squared quotients were \(1.060641502429801\) for the unbalanced scaling and \(1.060641502371611\) with trace balance, below \(\alpha=1.060660171779821\ldots\). These are finite floating-point checks. The Context7 quota was exhausted, so the NumPy 2.5.5 SVD and linear-algebra calls were checked against the official tagged source. The script ran with the specified interpreter, without nice. The local Astra helper failed during app-server initialization with “Operation not permitted”, leaving the new proof without an independent model review. [NumPy 2.5.5 linear algebra source](https://raw.githubusercontent.com/numpy/numpy/v2.5.5/numpy/linalg/_linalg.py)

On 26 November 2026 I checked the original problem, Carptopus's §6 and author index, and searched “arithmetic symmetric modulus” with “Frobenius”, “eigenvalue gap”, “scaling”, “Gram”, “contraction” and “rank three”. Site-restricted searches included arXiv, Zenodo, GitHub including openai/math, Preprints.org, OpenReview, Hexagon Math, ResearchGate and Google Scholar. The author index still describes the rank-two result. The inspected literature contains the rank-two Gram comparison and thus the two-index motivation for (3). It gave no one-row or one-column or two-scale theorem of the scope in §2, or the residual test (6). Several direct or indexed retrievals were incomplete, and this is a limited novelty check. [Carptopus author index](https://github.com/Carptopus/MathExplore-Notes) · [Zenodo manuscript](https://doi.org/10.5281/zenodo.23395582) · [OpenProblemsInNLA docket](https://github.com/ajt60gaibb/OpenProblemsInNLA/tree/main/matrix-inequalities-and-norms/MI-09)

The remaining step is to use the unitary completion in the two-gap region beyond (5). In the balanced rational coordinates it is the constraint \(J\Sigma^{-1}J^*=\Sigma\). Clearing \(\det\Sigma>0\) produces polynomial identities that preserve the constraint missed by the contraction relaxation.
