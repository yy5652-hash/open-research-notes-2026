PARTIAL RESULT
Proved a compact-quadrature-support theorem, a Wigner bound for relatively concentrated high-photon states, and the exact band supremum limit for half-width o(√N).
Open: the full bound on bands of arbitrary fixed multiples of √N, and the unrestricted sharp inequality and equality classification.

## Scope and referee corrections

Use \(G=(8\pi)^{-1/2}\int\sqrt Q\), \(L=\int|W|\), the physical \((x,p)\) coordinates, and \(\hat n\) for photon number. A vector denotes its projector and is normalized when a Born law is used. Let \(S(N,M)\) be the supremum of \(L/G^2\) on the band \([N-M,N+M]\cap\mathbb N_0\). Ratios and strict comparisons are stated for finite \(G\). The new methods are the Fourier \(L^1\) estimate on a position section and the weak limit of the probability density \(2\pi W^2\) for a pure state. Neither method needs inversion of a rotating squeezed-state reconstruction.

The Round 6 referee is correct about its equation (2). With \(B_0=(2/3)(1+50/(81\pi))\), that equation gives eventual strictness for \(C<C_*=\sqrt{-\log B_0/5}=0.212638122957708\ldots\), and a limsup at most one at \(C=C_*\). Its last paragraph understated this range as \(C\le1/5\). In particular \(C=0.21\) is covered by Round 6. Section 3 improves the verified range. The Round 5 qualifications recorded in Round 6 still apply: its deficit expression uses finite \(G\), its extended sum inequality covers infinite \(G\), and its Fejér lower bound requires integer \(M\ge1\). The transfer of a strict witness uses a witness-dependent \(C\). [Statement](STATEMENT.md) · [Round 6](CODEX_ROUND6.md) · [Referee report](REVIEW_of_CODEX_ROUND6.md)

## 1. States supported in a short interval of one quadrature

Let \(E\subset\mathbb R\) be compact, and let \(H=(E+E)/2\). If the range of a nonzero positive trace-class operator \(\rho\) lies in the position subspace \(L^2(E)\), then
\[
 L(\rho)\le \frac{2|H|}{\sqrt\pi}\,G(\rho)^2.                                      \tag{1}
\]
For finite \(G\) the bound is strict. This gives the conjectured strict inequality whenever \(|H|\le\sqrt\pi/2\). It includes every interval of half-width at most \(\sqrt\pi/4\) in any rotated quadrature and permits infinite Fock support and arbitrary coherences.

Use the unitary Fourier transform \(\widehat f(p)=(2\pi)^{-1/2}\int e^{-ipq}f(q)\,dq\). First let \(f\in L^2(E)\) be nonzero with \(G(f)<\infty\). Up to a phase of modulus one, its coherent amplitude is \(\pi^{-1/4}\int f(q)e^{-(q-x)^2/2}e^{-ipq}\,dq\). Also \(G(f)=(4\pi)^{-1}\int|\langle\alpha|f\rangle|\,dx\,dp\). Integrate the unphased amplitude over \(x\) for each \(p\), use \(\int e^{-(q-x)^2/2}dx=\sqrt{2\pi}\), and then use the triangle inequality. This yields \(G(f)\ge\|\widehat f\|_1/(2\pi^{1/4})\). Fubini in the position integral holds because \(f\in L^1\) by compact support.

