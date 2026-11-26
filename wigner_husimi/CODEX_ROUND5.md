# Round 5 · Wigner negativity and the square-root Husimi integral

**PARTIAL RESULT for the unrestricted conjecture.** The sharp inequality holds on the span of **any two coherent states, at every separation**, for all complex weights and every mixed state on that span. Equality requires one coherent state. Two independently derived continuum certificates overlap on $9/10\le d\le5/4$. For Fock superpositions there are also whole infinite-dimensional subspaces on which the vacuum can be coupled with arbitrary strength and arbitrary excited–excited coherences. A further population test allows every photon number to be occupied. An unrestricted strict counterexample, if one exists, can be transferred to a band of half-width $C\sqrt N$ around **each** sufficiently large photon number $N$. The general inequality and its general equality case remain open.

Write $G(\rho)=(8\pi)^{-1/2}\int\sqrt{Q_\rho}$, $L(\rho)=\int|W_\rho|$, and $D=G^2-L$. A vector denotes its unnormalized outer product. Its Bargmann amplitude is $P(z)=\sum c_n z^n/\sqrt{n!}$. Write $Z=X+iY$ with independent standard real normals, so $G(P)=E|P(Z)|$. Under the vacuum Wigner measure the signed density of a pure state is $F_P(Z)$, with $EF_P=\|P\|^2=n_P$. Thus $L(P)=n_P+2K$, $K=E(-F_P)_+$. Use $w,v$ for independent complex Gaussians of density $e^{-|w|^2}/\pi$, with half the coordinate variance of $Z$. All inequalities with an infinite right side are understood in the extended sense. Statements about equality concern finite values.

## Literature and scope · 26 November 2026

