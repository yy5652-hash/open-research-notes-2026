# Independent referee report on CODEX_ROUND11.md

**Main theorem (2) — VALID.** For every fixed \(C>0\), the pure and mixed band suprema tend to \(\mathcal M(C/\sqrt2)\). The endpoint continuity and the upper estimate over all band vectors survive scrutiny. I found no fatal step. **The \(0.999\) threshold in (12) and the unrestricted supremum identity in §5 are VALID.** An independent certificate extends the same \(0.999\) cap to \(C\le1571\sqrt2/5000\), with the same nonexplicit onset.

## Proof audit

Line numbers refer to [CODEX_ROUND11.md](CODEX_ROUND11.md). Take \(N\) through positive integers as in [Round 9, §3](CODEX_ROUND9.md#3-a-fixed-c-photon-band-embedding-and-an-inverse-localization-statement). This convention is needed for the statement at \(C=0\).

| Lines | Verdict | Referee check |
| --- | --- | --- |
| 1–9 | **VALID WITH FIXES** | State the integer convention and qualify the wider-width scope in line 3 in light of the extension below. With the physical coordinates of [STATEMENT.md](STATEMENT.md#conventions-sec-ii), \(\sqrt{Q_f}=\lvert A_f\rvert/\sqrt{2\pi}\) and both definitions give \(G=(4\pi)^{-1}\int \lvert A_f\rvert\) for a unit vector. The vacuum gives \(L=G=1\). The Wigner triangle inequality and integral \(\ell^2\) Minkowski give the pure/mixed equality, as in [PROOF.md](PROOF.md#step-0-reduction-to-the-slice-ψ_t-task-3b). The prior threshold and its originally excluded endpoint match [the Round 10 review](REVIEW_of_CODEX_ROUND10.md). |
| 11–30 | **VALID** | Absorbing the wave amplitudes into the profiles gives the Round 9 matrix with off-diagonal entries \(2\lVert W(f_i,U_{\theta_j-\theta_i}f_j)\rVert_1/(\pi G(f_i)G(f_j))\). The two ordered copies in the quadratic form account for \(4/\pi\) in (1). The Round 9 bilinear bound gives the diagonal cap \(2\) and the entry cap \(4/\pi<2\), so \(0\le\mathcal M(h)\le2\). Monotonicity is immediate. For the claims in line 24, fix a violating finite list for the lower bound or take a positive gap below one in the uniform upper bound. The value one supplies no gap. |
| 32–36 | **VALID** | At a nonzero midpoint \(m\) of a unit-circle chord, each endpoint has projection \(m\) on the radial line through \(m\). The unordered chord is therefore unique. Diagonal midpoints lie on the circle and small angle perturbations remove antipodal pairs and coincident sites. Multiplying all distances by \(\sqrt{2N}\) then separates every distinct site and unordered midpoint. Round 9 (2)–(4) applies to the rotated profiles, and (8) applies to each recentered cutoff with \(\chi(\sqrt2 X)f_i=f_i\). The sum of the finitely many \(G\)-errors tends to zero. The denominator tends to \((\sum_iG(f_i))^2>0\), and normalization cancels from the ratio. |
| 38–44 | **VALID** | Synthesis with \(d^2w/(2\pi)\) costs \(2G(f)\), and the translated window overlap integrates to \(4\pi G(\eta)\), giving \(G_\eta(f)\le2G(\eta)G(f)\). The squeezing map on \((q,p)\) has determinant one and sends the analysis window to \(V_\lambda^{-1}\phi\). The Gaussian overlap has a uniform integrable Gaussian bound for \(\lambda\) near one, and the window difference tends to zero in \(G\). Common squeezing leaves the Wigner \(L^1\) norm unchanged. |
| 46–63 | **VALID** | For \(U_u=e^{iu\hat n}\) the conjugated Mehler phase is \(+[(2q-x)^2\cos u+y^2\cos u-2(2q-x)y]/(2\sin u)\). Its quadratic terms in the integration variables are precisely \(Q_u\). The Fourier arguments are \(2p+2q\cot u\) and \(2q/\sin u\), with absolute determinant \(4/\lvert\sin u\rvert\). The outside factor before the Jacobian is \(2/\sqrt{2\pi\lvert\sin u\rvert}\). This verifies (5), including its sign. The two-variable Fourier \(L^1\) scaling contributes \(1/\lambda\). Sine concavity gives the ratio of prefactors at least one. The differentiated chirp coefficients have the two stated numerators. Near zero their cubic cancellation removes the apparent singularity, and at the other end the denominator is bounded below by \(4\delta^2/\pi^2\). The half-integer Fourier series in Round 10 has absolute coefficient sum one, so multiplication by any degree-\(d\) monomial costs at most \(h^d\) and the inverse chirp change yields (6). At \(u=0\) common squeeze covariance supplies the bound directly. |
| 65–71 | **VALID** | Lifting \(\theta_i\) by an integer multiple of \(\pi\) and applying the inverse parity change to \(f_i\) leaves \(U_{\theta_i}f_i\) invariant. For projective distance \(d\in[0,\pi/2]\), the lifted distance is \(d\) or \(\pi-d\). A bad pair requires \(d<\delta\) and the cut in the shorter arc, with probability \(d/\pi\). Repeated angles cost zero. Thus the lost portion of the old numerator is at most \(4\delta(\sum_iG(f_i))^2/\pi^2\). Equation (4) controls the new denominator when the bracket in (7) is nonnegative. With \(\delta=(1-b)^{1/3}\) both errors vanish uniformly on bounded \(h\), giving left and right continuity and the exact-width lower bound. |
| 75–90 | **VALID** | Round 10 (5) follows from the circle means of the lowest-power-divided and reversed polynomials and the monotone density-ratio comparison. The squared-radius variable has gamma shape \(k/2+1\) at index \(k\), giving the two Chebyshev tails in (8) uniformly over coefficients. The inner disk has uniformly vanishing mass by taking fixed \(B\) first and then \(B\to\infty\). For the new symbols the sum of absolute slopes is at most \(1/w\), the bad part of each shift period has length \(4w\), and dropping it costs at most twice its mean mass under synthesis. Reproduction uses the Gaussian first moment and the angular bound \(2\pi\lvert z-v\rvert/r_N\) for \(\lvert v\rvert\ge r_N/2\). Its main term summed over cells is at most \(G(f)\). Rotation covariance, \(Sf=f\) and the Fourier first moment give the summed commutator bound (9), independent of the number of cells. |
| 92–103 | **VALID** | Disjoint symbols give \(\sum_j b_j\le2G(f)\). Radial truncation followed by \(S\) costs \(2\lVert a\rVert_1\tau_N(B)G(f)\). In the recentered coordinates \(A_N=\sqrt2 X+\hat n/\sqrt N\) on the oscillator core, and its Fourier evolution gives the strong \(G\)-limit of Round 9 (8). Coherent centers lie within \(B+2T\) at fixed scales, so finite nets and the common multiplier bound upgrade convergence to uniform convergence on those centers. Summing the error weighted by \(b_j\) gives (10). The closed absolutely convex hull in the complete \(G\)-space is compact by finite-dimensional approximation. Rotations and the Wigner bilinear bound preserve precompactness of the normalized envelopes in \(L^1\). The displaced cross term has carrier length \(\lvert z_i-z_j\rvert\). Round 9 (2) gives the stated \(2b_i b_j\) translation-modulus error for the real cross term. |
| 105–119 | **VALID** | The inductive order \(S_k,T_k,D_k,U_k,S_{k+1}\) is noncircular. The \(k_*\) disjoint annuli force at least one distance-event probability at most \(1/k_*\), for each \(f,N\). The near-cell inclusion holds for every grid shift by the \(2S_k\) gap and \(r_N d_{\rm circ}\le(\pi/2)\lvert z_i-z_j\rvert\) at the centers. Disjoint support products prove (11). The far errors sum to at most \(4\epsilon G(f)^2\) and near real terms to at most \(16\lVert a\rVert_1^2G(f)^2/k_*\). The triangle inequality suffices even for coincident midpoints. Drop any zero \(h_j\) before applying (1). The finite menu makes the \(o_N(1)\) uniform over the selected scale and shift, and the leading errors depend only on \(\chi\) and the stated scale ratios. The order \(N\to\infty\), \(\epsilon\downarrow0\), then \(h\downarrow C/\sqrt2\) proves the upper bound without a tightness hypothesis on band sequences. |
| 123–137 | **VALID** | Round 10's short-support and rotated estimates (2)–(4) have the displayed dependence on \(h\) and apply at \(h=157/500\). In the Gaussian estimate \(\sigma=1/2\) gives \(225/64\) and the factor \(e^{4h^2}\). The fractional estimate follows from (5) and the Fourier-algebra bound. The denominator and both interval envelopes have the stated endpoint directions after powering. The exact test covers the split \(1960/16000=49/400\) from both sides. The diagonal uses \(\cos(0)=1\). Summing \(\cos(2(\theta_j-\theta_i))\) gives the nonnegative squared second angular moment. The fractional envelope exceeds one at the script's test angle, as a statement about the envelope. Band inclusion gives the conclusion for the single-level band \(C=0\). |
| 139–141 | **VALID** | For finite-\(G\) density operators, Minkowski gives \(\sum_i p_iG(f_i)^2<\infty\), and the Wigner series converges in \(L^1\) by the bilinear cap. Trace-norm convergence also gives the pointwise Wigner sum by bounded displaced parity. Position cutoffs converge in \(G\) by an integrable Fourier average of momentum shifts and \(G\)-continuity at zero. This places each pure ratio in the closure of the single-packet ratios. Conversely, each band state is an admissible finite-\(G\) state and (2) supplies the other inequality. Equality classification and the remaining positive Fock pairs stay open. |
| 143–151 | **VALID WITH FIXES** | Refresh the GitHub snapshot as below. The 16,000-interval certificate and both screens replayed. The separate 8,000-interval claim was independently reproduced. The scaling comparison in the screen is a consistency check between two discretizations of the same Fourier expression. The construction below evaluates Wigner rows directly. The Astra exit is author-reported provenance. |

## Replays and independent verification

I ran the four checks using \(\texttt{nice -n 10}\) with the specified [virtualenv Python](python3) and \(\texttt{-B}\). The environment returned \(\texttt{nice: setpriority: Operation not permitted}\), and all four checks ran to exit zero at the inherited priority.

| Script | Observed result |
| --- | --- |
| \(\texttt{round11_packets.py --screen}\) | All 16,000 rational intervals and the diagonal passed. Fine-grid matrix maxima were \(0.57645998\) at \(h=0.314\) and \(0.65639857\) at \(h=0.85\). The screens have no error enclosure. |
| \(\texttt{round10_check.py}\) | All 2,000 rational intervals passed, with \(2K/\pi<0.997\) at the script's width. |
| \(\texttt{round9_packets.py}\) | Rational thresholds \(0.999775000138\) and \(0.944534116466\), and the tangent vacuum moments through order eight, passed. |
| \(\texttt{cert_slice.py}\) | All three qubit regions passed, including 2,017 middle-region leaves and minimum reported margin \(9.26776006089926\times10^{-5}\). |

**Independent check of (2) for a rotated two-packet family.** I took \(h=0.85\), \(C=1.25\), \(\chi(t)=b(t/(\sqrt2 h))\), where \(b(u)=\exp(1-1/(1-u^2))\) for \(|u|<1\) and zero otherwise. I evaluated \(f(x)=\pi^{-1/4}e^{-x^2/2}b(x/h)\) and its inverse Fourier transform \(U_{\pi/2}f\) by position quadrature. On the band side I built the Hermite wavefunction with exact analytic coefficients \(e^{-N/2}N^{n/2}\chi((n-N)/\sqrt N)(1+i^n)/\sqrt{n!}\), supported inside the chosen band. I evaluated the defining Wigner and Gaussian-windowed coherent integrals by FFT in the difference and position variables, respectively. This uses the position-space Wigner integral for both the band side and each entry of (1).

| Case | Coarse grid | Fine grid |
| --- | ---: | ---: |
| Value of (1) for the fixed pair | 0.67375915 | 0.67372927 |
| Realized band ratio, \(N=36\) | 0.74207361 | 0.74206253 |
| \(N=144\) | 0.71271128 | 0.71269321 |
| \(N=576\) | 0.69736689 | 0.69737382 |
| \(N=1024\) | — | 0.69198086 |

Spatial steps were \(0.032\) and \(0.024\) with FFT lengths \(8192\) and \(16384\), using \(|x|\le32\) for the profiles and \(|x|\le\sqrt{2N}+8\) for band wavefunctions, rounded outward to the lattice. The fine-grid values of \(G(f),L(f),\|W(f,U_{\pi/2}f)\|_1\) were \(0.90621113,0.47463236,0.99262651\). The band wavefunctions' discrete squared norms agreed with the coefficient squared norms within \(3.8\times10^{-14}\) relative. The finite-\(N\) values move toward the predicted pair value. These unenclosed quadratures test one realization of the lower bound. The uniform supremum upper bound is established by the proof audit. The local FFT used NumPy 2.5.5. Context7 reported its quota exhausted, so I checked the official version-family documentation. [NumPy 2.5 FFT reference](https://numpy.org/doc/2.5/reference/generated/numpy.fft.fft.html)

**Independent exact check of (12).** I replaced the original fixed split and artanh exponential envelope by dyadic subdivision with either envelope allowed on each leaf, a Machin lower bound for \(\pi\), and a Taylor upper bound with geometric remainder. The test covered \([0,1]\) with 68 leaves at \(h=157/500\) and 77 at \(h=1571/5000\). The latter is the certified extension, since the two upper envelopes and the diagonal cap increase with \(h\). A separate uniform 8,000-interval calculation with degree 14 and the prescribed split gave minimum relative powered slack \(0.00092249872266\ldots>461/500000\) at index 980 (zero-based), agreeing with the reported secondary certificate.

The following reproduces the adaptive rational extension using only the standard library.

~~~python
from fractions import Fraction as F
from math import factorial

def atan_partial(x, count):
    return sum((-1)**k * x**(2*k+1)/(2*k+1) for k in range(count))

def exp_hi(x):
    assert 0 <= x < 14
    return (sum(x**k/factorial(k) for k in range(13))
            + x**13/factorial(13)/(1-x/14))

def sn(t):
    return 2*t/(1+t*t)

h, pi_lo = F(1571, 5000), F(3141592653, 10**9)
assert pi_lo < 16*atan_partial(F(1, 5), 10) - 4*atan_partial(F(1, 239), 3)
assert 16*h*h < pi_lo*F(989, 1000)**2
todo, counts = [(F(0), F(1), 0)], [0, 0]
while todo:
    a, b, depth = todo.pop()
    target = pi_lo/2 * (F(989, 1000) + sn(a)**2/50)
    if (1 + F(225, 64)*sn(b)**2)*exp_hi(16*h*h) < target**4:
        counts[0] += 1
    elif a and 2*h*h/a < 14 and 2*sn(b)*exp_hi(2*h*h/a) < target**2:
        counts[1] += 1
    else:
        assert depth < 17
        m = (a+b)/2
        todo.extend(((a, m, depth+1), (m, b, depth+1)))
assert counts == [8, 69]
~~~

## Novelty note

**VALID WITH FIXES.** On 2026-11-26, I found no public result matching (2) or (12) in the targeted arXiv, Zenodo and GitHub checks. Gagatsos v1 gives the general factor-two bound and the pure-state reduction. Stra–Svela–Trapasso Theorem 3.1 already gives the separated interference average on finite-measure phase-space domains, with an absolute-cosine factor \(2/\pi\) at \(p=1\) for the individual real part. It also uses profile decompositions in a different optimization problem. Locally, Round 9 supplies the packet separation and spectral-window lower bound, and Round 10 supplies angular localization, the rotated estimates and a narrower uniform cap. The additions I could distinguish are the uniform upper variational limit via gaps at several scales, continuity at the exact width via squeeze and projective-angle contraction, and the joint angular harmonic cap. [Gagatsos v1](https://arxiv.org/html/2611.30969v1) · [Stra–Svela–Trapasso, §3](https://arxiv.org/html/2510.18683v3#S3) · [Local status](STATUS.md#codex-round-11-2026-11-26)

The cited phase-space localization and fractional Fourier rotation methods have established precedents. [Daubechies](https://sites.math.duke.edu/~ingrid/publications/ieee34-1988.pdf) · [Namias](https://academic.oup.com/imamat/article-abstract/25/3/241/711477) · [McBride–Kerr](https://academic.oup.com/imamat/article-abstract/39/2/159/648342)

The two public Zenodo queries returned zero hits for the quoted identifier and title phrase. The separate DOI resolves to a restricted priority record with no public files for comparison. Physics-Workbench's research branch was at \(\texttt{550361b}\), two commits beyond the draft's snapshot. The added coherent-band entries 181 and 182 are both marked \(\texttt{screen_only}\). The comparison from \(\texttt{163eda5}\) leaves the pair manuscript untouched. LAIF main was at \(\texttt{e7d6d73}\), with a README-only delta from \(\texttt{1503f59}\). Priority remains unresolved for private or unindexed work. [Zenodo identifier](https://zenodo.org/api/records?q=%222611.30969%22) · [Zenodo title](https://zenodo.org/api/records?q=%22Wigner%20negativity%20costs%20phase-space%20area%22) · [Restricted record](https://doi.org/10.5281/zenodo.24547961) · [Physics-Workbench delta](https://api.github.com/repos/shunyaekam/Physics-Workbench/compare/163eda5...550361b) · [Entry 181](https://raw.githubusercontent.com/shunyaekam/Physics-Workbench/550361b/campaign/coherent-bands/00000181.json) · [Entry 182](https://raw.githubusercontent.com/shunyaekam/Physics-Workbench/550361b/campaign/coherent-bands/00000182.json) · [LAIF delta](https://api.github.com/repos/ssenge/LAIF/compare/1503f59...e7d6d73)