For each position \(x\), write \(h_x(y)=f(x+y)\overline{f(x-y)}\). Since \(W_f(x,p)=\sqrt{2/\pi}\,\widehat h_x(2p)\), the Fourier product rule and Young's inequality give
\[
 \int_{\mathbb R}|W_f(x,p)|\,dp
   =\frac{\|\widehat h_x\|_1}{\sqrt{2\pi}}
   \le \frac{\|\widehat f\|_1^2}{2\pi}.
\]
Here \(h_x\in L^1\) by Cauchy–Schwarz, and the two factors have integrable Fourier transforms because \(\widehat f\in L^1\). Outside \(H\), \(h_x=0\) almost everywhere. The inequality on the row is strict for almost every \(x\). For each Fourier argument \(v\) at which \((|\widehat f|*|\widehat f|)(v)>0\) is finite, the triangle inequality in the product formula would require the phase of \(e^{ix(2s-v)}\widehat f(s)\overline{\widehat f(v-s)}\) to be constant for almost all \(s\) on a set of positive measure. Equality at two distinct \(x\)'s would make \(e^{2i(x_1-x_2)s}\) constant on that set, which is impossible. By Fubini, almost every \(x\) has strict inequality for almost every \(v\) in the positive convolution set, which itself has positive measure. Integrating the row over \(H\) proves (1) with strictness.

For mixed states use the spectral decomposition and integral Minkowski for the square-root Husimi integral. If \(\rho=\sum_j\lambda_j |f_j\rangle\langle f_j|\), then \(G(\rho)^2\ge\sum_j\lambda_j G(f_j)^2\). The pure bounds make the Wigner series absolutely summable in \(L^1\) at finite \(G(\rho)\). The displaced-parity formula identifies its sum and any nonzero term supplies a strict gap. Phase-space rotations preserve \(L\) and \(G\). At infinite \(G\) the extended inequality is immediate.

## 2. Uniform high-photon bound from the midpoint distribution

For normalized states \(\rho_N\), suppose
\[
 \epsilon_N=\operatorname{Tr}\rho_N[(\hat n-N)/N]^2\longrightarrow0.
\]
The expectation is defined by the photon populations. Then
\[
 \limsup_{N\to\infty}\frac{L(\rho_N)}{\sqrt N}
 \ \le\ \kappa=\frac{\Gamma(3/4)}{\sqrt2\,\Gamma(5/4)}<\frac{24}{25}.                \tag{2}
\]
In particular this is uniform on every band of half-width \(M_N=o(N)\). It proves the conjectured strict inequality eventually for any such sequence with \(\liminf G(\rho_N)^2/\sqrt N>\kappa\). A sufficient explicit band criterion is \(G(\rho_N)^2\ge(24/25)\sqrt N\), or a population \(\rho_{jj}\ge77/100\) at any single level \(j\) in the band. No onset is specified.

### The square as a probability measure

