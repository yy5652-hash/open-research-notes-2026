# Sharp Schatten constants for the arithmetic symmetric modulus, round 2

26 November 2026. **PARTIAL RESULT.** Write \(S(X)=(|X|+|X^*|)/2\), \(|X|=(X^*X)^{1/2}\), \(T=\sum_{j=1}^m A_j\), \(D=\sum_j S(A_j)\). Here \(c_p^{\rm sym}(m,n)\) is the supremum of \(\|S(T)\|_p/\|D\|_p\) over nonzero tuples in \(M_n(\mathbb C)\). All statements below allow every \(m\ge2\).

| Case | Result of this round |
|---|---|
| \(n=2,\ 1<p<\infty\) | Carptopus already gives the exact one-variable maximum. A short independent dual proof below also characterizes all extremal tuples in terms of rank-one factors. Every nonzero summand of an extremizer has rank one. |
| \(n=3,\ p=2\), arbitrary total | \(\displaystyle L=\sqrt{3\sqrt2/4}\ \le c_2^{\rm sym}(m,3)\le ((1+\sqrt2)/2)^{1/4}=U\). The lower endpoint is Carptopus's rank-two construction. The upper proof works in every dimension. |
| \(n=3,\ p=2\), weighted cyclic-shift total | The sharp constant is \(L\), even with arbitrary complex summands. Invertible weighted cycles have quotient strictly below \(L\), with supremum \(L\) already for two summands. Unitarily reducible totals obey the smaller dimension-two bound. |

The unrestricted three-dimensional value remains undetermined in this report. The decimals are \(L=1.02988357195355887791513862760050539005134637207770\ldots\) and \(U=1.04818133615696953318731948919744616785804951137354\ldots\).

## Literature and referee finding

The round-two searches preceded the new bounds. The arXiv API query **abs:"symmetric modulus" OR ti:"symmetric moduli"** returned Zhang's original problem, Bourin–Lee and the follow-up on some matrix-analysis problems. The open-problem docket attributes the two-dimensional operator endpoint to Colbrook. Its 11 September statement about finite \(p\) predates the 15 October Zenodo paper. [Zhang, Problem 1.17 and §8](https://arxiv.org/abs/2603.01046) · [Bourin–Lee](https://arxiv.org/abs/2606.29188) · [OpenProblemsInNLA MI-09](https://github.com/ajt60gaibb/OpenProblemsInNLA/blob/main/matrix-inequalities-and-norms/MI-09/README.md)