The source was reopened before working on the extensions. Conjecture 1 concerns all single-mode states, Proposition 1 gives the pure-to-mixed reduction, and Proposition 2 has twice the conjectured constant. The source uses a two-coherent example for different Rényi orders. The arXiv identifier API returned v1. OpenAlex returned zero citing works and the Zenodo records API returned zero hits for the quoted identifier. [Original paper](https://arxiv.org/html/2611.30969v1) · [OpenAlex](https://api.openalex.org/works/W7239408307) · [Zenodo query](https://zenodo.org/api/records?q=%222611.30969%22)

Physics-Workbench main remained at a924c28. At the checked research head f891de3 the changes since the previous audit added numerical campaign batches, including triples and coherent bands. The status still listed continuum certificates for 54 of 120 excited pairs through level 16. Its diagonal, sparse and local results are prior work. LAIF main remained 7a7b6fb and gh-pages remained ec9f571. Its fixed-cutoff local theorem overlaps small parts of the Fock results here. Searches combining the identifier/title with proof, coherent-state span, Fock superpositions, cyclic support and photon bands included GitHub/openai/math, Zenodo, Preprints.org, OpenReview, ResearchGate and Hexagon. A direct Scholar response yielded no extractable result titles. A final git-ref check found Physics-Workbench research at ffe2427; its intervening diff consisted of eight campaign JSON files, including the next numerical triple and coherent-band batches. [Final research delta](https://github.com/shunyaekam/Physics-Workbench/compare/f891de3f81725fd16f536c239558afe05db38fc7...ffe24279930e8638e3b282b879cc2fc06ce24da2)

No matching full two-coherent-state span theorem, vacuum extension on the spaces below, or mesoscopic-band supremum theorem was identified. Search coverage does not establish priority. [Previous detailed audit](NOVELTY_round3.md) · [Physics-Workbench changes](https://github.com/shunyaekam/Physics-Workbench/compare/1194db640c3d6cde5a65e949747f2d9f7d3ea282...f891de3f81725fd16f536c239558afe05db38fc7) · [Pair and triple campaign](https://github.com/shunyaekam/Physics-Workbench/blob/f891de3f81725fd16f536c239558afe05db38fc7/campaign/fock-pairs/status.md) · [LAIF local theorem](https://github.com/ssenge/LAIF/blob/7a7b6fb4d8d7032eb71e66c6fdf2841b62dcaeaa/laif/phase-space-negativity-local-maximality/README.md)

## 1. Every two-coherent-state span

**Theorem.** For any complex centers $\alpha,\beta$, every density operator on their coherent-state span satisfies $L\le G^2$. For distinct centers, only the two individual coherent projectors give equality.

### An exponential integral of the local Bargmann curvature

For any entire physical amplitude with finite $G$, put $B=PP''-(P')^2$, and $\Phi(u)=(1-e^{-2u})/(2u)$, with $\Phi(0)=1$. The following pointwise-optimized version of the Round 2 two-copy estimate holds:
$$
 G(P)^2-n_P\ \ge\ E_w\big[|B(w)|\,\Phi(|P(w)|^2/|B(w)|)\big].                 \tag{1}
$$
The integrand is zero when $B=0$. Indeed $G^2=E|P(w+v)P(w-v)|$, and $n_P=E|P(w)|^2$. At fixed $w,r=|v|$, the constant and second Fourier coefficients of this analytic product are $P(w)^2$ and $r^2B(w)$. Align their phases and test with $(1+t e^{-2i\theta})/(1+t e^{2i\theta})$, $0\le t<1$. Its constant is $1-t^2$ and its sole negative mode is $-2$ with coefficient $t$. The angular integral is at least $(1-t^2)|P|^2+tr^2|B|$, also at $t=1$ by continuity. Optimize before integrating. Conditional on $w$, $V=r^2$ is unit exponential. After subtracting the constant and dividing by $|B|$, the gain is $V^2/(4u)$ for $V\le2u$ and $V-u$ otherwise. Integration gives exactly $\Phi(u)$. This also proves the formula at $u=0$. Only finite-circle Taylor expansions and nonnegative integration enter. The estimate alone cannot cover high number states. For $P=z^j$, $B=-jz^{2j-2}$ and $E|B|=j!=n_P$, so its certified surplus is at most $n_P$, while the number-state Wigner norm divided by $n_P$ grows on the order of $\sqrt j$ by Round 4's diagonal asymptotic. The local optimization was suggested in Round 2. Its explicit exponential integral gives a stronger sufficient test than optimizing one constant for all $w,r$. [Earlier two-copy estimate](CODEX_ROUND2.md)

### Nodes of the two-exponential amplitude · $0<d\le5/4$

Displace and rotate the centers to $\pm a$, $a=d/2>0$. Each genuine two-term amplitude is $P=C\sinh(a(z-z_0))$ for a complex $z_0$ and nonzero $C$, by the complex logarithm of the coefficient ratio. Its nodes are spaced by $i\pi/a$. Put $s=a^2$, $h=\sinh(s)/s$, and let $x=|\Re z_0|$, $y=\operatorname{dist}(\Im z_0,(\pi/a)\mathbb Z)$. Both integrals are invariant under these reflections and changes of representative. The parameter range is $x\ge0,\ 0\le y\le\pi/(2a)$, including destructive cancellation. Set $S_a(t)=(\sinh(at)/a)^2, T_a(t)=(\sin(at)/a)^2$. Then
$$
 |B|=a^2|C|^2,\quad u(w)=S_a(\Re w-x)+T_a(\Im w-y),\qquad
 2K/|B|=2E[ h-e^{-s}S_a(X-x)-e^s T_a(Y-y)]_+.                         \tag{2}
$$
Indeed the signed derivative squares $F_P=\sum_{j\ge0}(-1)^j |P^{(j)}|^2/j!$ sum to $\cosh(s)|P|^2-h|P'|^2$ since $P''=sP$. The derivative formula follows from the Wigner dyad generator $e^{uz+v\bar z-uv}$; here it can also be checked directly on the four exponential dyads. The series converge absolutely for this amplitude. Gaussian quadrature was first used as a sign test for (1)–(2); all bounds below use analytic inequalities or outward arithmetic.

On the positive-part support let $\eta=\operatorname{dist}(Y-y,(\pi/a)\mathbb Z)$. Equation (2) gives $\cos(2a\eta)>e^{-2s}\cosh(2a(X-x))\ge e^{-2s}$. Since $2a\le5/4<\pi/2$ and $\log\cos t\le-t^2/2$ there, $\eta<1$. Also $|X-x|<2$ since $e^{-s}(X-x)^2<h<26/25$. Thus for $0<a_0\le a\le a_1\le5/8$, or $a_0=0$ by continuation,
$$
 e^{s}T_a(\eta)\ge(1+s)(1-s/6)^2\eta^2\ge(1+a_0^2/2)\eta^2,qquad
 e^{-s}S_a(v)\ge e^{-a_1^2}S_{a_0}(v).
$$
The first estimate uses $\sin t/t\ge1-t^2/6$ and $s\le25/64<1/2$; $S_0(v)=v^2$. For (1), $u\le S_{a_1}(\Re w-x)+(\Im w-y)^2$, and $\Phi(u)=\int_0^1e^{-2tu}dt$ is positive, convex and decreasing.

The unbounded node region has an analytic bound. Put $R=\max(x,y)$. Jensen gives $E\Phi(u)\ge1/(1+2Eu)$ since $e^{2u}\ge1+2u$. Here $Eu=h+e^s S_a(x)+e^{-s}T_a(y)$, so $1+2Eu\le5+4R^2 e^{5R/4}+2R^2$. A negative Wigner value requires a standard normal coordinate of absolute value at least $R-2$, also for all translated nodes since $y\le\pi/(2a)$. Thus $2K/|B|\le6e^{-(R-2)^2/2}$ for $R\ge8$. The product of this upper bound with the preceding denominator is less than one at 8 and decreases thereafter (each term has logarithmic derivative at most (2/R+5/4-(R-2)<0)). This covers arbitrarily weak coefficients and arbitrarily small nonzero separations.

**Compact certificate.** On $0\le x,y\le8$ the mesh has width $1/40$ in each node coordinate. Three closed slabs in $a$ have endpoints $0,9/20,11/20,5/8$. For the Husimi lower bound use the above decreasing function of the two absolute distances, rounded down at the upper spatial endpoints on a mesh of width $1/48$. Discard distances above 12. For the Wigner upper bound use the positive part in (2) with $h(a_1)$ and the lower bounds on its two quadratic terms, evaluated at the lower spatial endpoints. Distances above 2 cannot contribute.

For a normal $T$ of either variance, the folded CDF $P(|T-c|\le v)$ decreases in $c\ge0$, by differentiating its two error functions. Therefore the expectation of each **decreasing kernel** decreases in either center. For (1) take both upper parameter endpoints, for the principal Wigner node take the lower endpoints. For the two pairs of neighboring nodes with indices $k=1,2$, lower bounds on their distances from the origin are $kP_0+y_{\rm lo}$ and $\max(kP_0-y_{\rm hi},(2k-1)y_{\rm lo})$, $P_0=\pi/a_1$. The latter uses the physical restriction $y\le\pi/(2a)$. The remaining nodes have distances at least $5(k-1/2)$. Their total upper-bound contribution is below $12e^{-10.5^2/2}/(1-e^{-5})<10^{-20}$, since the active distance is below 2. Rectangles including nonphysical corners cause no loss of coverage.

The script rounds the **cumulative** folded probabilities down or up on a $2^{-19}$ mesh, monotonizes them, and takes successive differences. Summation by parts against the decreasing kernel justifies both directions, including the step to zero at the final boundary. The kernel values are rounded on a $2^{-20}$ mesh. Arb at 256 bits encloses the elementary functions. Integer matrix multiplication sums products of nonnegative entries, following explicit monotonicity and signed-64-bit overflow checks. Each unit in the following column is exactly $2^{-58}$, before the alias tail subtraction.

| Range of $a$ | Rectangles | Smallest integer lower gap |
|---|---:|---:|
| $0<a\le9/20$ | 102,400 | 99,012,562,470,330 |
| $9/20\le a\le11/20$ | 102,400 | 34,082,085,714,699 |
| $11/20\le a\le5/8$ | 102,400 | 14,254,110,700,903 |

These are lower bounds on $D/|B|$ after dividing by $2^{58}$ and subtracting $10^{-20}$. No extrapolation from the positive mesh values to a parameter boundary is needed.

### Independent lognormal certificate · $9/10\le d\le3$

Use the Round 4 chart $|0\rangle+b e^{i\varphi}|d\rangle$ with $0<b\le1$, $s=e^{-d^2/2}$, $a=s\cos\varphi$ in this paragraph only. In the original standard normal measure put $t=b e^{dX-d^2/2}$, $\theta=\varphi+dY$, $F=1+2t\cos\theta+s^2t^2$, and $h(t,\theta)=|1+t e^{i\theta}|-1-t\cos\theta$. Write $H(t)=E_\theta h/t, N(t)=E_\theta(-F)_+/t$. Tilting by $t/b$ replaces $t$ by $\tau=b e^{dX+d^2/2}$. The exact signed deficit is
$$
 D/b=2E[H(\tau)-N(\tau)]-b+b(a+EH(\tau))^2.                         \tag{3}
$$
The weak-amplitude endpoint is analytic. The inequalities $h\ge t^2\sin^2\theta/[2(1+t)]$, $h\le t^2/2$, and $(2t-1)_+\le32t^3/27$ follow by squaring, rationalization, or maximizing the scalar quotient. Since $Et^j=b^j\exp((j^2-j)d^2/2)$, discarding the square gives $D/b^2\ge\sinh(d^2)-1-(1/2+64/27)b e^{3d^2}$. Retaining the square with $(ab+Eh)^2\ge a^2 b^2-b^3e^{d^2}$ improves the phase-independent constant to $\cosh(d^2)-1$, with total error at most $4b e^{3d^2}$. This uses $E\sin^2\theta=(1-s^4\cos(2\varphi))/2$, whose phase contribution cancels $a^2$ in the quadratic coefficient. For the first estimate insert $E\sin^2\theta\ge(1-s^4)/2$ before lower bounding $E[t^2/(1+t)]$ by $Et^2-Et^3$. For the second, let $c=|\cos\varphi|$. After dividing by $b^3 e^{3d^2}$, the combined cubic losses from $h$ and the square are at most $(1+s^4)/2-s^4c^2+s^5c\le1+s^6/4\le5/4$; adding $64/27$ still costs less than 4. Thus every fixed $d>0$ has the explicit all-phase weak-weight threshold $b<(\cosh(d^2)-1)e^{-3d^2}/4$.

For the finite bridge set $p=\min(t,1/t)$, $k=\max(1,t)$, $V=(1-1/t)_+$, $S=1-s^4\cos(2\varphi)$, and $m=(a-s^9\cos(3\varphi))/(2S)$. Then
$$
 H(t)\ge V(1-a)+\frac{Sp}{2k[\sqrt{1+p^2+2pm}+1+pm]} .
$$
To see this, reverse $t>1$ using $h(t)=(t-1)(1-\cos\theta)+t h(1/t)$. Write $h(p)=p^2\sin^2\theta/(|1+p e^{i\theta}|+1+p\cos\theta)$. Jensen for the reciprocal in the distribution weighted by $\sin^2\theta$, followed by concavity of the square root, gives the displayed bound. Its normalized cosine mean is $m$. For $q=(1/t+s^2t)/2<1$, set $U=2(\sqrt{1-q^2}-q\arccos q)/\pi$, $W=(\arccos q-q\sqrt{1-q^2})/\pi$. The constant and first cosine coefficients of $2(-\cos\theta-q)_+$, in the convention of uniform cosine moments, are $U,-W$. All further coefficients are bounded by $U$ in magnitude. Wrapped-normal Fourier damping gives $N(t)\le(1+2s^4/(1-s^5))U-2aW$. At $q\ge1$ the negative part vanishes.

The certificate for $5/4\le d\le3$ uses just these inequalities. The separate overlap down to $9/10$ uses four Fourier modes: minorize $h(p)/p^2$ by its chords in $c=\cos\theta$ on 32 angular subintervals using concavity in $c$. Integrate each linear piece against the first four cosines exactly. For the negative part integrate the same four modes on its active arc. In both cases the omitted contribution is at most $2s^{25}/(1-s^{11})$ times the uniform mean of the nonnegative integrand being expanded. An upper bound for $H$ also follows from $h(p)\le p^2/2$ and $h(t)/t\le1-\cos\theta$. This retains the square in (3) on intervals where $a+EH<0$.

On a log-radius cell the code uses its left endpoint for $H$, which increases since $h(t,\theta)$ is convex through the origin. For $N$ it uses a lower bound on $q\ge s$ valid throughout the cell. Survival probabilities of the tilted normal enclose each step-function expectation by summation by parts with the sign of each increment. The lowest log-tail has $H\ge0$, $N=0$; the upper tail has $N=0$ by $s^2t>2$. Log-amplitude extends from the analytic endpoint to $b=1$. Rounding uses Arb at 256 bits and exact integers on a $2^{-192}$ mesh. Each acceptance tests a strictly positive integer. The minimum printed decimal is diagnostic. The numbers of certified boxes in consecutive separation intervals are:

| Endpoints | Boxes |
|---|---:|
| $9/10,15/16,9/8,5/4$ | 151,392 + 251,712 + 45,600 |
| $5/4,11/8,13/8,9/4,3$ | 188,608 + 108,672 + 49,424 + 6,520 |

The 801,928 boxes of this second method include the overlap. The previous analytic bound covers $d\ge3$. For $d=0$ the span has dimension one. For $d>0$ the genuine two-term exponentials have nodes and cannot be coherent. A spectral ensemble in the span gives the mixed inequality by the Wigner triangle inequality and integral Minkowski on square-root Husimi densities. Equality requires each member to be coherent and the component Husimi densities to be proportional, which forces the same center. The same argument covers countable mixtures in which each component has its **own** pair of centers. At finite mixed $G$, integral Minkowski guarantees absolute Wigner summability for this extension. [Round 4 large-distance proof](CODEX_ROUND4.md)

## 2. One exponential variable for arbitrary superpositions

Let $f$ be an entire Bargmann tail vanishing to order at least $n\ge1$, possibly with infinitely many arbitrarily phased coefficients. It may also take values in a Hilbert space. For the remainder of this section put $X=|Z|^2/2\sim{\rm Exp}(1)$, $R_n(X)=X^{n/2}/\Gamma(1+n/2)$, $m(X)=E_\theta\|f(\sqrt{2X}e^{i\theta})\|$ and $u=Em=G(f)$. For $0<u<\infty$ and any convex function with defined expectations,
$$
 E\,\Psi(\|f(Z)\|)\ \ge\ E\,\Psi(m(X))\ \ge\ E\,\Psi(uR_n(X)).       \tag{4}
$$
In fact $f=z^nh$ and the circular mean of $\|h\|$ increases by subharmonicity (also by Cauchy's formula and the Poisson kernel for Hilbert-valued functions). Thus $m/(uR_n)$ increases, while $m$ and $R_n$ themselves increase. The two profiles have equal means. Unless identical, their order switches once, allowing intervals of equality. Subtract a supporting affine function of $\Psi$ at the crossing value. Its remainder decreases on the left and increases on the right, giving the second comparison. Conditional Jensen gives the first. The same argument compares $R_n$ to $R_{n_0}$ whenever $n\ge n_0$. Concave tests give reversed inequalities. This extends the monomial reduction of Round 4; it does not assume independent phases or rotational uniformity of the value of $f$.

### A gap comparison with no internal restrictions on the excited block

Suppose the only allowed levels are $0$ and **all** $j\ge64$. Write $\tau=\Pi_{\ge64}\rho\Pi_{\ge64}$, $a=\sqrt{\rho_{00}}>0$, $u=G(\tau)/a$. For $2^{-16}\le u\le2^{16}$ one has
$$
                D(\rho)\ \ge\ D(\tau)+a^2u/32.                         \tag{5}
$$
This includes arbitrary mixed states and every vacuum–excited and excited–excited coherence allowed by positivity. It transfers any known nonnegative bound for the excited block; when that bound is unknown, (5) is a comparison of two physical deficits.

To prove it, divide the amplitude vectors by $a$. In an ensemble write the square-root Husimi amplitude as the norm of $e+f(z)$, with a constant unit vector $e$ and a Hilbert-valued analytic $f$ of order at least 64. Then $Em=u$. On each circle its mean norm is at least $\max(1,m-1)$, by the constant coefficient and the triangle inequality. Hence $G(\rho)/a\ge1+u-E\min(2,m)\ge1+u-\sqrt{2u}\,h_{64}$ by (4), where $h_{64}=E\sqrt{R_{64}}=1/\sqrt{\binom{32}{16}}<1/24000$.

For the Wigner cross term put $b(z)=\langle e,f(z)\rangle$, using the convention in which this is analytic. With $d\mu=e^{-|z|^2/2}d^2z/(2\pi)$, the ordinary Bargmann projection $P$ has $L^1(\mu)$ norm at most 2. Indeed its kernel with respect to $d^2w/\pi$ is $\exp(z\bar w-|w|^2)$, and integrating its absolute value in $z$ costs exactly the factor 2 in this norm. It reproduces $b$ and kills $\bar b$ since $b(0)=0$, as follows by Fock orthogonality (the physical amplitudes have finite standard Fock norm). Applying it to $2i\Im b$ gives $\int|\Im b|\ge\int|b|/4$. The triangle inequality on the two-component vector $(|\Re b|,|\Im b|)$ gives $\int|\Re b|\le c\int|b|\le cu$ with $c=\sqrt{15}/4<31/32$. The signed vacuum cross density is $2\Re b$ in the same Gaussian measure, so $L(\rho)\le a^2(1+2cu)+L(\tau)$. These identities also follow by finite truncation and the bounded parity operator. The Husimi lower bound is positive. On squaring it and dropping a nonnegative square, the gain over $D(\tau)$ divided by $a^2u$ is at least
$$
 2(1-c)-2\sqrt2\, h_{64}\,(\sqrt u+1/\sqrt u)>1/32 .
$$
The exact constants use $\sqrt u+1/\sqrt u<257$. For other minimum levels use $E\sqrt{R_n}$ in the same formula. For $u>2^{16}$, if $L(\tau)\le(1991/2000)G(\tau)^2$, already $G(\rho)/a\ge u-1$ and the above Wigner bound give strictness. The very weak vacuum perturbation, uniform in its direction, requires more information on the excited amplitudes.

### All vacuum weights with cyclic excited support

For a scalar $f$, scale the vacuum amplitude to 1 and put
$$
 H(w)=|1+w|-1-\Re w,\qquad C(w)=H(w)-(-1-2\Re w)_+.
$$
The exact pure-state formulas and the Wigner triangle inequality give
$$
 D(1+f)\ \ge\ 2EC(f)+(EH(f))^2-L(f).                                  \tag{6}
$$
No pointwise positivity of $C$ is assumed. Round 4 gives a negative example on one circle for a general angular polynomial.

**Theorem.** Let the excited support lie in one residue class $k$ modulo $M$, with $q=M/\gcd(k,M)\ge5$. If the first allowed level is at least 10 and $L(f)\le(1991/2000)u^2$, then every vacuum amplitude and every complex multiple of $f$ obey the conjecture, strictly whenever the excited component is nonzero. At minimum level 14 the allowable self cost improves to $4999/5000$. In particular, if distinct excited levels also satisfy the Round 4 condition
$$
 \left|\sqrt{1+j/2}-\sqrt{1+l/2}\right|\ge9/2,
$$
the **entire closed span of the vacuum and these levels** satisfies the sharp inequality, with arbitrary density matrix and equality only at the vacuum. An example is $\{0\}\cup\{1+5(8+3j)^2:j=0,1,\ldots\}$. The previous separated-shell result required a restriction on the added vacuum weight. Here the restriction is removed. Simultaneous displacements give equivalent spaces.

For completeness, rotation by $2\pi/M$ cycles the values of $f$ through an exactly regular $q$-gon. Conditional on $t=|f|$ and a starting orientation, use the average over these rotations, denoted by a subscript $q$. This is an averaging identity for the original angular integral. Fourier extraction and the constant coefficient give $g_q=H_q\ge(t-1)_+$ and $G(1+f)\ge u$. For $q\ge5$ the signed angular comparison is
$$
 C_q\ \ge\ t^2/[64(1+t)],\qquad C_q\ \ge\ (7t/24-1)_+.                \tag{7}
$$
For $t\le1/2$ the hinge vanishes and rationalization gives $H\ge(\Im w)^2/[2(1+t)]$ by continuity. The polygon averages $\sin^2$ to $1/2$. For $t\ge4$ the cost of the hinge is at most $t/\sqrt2$ by the zero first moment and the cosine second moment. Consequently $C_q\ge(1-1/\sqrt2)t-1$ at every $t$ and this suffices at $t\ge4$. For $q\ge32$ use the Round 4 uniform-angle bound $C_\infty\ge\min(t^2,t)/32$. The absolute error of the $q$-point average for a periodic function with derivative of total variation $V$ is at most $\pi V/(6q^2)$, by two Fourier integrations by parts and summing multiples of $q$. The variations for $|1+t e^{i\theta}|$ and the hinge are at most $4t$ and $8t$. For the first the peak slope on a half circle is $\min(t,1)$ with a single interior extremum, including the limiting corner at $t=1$; for the second count the jump at the active arc and the monotone derivative there. Hence the loss for $t\ge1/2$ is at most $4\pi\min(t^2,t)/q^2<\min(t^2,t)/64$.

For $q=5,\ldots,31$ the compact bridge on $1/2\le t\le4$ is certified by exact integers. Cyclic symmetry and reflection reduce the orientation to $[0,\pi/q]$. Enclose cosines by the alternating series for the Machin formula for $\pi$ and a degree-22 cosine expansion with directed rounding, then use the integer square root. The cost of varying $t,\theta$ about each midpoint is at most $3|\Delta t|+3t_{\max}|\Delta\theta|$ for the averaged modulus minus the hinge; the subtracted linear cosine averages to zero. No comparisons with sampled amplitudes enter the proof. At $q=2,3,4$ and $t=1$, choose an orientation containing $-1$; the respective signed means are $-1/2,(2\sqrt3-4)/3,(2\sqrt2-3)/4$. This pinpoints an obstruction to this angular minorant.

Both minorants in (7) and $g_q\ge(t-1)_+$ are convex functions of $t$. In (4) take $R=X^p/p!$ with $p=5$ or $7$. For $u\le1/512$ the rational term in (7) gives
$$
 2EC/u^2\ge \frac{R(8)}{32(1+R(8)/512)}\,E[R\,\mathbf1_{X\ge8}].
$$
For $u\ge2^{14}$, $L(1+f)\le1+\sqrt2u+L(f)<u^2$. Between the endpoints put $J(v)=E(vR-1)_+$. For any $s\ge0$,
$$
 J(v)\ge e^{-s}\left(v\sum_{l=0}^p s^l/l!-1\right).
$$
On $[v,w]$ the verifier checks $(\underline J(v)/v)^2+2\underline J(7v/24)/w^2$ above the chosen self cost, or bisects. It uses that $J(v)/v$ increases. The bounds from the two grid thresholds bracketing $R(s)=1/v$, or a clipped endpoint, use exact rational enclosures of $e^{-s}$. The $p=5,7$ bridges closed in 124 and 73 amplitude intervals. Round 4's separated-shell bound has cost below $0.995034<1991/2000$. For infinite support the argument applies pointwise on circles by local uniform convergence, and on a separated set finite $G$ gives absolute Wigner convergence as in Round 4. General countable mixing is justified below.

### All vacuum weights on ordinary high bands

For each fixed $K\ge0$ there is $N_0(K)$ such that **all pure and mixed states** on $\{0,N,N+1,\ldots,N+K\}$ satisfy the conjecture for every $N\ge N_0(K)$, at every relative phase and vacuum weight. The excited levels here can be consecutive. In Round 4's fixed-width asymptotic the vacuum was absent, with an additional small-tail allowance. The onset of its self estimate, and hence the present onset, is nonexplicit.

Here is a proof of angular averaging uniform even at a zero of the envelope or as $f\to0$. On one circle write $f=e^{iN\theta}p(\theta)$, where $p$ has frequencies $0,\dots,K$. Set $A=\max|p|$, $m=E_\theta|p|$, $T(t)=\min(t^2,t)$. Coefficient extraction gives $A\le(K+1)m$ and $\|p'\|_\infty\le AK(K+1)/2$. Rotate the circle by independent $\delta$ uniform on $[0,2\pi/N]$; the reference value $e^{iN\delta}f(\theta)$ then has uniform phase. The actual shifted value differs by at most $\delta AK(K+1)/2$. On the disk of radius $A$ the function $C$ is $16\min(A,1)$-Lipschitz: for $A\le1/4$ the hinge vanishes and the gradient of $H$ has norm at most $2A/(1-A)$, while the global bound is 4. Also $E_\theta T\ge m^2/(1+m)\ge T(A)/(2(K+1)^2)$ by convexity. The angular error is at most $32\pi K(K+1)^3 E_\theta T/N$. For $N$ sufficiently large the uniform-angle minorant from Round 4 leaves $EC\ge ET/64$.

The following amplitude argument also serves the next theorem. If the first degree is at least 64 and $EC\ge ET/64$, put $\epsilon=1/128$. For $u\le\epsilon$, (4) and monotonicity in the denominator give
$$
 2EC/u^2\ge E[R_{64}^2/(1+\epsilon R_{64})]/32
 \ge [1-h_{64}/(2\sqrt\epsilon)]/(32\epsilon).
$$
The last step uses $t/(1+t)\le\sqrt t/2$. For $u\ge\epsilon$, $EH=G(1+f)-1\ge E(m-2)_+\ge E(uR_{64}-2)_+$, so $EH/u\ge1-16h_{64}$. Both conclusions hold for all phases. Round 4's excited-band theorem gives $L(f)\le0.7u^2$ uniformly once $N$ is large enough. Consequently (6) is strictly positive; the excited-only endpoint follows separately from that self estimate. The countable-mixture argument applies to every density operator in the indicated span.

### Geometric supports without a residue constraint, and general full-support tails

**Theorem.** If $\Lambda$ is any sequence beginning at 1024 or later, with each successive photon number at least 9 times its predecessor, the entire closed span of $\{0\}\cup\Lambda$ satisfies the conjecture. For a pure excited component $f$ with $u=G(f)$ and any complex vacuum coefficient $a$,
$$
                        D(a+f)\ \ge\ u^2/40.                            \tag{8}
$$
There is no phase, cardinality or amplitude constraint. More generally, any fixed successive ratio $q>2$ suffices after a possibly larger starting value depending on $q$.

For a finite sum write $t_j=|c_j|(2X)^{j/2}/\sqrt{j!}$, $D_0=\sum_j ET(t_j)$. Under the probability proportional to $T(t_j)e^{-X}dX$ the law is stochastically between $\Gamma(1+j/2,1)$ and $\Gamma(1+j,1)$. Indeed $T(t)/t$ increases and $T(t)/t^2$ decreases; a monotone density ratio gives the stochastic order by single crossing. Ignore zero coefficients. On the disjoint annuli $S_j=[j/4,2(j+1)]$ the missing fraction is at most $\delta_j=2e^{-j/12}$. The lower Gamma tail follows from its transform at $-1$, giving $e^{j/4}2^{-j/2-1}$. The upper follows from the transform at $1/2$, giving $e^{-(1-\log2)(j+1)}$. The same window bounds the missing fraction of $Et_j$. Write $\delta=\sum_{j\ge1024}\delta_j<10^{-30}$.

On $S_j$ keep only the $j$th monomial, and outside their union keep zero; call the resulting function $v$, and put $w=f-v$. The nonnegative function $\sqrt{T(t)}=\min(t,\sqrt t)$ is increasing, concave and subadditive. Its triangle inequality followed by integral $L^2$ Minkowski and Cauchy–Schwarz gives
$$
 ET(|w|)\le\left(\sum_j\sqrt{\delta_j ET(t_j)}\right)^2\le\delta D_0,
 \qquad ET(|f|)\le(1+\sqrt\delta)^2D_0.
$$
A single monomial has exactly uniform phase at fixed radius. Thus $EC(v)\ge(1-\delta)D_0/32$. The preceding Lipschitz estimates give
$$
 |C(v+w)-C(v)|\le16\{\sqrt{T(|v|)T(|w|)}+T(|w|)\}.
$$
For $|w|\ge1$ the global bound suffices. If $|v|\ge1>|w|$ the first term dominates $|w|$. If both moduli are below one, the disk bound along the segment gives $16(|v|+|w|)|w|$. Consequently $EC(f)\ge[(1-\delta)/32-16(\sqrt\delta+\delta)]D_0\ge ET(|f|)/64$. Circular coefficient extraction on the same disjoint windows gives $u\ge(1-\delta)\sum a_j$ with $a_j=|c_j|\sqrt{B_j}$, $B_j=2^j\Gamma(1+j/2)^2/j!$. Round 4's dyad bound gives $L(f)\le.97(\sum a_j)^2<.971u^2$. The preceding amplitude estimates in (6) give the stronger gap (8), by homogeneity, also for zero vacuum amplitude. For $q>2$ choose constants $l<1/2,\ h>1$ with $ql>h$ and use windows $[lj,hj]$. The same two Gamma transforms with sufficiently small fixed tilt of the appropriate sign give tails $O_q(e^{-c_qj})$ with $c_q>0$. Increasing the first level makes their sum as small as required.

Finite $G$ on the subspace implies $\sum a_j<\infty$ by the same coefficient extraction directly on infinite circles (a vacuum costs at most $|a|$). Partial excited sums converge in $G$; their Wigner dyads converge absolutely in $L^1$ by the diagonal and cross estimates of Round 4. For any of the whole-subspace theorems, take a countable ensemble of unnormalized vectors $\psi_i$; integral Minkowski gives $\sum_iG(\psi_i)^2\le G(\rho)^2$. If this is finite, summing the certified pure inequalities gives absolute $L^1$ convergence, and bounded displaced parity identifies its limit with $W_\rho$. Strictness from any excited component survives. In these Fock spaces a coherent vector with no one-photon term is necessarily vacuum.

**Full-support corollary.** Arbitrary coherences, including between any two excited levels, are allowed even when every photon number has positive population. With the above explicit $\Lambda$, put
$$
 a=\sqrt{\rho_{00}},\quad b=(1-\delta)\sqrt{\sum_{j\in\Lambda}B_j\rho_{jj}},\qquad
 A=\sum_{j\notin\Lambda,\ j>0}\sqrt{B_j\rho_{jj}}.
$$
For $0<b<\infty$ the condition $A\le b^2/[200(a+b)]$ suffices for strictness at finite $G$. To verify this, split a pure vector into its vacuum part, its on-set tail and the remaining tail; write $u$ for the on-set Husimi amplitude. Adding the remainder costs at most $2(|a|+u)A$ on the squared Husimi side, by the triangle inequality and the positive part of the lower bound. Its self Wigner norm costs at most $.97 A^2$, its vacuum cross norm at most $(4/\pi)|a|A$, and its on-set cross norm at most $1.9u A/(1-\delta)$ by the same dyad bounds. Thus the pure gap is at least $u^2/40-4(|a|+u)A-A^2$. For an arbitrary ensemble sum the gaps. With $V=(\sum u_i^2)^{1/2}$ one has $V\ge b$ by shell extraction, and $(\sum A_i^2)^{1/2}\le A$ by Minkowski. Finite $G(\rho)$ and $A$ give $V<\infty$ by $u_i\le G(\psi_i)+|a_i|+A_i$. The resulting lower bound is $V^2/40-4(a+V)A-A^2>0$, using monotonicity of $V^2/(a+V)$ and $1/40-4/200-1/200^2>0$. Absolute Wigner summability for this argument follows directly from the per-vector upper estimates and these square summability bounds. For example take (before normalization) $a=1$, $\Lambda=\{1024\cdot9^k:k\ge0\}$, and $\sqrt{B_j\rho_{jj}}=2^{-k-1}$ at its $k$th entry. Off this set and above zero take $\sqrt{B_j\rho_{jj}}=2^{-14}/(j+1)^2$. Then $b=(1-\delta)/\sqrt3>1/2$, $A<2^{-14}<1/1200$, so the criterion holds for every positive matrix with these diagonals, including rank-one states with arbitrary phases. Common normalization preserves the test. None of these criteria places a Fock cutoff.

## 3. A high-photon band reduction for the unrestricted problem

Let $S$ be the supremum of $L/G^2$ over physical single-mode states with finite $G$, equivalently over pure states by Proposition 1. It lies in $[1,2]$. For integer half-width $M$ let $S(N,M)$ be the supremum restricted to all density matrices on $[N-M,N+M]\cap\mathbb N_0$. For **every** sequence $M_N/\sqrt N\to\infty$,
$$
                         \lim_{N\to\infty}S(N,M_N)=S.                  \tag{9}
$$
More precisely, any particular strict violation can be transferred, with a fixed positive margin, to all sufficiently large $N$ using a fixed half-width $C\sqrt N$. Here $C$ may depend on the violation. This shows why the fixed-width estimate from Round 4 cannot simply be made uniform in the bandwidth.

First, finite polynomials approximate every finite-$G$ amplitude in $G$: average its rotations against the positive Fejér kernel of increasing order to get a finite polynomial. Rotations act strongly continuously in $L^1(d\mu)$, as follows from density of compactly supported continuous functions, and the kernels form an approximate identity. The Wigner norm is continuous under this approximation: for $G(f)=A,\ G(g)=B$ the signed cross norm is at most $8AB$ by polarizing Proposition 2 at $f\pm(A/B)g$, and $L(g)\le2B^2$. Thus any strict ratio threshold below $S$ is achieved by a nonzero polynomial.

Fix such a polynomial $\psi$ and displace it by the real amplitude $\sqrt N$ to obtain $\phi_N$. Displacement preserves both functionals. With number operator $\hat n$ and $Q=a_{\rm op}+a_{\rm op}^\dagger$,
$$
 (\hat n-N)^2\phi_N=D(\sqrt N)(\hat n+\sqrt N Q)^2\psi .
$$
Therefore $G((\hat n-N)^2\phi_N)=O_\psi(N)$, taking the two noncommuting cross terms separately. For $\mu(dt)=dt/(2\pi)$ on the circle put $F_m(t)=m^{-1}(\sin(mt/2)/\sin(t/2))^2$. The positive even kernel $J_m=F_m^2/[(2m^2+1)/(3m)]$ has integral one and Fourier support $|j|\le2m-2$. The normalization follows by summing the squares of the triangular Fejér coefficients. From $F_m(t)\le\min(m,\pi^2/(mt^2))$ and a split at $\pi/m$ one obtains $\int t^2 J_m\,d\mu\le2\pi^2/m^2$ on $[-\pi,\pi]$.

Average $e^{it(\hat n-N)}\phi_N$ against $J_m$. The resulting vector is supported on the stated band if $2m-2\le M$. Taylor's integral remainder, cancellation of the first derivative by evenness, and rotational invariance of $G$ bound the approximation error by $\pi^2G((\hat n-N)^2\phi_N)/m^2$. Differentiation in $G$ here is valid for a displaced polynomial and its finitely many number derivatives, by Gaussian domination on compact $t$ intervals. Taking $m=\lfloor M/2\rfloor+1$ proves convergence if $M/\sqrt N\to\infty$. For an individual witness, a sufficiently large fixed $C$ instead makes the error uniformly smaller than its strict margin for all large $N$. Ratio continuity gives (9) since the opposite supremum inequality holds by inclusion.

There is also a simple finite-$N$ lower bound. Apply the ordinary Fejér average of order $M$ to a coherent state of amplitude $\sqrt N$ with its frequencies centered at $N$. This vector has $G\le1$, and $L$ at least its trace, namely $E(1-|Y-N|/M)_+^2$ for $Y\sim{\rm Poisson}(N)$. Jensen and $E|Y-N|\le\sqrt N$ give $S(N,M)\ge(1-\sqrt N/M)_+^2$. At $M=\lceil6\sqrt N\rceil$ this is at least $25/36$, above the fixed-width limiting supremum $0.686725\ldots$ of Round 4. The example gives no violation of the conjecture.

## Verification and open step

From this folder the replay commands are

```sh
py=python3
for slab in 0 1 2; do "$py" -B round5_nodes.py --slab "$slab" || exit 1; done
"$py" -B round5_cats.py
"$py" -B round5_levels_cyclic.py
"$py" -B round5_levels_radial.py
"$py" -B round5_lacunary.py
"$py" -B round5_reductions.py
"$py" -B round5_band_search.py
```

The first two scripts enclose complete continua of cat states. The next four perform exact scalar, angular or amplitude checks for the stated reductions. The last script is an exploratory binary64 search in six bands centered at 36 and 81, each with 22 coherent-window, complex-envelope or random vectors. It integrates the actual Wigner and Husimi functions, retaining all coherences; the top coarse candidate of each band was re-evaluated with 1,440 radial and 1,024 angular nodes. The largest refined ratio among those six was 0.967428605 at center 36 and half-width 36. No sampled violation appeared. These finite grids give neither an upper bound nor a ranking of all possible states.

The local certificate environment was python-flint 0.9.0 and NumPy 2.5.5. The nodal certificate uses NumPy only for bounded integer sums and comparisons. Version-specific source and official API documentation were checked; Context7 supplied the Arb docs and reached its quota on the NumPy lookup. In-session independent review checked the angular estimates, Gaussian variances, folded Gaussian order, alias tails and high-band reduction. All artifacts and checks remained local. This is a computer-assisted subcase proof draft; no external Astra review or Lean formalization was performed. [Arb implementation](https://github.com/flintlib/python-flint/blob/0.9.0/src/flint/types/arb.pyx) · [NumPy 2.5 matrix multiplication](https://numpy.org/doc/2.5/reference/generated/numpy.matmul.html)

**Remaining step.** Equation (9) makes the unrestricted sharp upper bound equivalent to controlling the supremum on all sufficiently distant bands of half-width proportional to the square root of the center, for every fixed proportionality constant (a uniform limsup at most one suffices). The signed Laguerre kernels and their coherent cross terms must be controlled together on that scale. Equation (4) gives the radial convex comparison for every analytic tail, but alone it neither controls the signed angular hinge nor proves the excited block's self inequality. A direct target is the upper bound on the square-root-width band in (9); resolving noncoherent equality in unrestricted limits is a separate question.