For a pure state the inner interference formula gives \(4(W*W)(2r)=2\pi W(r)^2\). In these coordinates the product inside the convolution is the Wigner overlap of the state with its reflection about \(r\), divided by \(2\pi\). The reflected state is \(D(2r)\Pi f\) and its squared overlap is \(\pi^2 W(r)^2\), by displaced parity. This also checks the scale. Since \(Q=W*\gamma_{1/2}\), with \(\gamma_v\) the planar Gaussian of coordinate variance \(v\), the probability \(P(dr)=2\pi W(r)^2 dr\) satisfies
\[
 P*\gamma_{1/4}=\operatorname{Law}((U+V)/2),\qquad U,V\ \text{independent with law }Q.
                                                                            \tag{3}
\]
The interference identity is prior work. For \(L^2\) Wigner functions the convolution with itself exists by Cauchy–Schwarz. Averaging the displaced argument over \(\gamma_{1/2}\) in each factor commutes with the overlap integral because its absolute integral is bounded by \(\|W\|_2^2\), uniformly in both shifts. Thus the smoothed identity does not require \(W\in L^1\) in advance. [Van Herstraeten and Cerf, Eq. (22)](https://arxiv.org/html/2411.05562#S4) · [Royer's parity formula](https://doi.org/10.1103/PhysRevA.15.449)

Scale by \(r=\sqrt{2N}\,z\), and denote the density of the scaled \(P\) by \(p_N\). The left side of (3) in scaled coordinates is \(p_N\) smoothed by a Gaussian with variance \(1/(8N)\). For a normalized pure band vector with coefficients \(c_j\), or any normalized pure vector of finite \(\epsilon_N\), the radial variable \(Y=|U|^2/2\) has the mixture of \(\operatorname{Gamma}(j+1,1)\) laws with weights \(|c_j|^2\) by angular integration of its Bargmann expansion. Given \(j\), the mean and variance of \(Y\) are both \(j+1\). The assumption implies \(Y/N\to1\) in mean square and \(\mathbb E(Y/N)^2\to1\), using the conditional variance identity and \(\mathbb E(j/N-1)^2\to0\). Every subsequence of the scaled Husimi laws therefore has a further weak limit \(\nu\) on the unit circle. Independence, (3), and the vanishing Gaussian show along that subsequence that \(p_N\,dz\) tends weakly to the midpoint law of \(\nu\otimes\nu\). Indeed Jensen applied first to the added Gaussian in (3), then to the midpoint, shows \(\int |z|^4 p_N(z)dz\le\mathbb E(Y/N)^2\). This gives tightness before smoothing, and hence the same weak limit.

### Upper semicontinuity and the midpoint Jacobian

One has \(L/\sqrt N=\pi^{-1/2}\int\sqrt{p_N}\,dz\). The contribution outside \(|z|\le R\) to the integral of \(\sqrt{p_N}\) is at most \((\int |z|^4p_N)^{1/2}\sqrt\pi/R\) by Cauchy–Schwarz. On each disk of radius \(R>1\), the limiting measure gives zero mass to the boundary and the restricted measures converge weakly. Their affinity with Lebesgue measure is upper semicontinuous. For completeness, for finite measures \(\mu,\lambda\) on a compact disk this affinity is
\[
 \int\sqrt{\frac{d\mu}{d(\mu+\lambda)}\frac{d\lambda}{d(\mu+\lambda)}}\,d(\mu+\lambda)
 =\inf_{b>0,\ b\ {\rm continuous}}\frac12\left(\int b\,d\mu+\int b^{-1}d\lambda\right).
\]
Pointwise minimization proves the equality for measurable \(b\) by first clipping the minimizers to \([1/m,m]\) and then letting \(m\to\infty\). To replace each clipped \(b\) by continuous functions, use \(L^1(\mu+\lambda)\) density and clip again. The reciprocal is Lipschitz on \([1/m,m]\). The infimum of the corresponding continuous functions of the measure is upper semicontinuous. Let \(R\to\infty\) using the tail bound.

Write the absolutely continuous part of \(\nu\) as \(f(t)d\omega(t)\) with \(d\omega(t)=dt/(2\pi)\). The map \((t,s)\mapsto(e^{it}+e^{is})/2\) has Jacobian \(|\sin(t-s)|/4\) and is two-to-one off the origin and boundary of the disk. It is Lipschitz on the angular square and maps product measures with a singular factor onto singular measures, since they are carried by a planar null set. The area formula gives the absolutely continuous density at a midpoint as \(2 f(t)f(s)/(\pi^2|\sin(t-s)|)\). Thus along this subsequence
\[
 \limsup\frac{L}{\sqrt N}\ \le\
 \sqrt{\frac{\pi}{2}}\iint K(t-s)\sqrt{f(t)f(s)}\,d\omega(t)d\omega(s),
 \qquad K(u)=|\sin u|^{1/2}.                                                     \tag{4}
\]
In particular a purely singular \(\nu\) gives \(L=o(\sqrt N)\) on the subsequence. Define \(k_0=\int K\,d\omega=\Gamma(3/4)/(\sqrt\pi\,\Gamma(5/4))\). All nonconstant Fourier coefficients of \(K\) are nonpositive: expand \(K(u)=2^{-1/4}(1-\cos 2u)^{1/4}\) as \(2^{-1/4}[1-\sum_{m\ge1}b_m\cos^m 2u]\), with \(b_m=(-1)^{m-1}\binom{1/4}{m}>0\) and \(\sum b_m=1\). Each power of the cosine is a trigonometric polynomial with nonnegative Fourier coefficients whose sum is one. This yields an absolutely summable Fourier expansion. For any finite positive measure \(\eta\) on the circle,
\[
 \iint K(t-s)d\eta(t)d\eta(s)\le k_0\,\eta(\mathbb T)^2.
\]
Apply this with \(d\eta=\sqrt f\,d\omega\), whose total mass is at most one. Since every subsequence has a further subsequence to which the argument applies, the pure-state bound (2) follows. For the explicit constants the equivalent series \(K=(1-\cos^2 u)^{1/4}\) gives the rational upper bound \(k_0\le1-\sum_{m=1}^{256} b_m\binom{2m}{m}/4^m<77/100\). The replay also checks that this rational upper bound times \(\sqrt{11/7}\) is less than \(24/25\).

For mixed states use normalized spectral vectors of weights \(\lambda_i\), with \(d_i=\langle[(\hat n-N)/N]^2\rangle_i\). Then \(\sum_i\lambda_i d_i=\epsilon_N\). The pure argument holds uniformly over \(d_i\le\sqrt{\epsilon_N}\) by a sequential contradiction. The remaining weights sum to at most \(\sqrt{\epsilon_N}\). For every pure component with finite \(d_i\), (3) bounds \(\int |z|^4p_N\le\sum_j |c_j|^2(j+1)(j+2)/N^2\le18+2d_i\). The weighted Cauchy–Schwarz inequality using \((1+|z|^4)^{-1}\), whose integral is \(\pi^2/2\), gives \(L/\sqrt N\le\sqrt{\pi/2}\sqrt{19+2d_i}\). Cauchy–Schwarz in the weights makes the discarded contribution to \(L/\sqrt N\) at most \(\sqrt{\pi/2}\sqrt{\sqrt{\epsilon_N}(19+2\epsilon_N)}=o(1)\). These bounds also justify absolute \(L^1\) convergence of the spectral Wigner series at each sufficiently large \(N\). This proves (2) for mixed states.

Finally \(G(\rho)\ge\sqrt{\rho_{jj}}\,g_j\), with \(g_j=2^{j/2}\Gamma(1+j/2)/\sqrt{j!}\). In the Hilbert-space vector of coherent amplitudes of a spectral decomposition, extract the \(j\)th angular Fourier coefficient and apply the integral triangle inequality on each radius before integrating radially. The coefficient vector has norm \(\sqrt{\rho_{jj}}\,e^{-r^2/2}r^j/\sqrt{j!}\) at coherent radius \(r\). Stirling gives \(g_j^2\sim\sqrt{\pi/2}\sqrt j\). For band populations with \(j/N\to1\), the ratio \(k_0<77/100\) now gives the announced sufficient condition. The same conclusion holds under the moment hypothesis if a population is at least \(77/100\), since then its index necessarily satisfies \(j/N\to1\).

## 3. Exact sub-square-root bandwidth limit and a radial improvement

The exact limit for any integer \(M_N\ge0\) with \(M_N=o(\sqrt N)\) is
\[
 \lim_{N\to\infty}S(N,M_N)=c_0=\frac{8\Gamma(3/4)^2}{\pi^{5/2}}
                           =0.6867250603888\ldots.                               \tag{5}
\]
Use the Round 6 reconstruction with arbitrary fixed squeeze parameter \(0<\sigma<1\), so that \(\lambda=(1-\sigma^2)/(1+\sigma^2)\), \(d=1-\lambda>0\), and \(A_\sigma=(\sigma^{-2}-\sigma^2)^2/4\). The proof of its equation (4) uses only \(d>0\) and fixed \(\sigma\); for \(M=o(\sqrt N)\) its exponential inverse bound tends to one. The coefficient measure therefore satisfies \(\|b\|_1^2\le(2\sigma+o(1))G^2\). Its uniform real dyad bound is \(\max\{1,(2/\pi)(1+A_\sigma\sin^2\delta)^{1/4}\}+o(1)\). Since \((1+x)^{1/4}\le 1+x^{1/4}\), the expectation against the same positive probability in both angles is at most \(1+(2/\pi)A_\sigma^{1/4} k_0+o(1)\) by the kernel inequality above. Thus the limsup is at most \(2\sigma+(2\sqrt2/\pi)\sqrt{1-\sigma^4}\,k_0\). Take \(\sigma\downarrow0\) after the limsup in \(N\); the reflection formula for \(\Gamma\) gives \(c_0\). For the opposite bound, the number state at \(N\) belongs to every band. Its Wigner norm is \(\tfrac12\int_0^\infty e^{-u/2}|L_N(u)|du\). Aptekarev–Tulyakov's Theorem 1(b) at \((\alpha,p,\beta)=(0,1/2,0)\) and Stirling for \(g_N\) yield \(L/G^2\to c_0\). The mixed supremum equals the pure supremum by spectral decomposition and Minkowski. [Laguerre norm asymptotic](https://www.mathnet.ru/links/9f124a61099793d31d1ca4dd637fa655/rm9678_eng.pdf)

For fixed \(C\), one can spend part of the radial Husimi average on undoing the angular smoothing. In Round 6 notation let \(R=\sqrt N\), \(h\) be its trigonometric polynomial and \(K_N*\) the convolution by \(H_N/k_N\). Define
\[
 D_N h(t)=\mathbb E\, h(t-iT),\qquad T=\log(r/R)
\]
under the radial probability \(a_N(r)r\,dr/g_N\). Direct averaging gives \(\|D_N h\|_1\le G/g_N\). On \(|j|\le C R\), the imaginary translation at \(T=s/R\) has operator norm at most \(e^{C|s|}\) by Round 6's derivative bound. The density of \(RT\) converges to \(\pi^{-1/2}e^{-s^2}\) in weighted \(L^1(e^{C|s|}ds)\). To see this set \(x=N/2\). The unnormalized density is \(\exp[(N+2)s/R-x(e^{2s/R}-1)]\) and its normalization tends to \(1/\sqrt\pi\) by Stirling for \(\Gamma(x+1)\). It converges locally uniformly. At each fixed real \(u\), its moment \(\mathbb E e^{uRT}=x^{-uR/2}\Gamma(x+1+uR/2)/\Gamma(x+1)\) tends to \(e^{u^2/4}\), also by Stirling with the shift \(uR/2\). The bounded moments at \(\pm(C+1)\) give uniform weighted tails. Consequently \(D_N\) differs in \(L^1\) operator norm by \(o(1)\) from the multiplier \(e^{j^2/(4N)}\).

The product \((K_N*)D_N\) now differs by \(o(1)\) in operator norm from the multiplier \(e^{-(1/d-1/2)j^2/(2N)}\), using Round 6's real Gaussian kernel approximation and boundedness of both factors for fixed \(C\). Its inverse is bounded by \((1+o(1))e^{(1/d-1/2)C^2/2}\) by the same derivative estimate and Neumann argument. The two multipliers commute. Solving the reconstruction equation in the form \((K_N*)D_N b=(a_N(R)/k_N) D_N h\) now replaces \(1/d\) in the squared reconstruction estimate by \(1/d-1/2\). With \(\sigma=1/3\) and the same dyad estimate as Round 6 this gives
\[
 \limsup_{N\to\infty}S(N,\lfloor C\sqrt N\rfloor)\le B_0 e^{(9/2)C^2}.
                                                                            \tag{6}
\]
It proves eventual strictness for \(C<C_{**}=\sqrt{10/9}\,C_*=0.224140261976432\ldots\) and a limsup at most one at the endpoint. This improves the estimate for the unrestricted band by a finite amount. It uses the same analytic mixed-state lift and gives no explicit onset.

## 4. Literature re-check and verification

On 2026-11-26, before the new estimates, I reopened the source paper, searched its identifier and title with proof, counterexample, photon band, midpoint, compact support and quadrature, and checked arXiv, GitHub including openai/math, Zenodo, Preprints.org, OpenReview, Hexagon, ResearchGate, Google Scholar and author-site indexed results. OpenAlex returned zero indexed citations and Zenodo zero exact identifier hits. Scholar and other web-index checks have incomplete coverage. Physics-Workbench main was a924c28 and its research head advanced from d714648 to 8d75c66. The new Wigner-related entries are coherent-band and triple campaign batches. The inspected coherent-band entry is marked screen_only. The final reference check put Physics-Workbench research at 25c8fb7, adding another coherent-band and triple batch, and LAIF main at db80f77, whose delta since 107b0dc concerns a different problem. LAIF gh-pages was ec9f571. Its prior fixed-cutoff locality result remains distinct. The midpoint argument uses the established interference formula and the compact-support argument uses the standard Wigner support property. The sources checked did not contain (1)–(2), the \(o(\sqrt N)\) band supremum limit, or (6). The number-state limit underlying (5) is classical. Search coverage supports only this limited novelty statement. [Original paper](https://arxiv.org/html/2611.30969v1) · [OpenAlex](https://api.openalex.org/works/W7239408307) · [Zenodo identifier query](https://zenodo.org/api/records?q=%222611.30969%22) · [Physics-Workbench research delta](https://github.com/shunyaekam/Physics-Workbench/compare/d714648...8d75c66) · [Band batch](https://github.com/shunyaekam/Physics-Workbench/blob/8d75c66/campaign/coherent-bands/00000170.json) · [LAIF theorem](https://github.com/ssenge/LAIF/blob/107b0dc/laif/phase-space-negativity-local-maximality/README.md) · [Final Physics-Workbench delta](https://github.com/shunyaekam/Physics-Workbench/compare/8d75c66...25c8fb7) · [Final LAIF delta](https://github.com/ssenge/LAIF/compare/107b0dc...db80f77) · [Prior compact-support analysis](https://www.sciencedirect.com/science/article/abs/pii/S1386947709002422)

Replay from this folder:

~~~sh
OPENBLAS_NUM_THREADS=1 'python3' -B round7_check.py --screen
~~~

The default replay uses exact rational bounds for \(\pi\), the inverse hyperbolic tangent series for \(-\log B_0\), the kernel mean and the strip comparison. It brackets both \(C_*\) and \(C_{**}\) in one interval of length \(10^{-55}\). The optional binary64 replay checks four characteristic values in (3) for a non-even complex Fock vector, with maximum discrepancy \(4.44\times10^{-16}\). It checks the radial moment approximation and screens nine compactly supported wavefunctions and four high-band vectors. No sampled ratio exceeded one. The largest simulated strip and band ratios were 0.430055 and 0.717257, respectively, rounded upward. The screen uses NumPy 2.5.5 FFTs. Context7 returned a quota error, so I checked the versioned source and installed API docstrings. These numerical checks carry no integration error enclosure and are not used for the bounds. [NumPy 2.5.5 FFT documentation](https://github.com/numpy/numpy/blob/v2.5.5/numpy/fft/__init__.py#L79)

The prescribed independent Astra review exited during app-server initialization with “Operation not permitted”. I checked the analytic derivations against the independent Fourier-grid identities and exact scalar replay locally. Independent referee and Lean checks remain outstanding.

The high-band estimate (2) is on the scale \(\sqrt N\), while the displaced witnesses of Round 5 may have bounded \(G\) on arbitrarily high bands. Equation (4) loses fine angular information under weak convergence. The remaining direction is to control the localized midpoint contribution on the angular scale \(1/\sqrt N\) and compare it to the Husimi integral there. No counterexample or unrestricted equality theorem was obtained.