The live Zenodo API phrase search **"arithmetic symmetric modulus"** returned record 23395582. DataCite returned its version and concept DOIs. Theorem 1.1 of v0.1-beta states the exact \(n=2\) result for **all** finite interior exponents. Theorem 1.3 proves the sharp \(p=2\) result when \({\rm rank}\,T\le2\) in any \(n\ge3\). Section 7 treats weighted paths with two edges. The paper explicitly leaves arbitrary-rank \(n=3\) open. Its GitHub author index gives the same scope. The local PDF used for review has SHA-256 59f1fcdb230126896d9e118317dc10c3ccf3fc0257c11ae0fb57f37fda5aef17. [Zenodo manuscript](https://doi.org/10.5281/zenodo.23395582) · [Author's GitHub index](https://github.com/Carptopus/MathExplore-Notes)

GitHub and web searches included **"arithmetic symmetric modulus" "Frobenius" arbitrary rank**, **"weighted cyclic shifts" MI-09**, **"symmetric modulus" "weighted shift" Schatten**, the exact title, and site-restricted queries for arXiv, Zenodo, GitHub including openai/math, Preprints.org, OpenReview and Hexagon. OpenAlex listed 11 citing works for the journal DOI. One plausible later hit, Zenodo 24237737, concerns the ordinary one-sided modulus. None of the inspected sources gave the unrestricted three-dimensional value or the weighted three-cycle theorem below. The current openai/math overview had no match for the exact modulus phrases. Google Scholar returned a blocking page. Website indexing is incomplete, and authors' individual homepages were not independently exhausted. No priority claim follows from this search. [Citation index](https://api.openalex.org/works?filter=cites:W7133343672) · [One-sided problem](https://doi.org/10.5281/zenodo.24237737)

**Referee finding.** I found no error affecting Theorem 1.1 or Corollary 1.2. In Proposition 2.1, the equal-column-norm condition follows by making the diagonal of \(X^*X-Y^*Y\) zero. Only the upper argument may split an arbitrary input into more than \(m\) terms. The first branch of (5.1), which contains the finite-\(p\) optimum, is realized by a real block of rank two. This restores sharpness for each prescribed \(m\). In the spectral gate, the denominator in (3.12) is positive since \(L\ge1-h^2\) and \(x<1\); the quadratic-to-linear switch in (4.7) factors as printed. The statement after the second-branch direct sum in §5 has a factor-of-two ambiguity: \(4\sqrt r/(1+u)\) is the trace of \(D\); the displayed block has trace \(2\,{\rm tr}\,D\). Formula (5.1) uses the correct quantity. The exceptional singular \(D\) case can be closed directly: each summand and its adjoint are supported on \({\rm ran}\,D\), hence in dimension two the quotient is at most one.

At \(p=2\), the fixed-gap squared quotient obtained below is exactly (1.5) before maximizing. It coincides with the function in the local PROOF.md. In its L4 one must order the two basis vectors, or change the sign of the traceless basis element, to display \(|\Delta|/2\) rather than \(\Delta/2\). The eigenvalue bound is invariant under this choice. The negative decimal used in L6 can be dispensed with by differentiating the one-variable quotient, as in Corollary 1.2. The independent argument below bypasses the spectral gate, including all branch transitions. This review concerns the finite-\(p\) two-dimensional claim; later \(p=3\) strata were outside its scope.

## 1. Dimension two by weighted trace duality

For \(W\ge0\) and \(X\) in any dimension,
\[
 {\rm tr}\,WS(X)\ \ge\ \|W^{1/2}XW^{1/2}\|_1.
\]
Indeed, split an SVD into \(xy^*\) with \(\|x\|=\|y\|\). Its contribution on the left is the arithmetic mean of \(x^*Wx\) and \(y^*Wy\); the right side for this term is their geometric mean. Sum and apply the trace-norm triangle inequality. Thus, for \(q=p/(p-1)\) and \(\|W\|_q=1\),
\[
 \|D\|_p\ge {\rm tr}\,WD\ge \|W^{1/2}TW^{1/2}\|_1. \tag{1}
\]

First take \(\|T\|_1=1\). In a descending eigenbasis of \(S(T)\) its diagonal is \(((1+r)/2,(1-r)/2)\). The two-dimensional square-root identity gives \(2S(T)=T^*T+TT^*+2|\det T|I\), hence \(r=|T_{11}|^2-|T_{22}|^2\). For \(W={\rm diag}(u,v)\), \(u,v\ge0\), the identity \(\|M\|_1^2=\|M\|_F^2+2|\det M|\) gives the **exact remainder**
\[
 \|W^{1/2}TW^{1/2}\|_1^2
 =ru^2+(1-r)uv+|T_{22}|^2(u-v)^2. \tag{2}
\]
This extends the two-dimensional compression in the local proof to every finite \(p>1\).

For the next formulas take \(\|T\|_1=2\), so the square root of the first two terms of (2) is multiplied by two. At \(0<r<1\) put \(a=\sqrt r,\ b=\sqrt{1-r}\), and
\[
 T_r=\begin{pmatrix}2a&b\\-b&0\end{pmatrix},\qquad
 D_r(t)={\rm diag}(t^{-1}+rt,(1-r)t),\qquad t>0. \tag{3}
\]
Here \(S(T_r)={\rm diag}(1+r,1-r)\). Every pair in (3) is attainable by two real rank-one terms. Indeed put \(e=e_1,\ b_\pm=(a,\pm b)^t\), \(X=[e/\sqrt t,\sqrt t\,b_-]\), \(Y=[\sqrt t\,b_+,e/\sqrt t]\). Then \(XY^t=T_r\) and \((XX^t+YY^t)/2=D_r(t)\). Multiplying \(X,Y\) on the right by the same normalized two-by-two Hadamard matrix makes corresponding columns equal in norm (their original cross inner products both equal \(a\)). Their two outer products suffice.

Write \(d=t^{-1}+rt,\ e'=(1-r)t\). The function \(d^p+(e')^p\) is strictly convex, tends to infinity at both ends, and has a unique minimizer \(t_0\). Its derivative is negative at 1 and positive at \(1/\sqrt r\). At \(t_0\) take \(W={\rm diag}(u,v)\) proportional to \({\rm diag}(d^{p-1},(e')^{p-1})\), normalized in Schatten \(q\). It norms \(D_r(t_0)\). Differentiating gives
\[
 t_0^2=\frac{u}{ru+(1-r)v},\qquad
 {\rm tr}\,W D_r(t_0)=\min_{t>0}\big\{u/t+[ru+(1-r)v]t\big\}
 =2\sqrt{ru^2+(1-r)uv}.
\]
Thus (1)–(2) bound the denominator of *every* tuple with this gap below by \(\|D_r(t_0)\|_p\). Equation (3) attains the bound. Also \(t_0>1\) implies \(u>v\), and testing \(t=1\) shows that the sharp quotient at each interior \(r\) exceeds one. At \(r=0\) use scalar \(W\) in (1), and at \(r=1\) use the top eigenprojection in (2); both endpoint quotients are at most one. Zero total is harmless.

Put \(y=e'/d\) at \(t_0\). The stationarity equation gives \(2ry=(1-r)(1-y^p)\), hence \(r=(1-y^p)/(1+2y-y^p)\), a bijection between the two open unit intervals with reversed orientation. Substitution gives the claimed exact value
\[
 c_p^{\rm sym}(m,2)=
 \max_{0\le y\le1}\frac{\big[(1+y-y^p)^p+y^p\big]^{1/p}
                    (1+y^p)^{1/2-1/p}}{\sqrt{1+2y-y^p}}. \tag{4}
\]
For \(p=2\), direct minimization gives \(t_0^4=1/(r^2+(1-r)^2)\); the squared quotient is \((1+r^2)/(r+\sqrt{r^2+(1-r)^2})\). The derivative has the sign of \((2r^3-3r^2+1)-(1-r^2)\sqrt{r^2+(1-r)^2}\). Both terms being compared are positive in the interior, and the difference of their squares factors as \(2r(r-1)^2(r^3-3r^2-r+1)\). The cubic decreases from one to minus two, proving the unique interior maximum and yielding \(1.0178984906691398705130915736170631972054588907587\ldots\) for the norm quotient.

### Rigidity of all extremizers

Fix any maximizing gap. Equality in (2), since \(u>v\), forces \(T_{22}=0\). In the normalization (3), make \(T_{11}=2\sqrt r\) positive by a scalar phase. The off-diagonal entry of \(T^*T+TT^*\) then forces \(T_{21}=-\overline{T_{12}}\). The trace-norm identity fixes \(|T_{12}|=\sqrt{1-r}\). A diagonal unitary makes \(T=T_r\). Equality in Schatten Hölder also forces \(D=D_r(t_0)\) in this basis.

There is a complete description at the level of summands. Let \(Z\) be the unitary polar factor of \(W^{1/2}T_rW^{1/2}\), and put
\[
 F=W^{-1/2}ZW^{1/2},\qquad
 R=F^{-1}T_r=W^{-1/2}|W^{1/2}T_rW^{1/2}|W^{-1/2}>0.
\]
Up to the common normalizations above, every extremal tuple consists of \(A_j=F y_j y_j^*\), where
\[
 \sum_j y_jy_j^*=R,\qquad \|Fy_j\|=\|y_j\|\quad\text{for every }j. \tag{5}
\]
To see necessity, refine each summand by its SVD. Equality in the arithmetic–geometric mean and in the common polar supporting functional for (1) gives \(W^{1/2}x=ZW^{1/2}y\) for each balanced singular pair, including its phase. If one original summand had rank two, its two normalized right singular vectors would be an orthonormal basis that \(F\) maps to an orthonormal basis. This would make \(F\) unitary and \(Z\) commuting with \(W\). But \(W^{1/2}T_rW^{1/2}\) has the form \(\left(\begin{smallmatrix}A&B\\-B&0\end{smallmatrix}\right)\) with \(A,B>0\), whose polar factor is \(\left(\begin{smallmatrix}A&2B\\-2B&A\end{smallmatrix}\right)/\sqrt{A^2+4B^2}\). It cannot commute with the distinct diagonal entries of \(W\). Thus each nonzero original summand has rank one. Conversely (5) gives total \(T_r\) and \(D=(FRF^*+R)/2\), independent of the particular balanced decomposition. The pair constructed in (3) has this same denominator and attains (4).

## 2. A uniform Frobenius upper bound

This proof requires neither a rank hypothesis nor trace balancing. Take a unitary polar extension \(T=UA\) with \(A=|T|\). Put \(P=\sum_j |A_j^*|\), \(E=\sum_j |A_j|\), \(C=U^*PU\). Summing the positive singular-pair blocks and conjugating gives \(\left(\begin{smallmatrix}C&A\\ A&E\end{smallmatrix}\right)\ge0\). Thus \(A=C^{1/2}JE^{1/2}\) for a contraction \(J\). For singular blocks this follows by adding \(\epsilon I\) to both diagonals, applying the Schur complement and taking a convergent subsequence of contractions.

Write \(O(B)=UBU^*\), \(O^{-1}(B)=U^*BU\), with the real Hilbert–Schmidt inner product on Hermitian matrices. Set
\[
 a={\rm tr}\,A^2,\quad z=\langle A,OA\rangle,\quad
 x=\langle C,O^{-1}E\rangle={\rm tr}\,PE,\quad y=\langle C,OE\rangle.
\]
Then \(a\le\langle C,E\rangle\), \(z\le\sqrt{xy}\). Indeed, let \(B_\pm=E^{1/2}U^{\pm1}C^{1/2}\). Cyclicity gives \(z={\rm tr}(JB_+JB_-)\). Frobenius Cauchy–Schwarz and contractivity bound it by \(\|B_+\|_F\|B_-\|_F=\sqrt{xy}\). Replacing \(U\) by \(I\) in this last calculation gives the assertion for \(a\).

Take \(t=\sqrt{1+\sqrt2}\), \(u=1/(2t)\), and \(k=(t+t^{-1})/2\), so \(k^2=1+2u^2=(1+\sqrt2)/2\). Weighted arithmetic–geometric mean yields
\[
 a+z-kx
 \le \langle C,E+u(OE-O^{-1}E)\rangle
 \le k\|C\|_F\|E\|_F. \tag{6}
\]
For the last step, \(E\) is orthogonal to \(OE-O^{-1}E\), since \(O\) and \(O^{-1}\) are adjoint. The squared norm of their difference on \(E\) is at most \(2\|E\|_F^2\), since the two conjugates are positive and have nonnegative inner product. This explains the choice of \(k\).

Finally \(\|S(T)\|_F^2=(a+z)/2\) and
\[
 \|D\|_F^2=(\|C\|_F^2+\|E\|_F^2+2x)/4
 \ge(\|C\|_F\|E\|_F+x)/2 .
\]
Equation (6) proves \(c_2^{\rm sym}(m,n)\le\sqrt k=((1+\sqrt2)/2)^{1/4}\). This improves Zhang's stated \(\sqrt2\) upper bound at \(p=2\). The two trace Cauchy–Schwarz inequalities and the last estimate in (6) leave slack; no assertion of sharpness of this global upper bound is made.

## 3. The sharp three-dimensional cyclic-shift stratum

Assume the **total** is a weighted cyclic shift in some orthonormal basis, with absolute edge weights \(a_{12},a_{23},a_{31}\ge0\); arbitrary complex phases are allowed. No structural assumption is placed on the summands. Put \(s_i=\frac12\sum_{j\ne i}a_{ij}\) using unordered edge labels, and \(N=\|s\|_2\). The left and right moduli of \(T\) are diagonal, so \(\|S(T)\|_F=N\). Testing (1) with arbitrary diagonal \(W\) gives
\[
 \|D\|_F\ge B(a)=\max_{w\ge0,\ \sum w_i^2\le1}
                 \sum_{i<j}a_{ij}\sqrt{w_iw_j}. \tag{7}
\]
Indeed the weighted total is again a shift, with singular values \(a_{ij}\sqrt{w_iw_j}\). We compute the global maximum of \(N/B\), then check sharpness for actual decompositions.

**Interior stationary weights.** By homogeneity normalize \(\sum a_{ij}=1\). The objective in (7) is concave in \(w\), positive at its maximizing point and homogeneous of degree one. Two distinct maximizers on the sphere would have a midpoint of norm less than one with at least the same value, contradicting optimality by rescaling. For positive weights the unique maximizer has all \(w_i>0\): turning on a missing coordinate by \(\epsilon\) gains order \(\sqrt\epsilon\) from an incident edge while normalization costs order \(\epsilon^2\).

The function \(B\) is differentiable at a positive weight vector, with partial derivatives \(\sqrt{w_iw_j}\). For example, bound its difference quotient between the slopes at the old and new maximizing points; compactness and uniqueness give convergence of those points. At any interior maximum of \(N/B\), the log-derivatives in the three weight coordinates agree with zero after using degree-zero homogeneity to eliminate the simplex multiplier. Thus
\[
 \sqrt{w_iw_j}\ \propto\ s_i+s_j.
\]
The multiplier equation in (7), multiplied by \(w_i\), also gives \(w_i^2\propto\sum_{j\ne i}a_{ij}(s_i+s_j)\). All proportionality factors here are independent of the edge or vertex. As \(\sum_i s_i=1\), we have \(a_{ij}=s_i+s_j-s_k\). Consequently
\[
 \sum_{j\ne i}a_{ij}(s_i+s_j)
  =2s_i^2+s_i(s_j+s_k)+(s_j-s_k)^2
  =1-4q+3s_i-2s_i^2,\quad q=\sum_{i<j}s_is_j .
\]
Also \(w_i\propto (s_i+s_j)(s_i+s_k)/(s_j+s_k)\). Eliminating \(w_i\) shows that \(G(x)=(1-4q+3x-2x^2)(1-x)^4\) takes the same value at all three \(s_i\). On \([0,1/2]\) its derivative is
\[
 G'(x)=(1-x)^3(12x^2-19x+16q-1).
\]
The quadratic factor is strictly decreasing on this interval. Rolle's theorem therefore excludes three distinct \(s_i\). Two edge weights coincide at any interior maximum.

**Two equal edges.** Scale the weights to \((1,1,b)\). Symmetry and uniqueness in (7) give equal \(w\)'s at the two ends of the \(b\)-edge. Writing the other coordinate as \(t^2\) times either of those yields
\[
 B=\max_{t\ge0}\frac{2t+b}{\sqrt{2+t^4}},\qquad
 t^4+bt^3=2
\]
at its unique maximum. Substituting \(b=2/t^3-t\), \(0<t\le2^{1/4}\), gives
\[
 H(t)=\frac{N^2}{B^2}
 =\frac{t^8-2t^7+3t^6-4t^4+4t^3+4}{2(t^4+2)},\qquad
 H'(t)=\frac{t^2(t-1)(t^4+6)(2t^4-t^3+2t^2+2t-2)}{(t^4+2)^2}.
\]
The last quartic has positive derivative \(t(8t^2-3t+4)+2\) for \(t\ge0\). Its root lies between \(l=607/1000\) and \(h=608/1000\) by direct substitution. On that interval
\[
 H(t)\le\frac{h^8-2l^7+3h^6-4l^4+4h^3+4}{2(l^4+2)}
 <21/20<3\sqrt2/4 .
\]
These comparisons are exact rational operations after squaring the last positive inequality. The other critical value \(H(1)=1\) and the limiting value \(H(0)=1\) leave \(H(2^{1/4})=3\sqrt2/4\) as the only maximizing endpoint of this family.

**Boundary.** For two incident edges of weights \(a,b\), fix the middle \(w\). Hölder with exponents \(4/3,4\) on the endpoints, then \(w^2(1-w^2)\le1/4\), gives \(B=2^{-1/2}(a^{4/3}+b^{4/3})^{3/4}\), with equality in both steps achievable. The squared quotient is
\[
 \frac{a^2+ab+b^2}{(a^{4/3}+b^{4/3})^{3/2}}.
\]
For \(v=(b/a)^{1/3}\), its derivative in \(v\) is \(-3v^2(v-1)^3(v+1)/(1+v^4)^{5/2}\). The maximum is \(3\sqrt2/4\) at \(a=b>0\); a single edge gives one. This also recovers the \(p=2\) two-edge calculation in Carptopus §7. Continuity on the compact simplex and the interior calculation now prove \(N/B<L\) for **all three edges positive** and \(N/B\le L\) on its closure.

**Two-summand sharpness, including the invertible limit.** Put \(\alpha=2^{1/8}\), \(\beta=\alpha^{-1}\) and
\[
 A_\pm=\tfrac12(\alpha e_1\pm\beta e_2)(\beta e_2\pm\alpha e_3)^* .
\]
The total is \(e_1e_2^*+e_2e_3^*\), \(S(T)={\rm diag}(1/2,1,1/2)\), and \(D={\rm diag}(\alpha^2/2,\beta^2,\alpha^2/2)\). This is the rank-two witness of Carptopus in explicit balanced columns. Add \(\epsilon e_3e_1^*\) to \(A_+\) itself. Its left and right singular directions are respectively orthogonal to those of \(A_+\), so both moduli add on this summand. With \(d=\alpha^2\), the squared quotient becomes
\[
 \frac{(1+\epsilon)^2+2}{(d+\epsilon)^2+2/d^2}\longrightarrow
 \frac{3\sqrt2}{4}.
\]
For every \(\epsilon>0\) the determinant of the total is \(\epsilon\). This proves sharpness as a supremum over invertible weighted shifts for every prescribed \(m\ge2\), by padding with zeros. The equal-edge path attains equality if singular totals are included.

**Reducible totals.** If \(T=T_2\oplus z\) after unitary conjugation, (1) permits independent positive tests on the two blocks, even if all summands mix the blocks. The norm-one two-dimensional test from §1 certifies a sandwiched trace norm at least \(\|S(T_2)\|_F/c_2^{\rm sym}(m,2)\); the scalar test certifies \(|z|\). Taking nonnegative multiples of the tests with squared coefficients summing to one gives a lower bound on \(\|D\|_F\) equal to the Euclidean norm of those two certificates. Hence the dimension-two bound applies, sharply by embedding. In dimension three a monomial matrix with any other permutation has a reducing block of size at most two, so the cyclic result also gives the sharp bound for all monomial totals.

## Checks and remaining question

The companion verifier uses exact fractions for the quartic-root and rational comparisons and mpmath 1.3.0 at 100 decimal digits for independent matrix checks. SVD reconstructs the moduli directly. Checks covered 12 complex two-dimensional dual identities, four interior \(p,r\) pairs including transport (5), the trace and norm steps of (6) on 18 complex tuples, 40 weighted cycles, and the two-summand family at \(\epsilon=0,1/100,10^{-55}\). The symbolic proofs above supply the bounds outside those checks. [mpmath matrix conventions](https://mpmath.org/doc/1.3.0/matrices.html)

A separate, small seeded double-precision search used \(T=XY^*,\ 2D=XX^*+YY^*\), with three-column factors normalized to equal Frobenius norm. Carptopus Proposition 2.1 realizes such a point by at most three rank-one terms. In eight real and four complex starts the best ratios were respectively 1.0298835710 and 1.0298835557; the smallest-to-largest singular-value ratios there were approximately \(9.1\,10^{-12}\) and \(1.5\,10^{-7}\). The optimizer tended toward the rank-two boundary. These runs neither exclude an invertible counterexample to \(c_2=L\) nor certify a particular fixed-two-summand decomposition. The search used NumPy 2.5.5 and SciPy 1.18.1. [NumPy SVD source](https://github.com/numpy/numpy/blob/v2.5.5/numpy/linalg/_linalg.py) · [SciPy optimizer](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_minimize.py)

Reproduce with the project interpreter and run scripts/codex_round2_verify.py and scripts/codex_round2_search.py. Both took under one second in the recorded local runs. GPT-6.2 Astra independently attacked the two-dimensional certificate, the all-summand rigidity and the three-cycle argument; it checked the polar trace step used in (6). The command-line reviewer could not initialize its app server, so the mathematical queries were issued to the configured local model endpoint. This was a model review. No formal proof assistant was run.

**Next question.** Can (6) be strengthened to \(a+z\le(3\sqrt2/4)(x+\|C\|_F\|E\|_F)\) for full-rank three-dimensional polar data with the positive block constraint? This suffices for the lower endpoint. The cyclic proof uses a diagonal test whose weighted trace norm is a sum of edge weights. For a general nonmonomial total that reduction is unavailable. The outstanding case consists of invertible, unitarily irreducible totals outside the weighted-cycle class.
