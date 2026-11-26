PARTIAL RESULT
Proved a separated-packet limit for the Wigner–Husimi ratio, strict bounds for two classes of packet sums, and an embedding and a local compactness result for photon bands of half-width C√N.
General fixed-C photon bands, the remaining finite positive Fock pairs, and the unrestricted inequality and equality classification remain open.

## Scope and Round 8 corrections

The conjecture is \(L=\int|W|\le G^2\), where \(G=(8\pi)^{-1/2}\int\sqrt Q\), with equality only at coherent states. From the Round 8 referee, the strict high-pair theorem applies to **positive** pairs \(1\le m<n\), \(n\ge10^{14}\). On every vacuum–number span the inequality is strict except at the vacuum, where \(L=G^2=1\). This corrects the Round 8 opening summary, §3 and the historical status statement. Equations (1)–(4) of Round 8 survive. The Physics-Workbench paper describes a search through level 16. The actual table has 54 excited pairs with larger index at most 11, and the separate diagonal theorem covers the endpoints. At the referee's checked head `929b8f0`, the coherent-band campaign entries are numerical screens. The subsequent checked head and scope are recorded below. [Statement](STATEMENT.md) · [Round 8 referee](REVIEW_of_CODEX_ROUND8.md)

Rounds 7–8 mainly refined photon-band moment and angular estimates. This round changes the method to displacement-separated phase-space packets and an oscillator spectral multiplier. All coordinates \(z=(x,p)\) are the physical coordinates of STATEMENT.md. For an unnormalized vector \(f\), write \(A_f(z)=\langle z|f\rangle\), \(G(f)=(4\pi)^{-1}\int|A_f|\) and \(L(f)=\|W(f,f)\|_1\). The ratio \(R(f)=L(f)/G(f)^2\) is homogeneous of degree zero. All nonzero packet profiles below have finite \(G\). Weyl displacements and phase rotations preserve \(G\), by coherence covariance and measure preservation.

## 1. Separation formula and a finite counterexample test

