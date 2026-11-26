PARTIAL RESULT
Proved a finite photon-moment Wigner bound, strictness for concentrated supports with no short offset relations, and strictness on every two-level span whose larger level is at least 10^14.
Open: general bands of arbitrary fixed multiples of √N, the remaining finite two-level problem, and the unrestricted inequality and equality classification.

## Scope and referee corrections

Use the coordinates and \(G=(8\pi)^{-1/2}\int\sqrt Q\), \(L=\int|W|\) of Round 7. The last two rounds extended a squeezed reconstruction and a weak-limit estimate. This round changes the method to a weighted Cauchy–Schwarz estimate on the **smoothed** midpoint law and a positive trigonometric kernel that compares angular Husimi amplitudes with independent phases. Both estimates allow arbitrary complex coefficients. Normalize states to trace one unless expressly taking a square-root amplitude of a vector. [Statement](STATEMENT.md) · [Round 7](CODEX_ROUND7.md) · [Round 7 referee](REVIEW_of_CODEX_ROUND7.md)

The Round 7 scalar replay brackets \(C_*\) and \(C_{**}\) **each in its own interval of length \(10^{-55}\)**. It certifies scalar comparisons. The exact \(o(\sqrt N)\)-width limit and the other asymptotic results use the analytic arguments in that round. The corrected Round 7 threshold is \(C_{**}=0.22414026197643276294\ldots\), with eventual strictness below it and a limsup at most one at the endpoint. Round 4 already derived the fixed-width supremum limit and used the nonpositive Fourier coefficients of the angular kernel. Round 7 extends the limit to widths allowed to grow as \(o(\sqrt N)\), applies the prior midpoint law to relative photon concentration, and improves Round 6's inverse multiplier by radial averaging. Its compact-support estimate combines standard Fourier and Wigner-support facts with a quantitative comparison and strictness. The Round 7 Astra failure is provenance reported in that draft. The subsequent referee reproduced the scalar and numerical checks and independently reviewed the derivations. The referee's direct Zenodo queries timed out and the restricted record was inaccessible, so there is no independent confirmation of that draft's exact count or of the restricted contents. [Round 4 §7](CODEX_ROUND4.md#7-arbitrary-coherences-in-a-fixed-width-band-at-high-photon-number) · [Referee novelty audit](REVIEW_of_CODEX_ROUND7.md#novelty-note)

## 1. A finite bound from the midpoint law

Let \(N>0\) be a reference photon number and set
\[
 \delta^2=\frac{\operatorname{Tr}\rho[(\hat n+1-N)^2+\hat n+1]}{N^2},
 \qquad
 \kappa=\frac{\Gamma(3/4)}{\sqrt2\,\Gamma(5/4)}.
\]
For any state with finite \(\delta\),
\[
 \frac{L}{\sqrt N}\le
 \kappa+2^{-3/4}\sqrt\pi\,\delta^{1/4}
        +(2\sqrt\pi+\sqrt8)\delta^{1/2}+\sqrt8\,\delta.                 \tag{1}
\]
This gives an explicit modulus for the Round 7 relative-concentration bound and applies to unbounded Fock support.

