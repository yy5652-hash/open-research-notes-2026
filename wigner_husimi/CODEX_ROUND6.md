PARTIAL RESULT
Proved a universal factor below 1.52 and the sharp inequality on all sufficiently high photon bands of half-width at most √N/5.
Open: arbitrary fixed multiples of √N, the unrestricted sharp bound and its equality case.

## Scope and Round 5 corrections

Use \(G=(8\pi)^{-1/2}\int\sqrt Q\), \(L=\int|W|\), and \(n=\operatorname{Tr}\rho\). A vector denotes its unnormalized projector. For the band \([N-M,N+M]\cap\mathbb N_0\), \(S(N,M)\) denotes the supremum of \(L/G^2\) over nonzero physical states. Round 5 reduced an unrestricted strict counterexample to bands of half-width \(C\sqrt N\) with a witness-dependent \(C\). Rounds 4 and 5 expanded certified subspaces but left the growing-width upper bound open. This round changes the method to symplectic Fourier estimation and reconstruction from rotated squeezed Gaussians. Neither result uses a numerical bound on the Laguerre kernels. [Statement](STATEMENT.md) · [Round 5 reduction](CODEX_ROUND5.md#3-a-high-photon-band-reduction-for-the-unrestricted-problem)

Both Round 5 referee qualifications apply. The deficit \(D(a+f)\ge u^2/40\) in its equation (8) is a finite-\(u=G(f)\) statement. For all vectors of the closed span write the equivalent extended inequality \(L(a+f)+u^2/40\le G(a+f)^2\). If \(u=\infty\), the triangle inequality with the constant \(a\) gives \(G(a+f)=\infty\). The explicit Fejér lower bound in Round 5 requires integer \(M\ge1\). At \(M=0\) there is just the number state, with \(S(N,0)=L(|N\rangle)/G(|N\rangle)^2\). [Independent Round 5 referee report](REVIEW_of_CODEX_ROUND5.md)

## 1. Universal phase estimate with a trace correction

For every positive trace-class single-mode state,
\[
 L(\rho)\ \le\ \frac4\pi G(\rho)^2+
                \frac{2(2\log2-1)}{\pi}\operatorname{Tr}\rho .
 \tag{1}
\]
Consequently \(L/G^2\le(2+4\log2)/\pi<38/25\). The trace correction becomes negligible as \(G^2/n\to\infty\).

For a pure vector set \(A(u)=\langle u|\psi\rangle\) in the coherent plane \(u=(x+ip)/\sqrt2\), and \(a=|A|\). Then \(\int a=2\pi G\) and \(\int a^2=\pi n\), with planar Lebesgue measure. Assume \(0<G<\infty\). The coherent resolution of displaced parity gives the Wigner density relative to the coherent plane measure as
\[
 \widetilde W(z)=\frac{2}{\pi^2}
 \int e^{-i\Im(\bar u v)} A(u)\overline{A(v)}\,d^2s,
 \qquad u=z+s,\quad v=z-s .
\]
This follows from \(D(z)|s\rangle=e^{-i\Im(\bar z s)}|z+s\rangle\) and \(\Im(\bar u v)=-2\Im(\bar z s)\). Exchanging \(s\) with \(-s\) conjugates the integrand. Let \(U,V\) be independent with density \(a/\int a\), and \(\Theta=\arg A(U)-\arg A(V)-\Im(\bar U V)\). We can first take the real part and then bound its absolute value. The planar pair Jacobian \(d^2z\,d^2s=d^2u\,d^2v/4\) yields
\[
 L(\psi)\le 2G^2\,\mathbb E|\cos\Theta|.
\]
For integer \(k\ge1\), put \(F_k(u)=a(u)e^{2ik\arg A(u)}\) where \(a>0\), and set it to zero elsewhere. The numerator of \(\mathbb E e^{2ik\Theta}\) is the bilinear form with \(F_k(u)\overline{F_k(v)}\) and kernel \(e^{-2ik\Im(\bar u v)}\). This kernel acts on the plane as the ordinary unnormalized Fourier transform composed with a rotation and dilation by \(2k\). Its \(L^2\) operator norm is \(2\pi/(2k)=\pi/k\). Plancherel and Cauchy–Schwarz thus give
\[
 \left|\mathbb E e^{2ik\Theta}\right|
 \le \frac{(\pi/k)\int a^2}{(\int a)^2}=\frac{n}{4kG^2}.
\]
Absolute convergence of
\[
 |\cos t|=\frac2\pi+
 \frac4\pi\sum_{k\ge1}\frac{(-1)^{k-1}\cos(2kt)}{4k^2-1}
\]
allows termwise expectation. The sum of \(1/[k(4k^2-1)]\) is \(2\log2-1\) by the partial fractions \(1/(2k-1)+1/(2k+1)-1/k\). This proves (1) for vectors. For trace class, a spectral decomposition into countably many unnormalized vectors satisfies \(\sum_jG(\psi_j)^2\le G(\rho)^2\) by integral Minkowski, and \(\sum_j n_j=n\). When \(G(\rho)<\infty\), the vector bounds ensure absolute Wigner summability in \(L^1\); bounded parity identifies the sum with \(W_\rho\). For infinite \(G\) use the extended inequality. The last ratio estimate uses the Lieb–Solovej lower bound \(G^2\ge n\). As a normalization check the coherent vacuum has \(a=e^{-|u|^2/2}\), and conditioning on \(U\) gives \(\mathbb E e^{2ik\Theta}=1/(1+4k^2)\). [Original parity argument and Lieb–Solovej normalization](https://arxiv.org/html/2611.30969v1#S5)

## 2. Strict bound on bands of half-width \(\sqrt N/5\)

For each fixed \(C\ge0\),
\[
 \limsup_{N\to\infty}S(N,\lfloor C\sqrt N\rfloor)
 \ \le\ \frac23\left(1+\frac{50}{81\pi}\right)e^{5 C^2}.
 \tag{2}
\]
At \(C=1/5\) the right side is \(0.9742621568535\ldots<49/50\). Thus for all sufficiently large integer \(N\) the conjectured bound holds strictly on this whole band, for pure or mixed states with arbitrary coherences, and on all smaller bands. The proof gives a nonexplicit onset.

### Reconstruction from an orbit of squeezed Gaussians

Write \(R=\sqrt N\). Use \(\sigma=1/3\), \(\lambda=(1-\sigma^2)/(1+\sigma^2)=4/5\), \(d=1-\lambda=1/5\), and \(K=(1-\lambda^2)^{1/4}\). The normalized, even squeezed vacuum \(g\) has position wavefunction \(\pi^{-1/4}\sigma^{-1/2}e^{-x^2/(2\sigma^2)}\) and Bargmann amplitude \(K e^{-\lambda z^2/2}\), by Gaussian integration. The Bargmann amplitude for \(\chi=D(R)g\) is \(K e^{-N/2+Rz-\lambda(z-R)^2/2}\). Let \(\chi_\theta=e^{-i\theta\hat n}\chi\), with centers \(\sqrt2R(\cos\theta,-\sin\theta)\) in physical coordinates.

Use \(d\omega=dt/(2\pi)\) on \([-\pi,\pi]\), convolution with this measure, and its \(L^1\) norm \(\|\cdot\|_1\). Set \(a_j(r)=e^{-r^2/2}r^j/\sqrt{j!}\) and \(u_j=\langle j|\chi\rangle\). The Gaussian's amplitude on the circle of radius \(R\), with the carrier removed, is the kernel
\[
 H_N(t)=K\exp\!\left[N(e^{it}-1-it)-\frac{\lambda N}{2}(e^{it}-1)^2\right].
\]
It has Fourier coefficients \(\widehat H_N(j)=u_{N+j}a_{N+j}(R)\) for \(N+j\ge0\). Write \(k_N=\widehat H_N(0)\). The modulus satisfies \(|H_N(t)|=K\exp[-N(1-\cos t)(1-\lambda\cos t)]\), and \(H_N(s/R)\to K e^{-ds^2/2}\). On \(|s|\le\pi R\) the modulus is bounded by \(K e^{-2ds^2/\pi^2}\). Dominated convergence after the substitution \(s=Rt\) gives
\[
 Rk_N\to K/\sqrt{2\pi d},\qquad
 \big\|H_N/k_N-P_N\big\|_1=o(1),
\]
where \(P_N(t)=\sqrt{2\pi Nd}\sum_{l\in\mathbb Z}e^{-Nd(t+2\pi l)^2/2}\) is the periodized Gaussian of integral one. For the second limit, apply the same domination to the difference from the unperiodized Gaussian and note the vanishing \(L^1\) mass of its aliases on \([-\pi,\pi]\). Conjugate symmetry makes \(k_N\) real and its asymptotic makes it positive for large \(N\).

The operator \(P_N*\) has multiplier \(e^{-j^2/(2Nd)}\). On trigonometric polynomials of degree at most \(M=\lfloor C R\rfloor\), its inverse \(e^{-\partial_t^2/(2Nd)}\) has \(L^1\) norm at most \(e^{M^2/(2Nd)}\). Indeed, \(\|p'\|_1\le M\|p\|_1\) follows from the Riesz interpolation formula: the derivative is a sum of translates with alternating real weights whose absolute values sum to \(M\), as seen by applying the formula to \(e^{iMt}\). Iterating and summing the exponential series gives the stated inverse bound. The \(M=0\) case is the constant subspace. Young's inequality and the Neumann series then show that \((H_N/k_N)*\) is invertible on this degree subspace for all sufficiently large \(N\), with inverse norm at most \((1+o(1))e^{M^2/(2Nd)}\). The error is uniform on the entire subspace for fixed \(C\). [Riesz interpolation formula, with proof](https://www.imar.ro/journals/Mathematical_Reports/Pdfs/2023/2/3.pdf)

For the band vector \(\psi=\sum_{|j|\le M}c_j|N+j\rangle\), let \(h(t)=\sum_{|j|\le M}c_j a_{N+j}(R)e^{ijt}/a_N(R)\). Solve \((H_N/k_N)*b=(a_N(R)/k_N)h\) in the same degree subspace. Then \(\widehat b(j)=c_j/u_{N+j}\), so
\[
 \psi=\int b(t)e^{iNt}\chi_t\,d\omega(t),\qquad
 \|b\|_1\le(1+o(1))\,\frac{a_N(R)}{k_N}\,e^{C^2/(2d)}\|h\|_1.
 \tag{3}
\]
The vector integral exists in Hilbert norm, and each coefficient follows by circle orthogonality. Invertibility ensures all the required \(u_{N+j}\) are nonzero.

### Comparison with the Husimi integral

Write \(g_N=\int_0^\infty a_N(r)r\,dr=2^{N/2}\Gamma(1+N/2)/\sqrt{N!}\). The coherent amplitude magnitude on radius \(r\) is \(a_N(r)|h(t-i\log(r/R))|\) in the analytic Bargmann convention. Under the probability \(a_N(r)r\,dr/g_N\), let \(Y=r^2/2\) and \(T=\log(r/R)\). Then \(Y\) has gamma shape \(x+1\), where \(x=N/2\), and scale one. From \(EY=x+1\) and \(E(Y^{-1})=1/x\), Jensen applied to \(\log(Y/x)\) and \(\log(x/Y)\) gives \(0\le ET\le\log(1+1/x)/2\le1/N\).

The function \(s\mapsto\|h(\cdot-is)\|_1\) is convex: the modulus of the holomorphic periodic function is subharmonic and integrating its distributional Laplacian over the periodic real coordinate leaves a nonnegative second derivative in \(s\). The derivative inequality used above bounds an imaginary translation in \(L^1\) by \(e^{M|s|}\), by the exponential series. Applying the inverse translation and then using Jensen gives
\[
 G(\psi)=g_N E\|h(\cdot-iT)\|_1\ge g_N e^{-M/N}\|h\|_1 .
\]
Stirling gives \(a_N(R)^2\sim1/(\sqrt{2\pi}R)\) and \(a_N(R)g_N\to1/\sqrt2\). Since \(K/\sqrt d=\sigma^{-1/2}\), the limit of \(a_N(R)/(k_N g_N)\) is \(\sqrt{2\sigma}\). Thus (3) implies the uniform bound
\[
 \|b\|_1\le(1+o(1))\sqrt{2\sigma}\,e^{C^2/(2d)}G(\psi).
 \tag{4}
\]

### Real cross-Wigner norm and the angular average

Let \(W_{f,g}\) be the complex Wigner function of \(|f\rangle\langle g|\) in physical \((x,p)\) coordinates. For centered rotated copies of the squeezed Gaussian, let the positive Gaussian shape matrices be \(V_1,V_2\), so that \(W_j(r)=\pi^{-1}e^{-r^\mathsf{T}V_j^{-1}r}\), \(\det V_j=1\), and \(V_j\) is a rotation of \(\operatorname{diag}(\sigma^2,\sigma^{-2})\). With \(S=V_1+V_2\), parity evenness and the Wigner overlap identity give
\[
 |\pi W_{f,g}(r)|^2=|\langle g|D(2r)|f\rangle|^2
   =\frac{2}{\sqrt{\det S}}e^{-4r^\mathsf{T}S^{-1}r}.
\]
Here \(D(2r)\) denotes displacement by the physical vector \(2r\). The last step is Gaussian convolution of the two \(W_j\), multiplied by \(2\pi\). Taking a square root and integrating shows that the complex norm is
\[
 D_\sigma(\delta)=\det(S/2)^{1/4}
   =\left(1+A_\sigma\sin^2\delta\right)^{1/4},\qquad
 A_\sigma=(\sigma^{-2}-\sigma^2)^2/4 ,
\]
where \(\delta\) is the angle between the two rotations.

For displaced copies centered at \(a_1,a_2\), translate the argument by their midpoint. Weyl multiplication in the displaced-parity formula now multiplies the centered \(W_{f,g}(r)\) by \(e^{i\gamma+i\omega(a_1-a_2,r)}\), with \(\omega\) the physical symplectic form up to sign and \(\gamma\) constant. For \(\chi_\theta,\chi_\varphi\) this linear phase has frequency \(2\sqrt2R|\sin((\theta-\varphi)/2)|\). At any fixed positive angular distance from coincidence, the Fourier series of \(|\cos|\) and the Riemann–Lebesgue lemma give a real-part norm at most \((2/\pi)D_\sigma(\theta-\varphi)+o(1)\), uniformly in the rotations and every extra constant phase. Uniformity follows because the centered cross-Wigner functions are continuous in the two rotations in \(L^1\): the rotated Gaussians are continuous Schwartz vectors, and the Wigner map preserves that continuity. For each harmonic the map \(z\mapsto |z|(z/|z|)^{2k}\), extended by zero, is Lipschitz, so the corresponding family of integrands is compact in \(L^1\). The Riemann–Lebesgue lemma is uniform on such a family by a finite \(L^1\) net. The tail of the absolutely summable cosine series is uniform since the complex dyad norms are bounded. Near angular coincidence the real-part norm is bounded by \(D_\sigma(\delta)\), which approaches 1 as \(\delta\to0\). Choosing a small neighborhood first and then increasing \(N\) proves the uniform upper bound \(\max\{1,(2/\pi)D_\sigma(\delta)\}+o(1)\) on **all** pairs.

Concavity at 16 gives \((1+A_\sigma s)^{1/4}\le(49+A_\sigma s)/32\) for \(s\ge0\). As \(49/(16\pi)<1\), the upper bound on each real dyad is \(1+(A_\sigma/(16\pi))\sin^2\delta+o(1)\). In the double integral for the projector in (3), take the real part before the triangle inequality. Absolute convergence in \(L^1\) follows from the bounded complex dyad norms. Absorb the phases of \(b\) and the carrier into the constant dyad phase, and use the same probability \(d\nu=|b(t)|d\omega(t)/\|b\|_1\) for both rotations. Then
\[
 \iint\sin^2(\theta-\varphi)d\nu(\theta)d\nu(\varphi)
 =\frac{1-\left|\int e^{2i\theta}d\nu(\theta)\right|^2}{2}
 \le\frac12 .
\]
It follows that \(L(\psi)\le(1+A_\sigma/(32\pi)+o(1))\|b\|_1^2\). Inserting (4) and \(A_\sigma=1600/81\) proves (2) for pure states, uniformly on the band. The same spectral and Minkowski argument used in (1) gives (2) for mixed states. The same proof with \(C=0\) in each limiting estimate covers any sequence \(M=o(\sqrt N)\), with limsup at most \((2/3)(1+50/(81\pi))\).

## 3. Literature re-check and limits

On 26 November 2026 the literature-first check reopened arXiv:2611.30969 v1, especially Proposition 2 and its discussion of recovering phase cancellation. The identifier returned zero citing works in OpenAlex and zero exact identifier hits in the Zenodo records API. Physics-Workbench main was at a924c28 and research at 98a794a. Its delta since the Round 5 review adds coherent-band and three-level search batches, plus campaign changes. LAIF main at f879689 and gh-pages at ec9f571 retain the earlier finite-cutoff locality result. The LAIF delta since da11477 concerns other topics. Searches used the identifier or exact title plus proof, symplectic Fourier phase, and squeezed-state photon-band bounds. The checks covered arXiv and indexed material from Zenodo, GitHub including openai/math, Preprints.org, OpenReview, Hexagon, ResearchGate, Google Scholar, the author's site and his university. Google Scholar coverage was limited to indexed snippets. The author's site discusses the separate Wigner entropy conjecture. The Quantum Research Center synopsis describes v1. Displaced squeezed-state photon-number and interference analyses are prior work, and the original conjecture suggests exploiting the phase. No checked source gave (1) or the uniform band inequality (2). This finding is limited to the sources searched. [Original source](https://arxiv.org/html/2611.30969v1) · [OpenAlex](https://api.openalex.org/works/W7239408307) · [Zenodo query](https://zenodo.org/api/records?q=%222611.30969%22) · [Physics-Workbench changes](https://github.com/shunyaekam/Physics-Workbench/compare/2426b9a...98a794a) · [LAIF changes](https://github.com/ssenge/LAIF/compare/da11477...f879689) · [Author's research site](https://cgagatsos.com/) · [Research synopsis](https://quantumresearch.center/news/papers/2611.30969/index.html) · [Displaced squeezed-state interference](https://pmc.ncbi.nlm.nih.gov/articles/PMC5442127/)

Both bounds are analytic. As a separate check of the cross-Wigner normalization, direct position integration for centered real Gaussian widths \(s,t>0\) gives the modulus \(\sqrt{2st}[\pi\sqrt{s^2+t^2}]^{-1}\exp[-2(x^2+s^2t^2p^2)/(s^2+t^2)]\). Its integral is \(\sqrt{(s^2+t^2)/(2st)}\), agreeing with the dyad formula both at coincidence \(t=s\) and at right-angle rotation \(t=s^{-1}\). The exact-rational replay encloses the constants of (1) and (2) to 55 decimal places. An optional exploratory binary64 replay searches 22 pure vectors in each of four bands. Only the best coarse-grid candidate in each band is refined. The largest refined ratio is \(0.743293317\) at \((N,M)=(49,1)\). No sampled counterexample appeared. An exploratory extension to \(N\ge400\) was abandoned when the old Laguerre recurrence failed its Wigner trace check. The screen provides sampling evidence only.

From this folder run:

~~~sh
'python3' -B round6_check.py --screen
~~~

The prescribed Astra review launcher failed during app-server initialization with “Operation not permitted”. An ephemeral retry hit the same failure, and the local review proxy required authentication. The new results have local analytic and arithmetic checks. Independent Astra review and Lean verification remain outstanding.

Round 5's strict-witness transfer allows the multiplier \(C\) to depend on the witness. The narrower cutoff in (2) therefore leaves open the remaining range \(C>1/5\) and the unrestricted equality question. The \(e^{5C^2}\) loss comes from undoing Gaussian angular smoothing. A direct next step is to localize the reconstruction in angular frequency and control the cross-Wigner terms between the resulting packets at their different squeeze orientations.
