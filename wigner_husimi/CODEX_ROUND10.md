PARTIAL RESULT
Proved a uniform strict Wigner–Husimi bound at high photon number for every fixed band half-width C√N with C < 3√2/10, including sequences with escaping Husimi mass.
Wider fixed-width multiples, the outstanding finite positive Fock pairs, and the unrestricted inequality and equality classification remain open.

## Scope and Round 9 referee corrections

Use the physical coordinates of [STATEMENT.md](STATEMENT.md). For pure vectors write \(A_f(z)=\langle z|f\rangle\), \(G(f)=(4\pi)^{-1}\int|A_f(z)|\,d^2z\) and \(L(f)=\|W(f,f)\|_1\). For states \(G(\rho)=(8\pi)^{-1/2}\int\sqrt{Q_\rho}\). Let \(P_{N,C}\) project onto \(|n-N|\le C\sqrt N\). For each fixed \(0\le C<3\sqrt2/10\), we prove
\[
 \limsup_{N\to\infty}
 \sup_{\substack{\rho\ge0,\;\operatorname{Tr}\rho=1\\P_{N,C}\rho P_{N,C}=\rho}}
 \frac{L(\rho)}{G(\rho)^2}\ \le\ \frac{313}{100\pi}\ <\ \frac{997}{1000}.   \tag{1}
\]
This implies strictness for all sufficiently large \(N\), with a nonexplicit onset depending on \(C\). It allows arbitrary coherences, with no bound on \(G\) and no tightness assumption on the band states.

The [Round 9 referee](REVIEW_of_CODEX_ROUND9.md) upheld the main derivations. The derivative on its line 72 is \(\|\partial_e W(f_i,f_j)\|_1\). Its fixed-\(C\) strictness on line 105 for \(C\le\sqrt\pi/(2\sqrt2)\) requires tightness of the coherent-amplitude measures after rotation and displacement. Its separated-packet equality requires separated unordered midpoints. The referee's three-coherent-state control has separated limit \((3+12/\pi)/9\) and colliding limit \([7/3+(8+2\sqrt3)/\pi]/9\). The rational checks certify the scalar thresholds and the centered Poisson moment identity on the vacuum. The clipped-polynomial computation checks a scalar expectation. Strong \(G\)-convergence of the spectral multiplier is established by the proof of Round 9 Eq. (8). The numerical diagnostics and priority search have separate evidentiary status from the proof.

The referee traces the squeezed Gaussian determinant and \(2/\pi\) averaging to [Round 6](CODEX_ROUND6.md), and the displaced number operator and witness-dependent transfer to [Round 5](CODEX_ROUND5.md). Round 9 treats the finite-family separation functional, explicit packet criteria and specified-width embedding and inverse localization. This round replaces the extraction of a single weak profile with an angular partition of coherent synthesis. It controls the mass left outside any fixed finite list of packets.

## 1. Cross Wigner estimates for two short, rotated profiles