For a pure state, let \(p\) be the density obtained from \(2\pi W^2\) by scaling physical coordinates by \(1/\sqrt{2N}\). Then \(L/\sqrt N=\pi^{-1/2}\int\sqrt p\). By the inner interference formula in Round 7 Eq. (3), \(p\) convolved with the centered planar Gaussian of coordinate variance \(1/(8N)\) is the density \(q\) of \(S=(U+V)/2\), where \(U,V\) are independent draws from the scaled Husimi law. Concavity of the square root and Tonelli give \(\int\sqrt p\le\int\sqrt q\), in the extended sense. By angular integration, \(N|U|^2\) has the gamma mixture with shape \(j+1\), scale one, and weights \(\rho_{jj}\). In particular \(E(|U|^2-1)^2=\delta^2\). Put \(S_0=(U/|U|+V/|V|)/2\), defining the unit vectors arbitrarily at zero. Since \(\big||U|-1\big|\le\big||U|^2-1\big|\), Minkowski gives \((E|S-S_0|^2)^{1/2}\le\delta\). If \(D=(|S|-1)_+\), then
\[
 E D^2\le\delta^2,\qquad E D^4\le E|S|^4\le E|U|^4\le(1+\delta)^2.
\]
Here \(D\le |S-S_0|\), the third comparison uses convexity, and the last uses the triangle inequality in \(L^2\) for \(|U|^2=1+(|U|^2-1)\). [Inner interference formula](https://arxiv.org/html/2411.05562#S4)

Use the radial weight \(v(z)=[|z|^2(1-|z|^2)_+]^{1/4}\). The underlying real function \(r^2(1-r^2)_+\) is \(2\)-Lipschitz on \([0,\infty)\): its derivative inside \((0,1)\) is \(2r(1-2r^2)\), and it is continuous and zero past 1. Therefore \(|v(z)-v(w)|\le2^{1/4}|z-w|^{1/4}\). At \(S_0=(e^{it}+e^{is})/2\), \(v(S_0)=|\sin(t-s)|^{1/2}/\sqrt2\). Write \(k_0=\Gamma(3/4)/(\sqrt\pi\,\Gamma(5/4))\) for the circle mean of \(K(t)=|\sin t|^{1/2}\). Its nonconstant Fourier coefficients are nonpositive by the absolutely convergent binomial expansion in Round 7 §2. Since \(s,t\) are independent angles from the same law, their Fourier factors are modulus squares. Thus \(E v(S_0)\le k_0/\sqrt2\) and
\[
 E v(S)\le k_0/\sqrt2+2^{1/4}\delta^{1/4}.
\]
The inverse weight integrates to \(\pi B(3/4,3/4)\) over the unit disk, by the substitution \(u=|z|^2\) in polar coordinates. Thus Cauchy–Schwarz bounds the disk contribution to \(\pi^{-1/2}\int\sqrt q\) by
\[
 \sqrt{B(3/4,3/4)\big(k_0/\sqrt2+2^{1/4}\delta^{1/4}\big)}
 \ \le\ \kappa+2^{-3/4}\sqrt\pi\,\delta^{1/4}.
\]
The last step uses \(B(3/4,3/4)=\sqrt\pi\,\kappa\), \(k_0/\sqrt2=\kappa/\sqrt\pi\), and concavity at \(\kappa^2\).

On \(1<|z|\le2\), take the weight \(\delta^2+(|z|-1)^2\). Its expectation on that annulus is at most \(2\delta^2\) and its inverse integral is at most \(4\pi\int_0^\infty(\delta^2+r^2)^{-1}\,dr=2\pi^2/\delta\). Here \(\delta>0\) by the conditional gamma variance. Cauchy–Schwarz gives a contribution to \(\pi^{-1/2}\int\sqrt q\) at most \(2\sqrt\pi\,\delta^{1/2}\). On \(|z|>2\), the weight \(|z|^3\) has inverse integral \(\pi\). Also \(|z|\le2(|z|-1)\) there, giving an expected weight at most \(8 E D^3\le8\delta(1+\delta)\). This contribution is at most \(\sqrt{8\delta(1+\delta)}\le\sqrt8(\delta^{1/2}+\delta)\). Adding the three bounds proves (1) for pure states.

For trace-one mixed states, decompose spectrally with weights \(\lambda_i\). The pure moments satisfy \(\sum_i\lambda_i\delta_i^2=\delta^2\) by Tonelli on the Fock populations. For powers \(q=1/4,1/2,1\), Jensen gives \(\sum_i\lambda_i\delta_i^q\le\delta^q\). Each spectral vector of positive weight has finite moment. Their Wigner functions are absolutely summable in \(L^1\) after weighting by \(\lambda_i\), by the pure bound and Jensen. Bounded displaced parity identifies the sum. The triangle inequality then gives (1).

## 2. A Husimi lower bound for supports with no short offset relations

Let \(\Lambda\subset\mathbb N_0\) have least element \(a\), and put \(J=\{j-a:j\in\Lambda,\ j>a\}\). Suppose the only finitely supported integer vector \((l_m)_{m\in J}\) with \(|l_m|\le18\) and \(\sum_{m\in J}l_m m=0\) is zero. Write \(b=(\pi/4)\cos^2(\pi/19)\). Then every state supported in the closed Fock span on \(\Lambda\) satisfies
\[
 G^2\ \ge\ b\sum_{j\in\Lambda} g_j^2\rho_{jj}
 \ \ge\ b\sqrt{\pi/2}\,\operatorname{Tr}(\rho\sqrt{\hat n}),
 \qquad g_j=\frac{2^{j/2}\Gamma(1+j/2)}{\sqrt{j!}} .                 \tag{2}
\]
The exact comparisons \(k_0<7637/10000<191/250<b\) suffice here.

For the angular estimate on a finite subset of \(J\), let
\[
 K_{17}(u)=\frac{|\sum_{l=0}^{17} s_l e^{ilu}|^2}{\sum_{l=0}^{17}s_l^2},
 \qquad s_l=\sin((l+1)\pi/19).
\]
This is a nonnegative trigonometric polynomial of degree 17 with mean one. The sine recurrence with \(s_{-1}=s_{18}=0\) gives \(\widehat K_{17}(1)=\cos(\pi/19)\). With normalized Haar measures, define the joint density of \(t\) and angles \((\theta_m)\) by \(\prod_m K_{17}(\theta_m-mt)\). Integrating the \(\theta_m\) shows \(t\) is Haar. Expanding the finite product and integrating \(t\) leaves only the zero coefficient by the relation assumption, so the \(\theta_m\) are independent Haar angles. Multiplication by \(e^{imt}\) before integrating \(t\) leaves only the coefficient vector with a 1 in the \(m\) slot and zeros elsewhere. Indeed every other solution would differ from it by a relation with entries of absolute value at most 18. Consequently
\[
 E(e^{imt}\mid(\theta_k)_k)=\cos(\pi/19)e^{i\theta_m}.
\]
By conditional Jensen,
\[
 \int |d_0+\sum_m d_m e^{imt}|\,\frac{dt}{2\pi}
 \ \ge\ E|d_0+\cos(\pi/19)\sum_m d_m e^{i\theta_m}|
 \ \ge\ \sqrt b\,\big(|d_0|^2+\textstyle\sum_m |d_m|^2\big)^{1/2}.
\]
For the last step apply Sawa's sharp \(p=1\) Steinhaus Khintchine inequality, with constant \(\sqrt\pi/2\), to the constant coefficient and the other coefficients multiplied by \(\cos(\pi/19)\). The modulus expectation with a fixed \(d_0\) equals the expectation after replacing it by an independent Haar phase times \(d_0\), by rotation invariance of the other terms. This use of a positive trigonometric product is in the classical Riesz product framework. [Sawa's theorem](https://doi.org/10.4064/sm-81-1-107-126) · [Riesz products on dissociated sets](https://ems.press/content/serial-article-files/38611)

On a circle of coherent radius \(r\), remove the common angular factor with frequency \(a\) and apply the estimate to the coefficients \(c_j e^{-r^2/2}r^j/\sqrt{j!}\) of a pure vector. Finite truncations converge absolutely and uniformly on each circle by Cauchy–Schwarz and \(\sum_j r^{2j}/j!=e^{r^2}\). Radial integration with \(r\,dr\) and the integral triangle inequality in \(\ell^2\) give \(G\ge\sqrt{b\sum_j |c_j|^2g_j^2}\); one may take increasing finite coordinate projections in this triangle inequality. Gamma duplication gives \(g_j^2=\sqrt\pi\,\Gamma(x+1/2)/\Gamma(x)\) with \(x=(j+1)/2\). Log convexity gives \(\Gamma(x+1)\le\sqrt{\Gamma(x+1/2)\Gamma(x+3/2)}\), so the ratio is at least \(x/\sqrt{x+1/2}\ge\sqrt{x-1/2}\). This proves (2) for pure vectors. For mixed states use \(G(\rho)^2\ge\sum_i\lambda_iG(f_i)^2\) from integral Minkowski and then Tonelli on the populations, also when the sum diverges.

In any sequence of states carried by such supports (which may vary with \(N\)), relative photon mean-square concentration implies \(\delta\to0\) as \(N\to\infty\). Indeed if \(\epsilon=E_\rho[(\hat n-N)/N]^2\), then \(\delta^2\le(\sqrt\epsilon+1/N)^2+(1+\sqrt\epsilon)/N+1/N^2\). Also \(\operatorname{Tr}\rho\sqrt{\hat n/N}\ge1-\sqrt\epsilon\), because \((1-\sqrt x)_+\le |1-x|\). Equations (1)–(2) give
\[
 \limsup \frac{L}{G^2}\le k_0/b<1.                                 \tag{3}
\]
An infinite \(G\) in this setting has finite \(L\) by (1), and satisfies the strict comparison as well. This covers the indicated supports inside every half-width \(C\sqrt N\), for each fixed \(C>0\), with no bound on their cardinalities. One example takes offsets \(0,1,19,19^2,\ldots\) up to \(C\sqrt N\). At the largest index of any alleged relation, its offset exceeds 18 times the sum of all smaller positive offsets. The same reasoning works for successive positive offset ratios at least 19. These gaps can be too small for the radial disjoint-shell criteria of Rounds 4–5. Relative concentration also permits widths that are \(o(N)\) and unbounded tails of finite moment.

## 3. An explicit high-photon onset for all two-level spans

For two angular terms \(d_0+d_1e^{imt}\) with \(m\ne0\), the squared angular constant in (2) improves to \(b_2=8/\pi^2\). To see it, put \(D=|d_0|^2+|d_1|^2\) and \(s=2|d_0d_1|\le D\). The angle mean of \(\sqrt{D+s\cos t}\) is concave and even for \(-D\le s\le D\), and its minimum occurs at \(|s|=D\), where it is \(2\sqrt{2D}/\pi\). The same radial argument gives, for levels \(m<n\),
\[
 \frac{G^2}{\sqrt n}\ge \frac{8}{\pi^2}\sqrt{\frac{\pi}{2}}\sqrt{\frac{m}{n}}
                     =\frac{4\sqrt2}{\pi^{3/2}}\sqrt{\frac{m}{n}}.    \tag{4}
\]
By Round 4 §5, for \(1\le m<n\) a sufficient condition for strictness on the entire pair span is \((n-m)^2\ge16(n+2)\log 10\), derived there from the Bhattacharyya overlap of the two gamma radial profiles. If \(n\ge10^{14}\) and \(n-m\ge7\sqrt n\), that criterion applies since \(16(n+2)\log 10<40(n+2)<49n\). The vacuum pair also follows from Round 4 §1. [Separated-pair criterion](CODEX_ROUND4.md#5-entire-infinite-dimensional-subspaces-with-separated-excited-photon-numbers) · [Vacuum pairs](CODEX_ROUND4.md#1-arbitrarily-high-photon-number-coupled-to-the-vacuum)

For \(n-m<7\sqrt n\), set \(N=n\) in (1). On the entire span, \(\delta\le\sqrt{(7\sqrt n+1)^2+n+1}/n<9/\sqrt n\le9\cdot10^{-7}\). The last inequality gives \(\delta^{1/4}<1/32\), \(\delta^{1/2}<1/1000\). The constants in (1) satisfy \(\kappa<0.96\), \(2^{-3/4}\sqrt\pi<1.1\), \(2\sqrt\pi+\sqrt8<7\) and \(\sqrt8<3\). Thus \(L/\sqrt n<1.002\). In (4), \(4\sqrt2/\pi^{3/2}>1.01\) and \(m/n>1-7\cdot10^{-7}\), so \(G^2/\sqrt n>1.009\). These exact comparisons prove strictness, with arbitrary coherences, for every two-level span with \(n\ge10^{14}\). The threshold is deliberately conservative. Together with the vacuum and diagonal results, the outstanding two-level problem is a finite collection of positive pairs below this threshold, subject to the earlier partial covers. [Arithmetic replay](round8_check.py) · [Public diagonal theorem](https://github.com/shunyaekam/Physics-Workbench/blob/25c8fb7/papers/phase-invariant-wigner.tex)

## 4. Literature re-check and replay

On 2026-11-26 I reopened arXiv:2611.30969v1 and searched its identifier, exact title, and terms including “two excited levels”, “Fock high excited two level”, “Riesz product”, “Steinhaus”, “midpoint radial concentration” and “finite energy”. The targeted searches included arXiv, GitHub (including openai/math), indexed Zenodo, Preprints.org, OpenReview, Hexagon, ResearchGate, Google Scholar and author-site results. OpenAlex returned zero indexed citations and the public Zenodo API returned zero exact identifier hits in this check. Private or unindexed records remain outside that coverage. Physics-Workbench research was at 25c8fb7 and LAIF main at db80f77, the revisions inspected by the Round 7 referee. Physics-Workbench has a finite interval-certificate table for selected excited pairs with indices up to 16 and a separate diagonal theorem. LAIF's relevant locality statement is at fixed pure-state cutoff. The interference identity, kernel sign argument and Steinhaus inequality are prior inputs. I found no matching finite moment estimate (1), Husimi comparison (2) under the stated offset condition, or high-index pair cutoff in the sources checked. This is a bounded prior-art search. [Original conjecture](https://arxiv.org/html/2611.30969v1) · [OpenAlex](https://api.openalex.org/works/W7239408307) · [Public Zenodo query](https://zenodo.org/api/records?q=%222611.30969%22) · [Physics-Workbench pair paper](https://github.com/shunyaekam/Physics-Workbench/blob/25c8fb7/papers/sparse-fock-coherence.tex) · [LAIF locality theorem](https://github.com/ssenge/LAIF/blob/db80f77/laif/phase-space-negativity-local-maximality/README.md)

Replay from this folder with

~~~sh
'python3' -B round8_check.py --screen
~~~

The default mode uses rational arithmetic. Machin's formula brackets \(\pi\). For \(k_0\), expand \(K(t)=(1-\cos^2 t)^{1/4}\), with negative coefficients of every positive power of \(\cos^2 t\). The first 1,024 such terms and the exact moments \(\binom{2j}{j}/4^j\) give the rational upper bound. The lower bound on \(b\) uses \(\cos u\ge1-u^2/2\). The remaining rational checks establish the margins in §3. The optional screen uses a weighted Laguerre recurrence and analytic angle mean for the Wigner terms, and a separate polar Husimi quadrature. Four pair samples gave ratios in \([0.44416,0.70575]\) when rounded outward. Three coefficient samples on offsets \(0,1,19,361\) gave angular \(L^1/L^2\) ratios in \([0.89954,0.95579]\) when rounded outward. The finite grids have no error enclosure. They test the normalization and estimates and furnish no proof or counterexample.

The read-only Astra review command exited during app-server initialization with “Operation not permitted.” This round has local analytic and arithmetic checks. Independent referee and Lean verification remain outstanding.

The gap for general bands is angular cancellation from short arithmetic relations, for example long successive stretches of offsets. Equation (1) still controls \(L/\sqrt N\) there, while \(G^2/\sqrt N\) can be small. A next attack is to compare the midpoint affinity and the Husimi integral using angular localization at scale \(1/\sqrt N\), retaining the short-relation blocks rather than replacing all phases by independent variables. The unrestricted inequality and its equality classification remain open.