Write \(W(f,g)(x,p)=\pi^{-1}\int f(x+y)\overline{g(x-y)}e^{-2ipy}dy\). Equivalently it is \(\pi^{-1}\langle g,D(2z)\Pi f\rangle\). The coherent resolution inserts \(\int |v\rangle\langle v|\,d^2v/(2\pi)\) in this matrix element. Reflection maps the coherent center \(v\) to \(2z-v\), up to phase. Integrating the resulting pointwise absolute bound and changing \(z\) to \(2z-v\) gives
\[
 \|W(f,g)\|_1\le 2G(f)G(g).                                             \tag{1}
\]
In particular \(L\) is continuous in \(G\), since \(|L(f)-L(g)|\le2[G(f)+G(g)]G(f-g)\). Also \(\|f\|_2\le 2G(f)\) follows from the coherent resolution and \(|A_f|\le\|f\|_2\). The argument for (1) is the bilinear version of the original factor-two proof. [Original paper, §V](https://arxiv.org/html/2611.30969v1#S5)

For \(k\ne0\), a complex \(B\in L^1(\mathbb R^2)\), and any phase \(\phi\), let \(I(\phi)=\int|\Re(e^{ik\cdot z+i\phi}B(z))|\,d^2z\). Substitute \(z\mapsto z+uk/|k|^2\), compare to \(I(\phi+u)\), then average over \(-\pi\le u\le\pi\). Pointwise averaging of the absolute cosine gives
\[
 \big|I(\phi)-(2/\pi)\|B\|_1\big|
 \le \frac1{2\pi}\int_{-\pi}^{\pi}\|B(\cdot+uk/|k|^2)-B\|_1\,du.            \tag{2}
\]
The right side tends to zero uniformly in phase and direction as \(|k|\to\infty\), by \(L^1\) translation continuity. For \(B\in W^{1,1}\) it is at most \(\pi\|\partial_{k/|k|}B\|_1/(2|k|)\).

Take \(F=\sum_i c_i D(z_i)f_i\), \(a_i=|c_i|\), and \(H=\sum_i a_i G(f_i)\). Assume positive minimum site separation \(D\) and \(H<\infty\). The finite or countable sum converges in \(L^2\) and in \(G\) by the triangle inequality, the preceding \(L^2\) bound, and Fatou on the tails. Write \(T_i(s)=(4\pi)^{-1}\int_{|z|>s}|A_{f_i}(z)|d^2z\). Integration on disjoint disks of radius \(D/2\) about the sites gives
\[
 H-2\sum_i a_i T_i(D/2)\le G(F)\le H.                                  \tag{3}
\]
Indeed, each packet loses its own tail on its disk. Its contribution over the union of all the other disks is at most the same tail. Boundary circles have zero measure. The Wigner series is absolutely summable in \(L^1\) by (1). Substitution in the cross-Wigner integral shows that the displaced cross term equals \(e^{ik\cdot z+i\gamma}W(f_i,f_j)(z-(z_i+z_j)/2)\), with \(k=(p_i-p_j,q_j-q_i)\) for \(z_i=(q_i,p_i)\), and \(\gamma=(p_jq_i-p_iq_j)/2\). Thus the norm of the corresponding real term with coefficient \(2c_i\overline{c_j}\) is governed by (2), with \(|k|=|z_i-z_j|\).

Now use a finite family of fixed profiles and let the minimum site separation tend to infinity. Equations (2) and (3) give \(G(F)\to H\) and
\[
 \limsup L(F)\le \sum_i a_i^2L(f_i)+\frac4\pi\sum_{i<j}a_i a_j\|W(f_i,f_j)\|_1.       \tag{4}
\]
If the minimum separation of the unordered midpoints \((z_i+z_j)/2\), \(i\le j\), also tends to infinity, the limit equals the right side. Apply the same disk argument as in (3) to the real Wigner terms around these midpoints. Their tails are bounded by those of \(a_i^2|W(f_i,f_i)|\) or \(2a_i a_j|W(f_i,f_j)|\), independent of modulation. Both convergence assertions and the upper bound are uniform on \(H=1\) for each fixed finite profile list, including arbitrary coefficient phases. An example separating all midpoints is \(z_i=t(3^i,0)\), since all unordered sums of two powers of 3, with repetition allowed, are distinct.

Consequently define the real symmetric matrix \(M\) by
\[
 M_{ii}=R(f_i),\qquad M_{ij}=\frac{2\|W(f_i,f_j)\|_1}{\pi G(f_i)G(f_j)}\quad(i\ne j).
\]
For any \(w_i\ge0\), \(\sum_i w_i=1\), choose \(a_i=w_i/G(f_i)\). Separated midpoints realize \(w^T M w\) as the limiting ratio. A rigorous instance \(w^TMw>1\) therefore produces finite-separation counterexamples. More explicitly, two profiles that individually satisfy the conjecture give a violating limiting combination exactly when
\[
 \frac2\pi\|W(f_1,f_2)\|_1>
 G(f_1)G(f_2)+\sqrt{[G(f_1)^2-L(f_1)][G(f_2)^2-L(f_2)]}.
\]
Indeed \(G(F)^2-L(F)\) in the limit is a binary quadratic with nonnegative diagonal coefficients. It is negative for some positive amplitudes exactly when the cross coefficient divided by two is less than minus the geometric mean of the diagonal coefficients. This includes the zero-diagonal cases by taking one amplitude ratio sufficiently small or large.

## 2. Strict inequalities for packet sums

**Copies of an arbitrary profile.** Take \(f_i=f\), \(\nu=\sum_i a_i^2/(\sum_i a_i)^2\), \(\tau_f(s)=T_f(s)/G(f)\), and
\[
 \omega_f(s)=\frac{\sup_{|h|\le s}\|W(f,f)(\cdot+h)-W(f,f)\|_1}{L(f)}.
\]
Since \(L(f)\ge\|f\|_2^2>0\), this is well-defined. For \(2\tau_f(D/2)<1\), (2)–(3) give the finite-separation bound
\[
 R(F)\le R(f)\frac{\nu+(2/\pi+\omega_f(\pi/D))(1-\nu)}{(1-2\tau_f(D/2))^2}.       \tag{5}
\]
For example, all these packets satisfy strictness when \(\nu\le1/17\), \(\tau_f(D/2)\le1/40000\), and \(\omega_f(\pi/D)\le1/20000\). Use the universal Round 6 bound \(R(f)\le(2+4\log 2)/\pi\). With these errors, the exact upper bound is below \(0.9998\). Every fixed profile of finite \(G\) meets the two error conditions at sufficiently large \(D\). Thus 17 balanced displaced copies of any profile suffice, even if the profile's own sharp inequality is unknown. Equation (5) allows countably many sites and arbitrary complex absolutely summable coefficients under the same effective-weight condition. [Round 6, Eq. (1)](CODEX_ROUND6.md#1-universal-phase-estimate-with-a-trace-correction) · [Exact scalar replay](round9_packets.py)

**Unequal pure Gaussians.** Use normalized centered pure Gaussian profiles with covariances \(V_i>0\), \(\det V_i=1/4\), and eigenvalues \(e^{\pm2r_i}/2\) with \(r_i\ge0\). Their Wigner functions are probability Gaussians. The Husimi density has covariance \(V_i+I/2\), so \(G_i^2=\sqrt{\det(V_i+I/2)}=\cosh r_i\) and \(L_i=1\). Moyal overlap and displaced parity give \(|W(f_i,f_j)(z)|^2=(2/\pi)(W_i*W_j)(2z)\). With \(S=V_i+V_j\), this gives
\[
 |W(f_i,f_j)(z)|=\pi^{-1}(\det S)^{-1/4}e^{-z^TS^{-1}z},\qquad
 \|W(f_i,f_j)\|_1=(\det S)^{1/4}.
\]
For two fixed eigenvalue pairs, \(\det S=\det V_i+\det V_j+\operatorname{Tr}[(\operatorname{adj} V_i)V_j]\) is maximized when the largest eigenvalue of one is paired with the smallest of the other. In the diagonal basis of \(V_i\) the trace is an affine function of the diagonal entry of \(V_j\) along the smaller eigenvalue of \(V_i\), with nonnegative slope. At the maximizing orientation \(\det S=\cosh^2(r_i+r_j)\). Thus
\[
 \frac{\|W(f_i,f_j)\|_1}{G_iG_j}\le\sqrt{1+\tanh r_i\tanh r_j}\le\sqrt2.        \tag{6}
\]
The supremum \(\sqrt2\) is approached by orthogonally squeezed Gaussians with equal \(r_i=r_j\to\infty\). [Gaussian cross-Wigner formula](https://arxiv.org/abs/1708.01551)

Here is one fully finite sufficient separation. Assume \(e^{2r_i}\le E\) for all profiles, \(E\ge1\), and \(D\ge256E^4\). In position representation a centered pure Gaussian has the form \(K e^{-A x^2/2}\), \(\Re A>0\). Its covariance gives \(\Re A=1/(2V_{xx})\ge1/E\) and \(|A|^2=V_{pp}/V_{xx}\le E^2\). For two such parameters \(A,B\), Gaussian integration in the Wigner formula gives a constant times \(e^{-z^T M_0 z}\), with entries \(2A\bar B/(A+\bar B)\), \(-i(A-\bar B)/(A+\bar B)\), \(2/(A+\bar B)\) in the \(xx,xp,pp\) positions. The Frobenius norm is at most \(E^3+E\). Under the normalized modulus in the previous display, the covariance of \(z\) is \(S/2\), so \(\mathbb E|z|\le\sqrt{\operatorname{Tr} S/2}\le\sqrt E\), where the expectation here is with respect to that density. Differentiation gives \(|\partial_e W(f_i,f_j)\|_1\le2(E^3+E)\sqrt E\|W(f_i,f_j)\|_1\) for any unit \(e\). From (2), (6), and \(D\ge256E^4\), each real cross term contributes at most \(2 a_i a_j G_iG_j\cdot19/20\) to \(L(F)\), using the exact comparison \(\sqrt2(2/\pi+2\pi/256)<19/20\).

For the Husimi tails, the overlap modulus is proportional to \(e^{-z^T(V_i+I/2)^{-1}z/4}\). The largest covariance eigenvalue of \(V_i+I/2\) is at most \((E+1)/2\). Whitening the density and integrating its radial tail gives \(T_i(D/2)/G_i\le e^{-D^2/[8(E+1)]}\). Define \(w_i=a_iG_i/H\) and
\[
 \Delta=\sum_i w_i^2(1-G_i^{-2})+\frac{1-\sum_i w_i^2}{20}.
\]
The Wigner bound is \(L(F)/H^2\le1-\Delta\). Equation (3) gives \(G(F)^2/H^2\ge(1-2e^{-D^2/[8(E+1)]})^2\), with positive base under the required separation. Therefore \(L(F)<G(F)^2\) whenever
\[
 4e^{-D^2/[8(E+1)]}<\Delta.                                               \tag{7}
\]
This allows arbitrary squeezing axes, unequal widths, arbitrary complex phases, and finite or countable packet sums with \(H<\infty\). If all \(r_i\ge r_0>0\), then \(\Delta\ge\min(1-1/\cosh r_0,1/20)>0\). A single threshold on \(D\) then covers every coefficient on a finite span, including arbitrary mixed states on it by spectral decomposition, the Wigner triangle inequality, and integral Minkowski on the Husimi side as in STATEMENT.md. If some \(r_i=0\), (7) remains conditional on the coefficients. The one-packet coherent case has equality by direct calculation.

## 3. A fixed-C photon-band embedding and an inverse localization statement

Let \(P_{N,C}\) project onto \(|j-N|\le C\sqrt N\), \(N\) a positive integer and \(C>0\). Put \(r_N=(\sqrt{2N},0)\), \(Xf(x)=xf(x)\), and \(A_N=D(-r_N)(\hat n-N)D(r_N)/\sqrt N\). With \(U_\theta=e^{i\theta\hat n}\) and \(R_\theta\) the positive phase-plane rotation, \(U_\theta D(z)U_\theta^*=D(R_\theta z)\). For fixed \(t\), use \(u=t/\sqrt N\) and the Weyl composition law to obtain
\[
 e^{itA_N}=e^{iN(\sin u-u)}D(R_u r_N-r_N)U_u.
\]
Its displacement tends to \((0,\sqrt2\,t)\), and the scalar phase tends to one since \(|\sin u-u|\le|u|^3/6\). Thus \(e^{itA_N}f\to e^{it\sqrt2 X}f\) strongly in \(L^2\) and in \(G\) for finite-\(G\) vectors. For \(G\), displacement acts on \(A_f\) by translation times a pointwise continuous scalar phase, and rotation acts by rotating its argument. Strong continuity follows from \(L^1\) translation and rotation continuity and dominated convergence for the scalar phase. Both operations are isometries. For any \(\chi\in C_c^\infty(\mathbb R)\), Fourier inversion in the spectral calculus and \(\widehat\chi\in L^1\) now give
\[
 \chi(A_N)f\longrightarrow\chi(\sqrt2 X)f.                            \tag{8}
\]
Convergence is strong in \(L^2\), and in \(G\) when \(G(f)<\infty\). For the latter, apply \(A_f(z)\) as the coherent matrix functional to the \(L^2\) spectral integral, use the integral triangle inequality and Tonelli, then apply dominated convergence in \(t\) with bound \(2G(f)|\widehat\chi(t)|\).

If finitely many profiles \(f_i\) have position support in \([-c/\sqrt2,c/\sqrt2]\), \(c<C\), choose a real \(\chi\in C_c^\infty((-C,C))\) equal to one on \([-c,c]\). Then \(\chi((\hat n-N)/\sqrt N)D(r_N)f_i\) is supported in \(P_{N,C}\) and approaches \(D(r_N)f_i\) in \(G\)-distance. Rotate the \(i\)-th approximant by \(\theta_{i,N}=3^i N^{-1/8}\). These rotations preserve the photon band. Each rotated approximant is \(G\)-close to \(D(z_{i,N}) f_i\) with \(z_{i,N}=R_{\theta_{i,N}}r_N\), by rotation continuity. The momentum coordinate of each midpoint divided by \(N^{3/8}\) tends to \((3^i+3^j)/\sqrt2\), which is distinct for each unordered pair. Equation (4) and the continuity from (1) therefore realize every \(w^T M w\) from §1 as an actual band-ratio limit. The convergence is uniform on \(H=1\) for a fixed profile family. In particular a rigorously violating weight produces witnesses in every sufficiently high band of this specified width. This is a local quadrature test for the fixed-\(C\) problem.

Conversely take any unit band vectors \(f_N=P_{N,C}f_N\), with \(G(f_N)\le B<\infty\). Since \(\int |A_{f_N}|^2=2\pi\) and \(\int|A_{f_N}|=4\pi G(f_N)\), a center \(z_N\) exists with \(|A_{f_N}(z_N)|\ge1/(4B)\). For \(\mu_N=|z_N|^2/2\), the projection bound
\[
 |A_{f_N}(z_N)|^2\le\|P_{N,C}|z_N\rangle\|_2^2
     =\Pr(|\operatorname{Poisson}(\mu_N)-N|\le C\sqrt N)
\]
and Chebyshev imply \(|\mu_N-N|\le C\sqrt N+4B\sqrt{\mu_N}\). If the left side exceeds \(C\sqrt N\), the event forces a deviation from the mean of at least the excess, and otherwise the bound is immediate. Hence \(||z_N|-\sqrt{2N}|\le\sqrt2(C+4B)\). Rotate \(f_N\) to place \(z_N\) on the positive position axis with arbitrary rotation if \(z_N=0\), then translate by \(-r_N\) and call the result \(g_N\). Along a subsequence \(g_N\rightharpoonup g\) in \(L^2\) and the residual radius \(|z_N|-\sqrt{2N}\) converges. The moving coherent tests converge strongly in \(L^2\), so \(\|g\|_2\ge1/(4B)\). Pointwise convergence of coherent overlaps and Fatou give \(G(g)\le B\). For any real smooth compactly supported \(\eta\) outside \([-C,C]\), \(\eta(A_N)g_N=0\) exactly. Test against fixed \(L^2\) vectors and use strong convergence in (8). This gives \(\eta(\sqrt2 X)g=0\). Exhausting the complement shows \(g\) is supported on \([-C/\sqrt2,C/\sqrt2]\).

If there are rotations after which the recentered vectors \(g_N\) have uniformly tight \(|A_{g_N}(z)|d^2z\), every weak subsequential limit along those rotations gives strong \(G\)-convergence along that subsequence. On compact disks use pointwise convergence and \(|A_{g_N-g}|\le2\), and outside use tightness and Fatou. The proof of position support above applies to every weak limit after such rotations. The \(L^2\) bound in terms of \(G\) ensures \(\|g\|_2=1\). It follows that such a sequence has \(\limsup R(f_N)<1\) for \(C\le\sqrt\pi/(2\sqrt2)\). Indeed a subsequence approaching the limsup has a strong-\(G\) limit after recentering, and the Round 7 strict short-quadrature theorem applies to that limit. This conclusion uses the stated tightness of the coherent amplitude mass. A single weak local profile gives no upper bound for the contribution of escaping mass. [Round 7 quadrature theorem](CODEX_ROUND7.md#1-states-supported-in-a-short-interval-of-one-quadrature)

## 4. Novelty and verification

Literature checked on 2026-11-26 before the estimates and re-queried for the specific conclusions. I reopened arXiv:2611.30969v1 and searched the identifier and title with “separated packets”, “Gaussian superpositions”, “cross Wigner”, “quadrature”, “displaced photon number” and “spectral bands”. Searches covered arXiv, GitHub including openai/math, indexed Zenodo, Preprints.org, OpenReview, Hexagon, ResearchGate, Google Scholar and author-site results. OpenAlex showed zero indexed citations and the public Zenodo API returned zero records for the exact identifier. The checked Physics-Workbench research head was `0b5dfe8` and LAIF main was `f23a309`. The Physics-Workbench delta from `929b8f0` added three relevant coherent-band entries marked `screen_only`. Its 54-pair table remained unchanged. The LAIF delta from `db80f77` had no change in the relevant fixed-cutoff pure-state locality directory. Private and unindexed work are outside these checks. [Original conjecture](https://arxiv.org/html/2611.30969v1) · [OpenAlex](https://api.openalex.org/works/W7239408307) · [Public Zenodo query](https://zenodo.org/api/records?q=%222611.30969%22) · [Physics-Workbench delta](https://github.com/shunyaekam/Physics-Workbench/compare/929b8f0...0b5dfe8) · [Pair table](https://github.com/shunyaekam/Physics-Workbench/blob/0b5dfe8/papers/sparse-certified.tex) · [LAIF delta](https://github.com/ssenge/LAIF/compare/db80f77...f23a309)

Weyl displacement covariance, rapidly oscillating Wigner interference at packet midpoints, Gaussian cross-Wigner formulas, and large-amplitude quadrature limits are established inputs. The searched sources contained no matching Wigner–Husimi separation formula with its quadratic witness test, quantitative strict separated-Gaussian and equal-profile criteria, or combination of the \(G\)-norm spectral-window embedding and inverse localization above. Round 5 already gives a different high-band reduction with witness-dependent bandwidth. The contribution in §3 specifies the width via position support, treats separated multi-packet limits, and gives the weak inverse statement. [Semiclassical midpoint interference](https://publications.imp.fu-berlin.de/900/1/Kube.pdf) · [Gaussian cross-Wigner formulas](https://arxiv.org/abs/1708.01551) · [Quadrature measurement limit](https://arxiv.org/abs/0706.4436) · [Round 5 high-band reduction](CODEX_ROUND5.md#3-a-high-photon-band-reduction-for-the-unrestricted-problem)

Replay from the target folder with `'python3' -B round9_packets.py --screen`. The default mode uses exact rational Machin and \(\log 2=2\operatorname{artanh}(1/3)\) brackets to certify the constants in (5) and (7). A separate exact replay compares the vacuum moments of \(\sqrt2 X+\hat n/\sqrt N\) with those of the centered, scaled Poisson law through order eight at \(N=1,9,100\). The optional diagnostics use ordinary floating-point quadrature, with no error enclosure. Three unequal Gaussian packets gave limiting ratio 0.755665180 from the covariance formula and finite-grid ratios 0.757381452, 0.755699133 and 0.755662382 at distance scales 1, 2 and 4. A radial screen of the kernel on Fock profiles 0–12 gave maximum scaled off-diagonal entry about 0.636620. Its vacuum grid value 1.000002083 is a quadrature error since the exact vacuum ratio is one. A compact spectral-window test on the vacuum converged to the tangent Gaussian expectation 0.669716310. The diagnostics give no verified counterexample.

The Astra review invocation exited during app-server initialization with “Operation not permitted.” The derivations and scalar replay have local checks. Independent referee and Lean verification remain outstanding.

The remaining general-band difficulty is to account for coherent amplitude mass that escapes every local packet, especially interactions of very many weak contributions. A next step is a profile decomposition that controls those cross terms in \(L^1\), together with a search of the matrix test using certified non-Gaussian cross norms.
