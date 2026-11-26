# Frobenius triangle constant for the arithmetic symmetric modulus, round 3

26 November 2026. **PARTIAL RESULT** for the requested unrestricted constant. For every \(m\ge2\),
\[
 \sqrt{3\sqrt2/4}=L\ \le c_2^{\rm sym}(m,3)\ \le
 \sqrt{2(\sqrt7-1)/3}=1.04745765580749\ldots .
\]
The lower endpoint holds in an entire neighborhood of the singular totals, including invertible nonmonomial perturbations. There is no three-dimensional counterexample in this report. In dimension four an explicit pair of rational matrices gives a squared quotient of \(2925/2693>L^2\). The sharp constant for **all four-dimensional monomial totals**, with arbitrary summands, is \(1.0421883284925635691\ldots\), given algebraically in §4. A six-dimensional example exceeds this last value. In every dimension the constant is strictly less than \(419/400=1.0475\).

## Sources and notation

Zhang's Problem 1.17 asks for the supremum of \(N(T)/\|D\|_F\), where \(T=\sum_j A_j\), \(S(X)=(|X|+|X^*|)/2\), \(|X|=(X^*X)^{1/2}\), \(N(T)=\|S(T)\|_F\), and \(D=\sum_j S(A_j)\). All matrices may be complex. I checked the source TeX and Carptopus's manuscript, Theorem 1.3 and §6. The latter proves the bound \(L\) when the total has rank at most two in any dimension. [Zhang](https://arxiv.org/abs/2603.01046) · [Carptopus](https://doi.org/10.5281/zenodo.23395582) · [Author's repository](https://github.com/Carptopus/MathExplore-Notes/tree/main/research/arithmetic-symmetric-modulus-low-rank-phase-diagram)

The literature check preceded the new search. The arXiv API phrase query `"symmetric modulus"` returned six papers. The Zenodo API phrase query `"arithmetic symmetric modulus"` returned record 23395582. OpenAlex returned eleven works citing the journal article. Web queries combined the modulus name with `Frobenius`, `arbitrary rank`, `dimension three` and `weighted paths`, including site restrictions for arXiv, Zenodo, GitHub, OpenReview, Preprints.org, ResearchGate and Hexagon. The author's index still states the rank restriction. These searches located no unrestricted solution. The checked citation lists and search indexes have limited coverage. [Citation index](https://api.openalex.org/works?filter=cites:W7133343672) · [Open-problem docket](https://github.com/ajt60gaibb/OpenProblemsInNLA/tree/main/matrix-inequalities-and-norms/MI-09)

## 1. A norm that certifies bounds for every decomposition

Define
\[
 B(T)=\max_{W\succeq0,\ \|W\|_F\le1}\|W^{1/2}TW^{1/2}\|_1
 =\min_{\left(\begin{smallmatrix}P&T\\T^*&E\end{smallmatrix}\right)\succeq0}
     \|(P+E)/2\|_F.                                                   \tag{1}
\]
In particular \(B(T)\le\|D\|_F\) since the blocks for the singular pairs of the summands add. The left side is continuous and is a norm, since the scalar test sees every nonzero matrix.

Here is a proof of the equality in (1). For a fixed positive definite \(W\), congruence on both blocks reduces minimization of \({\rm tr}\,W(P+E)/2\) to the trace formula for the nuclear norm. Indeed each column factorization of a positive block gives pairs \(x_i,y_i\) with \(\sum x_i y_i^*=W^{1/2}TW^{1/2}\), so \(\sum(\|x_i\|^2+\|y_i\|^2)/2\) bounds its nuclear norm below and an SVD attains the minimum. The same infimum identity for singular \(W\) follows by bounding from above with \(W+\epsilon I\) and taking a limit. A minimizer \(D_*=(P+E)/2\) on the right of (1) exists by boundedness of the positive blocks on any norm sublevel. For \(T\ne0\), projection of zero onto this convex set gives \({\rm tr}(D_* D')\ge\|D_*\|_F^2\) for every feasible \(D'\). Testing with \(W=D_*/\|D_*\|_F\) proves the reverse inequality.

## 2. A full-rank neighborhood in dimension three

**Theorem.** There is a \(\delta>0\) such that every nonzero \(3\times3\) total with \(\sigma_3(T)\le\delta\|T\|_F\) satisfies \(N(T)\le L B(T)\), strictly if invertible. The proof gives no explicit value for \(\delta\).

**Rank-two equality cases.** Carptopus §6 estimates all positive blocks in (1), so its proof gives \(N(R)\le L B(R)\) on the rank-two set. We detail the needed equality information. Write \(R=V\Sigma Z^*\) with two-column isometries and \(K=V^*Z\). In Lemma 6.1 set \(H=\Sigma^{-1/2}C\Sigma^{-1/2}\), \(J=\Sigma^{1/2}K\Sigma^{1/2}\), and scale the eigenvalues of \(H\) to \(\sqrt\kappa,1/\sqrt\kappa\). In this basis write \(q,s\) for the two diagonal entries of \(\Sigma\), \(H_0=|\Sigma_{12}|^2/(qs)\), and \(U_0=q/s+s/q\). The branch \(\kappa\le L^2\) is strict since \({\rm tr}\Sigma^2>0\), \(\sqrt{AB}\ge{\rm tr}\Sigma^2\) in the source notation, and \(L^2>1\). In the other branch (6.20) forces \(H_0=0\). In (6.21) the numerator factors as \((\kappa-\sqrt2)^2(\kappa+2\sqrt2)\). In (6.22) the expression multiplied by \(\kappa^2\) factors as \((\kappa-\sqrt2)^2(\kappa^2+2\sqrt2\kappa-4)\), positive for \(\kappa>\sqrt2\). Thus equality requires \(\kappa=\sqrt2\) and the minimizing quadratic has its unique vertex at \(U_0=2\). Hence \(\Sigma=qI\). In (6.14) only the coefficient of \(|J_{21}|^2\) is negative, all other coefficients are strictly positive. Equality in (6.16) forces \(|K_{21}|=1\) and every other entry zero. The two singular frames therefore form an orthonormal three-vertex chain. The edge phases can be removed by diagonal unitary conjugation. Up to scale and unitary conjugation, the only rank-two equality total is
\[
 J_0=e_{12}+e_{23}.
\]
Here and below \(e_{ij}=e_i e_j^*\). Rank one gives \(B(R)=N(R)\). For \(R=\sigma uv^*\) with unit \(u,v\), the test \(W=S(R)/N(R)\) works since \(u^*Wu=v^*Wv\).

**Transverse estimate.** For \(d=2^{1/4}\), the two balanced summands from round two give the feasible denominator \(D_0={\rm diag}(d/2,1/d,d/2)\). Direct substitution gives
\[
 B(J_0)=2^{1/4},\qquad W_0={\rm diag}(1/2,1/\sqrt2,1/2).
\]
The diagonal test attains the value, and any maximizing test must attain equality in \({\rm tr}\,WD_0\le\|D_0\|_F\). Thus \(W_0\) is unique.

For invertible \(T\to J_0\), truncate its SVD as \(T=R+suv^*\), \(s=\sigma_3(T)>0\). The null lines of \(R^*,R\) converge to \(\mathbb C e_3,\mathbb C e_1\). Any maximizing test \(W_R\) for \(B(R)\) converges to \(W_0\) by compactness and uniqueness. With \(F=W_R^{1/2}\) put \(M=FRF\) and \(G=Fuv^*F\). The one-sided nuclear-norm derivative is
\[
 d_R=\Re {\rm tr}\,V_M^*G+\|P_{\ker M^*}G P_{\ker M}\|_1,
\]
where \(V_M\) is the partial polar factor. This follows by maximizing the linear functional of \(G\) over contractions supporting the nuclear norm at \(M\). In singular-vector bases those contractions equal the identity on the positive singular block and have an arbitrary contraction on the null block. Compactness of the maximizers justifies the directional derivative, or the same formula directly gives a supporting contraction. The two nonzero singular values stay separated from zero, so the partial polar factors and null projections converge. At the limit \(M=2^{-3/4}J_0\); \(G\) has limiting form \(e^{i\theta}e_{31}/2\). The first term vanishes and the second is \(1/2\) for every phase. Thus \(B(T)\ge B(R)+sd_R\), with \(d_R\to1/2\).

Set \(G_0=(uu^*+vv^*)/2\). The SVD gives \(S(T)=S(R)+sG_0\) exactly. In the upper bound for \(N(T)^2-L^2B(T)^2\) the constant term is nonpositive, the coefficient of \(s\) tends to
\[
 2\langle S(J_0),(e_{33}+e_{11})/2\rangle-2L^2 B(J_0)/2
 =1-L^2 2^{1/4}<0,
\]
and the quadratic coefficient stays bounded. This proves strictness in a neighborhood of the orbit for invertible totals. Finally, normalize \(\|T\|_F=1\). Any sequence of invertible totals with \(\sigma_3\to0\) and \(N(T)\ge L B(T)\) would have a subsequence tending to a singular equality case, excluded by the preceding argument and homogeneity.

The opposite end of the conditioning range is also explicit. Set \(\rho=\sigma_3/\sigma_1\), \(b=\sqrt{(L^2-1)/2}\). The scalar test \(W=I/\sqrt3\) and \(N(T)\le\|T\|_F\) imply
\[
 N(T)^2/B(T)^2\le 3(1+2\rho^2)/(1+2\rho)^2
 =1+2[(1-\rho)/(1+2\rho)]^2 .
\]
Indeed \((1+x^2+\rho^2)/(1+x+\rho)^2\) has its maximum over \([\rho,1]\) at an endpoint (differentiate once). Comparing the endpoints favors \(x=\rho\), since the numerator of their difference has sign \((1-\rho)^3(1+\rho)\). Therefore \(\rho\ge(1-b)/(1+2b)\) suffices for \(L\). These two conditioning regions have not been shown to meet.

## 3. Improved upper bounds, including unrestricted dimension three

Take a unitary polar extension \(T=VA\), \(A=|T|\), and write \(O(X)=VXV^*\), acting unitarily on Hilbert–Schmidt space. For a positive block from (1), put \(C=V^*PV\), so \(\left(\begin{smallmatrix} C&A\\A&E\end{smallmatrix}\right)\succeq0\). Use
\[
 a={\rm tr}\,A^2,\quad z=\langle A,OA\rangle,\quad
 x=\langle C,O^{-1}E\rangle,\quad y=\langle C,OE\rangle .
\]
All four numbers are nonnegative. The block implies \(A=C^{1/2}J E^{1/2}\) for a contraction \(J\) (regularize the diagonals if singular). Cyclicity gives \(z={\rm tr}(JB_+JB_-)\) with \(B_\pm=E^{1/2}V^{\pm1}C^{1/2}\). Frobenius Cauchy–Schwarz gives \(z\le\sqrt{xy}\); putting \(V=I\) in the calculation gives \(a\le\langle C,E\rangle\). For every \(u>0\), with \(k_0=u+1/(4u)\) and \(K=I+u(O-O^{-1})\), it follows that
\[
 a+z\le k_0 x+\langle C,KE\rangle .                                 \tag{2}
\]
Here \(N(T)^2=(a+z)/2\) and \(\|(P+E)/2\|_F^2\ge(\|C\|_F\|E\|_F+x)/2\).

The normal operator \(K\) has an invertible modulus \(M=|K|\). By its polar decomposition and commutation of its factors,
\[
 |\langle C,KE\rangle|\le\langle C,MC\rangle^{1/2}
                              \langle E,ME\rangle^{1/2}.               \tag{3}
\]
To bound its quadratic form on **positive matrices**, take \(F\succeq0\), \(\|F\|_F=1\), in an eigenbasis of \(V\), with eigenangles \(\theta_i\). Set \(p_{ij}=|F_{ij}|^2\) and \(X_{ij}=4\sin^2(\theta_i-\theta_j)\). Then
\[
 \langle F,MF\rangle=\mathbb E_p\sqrt{1+u^2X},\qquad
 \mathbb E_p X=2-2\langle F,O^2F\rangle\le2.
\]
The last inner product is nonnegative by positivity. Moreover \(p(X=0)\ge\sum_i F_{ii}^2\ge({\rm tr}F)^2/n\ge1/n\). Remove mass \(1/n\) at zero and apply concavity to the rest. Thus
\[
 \langle F,MF\rangle\le g_n(u)=1/n+(1-1/n)\sqrt{1+2u^2/(1-1/n)}.
\]
Equations (2)–(3) give \(c_2^{\rm sym}(m,n)^2\le\max(k_0,g_n(u))\). For \(n=3\), set \(u=(\sqrt7-2)/2\). Both arguments equal \(2(\sqrt7-1)/3\). This proves the stated three-dimensional upper bound.

There is also a uniform improvement on round two. Let \(H=(O^2+O^{-2})/2\), \(d=1+2u^2\) and \(v=2u^2/d<1\). Then \(M=\sqrt d(I-vH)^{1/2}\). In the norm-convergent binomial expansion of \((1-z)^{1/2}\), all nonconstant coefficients are negative. For every \(j\), \(\langle F,H^jF\rangle\ge0\), since it is an average of inner products of two positive matrices. At \(j=2\) the identity operator has weight \(1/2\), giving
\[
 \langle F,MF\rangle\le \sqrt d(1-v^2/16).
\]
For the rational \(u=32283/100000\), both this bound and \(k_0\) are strictly below \((419/400)^2\) by squaring positive rationals. Retaining the identity coefficients in *every* even power gives the sharper rigorous bound \(\langle F,MF\rangle\le g(u)\), where
\[
 g(u)=\frac1{2\pi}\int_0^{2\pi}\sqrt{1+4u^2\sin^2 t}\,dt .
\]
Indeed the integral is the constant Fourier coefficient of the same square root, and omitted conjugation terms only decrease the quadratic form. Hence \(\inf_{u>0}\sqrt{\max(k_0,g(u))}\) is an upper bound in all dimensions (approximately \(1.04748814843880\)). On \((0,1/2)\) the decreasing \(k_0\) and increasing \(g\) cross exactly once; for larger \(u\) the integral only increases. The decimal evaluates this bound; the exact rational inequality above is enough for \(c<1.0475\).

Two other three-dimensional exclusions can be checked directly.

* If either \([E,|T|]=0\) or \([P,|T^*|]=0\) for the tuple's margins, the quotient is at most \(L\). For invertible \(T\) in the first case replace \(C\) by \(AE^{-1}A\) using the Schur complement, which can only lower the norm of the positive denominator. Now \(C,E,A\) are diagonal in one basis. Both squared norms are affine in the doubly stochastic matrix \((|V_{ij}|^2)\). At each permutation matrix the numerator is that of a monomial total with singular values given by \(A\); the diagonal denominator bounds every weighted trace test for that total by edgewise arithmetic–geometric mean. The round-two monomial proof gives the desired *linear* inequality at every vertex, so it holds on their convex hull. The second case follows by taking adjoints. Singular totals were covered in §2.
* If \([|T|,|T^*|]=0\) then the quotient is at most \(L\), without a hypothesis on the tuple's margins. With simple singular spectrum the total is monomial in a common eigenbasis. In the full-rank repeated case write the singular values as \(s,s,t\). If \(s=t\), the scalar test suffices. Otherwise the exceptional right and left singular lines coincide or are orthogonal, since their projections commute. Coincidence gives a normal total. In the orthogonal case choose a weight \(W\) with entries \(u,u\) on the two exceptional lines and \(v\) on their common orthogonal complement, \(2u^2+v^2=1\). The sandwiched total has a scalar singular block of norm \(tu\), and a two-dimensional block with determinant modulus \(s^2uv\) and hence trace norm at least \(2s\sqrt{uv}\). Meanwhile \(N(T)^2=s^2+(s+t)^2/2\). Maximizing the resulting test is exactly the round-two estimate for a weighted three-cycle with edges \((s,s,t)\).

## 4. Four dimensions: a rational counterexample and the exact monomial constant

Let \(x_\pm=5e_1\pm3e_3\) and \(y_\pm=3e_2\pm5e_4\), and take the rational pair
\[
 A_+=x_+y_+^*/30+4e_{23},\qquad A_-=x_-y_-^*/30.
\]
The central edge is orthogonal on both sides to its rank-one partner. The right and left moduli of \(xy^*/30\) are \(yy^*/30\) and \(xx^*/30\), since the two vectors have equal norm. The total is \(e_{12}+4e_{23}+e_{34}\) and
\[
 S(T)={\rm diag}(1,5,5,1)/2,\quad
 D={\rm diag}(5/6,23/10,23/10,5/6),\quad
 N(T)^2/\|D\|_F^2=2925/2693 .
\]
Its square exceeds \(9/8=L^4\) by integer arithmetic. This is a certificate for the actual two summands. Padding with zero rows, columns, or summands extends the counterexample to every \(n\ge4,m\ge2\).

**Sharp four-dimensional monomial theorem.** A monomial total here means a matrix unitarily similar to a weighted permutation, allowing weights to vanish. Put \(h_*\) equal to the unique root above one of \(h^4-h^3-h^2+h-2\). The sharp norm quotient on this class for every \(m\ge2\) is
\[
 C_4=\sqrt{\frac{h_*^2+(h_*^4+h_*-1)^2}{h_*^4+h_*^8}} .
\]
The proof below optimizes a diagonal lower bound for \(B\), and at the maximum gives a matching pair of actual summands.

Write \(s_i\) for half the sum of the absolute edge weights incident to vertex \(i\) of a path or simple cycle. Then \(N=\|s\|_2\), and diagonal tests in (1) give
\[
 b(a)=\max_{w\ge0,\ \sum_i w_i^2=1}\sum_{ij\text{ edges}}a_{ij}\sqrt{w_iw_j}\ \le B(T).
\]
One can remove phases for this calculation since the singular values of a weighted partial permutation are the edge magnitudes. On a positive connected graph the maximizing \(w\) is unique: concavity of the objective and strict convexity of the unit ball give uniqueness by rescaling the midpoint. All coordinates are positive by the gain of order \(\sqrt\epsilon\) on an incident edge when a missing coordinate is turned on. The maximum is differentiable in positive edge weights, with partial derivative \(\sqrt{w_iw_j}\) (bound the difference quotient by the slopes of the old and new maximizing tests). At an interior maximum of \(N/b\), homogeneity and stationarity in the edge weights and then in the vertex test give
\[
 \sqrt{w_iw_j}\propto s_i+s_j,\qquad
 w_i^2\propto\sum_{j\sim i}a_{ij}(s_i+s_j).                          \tag{4}
\]
The factors are independent of the chosen edge or vertex. Normalize the sum of edge weights to get a compact simplex; an optimal point is interior or lies on a lower-edge boundary.

**Three-edge path.** Scale the weights to \((a,1,c)\) at a positive stationary point. Put \(A=a(2a+1), B=a+c+2, C=c(2c+1)\) in this paragraph. Equation (4) gives vertex squares proportional to \((A,A+B,B+C,C)\), and edge geometric means proportional to \((2a+1,B,2c+1)\). Dividing neighboring edge conditions and raising to the fourth power gives
\[
 a B^4=(B+C)(2a+1)^3,\qquad c B^4=(A+B)(2c+1)^3 .                  \tag{5}
\]
Suppose \(a\ne c\), put \(q=a+c,r=ac\). Comparing \(a(A+B)/(2a+1)^3\) and \(c(C+B)/(2c+1)^3\), and adding the two cleared equations (5), yields the polynomial pair
\[
\begin{aligned}
 f&=-4q^2r+q^2-8qr+q+8r^2-10r+1=0,\\
 g&=q^5-4q^3+16q^2r-16qr^2+48qr+q-32r^2+40r-4=0 .
\end{aligned}
\]
The resultant in \(r\) is \(-64q^2(q+2)^3(3q^5-2q^4-8q^3+12q^2+15q-2)\). Substituting \(q=1+x\) in the quintic gives coefficients \((3,13,14,6,22,18)\) in descending order. Thus \(0<q<1\). The remainder of \(g\) modulo \(f\) in \(r\) is
\[
 q(q^4-8q^2r-2q^2-16qr+6q-4r+7).
\]
Consequently \((8q^2+16q+4)(4r-q^2)=-4q^4-16q^3-12q^2+24q+28\ge28-8q>0\), contradicting \(4ac\le(a+c)^2\). These elimination identities are also verified in the exact script.

For \((a,1,a)\) take \(h>1\) with \(a=h/(h^4-1)\). The diagonal denominator
\[
 D_h={\rm diag}(ah,1+a/h,1+a/h,ah)/2
\]
is attained. Use \(x_\pm=\sqrt{ah}\,e_1\pm\sqrt{a/h}\,e_3\), \(y_\pm=\sqrt{a/h}\,e_2\pm\sqrt{ah}\,e_4\); take \(x_\pm y_\pm^*/2\) and add \(e_{23}\) to the plus sign. Conversely, the diagonal test proportional to \(D_h\) certifies its Frobenius norm because the inner-to-outer test ratio is \((1+a/h)/(ah)=h^2\), exactly the edgewise arithmetic–geometric equality condition. The squared quotient is
\[
 F(h)=\frac{h^2+(h^4+h-1)^2}{h^4+h^8},\quad
 F'(h)=\frac{-2(h-1)(3h^4+1)(h^4-h^3-h^2+h-2)}{h^5(h^4+1)^2}.
\]
The translated quartic at \(h=1+x\) is \(x^4+3x^3+2x^2-2\), strictly increasing on \(x>0\). Hence \(h_*\) gives the global maximum on the symmetric path. A path with a zero edge has at most a two-edge connected path or disjoint single edges; these have bound at most \(L\). Blocks combine by taking independently scaled diagonal tests and using Euclidean duality. The rational example already shows \(C_4>L\).

**Four-cycle.** At an interior maximum the two products of opposite edge geometric means agree. By (4),
\((s_1+s_2)(s_3+s_4)=(s_2+s_3)(s_4+s_1)\), so after cycling \(s_1=s_3\). Write \(p=s_2,q=s_4\); then \(s_1=s_3=(p+q)/2\). Restrict to \(w_1=w_3=x,w_2=y,w_4=z\). The test gives \(2\sqrt{x}(p\sqrt{y}+q\sqrt{z})\) under \(2x^2+y^2+z^2=1\). Hölder followed by maximizing over \(x\) gives \(2^{1/4}(p^{4/3}+q^{4/3})^{3/4}\). Setting \(t=(q/p)^{1/3}\), the squared quotient is bounded above by
\[
 \frac{3+2t^3+3t^6}{2\sqrt2(1+t^4)^{3/2}} .
\]
By reflection take \(0\le t\le1\). Its derivative has sign \((1-t^2)(t^2-3t+1)\) on the interior. At the unique maximum \(t+t^{-1}=3\), the *fourth* power of the norm quotient is at most \(8/7\), smaller than \((2925/2693)^2\). A boundary cycle is a path or disconnected edges as above. All other permutations on four coordinates split into blocks of size at most three; apply the corresponding diagonal monomial tests blockwise (a 2-cycle or loop needs only a scalar test on that block). This proves the theorem. Positive four-cycles can approach \(C_4\) by adding \(\epsilon e_{41}\) to one summand of the maximizing path and using continuity.

**Larger dimensions.** For a concrete six-vertex path take consecutive weights \((1/100,1/4,1,1/4,1/100)\) and scales \((7/2,5/3,1,3/5,2/7)\). Pair mirror edges \(i,j\) of equal weight \(a\) and reciprocal scales \(h_i,h_j\). Use the plus and minus outer products (each divided by two) of the vectors
\[
 \sqrt{ah_i}e_i\ \pm\sqrt{ah_j}e_j,\qquad
 \sqrt{a/h_i}e_{i+1}\ \pm\sqrt{a/h_j}e_{j+1}.
\]
Their norms agree. Group the plus terms and the central unit edge in one summand, the minus terms in a second. Distinct pairs have orthogonal left supports and orthogonal right supports, so their moduli add. The contributions of each edge of weight \(a_i\) to \(2D\) are \(a_i h_i,a_i/h_i\) at its two ends. The squared quotient is exactly \(28756728/26455153\). Its norm quotient is \(1.04259249894118\ldots\); the unrestricted bounds for \(n\ge6\) follow by embedding. To check it exceeds the algebraic \(C_4\), isolate \(h_*\) and evaluate \(F\) with rational outward bounds as in the script. No optimization over all six-dimensional totals is claimed.

## 5. An equivalent interior inequality with one free matrix

For invertible \(T\), (1) can be inverted explicitly as a change of variable. Write \(H=S(M)\). The unrestricted *relaxed* inequality in the invertible stratum is equivalent to
\[
  \boxed{\quad N(H^{-1/4} M H^{-1/4})^2\ \le L^2\,\|M\|_1
                \quad\text{for every invertible }M\in M_3(\mathbb C).\quad} \tag{6}
\]
This eliminates the optimization over positive tests and keeps all relative singular-vector angles.

To see surjectivity onto the invertible totals, take a minimizing block in (1). Both margins are positive definite and necessarily \(P=TE^{-1}T^*\), since decreasing a positive diagonal block strictly decreases the squared Frobenius norm of the denominator. Set \(D_*=(P+E)/2\). Variation of \({\rm tr}\,D_*^2\) in any Hermitian direction in \(E\) gives \(E D_* E=T^*D_*T\). For \(M=D_*^{1/2}T D_*^{1/2}\), positive square roots then give \(|M|=D_*^{1/2}E D_*^{1/2}\) and \(|M^*|=D_*^{1/2}P D_*^{1/2}\). The second identity follows either by multiplying the inverse first identity by \(M,M^*\), or from the minimal block. Thus \(S(M)=D_*^2\) and \(\|M\|_1={\rm tr}\,D_*^2=B(T)^2\). Conversely given invertible \(M\), conjugate its canonical positive block with off-diagonal \(M\) by the two copies of \(H^{-1/4}\). Its denominator is \(H^{1/2}\). The test proportional to \(H^{1/2}\) in (1) attains that norm, proving (6). A proof of (6) would settle the original three-dimensional problem for all \(m\). A violation of (6) would still require constructing an actual tuple with the prescribed number of summands.

For comparison, one tempting intermediate inequality already fails in dimension three. In (2) replacing both \(a,z\) by \(\langle C,E\rangle,\sqrt{xy}\) cannot by itself establish \(L\): for \(C={\rm diag}(0,1,2)\), \(E={\rm diag}(1,1,5)\), orient a cyclic permutation so that \(x=3,y=7\). Then
\[
 \frac{\langle C,E\rangle+\sqrt{xy}}{\|C\|_F\|E\|_F+x}
 =\frac{11+\sqrt{21}}{3+\sqrt{135}}>3\sqrt2/4.
\]
For instance \(\sqrt{21}>4.58,\sqrt{135}<11.62,\sqrt2<1.415\) certify the comparison. The data refute the intermediate estimate only. The positive-block relation and the actual overlap \(z\) remain available in (6).

## Verification and remaining work

* `scripts/codex_round3_exact.py` checks the rational matrix roots by squaring, the exact quotient, the polynomial elimination, the isolated critical value comparison and the rational all-dimensional upper estimate. Positivity of the rational roots follows from their displayed positive rank-one decompositions.
* `scripts/codex_round3_verify.py` independently starts from the entries of the rational four-dimensional pair and reconstructs both moduli by SVD at 100 decimal digits. It also checks the four- and six-vertex path constructions and the transverse derivative at the equal-edge path.
* `scripts/codex_round3_search.py` searches the relaxed three-dimensional model from (1). Diagonalize the polar unitary \(V\) and write \(A=ZZ^*, C=Z\operatorname{diag}(h)Z^*, E=Z\operatorname{diag}(h^{-1})Z^*\), \(h_i>0\). This parameterizes minimal positive blocks at full rank by diagonalizing \(A^{-1/2}CA^{-1/2}\) and absorbing the eigenbasis in \(Z\). All 48 unconstrained starts used complex coordinates. The best observed quotient was 1.029883571953558, with \(\sigma_3/\sigma_1\) about \(7\times10^{-16}\); 38 ended above 1.02988. A scale-invariant log-determinant penalty encouraged full rank in three batches of 16. Their best unpenalized quotients were 1.029728865154, 1.028334216382 and 1.024080430486 at singular-value ratios 0.001649, 0.015745 and 0.138619. Finite differences check the analytic gradients. Another 54 complex positive-matrix cases check the kernel bounds. These floating-point searches exclude no unseen interior maximizer.
* All checks used the requested local Python. The scripts use SciPy 1.18.1, NumPy 2.5.5, SymPy 1.14.0 and mpmath 1.3.0. The NumPy 2.5.5 and mpmath 1.3.0 documentation was checked at source because the retrieved indexes did not establish those exact versions. [SciPy optimizer](https://github.com/scipy/scipy/blob/v1.18.1/doc/source/tutorial/optimize.rst) · [NumPy linear algebra](https://github.com/numpy/numpy/blob/v2.5.5/numpy/linalg/_linalg.py) · [SymPy polynomials](https://github.com/sympy/sympy/blob/1.14.0/doc/src/modules/polys/reference.rst) · [mpmath SVD](https://mpmath.org/doc/1.3.0/matrices.html#the-singular-value-decomposition)
* GPT-6.2 Astra independently attacked the transverse derivative and compactness argument conditional on rank-two rigidity, and recomputed the four-dimensional rational tuple. It confirmed the tuple ratio and pointed out that the displayed rational denominator need not minimize (1). The rank-two rigidity factors and four-vertex stationary equations were checked separately. No Lean verification was run.

**Open.** For arbitrary complex three-dimensional totals the exact constant is still undetermined here. Equation (6) on the remaining full-rank region, between the near-singular band and the explicit well-conditioned region, is the next target. For higher dimensions, \(L\) is ruled out for every \(m\ge2\), but the unrestricted sharp values remain undetermined. The round-two status file can be authenticated historically by hashing its first 3143 bytes; the recorded digest was `2d3932e8e7f9e3357ea36b0bd7d04a570bef010463d2a466c43e190115d5f955`.