Set \(h=3/10\). Suppose \(f,g\) have finite \(G\) and position support in \([-h,h]\). Use the unitary Fourier transform and \(U_\theta=e^{i\theta\hat n}\). We show
\[
 \|W(f,g)\|_1\le d\,G(f)G(g),\qquad d=\frac{4h}{\sqrt\pi},
 \qquad
 \|W(f,U_\theta g)\|_1\le K\,G(f)G(g),\qquad K=\frac{313}{200}.           \tag{2}
\]
Here \(W(f,g)(x,p)=\pi^{-1}\int f(x+y)\overline{g(x-y)}e^{-2ipy}\,dy\). Integrate the coherent amplitude with its Weyl scalar phase removed over its position coordinate, and use the Gaussian integral and triangle inequality. This gives \(\|\widehat f\|_1\le2\pi^{1/4}G(f)\) and the same for \(g\), as in [Round 7 §1](CODEX_ROUND7.md#1-states-supported-in-a-short-interval-of-one-quadrature). At each \(x\) the product rule bounds the Fourier \(L^1\)-norm of \(f(x+\cdot)\overline{g(x-\cdot)}\) by \((2\pi)^{-1/2}\|\widehat f\|_1\|\widehat g\|_1\). The absolute Wigner row has integral at most \((2\pi)^{-1}\|\widehat f\|_1\|\widehat g\|_1\) and vanishes outside \([-h,h]\). Integration gives the first bound in (2).

We use the Fourier-algebra Bernstein estimate \(\|\widehat{x^m f}\|_1\le h^m\|\widehat f\|_1\) for integers \(m\ge0\). Expand \(it\) on \([-1,1]\) in the basis \(e^{i\pi(k+1/2)t}\), \(k\in\mathbb Z\). Integration gives coefficients \((-1)^k/[\pi^2(k+1/2)^2]\). The series converges absolutely and agrees with \(it\) by completeness and continuity. At \(t=1\) all terms have phase \(i\), so the absolute coefficients sum to one. Multiply \(f\) by the series at \(t=x/h\), use the triangle inequality for the translated Fourier transforms, and iterate. The resulting two-variable monomial estimate for \(u^a v^b f(u)\bar g(v)\) is \(h^{a+b}\|\widehat f\|_1\|\widehat g\|_1\) in Fourier \(L^1\). Power series used below converge in Fourier \(L^1\) by these estimates and agree with the pointwise products by uniform convergence on the support.

Put \(s=|\sin\theta|\) and \(c=|\cos\theta|\). Two estimates give the second bound in (2).

**Gaussian synthesis.** Set \(\sigma=1/2\) and \(v_\sigma(x)=e^{-x^2/(2\sigma^2)}\). Write \(f=v_\sigma F\) with \(F=e^{x^2/(2\sigma^2)}f\). The monomial bound gives \(\|\widehat F\|_1\le e^{h^2/(2\sigma^2)}\|\widehat f\|_1\). Fourier inversion synthesizes \(f\) from frequency translates of \(v_\sigma\) with coefficients \((2\pi)^{-1/2}\widehat F\), and likewise for \(g\). Independent displacements of the windows change the cross Wigner by a phase and a translation, preserving its norm. For the common Gaussian, \(\|v_\sigma\|_2^2=\sqrt\pi\,\sigma\) and the normalized covariance is \(V=\tfrac12\operatorname{diag}(\sigma^2,\sigma^{-2})\). Round 9 §2 gives the cross norm of the unit windows as \(\det(V+R_\theta V R_\theta^T)^{1/4}\). Direct expansion gives determinant \(1+(\sigma^{-2}-\sigma^2)^2s^2/4\). The synthesis integrals converge in \(G\) by absolute integrability and displacement isometry. The bilinear bound \(\|W(u,v)\|_1\le2G(u)G(v)\) from Round 9 Eq. (1) allows taking the cross Wigner under both integrals. Applying the coherent Fourier bounds, the prefactor is \((2\pi)^{-1}(4\sqrt\pi)(\sqrt\pi\,\sigma)=2\sigma\) and the exponential factor is \(e^{h^2/\sigma^2}\). Thus
\[
 \frac{\|W(f,U_\theta g)\|_1}{G(f)G(g)}
 \le e^{4h^2}(1+225s^2/64)^{1/4}.                                     \tag{3}
\]

**Fractional Fourier kernel.** For \(s>0\) the oscillator rotation kernel has magnitude prefactor \((2\pi s)^{-1/2}\) and quadratic phase \([\cos\theta(y^2+v^2)-2yv]/(2\sin\theta)\), up to a common sign and constant phase, by the Mehler formula for the oscillator group. Substitute its conjugate at \(y=2x-u\) in the Wigner integral with \(u=x+y_{\rm Wigner}\). The integrals in \(u,v\) are absolutely convergent by compact support. After taking modulus the result is \(2/\sqrt{2\pi s}\) times the absolute unitary two-variable Fourier transform of \(f(u)\bar g(v)\) times a chirp. The coefficients in the chirp exponent have absolute magnitudes \(c/(2s),c/(2s),1/s\) on \(u^2,v^2,uv\). The two Fourier arguments are \(2p\pm2x\cot\theta\) and \(\pm2x/\sin\theta\), with absolute Jacobian \(4/s\). These follow by expanding \((2x-u)^2\) and \((2x-u)v\). By the monomial estimate the transform's \(L^1\)-norm is at most \(e^{h^2(1+c)/s}\|\widehat f\|_1\|\widehat g\|_1\). Using the Jacobian and the coherent Fourier bounds gives
\[
 \frac{\|W(f,U_\theta g)\|_1}{G(f)G(g)}
 \le \sqrt{2s}\,\exp[h^2(1+\sqrt{1-s^2})/s].                           \tag{4}
\]

Use (3) for \(s\le1/3\) and (4) for \(s\ge1/3\). The exact replay checks the fourth power of (3) at \(1/3\) against \(K^4\). For (4), \((1+\sqrt{1-s^2})/s\) decreases on \((0,1]\). The replay checks the squared upper bound \(2b\exp[2h^2(1+\sqrt{1-a^2})/a]<K^2\) on each consecutive interval \([a,b]\) of step \(1/3000\) from \(1/3\) to \(1\). This proves (2). We will use \(d<2K/\pi<997/1000\). The first inequality follows from \(4h\sqrt\pi<2K\) using \(\pi<4\), and the second is in the exact replay. [Exact scalar check](round10_check.py)

## 2. Angular coherent-state partition

First control radial tails relative to \(G(f)\). Put \(r=|z|\), \(r_N=\sqrt{2N}\), and let \(m,n\) be the least and greatest allowed photon indices. After removing \(e^{-r^2/4}\), the coherent amplitude is a polynomial in \(r e^{-i\theta}\) with exponents in \([m,n]\). For its circle mean of the modulus \(M(r)\), \(M(r)/r^m\) is nondecreasing by subharmonic circle-mean monotonicity. Also \(M(r)/r^n\) is nonincreasing by applying that fact to the reversed polynomial at \(1/r\). Thus the probability law with density proportional to \(r e^{-r^2/4}M(r)\) is stochastically between the laws with \(M(r)=r^m\) and \(M(r)=r^n\). Indeed a nondecreasing density ratio has nonnegative covariance with an upper-tail indicator under its reference law, by the two-independent-copy covariance formula. A nonincreasing ratio has the opposite sign.

In the reference laws \(r^2/4\) is gamma of shape \(m/2+1\) or \(n/2+1\) with unit scale, so both the mean and variance equal the shape. The event \(|r-r_N|>B\) implies \(|r^2/4-N/2|>B r_N/4\). Let \(\tau_N(B)\) be the supremum of this relative radial tail over nonzero band vectors. By the stochastic comparisons and Chebyshev,
\[
 \limsup_{N\to\infty}\tau_N(B)\le \frac{4}{(B/\sqrt2-C)^2}
 \qquad(B>\sqrt2 C).                                                   \tag{5}
\]
For either reference law the deviation from its mean is at least \(\tfrac12(B/\sqrt2-C)\sqrt N-1\), and its variance is \(N/2+O_C(\sqrt N)\). The two one-sided tails each contribute at most \(2/(B/\sqrt2-C)^2\) in the limsup.

Fix a scale \(T>0\) along the circle. For large \(N\), let \(J=\lfloor2\pi r_N/T\rfloor\), \(\delta=2\pi/J\) and \(z_j=R_{\theta_j}(r_N,0)\), \(\theta_j=j\delta\), \(0\le j<J\). Nonnegative periodic linear hats \(\varphi_j\) centered at \(\theta_j\) with support of angular radius \(\delta\) sum to one and satisfy
\[
 \sum_j|\varphi_j(\theta)-\varphi_j(\phi)|\le 2d_{\mathrm{circ}}(\theta,\phi)/\delta .
\]
This follows by integrating the sum of the absolute slopes along a shortest arc. Define \(T_\varphi f=\int\varphi(v)A_f(v)|v\rangle\,d^2v/(2\pi)\) for bounded symbols and \(T_j=T_{\varphi_j(\arg v)}\). Coherent resolution gives \(\sum_j T_j f=f\). Since \(G(|v\rangle)=1\), each synthesis has \(G(T_\varphi f)\le(2\pi)^{-1}\int|\varphi(v) A_f(v)|\,d^2v\). These are Banach-space integrals. Completeness in \(G\) follows from \(\|f\|_2\le2G(f)\) in Round 9 and from Fatou applied to coherent amplitudes of differences between members of a \(G\)-Cauchy sequence and its \(L^2\)-limit.

In fact the sum of localization norms satisfies, uniformly over the band,
\[
 \sum_j G(T_j f)\le [1+O(T^{-1})+o_N(1)]G(f).                          \tag{6}
\]
Compare \(A_{T_j f}(z)\) to \(\varphi_j(\arg z)A_f(z)\) using coherent reproduction. Their difference has factor \(\varphi_j(\arg v)-\varphi_j(\arg z)\) under the integral, with kernel modulus \(e^{-|z-v|^2/4}\). If \(|v|\ge r_N/2\), the angular distance is at most \(\pi |z-v|/|v|\), by comparing the normalized vectors and using the chord bound for angle. The summed symbol differences are therefore at most \(4\pi|z-v|/(r_N\delta)\). Integrating the Gaussian first moment and using \(r_N\delta\to T\) gives the \(O(T^{-1})G(f)\) error. If \(|v|<r_N/2\), the summed differences are at most 2. Since the Gaussian kernel integrates to \(4\pi\), the exceptional error is at most \(4G(f)\) times the relative input mass there. This tends uniformly to zero by (5), first bounding it by the tail at any fixed \(B\) for \(r_N>2B\), then sending \(B\to\infty\). The main term is exactly \(G(f)\) after summing the hats.

Choose real \(\chi\in C_c^\infty((-\sqrt2 h,\sqrt2 h))\) equal to one on \([-C,C]\), and write \(S_N=\chi((\hat n-N)/\sqrt N)\). Let \(\chi(x)=\int a(t)e^{itx}\,dt\) with \(\int(1+|t|)|a(t)|\,dt<\infty\). Then \(G(S_N b)\le\|a\|_1 G(b)\), by spectral calculus and rotation isometry. Since \(S_N f=f\) for band vectors, apply Fourier inversion to the commutators \([S_N,T_j]f\). Covariance \(U_uT_\varphi=T_{\varphi\circ R_{-u}}U_u\) and \(u=t/\sqrt N\) bound the sum of the symbol variations by \(2|u|/\delta\). The synthesis bound gives
\[
 \sum_j G(S_N T_j f-T_j f)
 \le \frac{4G(f)}{\delta\sqrt N}\int |t a(t)|\,dt
 = O_\chi(T^{-1})G(f).                                                \tag{7}
\]

Let \(q_j\) be the synthesis \(T_j f\) restricted to input \(\big||v|-r_N\big|\le B\). The total \(G\)-norm of the difference from \(T_jf\) is at most \(2\tau_N(B)G(f)\). Let \(b_j\) denote the absolute coefficient mass of \(q_j\), including the factor \((2\pi)^{-1}\), so \(\sum_j b_j\le2G(f)\). In recentered coordinates \(D(-(r_N,0))U_{-\theta_j}\), the synthesis for \(q_j\) has centers in the fixed ball of radius \(B+2T\), by \(|v-z_j|\le B+r_N\delta\); its scalar Weyl phases leave \(b_j\) unchanged.

In those coordinates replace the conjugated \(S_N=\chi((\hat n-N)/\sqrt N)\) by multiplication by \(\chi(\sqrt2 X)\), \(Xf(x)=xf(x)\). More precisely let
\[
 h_j=\chi(\sqrt2 X)D(-(r_N,0))U_{-\theta_j}q_j,\qquad
 F_j=D(z_j)U_{\theta_j}h_j .
\]
Each \(h_j\) is supported in \([-h,h]\). The replacement has \(G\)-error \(o_N(1)b_j\), uniformly at fixed \(T,B,\chi\). To see this, the recentered multiplier is \(\chi(A_N)\) with \(A_N=D(-(r_N,0))(\hat n-N)D((r_N,0))/\sqrt N\), since \(S_N\) commutes with rotations. Round 9 Eq. (8) proves strong convergence in \(G\) to \(\chi(\sqrt2 X)\). The proof uses \(e^{itA_N}=e^{iN(\sin u-u)}D(R_u(r_N,0)-(r_N,0))U_u\) with \(u=t/\sqrt N\), and Fourier inversion. Both multipliers have \(G\) operator norm at most \(\|a\|_1\), for the limiting operator by its Fourier integral of momentum displacements. Hence convergence is uniform on the compact family of coherent vectors in the ball, by a finite net and strong continuity of displacements in \(G\). Integration against the coefficient mass gives the error. Together with (7) and the radial truncation,
\[
 \sum_j G(F_j-T_j f)\le
 [O_\chi(T^{-1})+2\|a\|_1\tau_N(B)+o_N(1)]G(f).                       \tag{8}
\]
In particular \(F=\sum_jF_j\) satisfies
\[
 G(f-F)\le\epsilon_{N,T,B}G(f),\qquad
 \sum_j G(F_j)\le(1+\epsilon_{N,T,B})G(f),\qquad
 \lim_{T,B\to\infty}\limsup_{N\to\infty}\epsilon_{N,T,B}=0.             \tag{9}
\]
Here \(\epsilon_{N,T,B}\) is nonnegative and uniform over the band by (5), (6) and (8). This estimates the total error even if the coherent mass spreads across a growing number of sectors.

## 3. Near and far interference

At fixed \(T,B,\chi\), the profiles \(h_j/b_j\) with \(b_j>0\) lie in the closed absolutely convex hull of \(\{\chi(\sqrt2 X)|v\rangle: |v|\le B+2T\}\). This hull is compact in \(G\). A finite net for the generating set approximates its hull to the same accuracy by an absolutely convex compact set in finite dimension, and completeness gives compactness of the closure. The rotated profiles \(U_{\theta_j}h_j/b_j\) also lie in a compact set, by joint strong continuity on the compact rotation group. Their cross Wigner functions therefore form a precompact family in \(L^1\) by bilinear continuity from Round 9 Eq. (1). The uniform \(L^1\) translation modulus \(\omega(\eta)\) of that family tends to zero as \(\eta\downarrow0\), by a finite net and continuity of translations in \(L^1\). A zero \(b_j\) gives a zero summand.

Put \(\lambda=2K/\pi\) and fix \(D>0\). Each diagonal term contributes at most \(d\,G(F_j)^2\) by (2). For pairs \(|z_i-z_j|\le D\), the angle difference tends uniformly to zero modulo \(2\pi\) as \(N\to\infty\). Remove the displacements and common rotation by cross-Wigner covariance. Uniform strong rotation continuity on the normalized compact family lets us compare \(W(h_i,U_{\theta_j-\theta_i}h_j)\) with \(W(h_i,h_j)\) at \(L^1\) cost \(o_N(1)b_i b_j\). The real cross term contributes at most \(2d\,G(F_i)G(F_j)+o_N(1)b_i b_j\).

For \(|z_i-z_j|>D\), the displaced cross Wigner is the undisplaced envelope translated to the midpoint and modulated at frequency of length \(|z_i-z_j|\), up to a constant phase. Round 9 Eq. (2) compares the \(L^1\)-norm of its real part to \(2/\pi\) times the norm of the envelope, with error at most its translation modulus at radius \(\pi/D\). This follows by translating to add a uniform carrier phase and using the period average of the absolute cosine. Applying the all-angle bound of (2), the real cross term contributes at most \(2\lambda G(F_i)G(F_j)+2\omega(\pi/D)b_i b_j\). This upper bound uses the triangle inequality even when midpoints coincide.

Use \(d<\lambda\) and \(\sum b_j\le2G(f)\). The error terms sum to at most \([o_N(1)+4\omega(\pi/D)]G(f)^2\). In particular
\[
 \frac{L(F)}{G(f)^2}
 \le \lambda(1+\epsilon_{N,T,B})^2+o_N(1)+4\omega(\pi/D).
\]
Also \(|L(f)-L(F)|\le 2(G(f)+G(F))G(f-F)\), which is \(O(\epsilon_{N,T,B}G(f)^2)\) when \(\epsilon_{N,T,B}\) is bounded. All estimates are uniform over the band. Take the limsup in \(N\) at fixed \(T,B,D,\chi\), then send \(D\to\infty\) at fixed \(T,B,\chi\), and finally send \(T,B\to\infty\) using (9). This proves (1) for pure states. For each \(N\), the pure supremum bounds the mixed ratio by the Wigner triangle inequality and integral Minkowski on a spectral decomposition, \(G(\rho)^2\ge\sum p_k G(f_k)^2\). This gives (1) for all band states.

## 4. Novelty and verification

On the task date (2026-11-26), I checked the original arXiv record and searched its identifier and title with “photon band”, “angular localization”, “Wigner Husimi”, “rotated quadratures”, “Bernstein”, and “profile decomposition”. Searches included arXiv, GitHub including openai/math, Zenodo, Preprints.org, OpenReview, Hexagon Math, ResearchGate, indexed Google Scholar and author-site results. I checked the public heads and deltas from the Round 9 referee's revisions. Physics-Workbench research was at 163eda5 and the new relevant coherent-band entry 179 was marked screen_only. The table of 54 excited pairs from the referee check was unchanged. The public Zenodo API returned zero exact-identifier hits. LAIF main was at 1503f59 with no change in its relevant fixed-cutoff locality directory. I found no public solution or matching uniform angular-localization band theorem in the sources checked. Private and unindexed results were outside the search. [Original paper](https://arxiv.org/abs/2611.30969) · [Physics-Workbench entry 179](https://github.com/shunyaekam/Physics-Workbench/blob/163eda5/campaign/coherent-bands/00000179.json) · [Zenodo identifier query](https://zenodo.org/api/records?q=%222611.30969%22) · [LAIF delta](https://github.com/ssenge/LAIF/compare/adc7a99...1503f59)

Coherent-state localization operators, oscillator rotation kernels and Fourier Bernstein inequalities are established tools. The closest external overlap found is Stra, Svela and Trapasso's profile decomposition and Wigner fringe averaging for \(L^p\)-concentration on finite-measure domains. The contribution here is the combination of a relative \(G\)-norm angular partition, short-support cross bounds for different quadratures, and summable interference estimates for the whole-plane Wigner–Husimi ratio on a growing spectral band. The search offers bounded evidence of novelty for that combination. [Time-frequency localization](https://sites.math.duke.edu/~ingrid/publications/ieee34-1988.pdf) · [Fractional Fourier transform](https://academic.oup.com/imamat/article-abstract/25/3/241/711477) · [Wigner concentration and separated profiles](https://arxiv.org/abs/2510.18683)

Replay from this folder with `'python3' -B round10_check.py --screen`. The script checks the angle constants on 2,000 intervals with exact rational arithmetic. Square roots are rounded up by an integer square root, exponentials are bounded from above by a degree-18 sum and geometric tail, and the bound on \(\pi\) uses opposite-sided Machin arctangent sums. The finite-grid diagnostics have no error enclosure. They reproduce the two radial polynomial monotonicities in a seven-offset example. The triangular-profile cross estimates at angles \(0.55,1.2,\pi/2\) were \(0.968717,1.289258,1.334918\) when normalized by the Fourier-based lower bounds on \(G\). Round 9's diagnostic was also replayed. The grids produced no verified counterexample. Astra exited during local app-server initialization with “Operation not permitted.” Independent referee and Lean verification of Round 10 remain pending.

The next target is the short-profile estimate (2) for larger position widths. The partition reduces the next width advance to an all-angle cross-Wigner cap below \(\pi/2\), together with a near-aligned cap below one. The general fixed-\(C\) problem and unrestricted equality classification remain open.
