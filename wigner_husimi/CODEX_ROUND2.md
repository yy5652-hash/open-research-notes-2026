# Round 2 — Gagatsos's Wigner–Husimi conjecture

**PARTIAL RESULT for the unrestricted conjecture.** The computer-assisted proof covers **every density matrix supported on levels 0 through 3**, with equality only at the vacuum. All four complex-amplitude charts terminated with zero unresolved boxes. The qutrit verifier was reimplemented independently of the archived Cartesian code and covers arbitrary three-level coherences and mixed states. The two-copy inequality below gives a uniform local estimate of sharp order in every fixed degree. The unrestricted Wigner-negativity comparison remains open.

In the convention with vacuum Wigner density $e^{-x^2-p^2}/\pi$, the finite-sector theorem is
\[
 \|W_\rho\|_1\le\frac{1}{8\pi}\left(\int_{\mathbb R^2}\sqrt{Q_\rho(x,p)}\,dx\,dp\right)^2,
 \qquad \operatorname{supp}\rho\subseteq \operatorname{span}\{|0\rangle,|1\rangle,|2\rangle,|3\rangle\}.
\]
This is a local research proof draft with executable interval certificates. The independently rerunnable qutrit cover uses 7,447 terminal boxes. The four-level proof below uses 612,353 terminal boxes across the four starting charts, of which 19,513 are certified outside the respective dominance constraints.


## Public work rechecked on 26 November 2026

