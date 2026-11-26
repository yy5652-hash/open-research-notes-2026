# Wigner–Husimi bound in finite Fock cutoffs

**Outcome for arXiv:2611.30969 overall — PARTIAL RESULT.** The vacuum is a strict local maximiser in every fixed finite single-mode Fock cutoff, including mixed states. A computer-assisted proof draft treats the whole three-level cutoff. Section 5 gives the finite certificate and its implementation assumptions.

## 1. Literature recheck (2026-11-26)

The [arXiv record](https://arxiv.org/abs/2611.30969) lists only v1. Conjecture 1 asks for \( \|W_\rho\|_1 \le M(\rho)^2/(8\pi) \), where \(M=\int\sqrt Q\,dx\,dp\), with equality only for coherent states. Section VII asks about local maximisation by coherent states. Propositions 1–2 give the pure-state reduction and the weaker constant \(1/(4\pi)\). The squeezed example in Appendix D concerns the inequality for arbitrary two-mode wavefunctions in Eq. (39).

Searches used the arXiv identifier, the exact title, “Wigner negativity Husimi Rényi Gagatsos conjecture proof”, and “local maximizers”, including arXiv, INSPIRE, SciRate, and site-filtered searches for Zenodo, GitHub (including OpenAI's math repository), Preprints.org, OpenReview, hexagonmath.org, ResearchGate, Scholar and author-indexed pages. Results included the original v1, summaries and adjacent papers on Wigner entropy. No indexed follow-up proving, refuting or covering the results below was located. This is an indexed search as of the stated date.

For the local proof I use [Frank, Nicola and Tilli, The generalized Wehrl entropy bound in quantitative form, Theorem 3](https://arxiv.org/abs/2307.14089v3), which gives a squared trace-distance remainder for the generalised Wehrl bound. Both the mixed-state statement and the convex test function \(\Phi(u)=-\sqrt u\) are used below.

## 2. Local theorem for every finite cutoff

Let \(d\ge1\) and let \(\rho\) be a trace-one positive operator on \(S_d=\operatorname{span}\{|0\rangle,\dots,|d\rangle\}\). Write \(\rho_0=|0\rangle\langle0|\), \(\varepsilon=\|\rho-\rho_0\|_1\) (trace norm) and \(D=\inf_{z\in\mathbb C}\|\rho-|z\rangle\langle z|\|_1\), where \(|z\rangle\) here denotes a coherent state. Define \(u(\alpha)=\langle\alpha|\rho|\alpha\rangle=2\pi Q\). The coherent-state measure is \(d^2\alpha/\pi=dx\,dp/(2\pi)\), so the integral of \(\sqrt u\) against this measure is \(M/\sqrt{2\pi}\), equal to 2 at the vacuum. Theorem 3, with the convex continuous non-linear test \(\Phi(u)=-\sqrt u\) and \(\Phi(0)=0\), gives
\[
 M/\sqrt{2\pi}\ge 2+c D^2,\qquad
 M^2/(8\pi)-1\ge cD^2
\tag{1}
\]
for some fixed \(c>0\).

For each coherent projector \(\sigma_z=|z\rangle\langle z|\), put \(D_z=\|\rho-\sigma_z\|_1\). The trace distance to the vacuum is \(\|\sigma_z-\rho_0\|_1=2\sqrt{1-e^{-|z|^2}}\le2|z|\). Thus either \(D_z\ge\varepsilon/2\) or \(|z|\ge\varepsilon/4\). In the latter case, testing the difference against the projection onto \(S_d^\perp\) gives
\[
 D_z\ge\operatorname{Tr}(\sigma_z \Pi_{S_d^\perp})
 =1-e^{-|z|^2}\sum_{j=0}^d |z|^{2j}/j!
 \ge e^{-1}(\varepsilon/4)^{2d+2}/(d+1)!.
\tag{2}
\]
Indeed, the Poisson tail is increasing in its mean \(x\), with derivative \(e^{-x}x^d/d!\). Evaluate it at \(x=(\varepsilon/4)^2\le1\) and keep only its first positive term. Since \(0<\varepsilon\le1\) locally, both alternatives give \(D\ge c_d\varepsilon^{2d+2}\). This controls the directions tangent to the coherent orbit with one power valid throughout the cutoff neighbourhood.

With \(r^2=x^2+p^2\), the Wigner function on this finite sector has the form
\[
 W_\rho(x,p)=\pi^{-1}e^{-r^2}\big[1+P_{\rho-\rho_0}(x,p)\big].
\]
Each Fock matrix unit has a Gaussian times a polynomial of degree at most \(2d\). For instance for \(m\ge n\) its polynomial is \((-1)^n\sqrt{n!/m!}(\sqrt2(x-ip))^{m-n}L_n^{m-n}(2r^2)\), with other entries given by conjugation. Each coefficient of \(P_{\rho-\rho_0}\) is a bounded linear functional of \(\rho-\rho_0\), so there is \(C_d>0\) with \(|P_{\rho-\rho_0}|\le C_d\varepsilon(1+r)^{2d}\). The bracket is at least \(1/2\) for \(r\le R_\varepsilon=(2C_d\varepsilon)^{-1/(2d)}-1\). For \(\varepsilon\) small the negative integral is then bounded by the integral outside this radius of \(C'_d e^{-r^2}(1+r)^{2d}\), which is at most \(C''_d e^{-R_\varepsilon^2/2}\). In particular
\[
 0\le \|W_\rho\|_1-1=2\int (W_\rho)_-
   =O_d(\exp[-c'_d\varepsilon^{-1/d}]).
\tag{3}
\]
Equations (1)–(2) give a positive lower bound of order \(\varepsilon^{4d+4}\) for \(M^2/(8\pi)-1\). It exceeds (3) for all sufficiently small positive \(\varepsilon\), uniformly within the fixed sector. The vacuum ratio is \(1/(8\pi)\), so this gives strict local maximality. For \(d=0\) the vacuum is the entire state space. The statement is relative to the fixed cutoff, with the neighbourhood allowed to depend on \(d\).

## 3. Three-level phase-space formulas and the tangent curve

Write the unnormalised vector as \(a|0\rangle+b|1\rangle+\sqrt2 c|2\rangle\), with \(P(z)=a+bz+cz^2\) and \(n=|a|^2+|b|^2+2|c|^2\). Let \(Z=X+iY\), where \(X,Y\) are independent standard normal variables. Define
\[
 F_P(z)=|P(z)|^2-|P'(z)|^2+2|c|^2,\quad
 G(P)=\mathbb E|P(Z)|,\quad K(P)=\mathbb E[-F_P(Z)]_+.
\tag{4}
\]
Then the normalised state satisfies
\[
 \frac{M^2}{8\pi}=\frac{G(P)^2}{n},\qquad
 \|W\|_1=1+\frac{2K(P)}{n}.
\tag{5}
\]
For Husimi, the square root has weight \(e^{-|\alpha|^2/2}\) and the coherent amplitude polynomial has argument \(\bar\alpha\), which has the same Gaussian law. For Wigner, the matrix-element formula in Section 2 gives \(W=e^{-r^2}F_P(\sqrt2(x-ip))/(\pi n)\). In particular the \(|2\rangle\langle1|\) polynomial gives the cross term \(2\operatorname{Re}(\bar b c z)(|z|^2-2)\), and the \(|2\rangle\langle2|\) term is \(|c|^2(|z|^4-4|z|^2+2)\). Thus the sign and Gaussian scale in (4)–(5) are fixed by the normalised convention.

On the requested curve, rotate so that \(b\ge0\) and take \(P=1+bz+b^2z^2/2\). The branch of \(\sqrt{1+w+w^2/2}\) equal to 1 at zero starts with \(1+w/2+w^2/8-w^3/16\). For \(|w|\le1/2\) the angular mean of \(|1+w+w^2/2|\) is the sum of squared Taylor coefficients times the respective radius powers by Parseval. The remainder after the cubic coefficient is \(O(|w|^8)\) uniformly there. The contribution from \(|Z|>1/(2b)\) is bounded by a Gaussian tail times a polynomial. Using \(\mathbb E|Z|^{2k}=2^k k!\) gives
\[
 G=1+\tfrac12 b^2+\tfrac18 b^4+\tfrac{3}{16}b^6+O(b^8),\qquad
 G^2/n=1+\tfrac12 b^6+O(b^8).
\tag{6}
\]
Section 4 gives \(K=O(e^{-25/(128b^2)})\) on this curve. Consequently \(8\pi\|W\|_1/M^2=1-b^6/2+O(b^8)\).

## 4. Explicit cutoff-3 neighbourhood and root bound

Take \(a=1\), \(b\ge0\), \(t=b^2\), \(e=c-t/4\), and \(\delta=c-t/2\). Suppose \(P\) has no zero for \(|z|<R_H\). The first four coefficients of the branch of \(\sqrt P\) at zero are \(1,b/2,e/2,-be/4\). Parseval inside the disk and the angular triangle inequality \(\mathbb E_\theta|P(r e^{i\theta})|\ge1\) at every radius give
\[
 G\ge G_3-T,\qquad
 G_3=1+k_1+k_2+k_3,\quad (k_1,k_2,k_3)=(t/2,2|e|^2,3t|e|^2),
\tag{7}
\]
where \(T=e^{-y_H}\sum_{k=1}^3 k_k\sum_{j=0}^k y_H^j/j!\) and \(y_H=R_H^2/2\). In (7), \(G_3-T\ge1\) since each discarded tail is at most the corresponding full moment. Squaring, discarding nonnegative terms, and substituting \(n\) give
\[
 G^2-n\ge 2|\delta|^2+8t|e|^2-2G_3T.
\tag{8}
\]
In particular \(G_3^2-n\ge2|\delta|^2+8t|e|^2\) follows by retaining \((1+t/2)^2+4|e|^2+2t|e|^2+6t|e|^2\) in \(G_3^2\).

**Explicit neighbourhood.** Set \(s=\max(b,\sqrt{2|c|})\). For \(0<s\le3/32\), take \(R_H=R_W=5/(8s)\). On its disk, \(|P|\ge1-5/8-25/128=23/128\) and \(|P'|\le(13/8)s\le39/256<23/128\), so \(F_P\ge0\). In general if \(F_P\) is nonnegative up to \(R_W\), the pointwise bound \([-F_P]_+\le|P'|^2\) and angular integration give
\[
 K\le e^{-y_W}\big[t+8|c|^2(1+y_W)\big],\qquad y_W=R_W^2/2.
\tag{9}
\]
For the specified disk, put \(y=25/(128s^2)\). We have \(s^2(1+y)<1/4\), \(G_3\le2\), \(T\le2e^{-y}\) and \(K\le e^{-y}\). For example \(k_1\le s^2/2\), \(k_2\le9s^4/8\) and \(k_3\le27s^6/16\), and \(\sum_{j=0}^k y^j/j!\le(1+y)^k\). If \(|\delta|\ge s^3/8\), the first term in (8) is at least \(s^6/32\). Otherwise \(t>s^2/2\): if \(t\le s^2/2\), then \(|c|=s^2/2\) and \(|\delta|\ge s^2/4\). In this second case \(|e|\ge t/4-|\delta|>s^2/16\). Thus \(G^2-n-2K\ge s^6/64-10e^{-y}>0\). The last comparison suffices at \(s=3/32\) because \(y^3e^{-y}\) decreases for \(y\ge200/9\). The endpoint is checked at 200 bits by the verifier. On the curve in Section 3, \(s=b\), giving the claimed tail estimate.

**Root bound for additional parameter boxes.** For \(D_0=b^2-4c\), the reciprocals of the polynomial roots have maximum modulus
\[
 L=\tfrac12\sqrt{b^2+|D_0|+2b\sqrt{(|D_0|+\operatorname{Re}D_0)/2}}.
\tag{10}
\]
This follows by factoring with reciprocal roots \((-b\pm\sqrt{D_0})/2\). A zero reciprocal represents a missing root. The code takes \(R_H=1/L_*\) for an upper bound \(L_*\) on the box. For Wigner, wherever the root distances are at least 2, \(|P'/P|\le1\) by logarithmic differentiation. If the separation of two roots has lower bound \(J>4\), then the same holds whenever the smaller distance is at least \(1+1/(J-3)\): for a smaller distance at most 2 the larger one is at least \(J-2\). The separation for a genuine quadratic is \(\sqrt{|D_0|}/|c|\). Hence (9) applies with \(R_W=R_H-2\), or with \(R_W=R_H-1-1/(J-3)\) when using separation. Both bounds remain valid for one finite root. The script tests (8) minus twice (9) by outward interval arithmetic. Any undecided box can go to the next bound.

## 5. Finite three-parameter certificate

### Parameter reduction

Global phase, rotation \(P(z)\mapsto P(e^{i\phi}z)\) and conjugation of the coefficients preserve both sides of (5). Their action on \((X,Y)\) preserves the Gaussian measure in (4). Scale by the largest of \(|a|,|b|,|c|\). This covers all pure states by the following three closed boxes. A tie may occur in more than one box.

| Chart | Coefficients fixed by symmetry | Free real coordinates and box |
|---|---|---|
| 0 | \(a=1\), \(b\ge0\), \(\operatorname{Im}c\ge0\) | \((b,\operatorname{Re}c,\operatorname{Im}c)\in[0,1]\times[-1,1]\times[0,1]\) |
| 1 | \(b=1\), \(a\ge0\), \(\operatorname{Im}c\ge0\) | \((a,\operatorname{Re}c,\operatorname{Im}c)\in[0,1]\times[-1,1]\times[0,1]\) |
| 2 | \(c=1\), \(a\ge0\), \(\operatorname{Re}b,\operatorname{Im}b\ge0\) | \((a,\operatorname{Re}b,\operatorname{Im}b)\in[0,1]^3\) |

In chart 2 the two rotations fixing \(c\) differ by a sign on \(b\), and conjugation permits the two signs of its coordinates to be chosen independently. These reductions also apply when an unfixed coefficient vanishes. The boxes extend beyond the dominance conditions, and the verifier covers the extended boxes.

### Bounds over closed parameter boxes

For a parameter point \(p\) in a box, let \(\lambda_i\) be the tensor-product linear interpolation weights of its eight vertices \(p_i\). Since \(F\) is a quadratic form in the real coefficient vector,
\[
 F_p=\sum_i\lambda_i F_{p_i}-\sum_i\lambda_i F_{p_i-p}.
\]
Taking the negative part and integrating shows
\[
 K(p)\le\sum_i\lambda_i K(p_i)+
 \sum_i\lambda_i \left(|a_i-a|^2+2|b_i-b|^2+10|c_i-c|^2\right).
\]
Indeed \((F_q)_+\le |P_q|^2+2|c_q|^2\) and the Gaussian moments of the analytic monomials are orthogonal. For each coordinate \(x\) its weighted variance \(V_x=\sum_i\lambda_i|x_i-x|^2\) is at most the squared half-width. The exact identity for \(n(p)\) subtracts \(V_a+V_b+2V_c\) from \(\sum_i\lambda_i n(p_i)\). Thus
\[
 n(p)+2K(p)\le\sum_i\lambda_i[n(p_i)+2K(p_i)]+V_a+3V_b+18V_c.
\tag{11}
\]

For a lower bound on \(G\), split the phase-space square \([-8,8]^2\) into dyadic Cartesian cells \(J\). Let \(w_J\) be the Gaussian mass and let \(s_J\) be any complex number of modulus at most 1. Then
\[
 G(P)\ge \ell(P)=\sum_J w_J\operatorname{Re}\!\left(\overline{s_J}\,\mathbb E[P(Z)\mid J]\right).
\tag{12}
\]
The phases are chosen using the cell conditional means for the parameter-box centre. For any nonnegative \(T_0\), \(G(P)^2\ge2T_0\ell(P)-T_0^2\). This is an affine lower bound on the whole parameter box. The solver checks that this lower bound at each vertex exceeds \(n(p_i)+2K^+(p_i)\) plus the sum of squared half-widths with the weights in (11); \(K^+\) is the vertex upper bound explained below. The strict vertex inequalities imply the strict inequality throughout the closed box. In chart 0 the two analytic tests of Section 4 can also accept boxes. In particular boxes containing the vacuum use the small-\(s\) inequality, with equality at \(s=0\).

### Upper bound for the Wigner integral at a vertex

For a phase-space square of side \(h\), let \(m\) be its geometric centre, write \(A=P(m)\), \(B=P'(m)\), \(L=\bar A B-2\bar Bc\), and take \(d=3h/4\ge |z-m|\). Expanding (4) in \(q=z-m\) gives
\[
 F_P(z)-F_P(m)
 =2\operatorname{Re}(Lq+\bar A c q^2)+|Bq+cq^2|^2-4|c|^2|q|^2 .
\tag{13}
\]
The absolute value of the linear term is at most \(h(|\operatorname{Re}L|+|\operatorname{Im}L|)\). The absolute value of the \(\bar A c\) term is at most \(2|A||c|d^2\). Thus a lower endpoint \(l\) for \(F\) follows by subtracting these two quantities and \(4|c|^2d^2\) from \(F_P(m)\). An upper endpoint \(u\) follows by adding the first two and \((|B|d+|c|d^2)^2\).

The exact conditional mean \(\mu_J=\mathbb E[F_P\mid J]\) is computed using the first four one-dimensional conditional moments. They follow by integration by parts from unnormalised moments \(I_0=\int_v^w\varphi\), \(I_1=\varphi(v)-\varphi(w)\), \(I_k=v^{k-1}\varphi(v)-w^{k-1}\varphi(w)+(k-1)I_{k-2}\), where \(\varphi\) is the standard normal density. The exact expression for the conditional mean is
\[
 |a|^2-|b|^2+2|c|^2+
 (|b|^2-4|c|^2)\mathbb E_J |Z|^2+|c|^2\mathbb E_J |Z|^4
 +2a\operatorname{Re}\mathbb E_J[bZ+cZ^2]
 +2\operatorname{Re}\!\left(\bar b c\,\mathbb E_J[(|Z|^2-2)Z]\right).
\]
Here \(a\) is real in the three charts. On \(l<0<u\), the chord of the convex function \(x\mapsto[-x]_+\) bounds the conditional negative part by \((-l)(u-\mu_J)/(u-l)\). If \(l\ge0\) it is zero, and if \(u\le0\) it is exactly \(-\mu_J\). The implementation uses a downward enclosure of \(\mu_J\) and may cap the chord at \(-l\), also an upper bound. Sum these bounds weighted by \(w_J\). Outside the square, (9) applied to the integral over \(|Z|\ge8\) gives the addend \(530e^{-32}\), since \(|b|^2,|c|^2\le2\) in all charts. The derivation of that tail estimate only uses \([-F]_+\le |P'|^2\) outside the square.

### Arithmetic and reproducibility

The code uses [python-flint 0.9.0](https://python-flint.readthedocs.io/en/stable/arb.html) with 200-bit Arb precision for analytical tests, Gaussian interval masses and moments, enclosing the quadrature results, and comparing vertex margins. Context7 returned a quota error, so the versioned API was checked against the project's official documentation. The vector operations inside each phase-space quadrature use IEEE-754 binary64 round-to-nearest with explicit outward bounds. This avoids running the phase-space grid in Python Arb loops. The certificate uses inequalities over every box and exact Gaussian mass identities.

The following bounds justify the binary64 part. Write \(\eta=2^{-53}\); the relative error of a chain of \(k\) basic rounded operations is bounded by \(\gamma_k=k\eta/(1-k\eta)\) in the normal range. Interval endpoints and dyadic parameter midpoints in the verifier are exactly representable. All coordinates have absolute value at most 8, all real coefficient coordinates at most 1, and the phase grid has at most 65,536 cells.

1. Each stored one-dimensional mass is checked in Arb to within \(2^{-49}\) times its stored value. The resulting floating tensor weight has relative error at most \(2^{-46}\). Each stored \(k\)-th conditional moment, \(1\le k\le4\), differs by at most \(2^{-49}8^k\); the rounded moment is itself bounded by \(8^k\) since this bound is exactly representable. Separating real and imaginary parts, the sum of absolute monomials of the expressions for \(F(m)\) and \(\mu_J\) is bounded by \(2(273)^2+2(33)^2+4<2^{18}\) using these coordinate bounds. Every expanded term has at most 64 roundoff factors, with at most two input moment factors of size \(8^k\). The absolute error in each of these two quantities is therefore below \(2^{18}(\gamma_{64}+2^{-47})<2^{-27}\).
2. The real and imaginary parts of \(A\) and \(B\) have absolute errors below \(273\gamma_{32}\) and \(33\gamma_{32}\), respectively. Taking magnitudes is 1-Lipschitz in the exact pair of reals, followed by the three rounded operations for the sum of squares and square root. The real and imaginary parts of \(L\) have absolute errors below \(2^{-29}\) by the bounds on \(A,B,c\); for example the monomial absolute sum for either is less than \(2(273)(33)+4(33)\) and the arithmetic path has at most 64 factors. The remaining bounds in (13) use \(h\le1/4\), \(d\le3/16\), \(|A|<387\), \(|B|<47\), \(|c|\le\sqrt2\). Including their products and additions gives absolute error below \(2^{-25}\) for either endpoint before padding. The implemented \(2^{-22}\) padding bounds both endpoints outward and the conditional mean downward, including the rounding in adding the padding.
3. In (12) each stored pair \(s_J\) is constructed from two arbitrary finite floats \(r,i\), using the computed \(\sqrt{r^2+i^2}\) with a denominator floor \(2^{-40}\) and a shrink by \(1-2^{-40}\). It has exact Euclidean norm at most 1. If both input coordinates are at most \(2^{-41}\) in magnitude the floor suffices. Otherwise the norm calculation and the two scaled coordinates have relative errors below \(2^{-48}\) in the norm bound, allowing the stated shrink. Multiplying the witnesses by the weights and summing their real pairings with the basis \(1,Z,iZ,Z^2,iZ^2\) forms the five support coefficients. For each coefficient, the sum of absolute real summands is at most \(256(1+2^{-46})\). Moment and weight errors contribute less than \(256\cdot 2^{-43}\). Even sequential summation over twice the maximum cell count has rounding error less than \(256\gamma_{131072}(1+2^{-46})\). Together with products these errors are below the implemented radius \(2^{-26}\) per coefficient.
4. For (13), after selecting the padded floating endpoints and mean, the chord operations and the nonnegative weighted sum introduce relative error at most \(\gamma_{65536+16}+2^{-46}\), with no cancellation in the sum. Subtractions in the chord take differences of the selected floating numbers, and clipping to \([0,1]\) preserves the bound with the same error allowance. The padded denominator is greater than \(2^{-22}\). The outward factor \(1+2^{-34}\) and addend \(2^{-50}\) enclose the errors, including subnormal absolute rounding in the phase grid. The tail is added in Arb.

On any failure of an inequality the verifier bisects the box, or reports incomplete with a nonzero exit status if a configured limit is reached. The spatial grids use 4, 8 or 16 cells per unit in each coordinate. The computed margin is for the homogeneous comparison \(G^2-n-2K\). The local boxes have no positive uniform margin when they contain the vacuum.

Reproduce from this folder with the research virtual environment:

~~~sh
OPENBLAS_NUM_THREADS=1 nice -n 10 timeout 600 \
  'python3' -B -u codex_cert3.py
~~~

The run finished with exit status 0 and printed `CERTIFIED 11111` on arm64 with Python 3.12.15, NumPy 2.5.5 and python-flint 0.9.0. The explicit `nice` adjustment was denied by the sandbox and the verifier recorded an inherited nice value of 15. The launch used one computational process and a 600-second limit. The leaf counts and conservative lower bounds rounded down from the printed margins are

| Chart | Analytic near-vacuum leaves | Analytic root-tail leaves | Grid leaves | Grid margin above | Unresolved |
|---|---:|---:|---:|---:|---:|
| 0 | 19 | 487 | 3,944 | \(3.80984\cdot10^{-8}\) | 0 |
| 1 | 0 | 0 | 1,066 | \(7.26102\cdot10^{-5}\) | 0 |
| 2 | 0 | 0 | 41 | \(0.00696352\) | 0 |

Run `codex_check3.py` in the same virtual environment for an exact rational check of (6), 200-bit checks against the closed forms at the three Fock endpoints, and an independent numerical check of the Wigner and Husimi scaling against the previous Laguerre evaluator on three coefficient sets, including complex ones. These checks passed. The finite cover and outward bounds carry the proof. The draft has no external referee report. I kept the draft and review material local under the no-upload instruction.

### Mixed states and scope

Let \(\rho=\sum_i p_i|\psi_i\rangle\langle\psi_i|\) in the same three-level support. Then \(\|W_\rho\|_1\le\sum_i p_i\|W_{\psi_i}\|_1\). Minkowski's integral inequality applied to the vector \((\sqrt{p_iQ_{\psi_i}})_i\) gives \(M(\rho)^2\ge\sum_i p_i M(\psi_i)^2\). When the pure-state cover passes, this proves the bound for every such density operator, with strict inequality unless \(\rho=\rho_0\). For cutoffs above three levels the result in Section 2 is local. The unrestricted conjecture, which allows perturbations of unbounded Fock support, remains open.