The arXiv title API returned 2611.30969v1, submitted 23 November. Proposition 1 reduces to pure states, Proposition 2 proves the constant $1/(4\pi)$, and Conjecture 1 asks for $1/(8\pi)$ with coherent equality. The OpenAlex record returned zero citing works, last updated 25 November. The Zenodo public records API returned zero hits for both the quoted identifier and `Wigner AND Husimi AND conjecture`. A restricted archive timestamp in STATUS.md does not disclose a qutrit theorem. These searches have indexing delays. [Original paper, including Appendix D](https://arxiv.org/html/2611.30969v1) · [OpenAlex record](https://openalex.org/W7239408307) · [Zenodo archive metadata](https://zenodo.org/records/24547961)

Physics-Workbench's 25 November manuscripts cover photon-number-diagonal states, arbitrary single-rail qubits, and mixtures of pure states each occupying at most two of levels 0 through 5. These include all three coordinate faces of the qutrit. Its research notebook also explicitly gives the **mixed** finite-cutoff local result, a reduction of strict violations to finite witnesses, and results for a weak cubic-phase gate on a Gaussian. That gate has infinite Fock support. LAIF Theorem 2 gives the pure-state vacuum local maximum in every fixed truncation. We assign these results to their public authors. The GitHub tree API returned HTTP 403 on this check. Git refs, repository pages and the manuscript/notebook files were accessible. [Diagonal](https://github.com/shunyaekam/Physics-Workbench/blob/dc7238dc9c63e7ff080ff77d084e983529326fdf/papers/phase-invariant-wigner.tex) · [Single rail](https://github.com/shunyaekam/Physics-Workbench/blob/580708bdf1774f87317b1c6064eaef6f90055622/papers/single-rail-wigner.tex) · [Two-level pairs](https://github.com/shunyaekam/Physics-Workbench/blob/a924c28f3fe9d7f3f7992ca778d1f16710070219/checks/optical-sprint.md) · [Research notebook](https://github.com/shunyaekam/Physics-Workbench/blob/6b40f88ba77a5e46422f2ae94c4f5cd644aff386/discovery/coherent-optimality.md) · [LAIF Theorem 2](https://github.com/ssenge/LAIF/blob/07b1488b8af974d77c8d970c85bdcb154497a0fd/laif/phase-space-negativity-local-maximality/README.md)

The earlier stability route uses the quantitative generalized Wehrl theorem of Frank, Nicola and Tilli. The two-copy estimate below gives an explicit surplus in polynomial coefficients. [Frank–Nicola–Tilli](https://arxiv.org/abs/2307.14089v3)

Indexed searches combined the identifier or title with “qutrit”, “four level”, “proof”, “conjecture”, GitHub and Zenodo, and included OpenReview, Preprints.org, hexagonmath.org and ResearchGate. I located no posted proof for arbitrary three- or four-level coherence or for the unrestricted conjecture. The known public two-level package was inspected for its stated scope. This search cannot establish priority.

## Common normalization

Use the polynomial $P(z)=\sum_{j=0}^d p_j z^j$ for the unnormalized vector $\sum_j\sqrt{j!}\,p_j|j\rangle$. Write $n=\sum j!|p_j|^2$. Let $Z=X+iY$ with independent unit normal coordinates. Put
\[
 F(z)=\sum_{k=0}^d\frac{(-1)^k}{k!}|P^{(k)}(z)|^2,\quad
 G=\mathbb E|P(Z)|,\quad K=\mathbb E[-F(Z)]_+ .
\]
Then $M^2/(8\pi)=G^2/n$, $\|W\|_1=(n+2K)/n$, where $M=\int\sqrt Q$. Indeed the generating Wigner polynomial for coherent dyads is $\exp(uz+v\bar z-uv)$, obtained by normally ordering displaced parity. Applying the displayed derivative formula to the generating exponentials gives the same generating function, hence every coefficient agrees. The Wigner argument is $z=\sqrt2(x-ip)$. The Gaussian vacuum measure gives $Z$ this law. The square root of the Husimi Gaussian gives the same law in the coherent amplitude. Independently, $\mathbb E F=n$ follows from $\mathbb E|Z|^{2j}=2^j j!$ and $\sum_k(-1)^k\binom jk 2^{j-k}=1$. We certify the homogeneous gap $G^2-n-2K$.

## A two-copy inequality valid at every polynomial degree

Let $w,v$ be independent standard circular complex Gaussians with density $e^{-|w|^2}/\pi$ (real variance $1/2$). Then $w+v,w-v$ are independent with the law of $Z$. In particular
\[
 G^2=\mathbb E_{w,v}|P(w+v)P(w-v)|,\qquad n=\mathbb E_w|P(w)|^2.
\]
For fixed $w$, the analytic product has constant $P(w)^2$ and quadratic coefficient $B(w)=P(w)P''(w)-P'(w)^2$. Put $H=\mathbb E_w|B(w)|$. For every $0\le t\le1$,
\[
                     G^2\ \ge\ (1-t^2)n+tH.                       \tag{1}
\]
To see this, fix $r=|v|$. A rotation of the angular variable and a constant phase make the constant and second Fourier coefficients real nonnegative (zeros cause no problem). Multiply the product by $(1+t e^{-2i\theta})/(1+t e^{2i\theta})$, which has modulus one. For $t<1$ its only strictly negative Fourier mode is $-2$ with coefficient $t$, and its constant is $1-t^2$. Angular integration now gives $(1-t^2)|P(w)|^2+tr^2|B(w)|$ as a lower bound. Integrate $\mathbb E|v|^2=1$ and pass to $t=1$ by continuity. The same argument, before integration, allows an optimizing $t=t(w,r)$. For a polynomial of any degree this is a quantitative form of the Husimi-only lower bound. It uses interference between the two copies. It also applies to entire Bargmann functions with finite $G$ and $n$, by the Taylor expansion on each circle and Tonelli for the nonnegative quantities.

In particular $n,H\le G^2$. Choosing $t=H/(2G^2)$ gives $G^2-n\ge H^2/(4G^2)\ge H^2/(4U)$, with $U=\mathbb E|P(Z)|^2=\sum 2^j j!|p_j|^2$ for polynomials. When $B(w)=\sum h_j w^j$, the angular Fourier coefficient bound gives $H\ge |h_j|\Gamma(1+j/2)$ for each $j$. All three statements retain their signs at multiple roots. Vanishing $B$ forces $P'/P$ constant on any zero-free open disk, hence $P$ is exponential-linear there and everywhere by analytic continuation. Among polynomials this means a constant, for nonzero states.

**Remaining general obstruction.** Equation (1) gives a Husimi surplus. To settle the conjecture it must dominate $2K$. With $P=z$ one has $n=H=1$, and optimizing the constant $t$ in (1) gives surplus $1/4$, whereas $2K=4e^{-1/2}-2>1/4$. This is an exact failure of that sufficient test. The true surplus is $\pi/2-1$. Also a proposed pointwise bound comparing $|F(\sqrt2 w)|$ to $\mathbb E_v |P(w+v)P(w-v)|$ fails for this polynomial whenever $|w|^2>2$, since $2|w|^2-1>|w|^2+1$. A global signed or integrated estimate must do additional work. Direct log-concavity is unavailable even for the one-photon Husimi density, which vanishes at the midpoint of two points of positive density.

A further exact family of tests follows by extracting the $2j$-th angular coefficient instead. If $B_{2j}(w)=[v^{2j}]P(w+v)P(w-v)$, the same unit-modulus witness with $2j$ in place of $2$ gives $G^2\ge(1-t^2)n+t\,j!\,\mathbb E_w|B_{2j}(w)|$. A possible next step is to choose the mode and $t$ at each $(w,|v|)$ before integrating, then bound the negative part of the Wigner polynomial by that integrated gain. The comparison with $K$ is open.

## Three-level proof and independent implementation

Write $P=a+bz+cz^2$. After division by the largest coefficient modulus, fix its coefficient to one. In charts 0 and 1 use global phase and rotation to make $a,b$ real nonnegative, then conjugate to make $\Im c\ge0$. The other real coefficient lies in $[0,1]$ and $c\in[-1,1]+i[0,1]$. In chart 2 fix $c=1,a\ge0$. The remaining rotation by $\pi$ reverses $b$, and conjugation permits $b$ in the first quadrant. These choices also cover zero coefficients and ties.

**Analytic vacuum cells.** In chart 0 let $s=\max(b,\sqrt{2|c|})\le3/32$. For $s>0$, $H\ge s^3/4$. Indeed the first two coefficients of $B$ are $2c-b^2,-2bc$. If $b=s$ and $|c|<s^2/4$, the first has modulus at least $s^2/2$. For $b=s,|c|\ge s^2/4$ use the second and $\Gamma(3/2)>1/2$. If $|c|=s^2/2$, use the first when $b<s/2$, and the second otherwise. Here $U=1+2b^2+8|c|^2<2$, so even the weakened estimate $G^2-n\ge s^6/256$ follows from (1). On $|z|\le5/(8s)$, $|P|\ge23/128>|P'|$ since $|P'|\le13s/8$. Thus $F\ge0$ there. On its complement $[-F]_+\le |P'|^2$, and with $y=25/(128s^2)$,
\[
 2K\le 2 e^{-y}(b^2+8|c|^2(1+y))<3s^2 e^{-y}.
\]
The comparison $768e^{-y}<s^4$ holds at $s=3/32$ by Arb and on the entire interval since $y^2e^{-y}$ decreases for $y\ge200/9$. The vacuum itself has equality.

**Additional analytic cells.** Set $a=1,t=b^2,e=c-t/4,D=b^2-4c$. If both roots have modulus at least $R$, the branch of $\sqrt P$ equal to one at zero begins $1+(b/2)z+(e/2)z^2-(be/4)z^3$. The angular mean of $|P|$ dominates the corresponding sum of squared coefficients times radius powers on the disk, by Parseval. On its exterior the mean is at least one. Let $k=(t/2,2|e|^2,3t|e|^2)$, $L=1+\sum k_j$, $y=R^2/2$ and $T=e^{-y}\sum_{j=1}^3 k_j\sum_{l=0}^j y^l/l!$. Then $G\ge L-T\ge1$ and expansion of $L^2$ gives
\[
 G^2-n\ge 2|c-t/2|^2+8t|e|^2-2LT .
\]
Here $L^2\ge(1+t/2)^2+(4+8t)|e|^2$ by dropping nonnegative terms, and $t^2/4+4|e|^2-2|c|^2=2|c-t/2|^2$. The tail bound uses $G^2\ge2LG-L^2$.

For a uniform $R$, the largest reciprocal-root modulus squared is $(t+|D|+2b\sqrt{(|D|+\Re D)/2})/4$, whose upper endpoint is used. Infinite roots are omitted. Root distances of at least 2 imply $|P'/P|\le1$. If the separation is $J>4$, distance $1+1/(J-3)$ suffices. When the nearest distance is at most 2 the other is at least $J-2$, and the reciprocals sum to at most one. One finite root only needs distance one. Writing $u$ for the applicable distance and assuming $R>u$, $F\ge0$ for $|z|<R-u$. Finally $(P')^2=4cP+D$ gives $F\ge-(|D|+2|c|^2)$ by completing a square in $|P|$. Hence $K\le (|D|+2|c|^2)e^{-(R-u)^2/2}$. All parameter tests use 224-bit Arb endpoints, including discriminants that contain zero. Failed tests go to the polar cover.

**Polar cells.** In `round2_verify.py` the disk of radius 8 is partitioned into radial shells and equal angular arcs. In the term $\bar p_i p_j$, $i\le j$, the Wigner kernel is
\[
 e^{i(j-i)\theta} H_{ij}(r),\quad
 H_{ij}(r)=\sum_{k=0}^i(-1)^k k!\binom ik\binom jk r^{i+j-2k}.
\]
Off-diagonals enter as twice their real part. The table encloses extrema and conditional means separately. Radial moments $I_j=\int_l^h r^{j+1}e^{-r^2/2}\,dr$ satisfy $I_j=l^je^{-l^2/2}-h^je^{-h^2/2}+j I_{j-2}$ for $j\ge1$, with $I_{-1}$ from erf and $I_0=e^{-l^2/2}-e^{-h^2/2}$. Angular harmonic means are sinc factors times the midpoint phase. Polynomial ranges are enclosed by Horner evaluation and, when used, midpoint Taylor bounds. A second pointwise lower bound follows from the Taylor coefficients $t_j=P^{(j)}(m)/j!$ at the binary64 center of an enclosing disk. For disk radius $h$ the displaced $t_k$ varies by at most $E_k=\sum_{j>k}\binom jk|t_j|h^{j-k}$. For positive terms in $F$ use $|t_k(z)|^2\ge\max(0,|t_k(m)|^2-2|t_k(m)|E_k)$ and for negative terms use $(|t_k(m)|+E_k)^2$. The sector disk radius includes radial width, the outer radius times half-angle, and rounding of its center.

For a sign-changing cell with $l\le F\le u$ and conditional mean $\mu$, convexity gives $\mathbb E[-F]_+\le(-l)(u-\mu)/(u-l)$. On a constant-sign cell the integral is exact given the mean. Outside radius 8, discard the positive derivative terms in $F$ and integrate the squared odd derivatives using angular orthogonality and the incomplete Gaussian moments. For a lower bound on $G$, choose a complex phase of modulus at most one on each cell from the box center. Integrating its real pairing with $P$ gives a real linear functional $\ell\le G$. The exterior witness is zero. Any chosen $T\ge0$ gives $G^2\ge2T\ell-T^2$.

**Parameter interpolation.** For the product barycentric weights of a box, let $V_j$ denote the variance of the complex coefficient $p_j$, the sum of the variances of its independent real coordinates. Pointwise, $\sum_v\lambda_v F_v=F_p+\sum_j V_j F_{z^j}$. This follows by expanding the Hermitian form and using independence for distinct coordinates. Consequently
\[
 \mathbb E|F_p|\le \sum_v\lambda_v\mathbb E|F_v|+\sum_j V_j\mathbb E|F_{z^j}|.
\]
Use each real half-width squared for its variance and upper-enclose each monomial norm once. Checking the affine Husimi lower bound against all vertex upper bounds plus this common penalty suffices for the entire closed box. Recursive bisection covers both children and fails on any outstanding depth or box limit. Equality occurs only at the vacuum. For mixed states, convexity of the Wigner norm and Minkowski applied to $(\sqrt{p_i Q_i})_i$ yield $M(\rho)^2\ge\sum p_i M_i^2$. Positive weight on a nonvacuum vector preserves strictness.

**Rounding.** The polar implementation has no imports from the round-1 verifiers. It uses Arb to enclose all precomputed Gaussian and trigonometric quantities, checks both inequalities in every conversion to a pair of exact dyadics, and checks exact representation of each vertex multiplier. `round2_polar.cpp` sets IEEE rounding toward $+\infty$ within each entry point and restores the former mode on exit. Lower endpoints use negation of an upper operation. Sums of signed terms round outward even during cancellation. For a chord use an upper numerator and a downward-rounded positive denominator, then cap at $-l$. For a phase proposed from any finite pair $(x,y)$, the denominator bounds $\sqrt{x^2+y^2}$ upward and component magnitudes are divided downward. Thus the witness is admissible regardless of error in the proposal. The build requests strict floating-point semantics, disables contraction, and checks directed addition near both signs of one, multiplication, division and square root at runtime. The trusted arithmetic is python-flint 0.9.0 (224-bit midpoint precision), correctly rounded IEEE binary64 basic operations including sqrt, and a compiler/CPU honoring the floating-point environment. There is no relative-error claim for a cancelling sum and no assumed magnitude bound on converted moments. These changes address the two specific issues in REVIEW_codex_astra.md. [Arb arithmetic and endpoints](https://python-flint.readthedocs.io/en/latest/arb.html)

The independent qutrit traversal visited **14,891 nodes and certified all 7,447 terminal boxes**. The minimum figures below refer to polar leaves. Analytic boxes containing the vacuum have no positive uniform gap.

| Fixed coefficient | Vacuum | Root bound | Polar 24 × 48 | Polar 48 × 96 | Polar 96 × 192 | Minimum polar gap exceeds |
|---|---:|---:|---:|---:|---:|---:|
| $p_0=1$ | 35 | 514 | 314 | 1,394 | 918 | $2.7648\times10^{-7}$ |
| $p_1=1$ | 0 | 0 | 0 | 1,163 | 2,476 | $1.5191\times10^{-5}$ |
| $p_2=1$ | 0 | 0 | 0 | 294 | 339 | $3.1064\times10^{-5}$ |

A generic pure qutrit with three nonzero coefficients cannot be a mixture of two-coordinate rays, because every component of a rank-one density matrix lies on the same ray. This is the substantive distinction from the public sparse-state result.

## Four levels near the vacuum

Let $P=1+bz+cz^2+dz^3$ and $s=\max(|b|,\sqrt{|c|},\sqrt[3]{|d|})$. **Every pure state with $0<s\le1/16$ has strict gap.** Its phases are arbitrary. Here
\[
 B=(2c-b^2)+(6d-2bc)z-2c^2z^2-4cdz^3-3d^2z^4.
\]
Write $(b,c,d)=(s\beta,s^2\gamma,s^3\delta)$, so the maximum of the three scaled moduli is one. If $|\gamma|\ge1/4$, the quadratic coefficient yields $H\ge s^4/8$. Otherwise, when $|\beta|=1$ the constant gives $H\ge s^2/2$. In the remaining case $|\delta|=1$ and the linear coefficient gives $H\ge(6-1/2)\Gamma(3/2)s^3$. Thus $H\ge s^4/8$ in every direction. Here $U\le1+2s^2+8s^4+48s^6<2$ so (1) implies, conservatively, $G^2-n\ge s^8/1024$.

Set $h=15/32$, $R=h/s$ and $y=R^2/2$. Inside the disk,
\[
 F\ge(1-h-h^2-h^3)^2-s^2(1+2h+3h^2)^2-6s^6>0 .
\]
The last comparison is rational at the largest allowed $s$. Outside, drop the positive derivatives and integrate the two negative ones using their angular moments. This yields
\[
 K\le e^{-y}\big[s^2+8s^4(1+y)+72s^6(1+y+y^2/2)+6s^6\big]<3s^2e^{-y}.
\]
The second inequality follows from $s^2(1+y)=s^2+h^2/2$ and the endpoint test in `round2_radial.py`. At $s=1/16$, $y=225/8$ and $6144e^{-y}<s^6$. Since $y^3 e^{-y}$ decreases for $y\ge225/8$, strictness holds throughout the stated neighborhood. This supplies an explicit radius and lower surplus in coefficient coordinates for the earlier qualitative local result.

There is also an explicit mixed-state consequence. Write $q=\langle0|\rho|0\rangle$. If $0<(1-q)/q\le6/16^6$, the same strict bound holds. To see this, diagonalize the traceless Hermitian matrix $\sqrt\rho(|0\rangle\langle0|-qI)\sqrt\rho$ and take a Fourier basis relative to that eigenbasis. Every diagonal entry in the new basis vanishes, because all squared Fourier entries are equal. The nonzero vectors $\sqrt\rho u_j$ give a pure-state ensemble whose normalized members have vacuum probability $q$. For each member $|p_k|^2\le(1-q)/(k!q)\le16^{-2k}$ after normalizing its constant to one. Apply the pure result and Minkowski. This is the equal-vacuum-probability reduction already recorded in the prior review.

**All degrees on the truncated coherent curve.** Let $P(z)=\sum_{k=0}^d (bz)^k/k!$, $m=d+1$, $d\ge1$, $b\ge0$. In the expansion of $\sqrt{P}$ as a series in $bz$, coefficients up to $m-1$ equal those of $\exp(bz/2)$. The coefficient at $m$ is $(2^{-m}-1/2)/m!$, obtained by squaring and matching. Choose a fixed disk in $bz$ of sufficiently small radius that this analytic square root exists on a larger disk. Angular Parseval, followed by the Gaussian moments, gives an expansion of $G$ in $b^2$. The omitted angular series after index $m$ is $O(|bz|^{2m+2})$ on the smaller disk. Its integrated contribution is $O(b^{2m+2})$, and the complementary tail, including all finitely many subtracted moment terms, is exponentially small. The first change to the coefficients of $G$ compared to $\exp(b^2/2)$ is $(2^{m-2}-1)b^{2m}/m!$. Also $n=\exp(b^2)-b^{2m}/m!+O(b^{2m+2})$. In the same small disk in $bz$, $|P|$ is bounded away from zero and every odd derivative is $O_d(b)$, so $K$ is exponentially small. Therefore
\[
 \frac{8\pi\|W\|_1}{M^2}
 =1-\frac{2^{m-1}-1}{m!}\,b^{2m}+O_d(b^{2m+2}).
\]
For four levels the first ratio deficit is **$7b^8/24$**. The qutrit check gives $b^6/2$. The coefficient recurrence and its cancellations were checked with exact fractions for $1\le d\le16$.

**A degree-dependent uniform consequence.** For fixed $d$, set $P(0)=1$ and $s=\max_{1\le j\le d}|p_j|^{1/j}$. There is $c_d>0$ such that the homogeneous gap is at least $c_d s^{2d+2}$ for all sufficiently small positive $s$. For the proof put $P(z)=A(sz)$, where $A(0)=1$, its remaining coefficients lie in the unit disk, and at least one has modulus one. The first $d$ Taylor coefficients (indices $0,\ldots,d-1$) of $AA''-(A')^2$ cannot all vanish. Otherwise $(A'/A)'=O(z^d)$ near zero, whence $A(z)=e^{A'(0)z}+O(z^{d+2})$. Its missing coefficient of degree $d+1$ forces $A'(0)=0$ and then every nonconstant coefficient of $A$ is zero. Compactness therefore gives a positive common lower bound on the maximum of those $d$ coefficients. Returning to $P$ multiplies the coefficient of index $j$ by $s^{j+2}$. The angular coefficient bound gives $H\ge c'_d s^{d+1}$ for $s\le1$, and $U$ is bounded. For $|sz|\le1/4$ the polynomial $A(sz)$ is bounded away from zero and its finitely many scaled odd derivatives tend uniformly to zero. The disk complement costs $O_d(e^{-c/s^2})$ by the odd-derivative moment bound. Equation (1) proves the assertion. The coherent truncation above attains the indicated exponent. The estimates depend on $d$.

## Four levels away from the vacuum

**Pure Arb radial cover.** With $p_3=1$, allow arbitrary complex $p_0,p_1,p_2$ of modulus at most $3/8$. No restriction is imposed on relative phases. At every radius, extracting the third Fourier coefficient gives $G\ge \mathbb E|Z|^3=3\sqrt{2\pi}/2$. Write $F(r,\theta)=A_0(r)+2\Re\sum_{k=1}^3 A_k(r)e^{ik\theta}$, where $A_k=\sum_i\bar p_i p_{i+k}H_{i,i+k}$. Enclose $A_0$ with interval squared moduli, and bound $|A_k|$ by the sum of the moduli of its terms. Where $|A_0|\ge2\sum|A_k|$, the angular mean of $|F|$ is exactly $|A_0|$. Else Cauchy–Schwarz and angular orthogonality bound that mean by $(A_0^2+2\sum|A_k|^2)^{1/2}$. The code may also enclose the negative integral directly and use $n+2K$. For this it uses the decreasing function $(\sqrt{x^2+c}-x)/2$ of $x=A_0$, with $c$ an upper bound on $2\sum|A_k|^2$. Gaussian mass times each enclosing upper bound is summed over 1,024 radial intervals on $[0,8]$. The exterior uses exact upper Gaussian tail moments. Optional lower bounds on $G$ on each shell use the same phase witness as (1), applied to the angular polynomial or its coefficient reversal, extracting any one harmonic relative to its constant. These only strengthen the basic lower bound above. All comparisons and enclosures in this cover use Arb, including the final margin.

**All-Arb interior boxes.** Independently of the radial majorant, `round2_interior.py` encloses the five coordinates $(b,\Re c,\Im c,\Re d,\Im d)$ of $P=1+bz+cz^2+dz^3$ simultaneously. Each coordinate varies by $\pm1/1024$ about its tabulated center. These include states with comparable Fock populations and four nonzero amplitudes.

| Center | Lower bound on $G^2-n-2K$ |
|---|---:|
| $(3/4,-1/2,1/2,1/4,1/4)$ | $0.69159$ |
| $(1,1/2,1/4,-1/4,1/4)$ | $0.50908$ |
| $(3/4,1/2,-1/4,1/4,-1/4)$ | $0.22769$ |

The script evaluates 144 shells and 240 arcs per shell at 224 bits. Jensen gives the cell Husimi lower bound from the modulus of the conditional complex mean. Each parameter product, harmonic range, conditional Wigner mean and chord bound is enclosed directly in Arb. The exterior uses the odd-derivative estimate. For the first closed box the verified lower endpoint exceeds $0.69159018009529792059509564462140603914066854105018$. The bounds apply to every point in each closed box. Minkowski also certifies any mixture of pure states drawn from any of the certified regions.

### Complete chart with dominant cubic coefficient

**The sharp bound is strict on the whole four-level chart $|p_3|\ge\max(|p_0|,|p_1|,|p_2|)$, with $p_3\ne0$.** This condition uses polynomial coefficients. In terms of the physical Fock amplitudes $c_j$ it reads $|c_3|/\sqrt{6}\ge\max(|c_0|,|c_1|,|c_2|/\sqrt 2)$. In particular every pure four-level state with probability at least $6/7$ in level 3 belongs to it. The proof also covers the convex hull of the indicated pure states.

Set $p_3=1$ and $p_0\in[0,1]$ by scaling, global phase and rotation. The remaining rotations by $2\pi/3$ and complex conjugation move $p_1$ into the wedge of arguments $[0,\pi/3]$. We cover its containing first-quadrant square. The real and imaginary parts of $p_2$ both run over $[-1,1]$. If $p_0=0$ the same choices are available. The full five-coordinate starting box is therefore $[0,1]^3\times[-1,1]^2$. Only boxes with one of the two complex moduli strictly above one throughout were discarded. Ties and all boundary phases are included. Use degree three in the polar proof above, including the constant negative derivative contribution $-|P'''|^2/6$ and its exterior tail.

The completed run visited **447,943 nodes**. There were 44,592 certified leaves at $(48,96)$ radial/angular resolution and 162,462 at $(96,192)$, plus 16,918 leaves outside the dominance disks. The leaf count is consistent with the node count of a full binary tree. The smallest polar lower bound on $G^2-n-2K$ exceeded **$8.4629\times10^{-8}$** in this scale. No physical portion of this chart remained unresolved.

Two more all-Arb radial neighborhoods hold with no phase restrictions. With $p_1=1$ and every other coefficient of modulus at most $1/16$, the homogeneous gap exceeded $0.00109877$. With $p_2=1$ and every other coefficient of modulus at most $1/8$, it exceeded $0.13666568$. The radial check for $p_3=1$ and the other moduli at most $3/8$ gave $0.20810778$. The same radial argument uses the Fourier coefficient corresponding to the fixed level in each case.

### The one-parameter cubic coherent truncation

For $P_b(z)=E_3(bz)$, $E_j(w)=\sum_{k=0}^j w^k/k!$, rotation permits $b\ge0$. The vacuum neighborhood covers $b\le1/16$. For $b\ge3$ the cubic coefficient is largest. The bridge verifier uses the following two bounds.

For $b$ in a positive interval $[a,B]$, take $w=bZ$ and a fixed polar grid in $w$. Its Gaussian density is at most $(B/a)^2$ times that of width $B$. A fixed lower Wigner polynomial on the whole interval is
\[
 |E_3(w)|^2-B^2|E_2(w)|^2+(a^4/2)|E_1(w)|^2-B^6/6 .
\]
Bound its negative part by cell ranges, exact conditional means and the chord rule. Taylor expansion of $E_j$ at each sector's enclosing-disk center bounds its modulus above and below. The exact conditional mean uses the four cosine harmonics and radial Gaussian moments of orders zero through six. The odd-derivative bound treats the omitted exterior.

For the Husimi part let $h_j$ be the coefficients of $\sqrt{E_3(w)}$ at zero and $S(r)=\sum_{j=0}^4|h_j|^2r^{2j}$. The monic reciprocal polynomial with coefficients $(1,(3/2),(3/2)^2/2,(3/2)^3/6)$ is Schur stable. The exact rational recursion first tests $|a_n|<|a_0|$, then replaces the descending coefficient vector by $(\bar a_0a_j-a_n\bar a_{n-j})_{j=0}^{n-1}$. To see sufficiency, on the unit circle the reversed conjugate has the same modulus and the reduced polynomial is the difference divided by $z$. Thus $E_3$ is zero-free up to radius $3/2$. Angular Parseval gives a lower bound $S(r)$ inside. Outside, each shell carries a lower bound on the angular mean using Jensen on arcs at its left radius and monotonicity of the circular mean. Integrating the positive part of $S(\text{right})$ minus this lower bound bounds the loss on that shell. On the exterior of the grid use the full tail of $S$. Write $G_4=\mathbb E S(|bZ|)$. All coefficients of $G_4^2-n$ are nonnegative, with the first nonzero coefficient $7/24$ at degree eight. Consequently
\[
 G^2-n\ge (G_4^2-n)(a)-2G_4(B)\,\text{loss}.
\]
This avoids subtraction of two near-vacuum quantities of order one. The script can also lower-bound $G(a)$ by integrating shell support planes and the exterior angular coefficient $r^3/6$. Monotonicity gives $G(b)\ge G(a)$. Each alternative is valid on the entire parameter interval.

For the rest of the bridge, divide all coefficients by the largest monomial coefficient on $[5/8,1]$, $[1,2]$ or $[2,3]$, respectively. Each resulting coefficient is a monotone monomial in $b$. Round the endpoint range outward to dyadics and apply the parameter interpolation proof to its rectangular hull. The upper bound on $K$ here uses a second spatial integration method in `round2_bernstein.py`. Each Wigner term is a polynomial of degree at most six in $r$ times $\exp(ik\theta)$, $|k|\le3$. On an arc starting at $\theta_0$ put $t=\tan((\theta-\theta_0)/2)\in[0,T]$. Multiplication by $(1+t^2)^3$ makes each harmonic a polynomial of degree six, via the numerator $e^{ik\theta_0}(1+it)^{3+k}(1-it)^{3-k}$. Expand the resulting real polynomial in the tensor Bernstein basis on the radial interval and $[0,T]$. These basis functions are positive and sum to one, so the negative part is bounded by the weighted sum of the negative parts of the coefficients. Radial Bernstein weights are integrated exactly up to Arb enclosure. In the angular weights, $d\theta/(2\pi)=dt/(\pi(1+t^2))$. Dropping the positive reciprocal denominator $(1+t^2)^{-4}\le1$ gives the upper weight $T/(7\pi)$ for each angular basis element. The vertex kernel accumulates the mass-weighted negative coefficients with directed rounding. This method never needs to locate a Wigner nodal curve.

The scaled interval $[1/16,5/8]$ passed in **445 closed Arb intervals** with smallest lower bound exceeding $6.6081\times10^{-11}$. The three remaining bridge ranges used 10, 5 and 1 closed intervals, with lower bounds above $0.0016798$, $0.064883$ and $0.17374$ in their respective homogeneous chart normalizations. The proof covers the entire complex-amplitude curve by rotation, with equality at $b=0$.

### Complete chart with dominant quadratic coefficient

**All four-level pure states with $|p_2|\ge\max(|p_0|,|p_1|,|p_3|)$ are strict.** Set $p_2=1$, make $p_0\ge0$, and use the residual sign rotation and conjugation to put $p_1$ in the first quadrant. The two coordinates of $p_3$ remain unrestricted in the unit disk. The enclosing box and the dominance-disk pruning are the same size as for the preceding cubic-leading chart. The run used polar Husimi support planes and the Bernstein Wigner bounds described above. It visited **16,103 nodes**. There were 4,477 and 3,268 certified leaves at the first two resolutions and 307 leaves outside the dominance disks. The positive minimum homogeneous lower bound exceeded $1.60548\times10^{-5}$. This chart includes arbitrary relative phases and zero lower coefficients.

### Complete chart with dominant linear coefficient

**All four-level pure states with $|p_1|\ge\max(|p_0|,|p_2|,|p_3|)$ are strict.** Take $p_1=1$, $p_0\in[0,1]$, $\Im p_2\ge0$ by conjugation, and let $p_2,p_3$ range in their unit disks. The same Bernstein parameter-box comparison visited **107,037 nodes**. It certified 10,857, 41,215 and 407 leaves at the three resolutions and excluded 1,040 leaves outside the dominance disks. The minimum homogeneous lower bound exceeded $2.02505\times10^{-6}$.

### Tests for the constant-leading four-level chart

The solver first uses the explicit punctured vacuum neighborhood. For other boxes it can combine (1) with a direct interval upper bound for $K$. With a lower bound $H_L$ from the five curvature coefficients and a norm upper bound $n_U$, use $t=\min(1,H_L/(2n_U))$, rounding the proposed value toward zero. This gives the nonnegative candidate surplus $tH_L-t^2n_U$ on the whole box. A Schur test on the reciprocal polynomial can also certify a common zero-free radius $R$. If $R>25/8$, then at $|z|<R-25/8$ each root is farther than $25/8$ from $z$. Logarithmic differentiation gives $|P'/P|\le3/(25/8)$ and $|P'''/P|\le6/(25/8)^3$. Their squared contributions to $F/|P|^2$ cost at most $9/(25/8)^2+6/(25/8)^6<1$. Missing roots only improve this estimate. The odd-derivative tail beyond this disk bounds $K$.

A second lower bound is useful near the coherent curve. For $N=3,4,5$, compute the first $N+1$ coefficients $h_i$ of $\sqrt P$ formally, with $h_0=1$. Let $g_N=\sum_{i=0}^N 2^i i!|h_i|^2$. The product identity gives, for $0\le k\le N$,
\[
 \sum_{i=0}^k 2^k i!(k-i)!\,
 \left|h_i h_{k-i}-2^{-k}\binom ki p_k\right|^2
 =\sum_{i=0}^k2^k i!(k-i)!|h_i h_{k-i}|^2-k!|p_k|^2 ,
\]
where $p_k=0$ for $k>3$. Summing and adding the positive terms for $i,j\le N$, $i+j>N$ gives $g_N^2-n$. This representation avoids cancellation in interval evaluation. On the zero-free disk, Parseval bounds the circular mean from below. Its monotonicity preserves the same lower bound at radius $R$ throughout the exterior. Relative to retaining all Gaussian moments of the truncated series, the loss is at most
\[
 T_N=e^{-y}\sum_{k=1}^N 2^k k!|h_k|^2\sum_{l=0}^{k-1}y^l/l!,\qquad y=R^2/2.
\]
The missing highest term in the incomplete-gamma polynomial is exactly the retained value at $R$. Thus $G^2-n\ge g_N^2-n-2g_NT_N$. Each candidate lower bound is compared to twice either the derivative tail or the Bernstein upper bound for $K$ with all coefficients enclosed simultaneously. The interval Bernstein calculation bounds the signed coefficient of each positive basis function before taking its negative part.

For grid certificates in this chart the Husimi witness can follow the linear phase. On each Cartesian cell choose a unit-disk number $s_J$ and multiply it by $e^{it\,\Im z}$, with $t$ chosen on a $1/64$ grid near the box-center linear coefficient. The admissibility of the witness holds for every state in the box. Integrals of $e^{-ity}z^k$ on a Cartesian cell factor into one-dimensional complex Gaussian moments. For $f(y)=e^{-y^2/2-ity}/\sqrt{2\pi}$, $I_0=\int_l^h f$ is the difference of complex error functions at $(h+it)/\sqrt2,(l+it)/\sqrt2$, multiplied by $e^{-t^2/2}/2$. Integration by parts gives $I_k=l^{k-1}f(l)-h^{k-1}f(h)-itI_{k-1}+(k-1)I_{k-2}$. The $x$ moments use $t=0$. The linear support and dyadic endpoint checks then work as before. Alternatively, $2T\ell(p)-T^2-n(p)$ is concave in the real coefficients, so its minimum on the box is bounded below by its smallest vertex value. A uniform Bernstein upper bound on $K$ can be subtracted directly in this test.

**Completed vacuum-chart traversal.** The starting box is $p_0=1$, $0\le p_1\le1$, $p_2\in[-1,1]+i[0,1]$, $p_3\in[-1,1]+i[-1,1]$. Conjugation supplies the sign restriction on $\Im p_2$. The first trial stopped on an unresolved near-vacuum box. Its complex absolute-value enclosure reached zero although the real component excluded zero. The successful verifier lower-bounds a complex modulus by the square root of the sum of the separate squared distances of its real and imaginary intervals to zero. This is a valid rectangle bound even when an interval contains zero. The final run visited **653,619 nodes** and closed all **326,810 leaves**:

| Decision | Leaves |
|---|---:|
| Outside dominance disks | 1,248 |
| Explicit vacuum neighborhood | 201 |
| Curvature with Gaussian tail | 1,789 |
| Square-root series with Gaussian tail | 17 |
| Analytic surplus with uniform Bernstein upper bound | 51,098 |
| Modulated support with interpolated vertices, resolutions 0 / 1 / 2 | 128,140 / 128,771 / 15,283 |
| Modulated support with direct uniform Bernstein bound, resolutions 0 / 1 / 2 | 6 / 122 / 135 |

In this chart the three Cartesian support meshes have 2, 4 and 8 cells per unit length in each coordinate on $[-8,8]^2$. At the same levels, the radial/arc Bernstein partitions use $(7,12),(12,20),(18,32)$ cells. These Bernstein resolutions also apply to the quadratic- and linear-leading chart runs with polar Husimi support. The smallest recorded grid margin in the vacuum chart exceeded $1.30698\times10^{-10}$. No uniform positive gap is claimed for the boxes that contain the vacuum.

**Conclusion for four levels.** Every nonzero amplitude vector has a largest polynomial coefficient in modulus. The four chart symmetry arguments cover ties, lost degree, complex phases, and all coordinate faces. Each of the four verified traversals drained its stack. Across the four charts the node count is 1,224,702, the number of certified leaves after removing wholly exterior boxes is 592,840, and the remaining 19,513 leaves were discarded by rigorous dominance tests. Overlaps between chart boundaries are harmless. The charts give strictness at every nonvacuum pure state. Convexity of $\|W\|_1$ and concavity of $M^2$ then give strictness at every nonvacuum mixed state supported in the four-level subspace. Each chart has its own homogeneous normalization, so its minimum reported margin refers to that chart. The general proof still lacks an estimate of the signed Wigner integral for arbitrary Fock degree. Neither a counterexample nor a full unrestricted proof follows from these computations.

## Independent controls and replay

The Cartesian control in `round2_audit.py` evaluates Fock matrix units by associated Laguerre polynomials in $x,y$. On Cartesian rectangles it computes a lower bound on $K$ from the signed mean, and an upper bound on $G$ by conditional Cauchy–Schwarz. The exterior of the square costs at most $e^{-16}\sqrt U$ on the Husimi side. On three complex examples, including two genuine four-level superpositions, each polar/Bernstein upper bound on $K$ exceeded that independent lower bound and each polar/carrier lower bound on $G$ lay below that independent upper bound. The continuous box tests establish the certificate. A separate radial Laguerre root bisection enclosed $K$ at all four Fock endpoints, e.g. $K(z^3)$ in $2.930020145975114616387087053199282235118584582466380\pm4.0\times10^{-52}$. This is the homogeneous quantity with $n=6$.

The research virtual environment has python-flint 0.9.0. The native runs used Apple clang 21.0.0 on arm64. The precision setting of 224 bits applies to the Arb operations. Dyadic endpoint enclosures certify comparisons in the native reductions. The printed small margins are conservative lower endpoints and do not estimate the physical minimum to 50 decimal places. Run the commands separately from this directory. Each command below has a deadline under 45 minutes. Temporary compiler output is created inside the target directory and removed at normal exit.

~~~sh
PY='python3'
timeout 2400 "$PY" -B -u round2_verify.py qutrit
timeout 2400 "$PY" -B -u round2_verify.py chart4 --chart 3 --kernel polar
timeout 2400 "$PY" -B -u round2_verify.py chart4 --chart 2 --kernel bernstein
timeout 2400 "$PY" -B -u round2_verify.py chart4 --chart 1 --kernel bernstein
timeout 2400 "$PY" -B -u round2_verify.py chart4 --chart 0 --kernel bernstein
timeout 850 "$PY" -B -u round2_curve.py
timeout 60 "$PY" -B round2_radial.py
timeout 60 "$PY" -B round2_interior.py
timeout 60 "$PY" -B round2_verify.py check
timeout 60 "$PY" -B round2_audit.py
shasum -a 256 -c SHA256SUMS_codex.txt
~~~

A final replay reproduced the qutrit counts and all three printed minimum grid margins. As a separate check of the cubic-leading chart, the Bernstein integrator with polar Husimi support also passed: 3,097 nodes, 1,511 positive grid leaves and 38 exterior leaves, minimum grid margin above $0.00035221309$. This additional traversal is excluded from the four-chart totals. To replay it, use the chart-3 command above with `--kernel bernstein`.

The previous referee reviewed the first Cartesian qutrit implementation. The present polar implementation, Bernstein bounds and four-level results have local mathematical and computational checks. They have no new external referee report or Lean formalization. The original hashed proof and scripts passed their SHA-256 checks. The report and code stayed local. Runs used one computational worker and no explicit niceness adjustment. One chart-2 launch sampled a shared load of 11.55 alongside process startup. Later long launches checked the load before starting. [Previous round](CODEX_ROUND.md) · [Previous referee report](REVIEW_codex_astra.md)

