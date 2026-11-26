PARTIAL RESULT
Proved an exact finite-packet variational limit for every fixed positive square-root photon-band width, and a uniform limsup at most 0.999 for C ≤ 157√2/500.
The packet supremum for larger widths, the remaining positive Fock pairs, and the unrestricted sharp inequality and equality classification remain open.

## 1. Statement and referee corrections

Use physical coordinates and normalization from [STATEMENT.md](STATEMENT.md). For pure vectors set \(A_f(z)=\langle z|f\rangle\), \(G(f)=(4\pi)^{-1}\int |A_f|\), \(L(f)=\|W(f,f)\|_1\), and \(R(f)=L(f)/G(f)^2\) for \(f\ne0\). For a state, \(G(\rho)=(8\pi)^{-1/2}\int\sqrt{Q_\rho}\). Write \(P_{N,C}=\mathbf 1_{|\hat n-N|\le C\sqrt N}\) and let \(S_N(C)\) be the supremum of \(L(\rho)/G(\rho)^2\) over density matrices in its range. In a spectral decomposition integral Minkowski gives \(G(\rho)^2\ge\sum_i p_i G(f_i)^2\), and the Wigner triangle inequality gives \(L(\rho)\le\sum_i p_i L(f_i)\). Thus the pure and mixed band suprema are equal for each \(N,C\).

The [Round 10 referee](REVIEW_of_CODEX_ROUND10.md) upheld its angular partition and scalar estimates and corrected its scope. The independent rational certificate in that report uses \(h=301/1000\) and gives the same \(313/(100\pi)\) limit cap for every \(0\le C<301\sqrt2/1000\), including the old excluded endpoint \(3\sqrt2/10\). The general fixed-\(C\) case, the outstanding positive Fock pairs, and the unrestricted conjecture and equality case remained open after Round 10. Its scalar and grid replays check the indicated constants and samples. The uniform operator conclusions follow from the analytic proof. The nearest prior work and the referee's corrected public revisions are credited in §6.

For \(h>0\), take any finite family \(f_i\) of nonzero finite-\(G\) vectors supported in \([-h,h]\), and any angles \(\theta_i\). Define
\[
\mathcal M(h)=\sup
\frac{\displaystyle \sum_i L(f_i)
      +\frac4\pi\sum_{i<j}\|W(f_i,U_{\theta_j-\theta_i} f_j)\|_1}
     {\displaystyle \big(\sum_i G(f_i)\big)^2},\qquad U_\theta=e^{i\theta\hat n}.
\tag{1}
\]
The supremum includes all finite sizes, repeated angles and all magnitudes of the \(f_i\), so it is equivalently a supremum over finite matrices and nonnegative weights as in Round 9. This round proves
\[
\boxed{\displaystyle\lim_{N\to\infty}S_N(C)=\mathcal M(C/\sqrt2)\quad(C>0).}
\tag{2}
\]
A finite family with (1) greater than one yields violations in every sufficiently high band of that fixed width, while \(\mathcal M(C/\sqrt2)<1\) gives strictness uniformly at a nonexplicit onset. A limit equal to one leaves eventual strictness undecided.

The proof changes the upper-bound method. Round 10 used uniform caps on nearby and distant pairs of overlapping angular sectors. Here a multiscale partition with gaps makes the total mass of distinct nearby pairs arbitrarily small. This preserves the complete finite-packet expression in the upper limit. A separate angular deformation gives continuity at the exact support width.

## 2. Lower bound and continuity at the support width

The bilinear bound and continuity used below are \(\|W(f,g)\|_1\le2G(f)G(g)\) and \(|L(f)-L(g)|\le2(G(f)+G(g))G(f-g)\). See [Round 9 §1](CODEX_ROUND9.md). It follows that \(0\le\mathcal M(h)\le2\), and monotonicity in \(h\) follows from the definition.

Take a family supported in \([-h,h]\) with \(\sqrt2 h<C\). Perturb its angles by arbitrarily small amounts to make the circle centers distinct and exclude antipodal pairs. The normalized unordered midpoints, including diagonal ones, are then distinct. A nonzero midpoint inside the unit circle determines its chord uniquely by the perpendicular bisector through the origin. A diagonal midpoint is on the boundary. Rotation in \(G\) is strongly continuous, so the perturbation changes (1) by an arbitrarily small amount for the chosen finite family. Now use sites \(z_{i,N}=\sqrt{2N}(\cos\theta_i,\sin\theta_i)\). Their minimum distinct-site and distinct-midpoint separations both tend to infinity. The Round 9 separation formula gives the packet expression in (1) as the limit for the sum of displaced, rotated packets. To put this sum in the band, fix \(\chi\in C_c^\infty((-C,C))\) equal to one on \([-\sqrt2 h,\sqrt2 h]\). Apply \(\chi((\hat n-N)/\sqrt N)\) to each packet. In its recentered frame the difference tends to zero in \(G\) by Round 9 Eq. (8), whose limiting multiplier is \(\chi(\sqrt2 X)\) with \(Xf(x)=xf(x)\). A finite sum of these errors tends to zero. Band normalization leaves the ratio invariant. Therefore
\[
 \liminf_{N\to\infty}S_N(C)\ge\sup_{0<h<C/\sqrt2}\mathcal M(h).
\tag{3}
\]

We next prove continuity of \(\mathcal M\) on \((0,\infty)\). Let \(0<\lambda<1\), \(b=\lambda^2\in[1/2,1)\), and \(V_\lambda f(x)=\lambda^{-1/2}f(x/\lambda)\). For the vacuum \(\phi\), write \(G_\eta(f)=(4\pi)^{-1}\int|\langle D(z)\eta,f\rangle|\,d^2z\). Coherent resolution gives \(G_\eta(f)\le2G(\eta)G(f)\) by the Weyl product and Tonelli. Indeed the integral in \(z\) of \(|\langle D(z)\eta,D(w)\phi\rangle|\) is \(4\pi G(\eta)\) for every \(w\), and the coherent resolution uses \(d^2w/(2\pi)\). Squeezing changes the coherent analysis window to \(V_\lambda^{-1}\phi\), with unit Jacobian on phase space. Thus
\[
 G(V_\lambda f)\le (1+\varepsilon_\lambda)G(f),\qquad
 \varepsilon_\lambda=2G(V_\lambda^{-1}\phi-\phi)\longrightarrow0.
\tag{4}
\]
The overlaps of the squeezed vacuum with coherent vectors converge pointwise to the vacuum overlaps and have a common Gaussian majorant for \(\lambda\) near one. This follows by integrating their Gaussian wavefunctions in the overlap. Common squeezing preserves \(L\) by Wigner covariance, or by scaling both variables in the Wigner integral.

For a signed difference \(u\) with \(0<|u|<\pi\), the fractional Fourier representation of [Round 10 §1](CODEX_ROUND10.md) gives
\[
 \|W(f,U_u g)\|_1=\frac{\sqrt{|\sin u|}}{2\sqrt{2\pi}}\,
   \big\|\widehat{e^{iQ_u}f\otimes\overline g}\big\|_1,\qquad
 Q_u(x,y)=\frac{\cos u\, (x^2+y^2)+2xy}{2\sin u}.
\tag{5}
\]
The transform is unitary in two variables. Inserting the conjugated oscillator kernel at \(2q-x\) in the Wigner integral gives the phase in (5), up to a term independent of \(x,y\). The linear Fourier arguments have absolute Jacobian \(4/|\sin u|\). This gives the prefactor in (5). Replacing \((f,g,u)\) by \((V_\lambda f,V_\lambda g,bu)\) changes the phase on the original support to \(bQ_{bu}\) and contributes a Fourier dilation factor \(1/\lambda\). The resulting ratio of prefactors is \(\sqrt{|\sin(bu)|/(b|\sin u|)}\ge1\) by concavity of sine on \([0,\pi]\).

Uniformly for \(0<|u|\le\pi-\delta\), \(0<\delta\le1\), the sum of the absolute differences of the three chirp coefficients between \(bQ_{bu}\) and \(Q_u\) is bounded by \(K(1-b)/\delta^2\), for a universal \(K\). To see this, differentiate \(v/\sin(vu)\) and \(v\cot(vu)\) with respect to \(v\) for \(b\le v\le1\). At \(t=vu\) their derivative numerators are respectively \(\sin t-t\cos t\) and \(\sin t\cos t-t\), with denominator \(\sin^2 t\). The numerators have magnitude at most \(|t|^3/3\) and \(2|t|^3/3\) for \(|t|\le\pi/2\), by integrating their derivatives. Here \(|\sin t|\ge2|t|/\pi\). For \(\pi/2<|t|\le\pi-\delta\), use \(|\sin t|\ge2\delta/\pi\) and numerator magnitudes at most \(1+\pi\).

If a function on \([-h,h]^2\) has integrable Fourier transform, the two-variable monomial bound from Round 10 gives multiplier norm at most \(e^{h^2\sum|\Delta_j|}\) in Fourier \(L^1\) for a chirp difference with coefficients \(\Delta_j\) on \(x^2,y^2,xy\). This follows by applying the absolutely convergent Fourier expansion of multiplication by \(x/h\) or \(y/h\), whose coefficients have absolute sum one, then expanding the exponential. The inputs in (5) have integrable Fourier transform by the coherent Fourier bound and the same chirp argument. Applying the estimate to the inverse chirp change yields
\[
 \|W(V_\lambda f,U_{bu}V_\lambda g)\|_1
 \ge e^{-K h^2(1-b)/\delta^2}\|W(f,U_u g)\|_1 .
\tag{6}
\]
This also holds for \(u=0\) by common squeeze covariance. Bringing all angles closer to a chosen origin therefore offsets the singular chirp change at nearly aligned angles.

To use (6) for an arbitrary finite family, lift its projective angles to \([a,a+\pi)\) via a cut \(a\) on the projective circle. Absorb any change by \(\pi\) into \(f_i\) by parity. This preserves the support, norms and packet entries. Call a pair bad if its lifted distance exceeds \(\pi-\delta\). A random uniform cut makes a given pair bad with probability at most \(\delta/\pi\), the relative length of the shorter projective arc when that arc has length below \(\delta\). With \(m_i=G(f_i)\) there is a cut with \(\sum_{\rm bad,\ i<j}m_im_j\le \delta (\sum_i m_i)^2/(2\pi)\), by linearity and \(\sum_{i<j}m_im_j\le(\sum_i m_i)^2/2\). Endpoints of the angular lift have zero probability. Squeeze every profile and apply \(\theta\mapsto a+b(\theta-a)\) to the lifted angles. The numerator of (1) keeps the entire diagonal and satisfies (6) on good pairs. Bad contributions in the old numerator cost at most \(8m_i m_j/\pi\) by the bilinear bound. For its old ratio \(r\), the new ratio is at least
\[
 (1+\varepsilon_\lambda)^{-2}
 \left(e^{-K h^2(1-b)/\delta^2}r-\frac{4\delta}{\pi^2}\right).
\tag{7}
\]
If the bracket is negative the inequality follows from nonnegativity. Otherwise (4) gives the required denominator bound. Taking suprema gives the same inequality for \(\mathcal M(\lambda h)\) in terms of \(\mathcal M(h)\). Set \(\delta=(1-b)^{1/3}\). The error tends to zero uniformly on bounded ranges of \(h\), since \(\mathcal M(h)\le2\). Taking \(h\) fixed and \(\lambda\uparrow1\) gives left continuity. Taking \(h\downarrow h_0>0\) and \(\lambda=h_0/h\) gives right continuity. Hence (3) implies the desired lower bound at \(C/\sqrt2\).

## 3. Uniform upper bound using angular partitions at several scales

Fix \(h>C/\sqrt2\) and \(\chi\in C_c^\infty((-\sqrt2h,\sqrt2h))\) real and equal to one on \([-C,C]\). Write \(\chi(x)=\int a(t)e^{itx}\,dt\), where \(\int(1+|t|)|a(t)|\,dt\) is finite, and \(S=\chi((\hat n-N)/\sqrt N)\). For nonzero \(f=P_{N,C} f\) let \(r_N=\sqrt{2N}\) and let \(\mu\) be the angular marginal of the probability measure \((4\pi G(f))^{-1}|A_f(v)|\,d^2v\). Denote by \(\tau_N(B)\) the uniform bound on its underlying phase-space mass outside \(||v|-r_N|\le B\). The relative radial estimate of [Round 10 Eq. (5)](CODEX_ROUND10.md) is
\[
 \limsup_N \tau_N(B)\le 4/(B/\sqrt2-C)^2\quad(B>\sqrt2 C).
\tag{8}
\]
The two bounding reference radial distributions come from the smallest and largest photon indices in the band and have gamma laws for \(r^2/4\). In particular the mass at \(|v|<r_N/2\) is \(o_N(1)\) uniformly.

For fixed scales \(1\le S_0<T/8\), tile the angle circle by equal cells of width \(\delta_N=2\pi/\lfloor2\pi r_N/T\rfloor\) with a common adjustable shift, for all sufficiently large \(N\). Let \(w=S_0/r_N\). In each cell choose a piecewise linear symbol \(\varphi_j\) that vanishes within distance \(w\) of its endpoints, rises linearly to one by distance \(2w\), and is one in the interior left over. Extend by zero to the other cells. The nonzero supports are disjoint and separated by angular gaps of length at least \(2w\). The summed symbol variation is bounded by \(d_{\mathrm{circ}}(\theta,\theta')/w\), since at almost every point the sum of the absolute slopes is at most \(1/w\). Average the total omitted \(\mu\)-mass over one period of grid shifts. This mean is at most \(4w/\delta_N\), since for a fixed angle the omitted symbol is supported within \(2w\) of a grid boundary. Choose a shift attaining at most this mean.

As in Round 10, let \(T_j f\) be coherent synthesis of \(\varphi_j(\arg v) A_f(v)\) with measure \(d^2v/(2\pi)\). Coherent resolution gives \(G(f-\sum_j T_j f)\le8wG(f)/\delta_N\). To bound \(\sum_j G(T_j f)\), compare \(A_{T_j f}(z)\) to \(\varphi_j(\arg z) A_f(z)\) by coherent reproduction. The difference uses the Gaussian kernel of modulus \(e^{-|z-v|^2/4}\) and the symbol difference. For \(|v|\ge r_N/2\), the sum of these differences is at most \(2\pi|z-v|/(w r_N)\) using the normalized chord estimate for the angle. On the inner exception the sum is at most two. Integrating gives \(\sum_j G(T_j f)\le[1+O(S_0^{-1})+o_N(1)]G(f)\) by (8) and the Gaussian first moment. These estimates are uniform in the shift. Rotation covariance of the synthesis operator and the slope bound also give
\[
 \sum_j G(ST_j f-T_j f)
 \le \frac{2G(f)}{w\sqrt N}\int |t a(t)|\,dt .
\tag{9}
\]
Indeed \(Sf=f\), and in the Fourier representation of \([S,T_j]\) the variation of all shifted symbols for rotation by \(t/\sqrt N\) sums to at most \(|t|/(w\sqrt N)\). The factor two is the coherent synthesis bound. This commutator estimate remains uniform as the number of cells grows.

Let \(q_j\) be \(T_j f\) with input restricted to \(||v|-r_N|\le B\), and \(b_j\) its absolute synthesis coefficient mass, including the factor \((2\pi)^{-1}\). Then \(b_j\le2G(f)\mu(\operatorname{supp}\varphi_j)\) and \(\sum_j b_j\le2G(f)\). Let \(\theta_j\) be the cell center, \(z_j=R_{\theta_j}(r_N,0)\), and
\[
 h_j=\chi(\sqrt2 X)D(-(r_N,0))U_{-\theta_j}q_j,\qquad
 F_j=D(z_j)U_{\theta_j}h_j,\qquad F=\sum_j F_j .
\]
The profiles \(h_j\) are supported in \([-h,h]\). The cost of replacing \(ST_j f\) by \(F_j\), summed over \(j\), is at most \(2\|a\|_1\tau_N(B)G(f)+o_N(1)\sum_j b_j\). To verify it, first truncate the radial input at cost at most \(2\tau_N(B)G(f)\) before applying \(S\), which has norm at most \(\|a\|_1\) in \(G\). In the recentered frame the truncated coherent centers lie in radius \(B+2T\) for all sufficiently large \(N\). On these coherent vectors the strong convergence of the recentered spectral multiplier to \(\chi(\sqrt2 X)\) is uniform by the finite-net argument of Round 10 Eqs. (7)–(9). Multiplying its uniform error by the absolute coefficient mass gives the second term. All estimates hold for the chosen shift as well as any shift. In particular
\[
 G(f-F)\le e_NG(f),\qquad \sum_jG(F_j)\le(1+e_N)G(f),
 \qquad e_N=O_\chi(S_0^{-1})+O(S_0/T)+2\|a\|_1\tau_N(B)+o_N(1).
\tag{10}
\]
Here \(e_N\) denotes a nonnegative bound with the displayed dependence. Also \(G(h_j)\le\|a\|_1 b_j\). For \(b_j>0\) the \(h_j/b_j\) lie in the closed absolutely convex hull of \(\{\chi(\sqrt2 X)|v\rangle: |v|\le B+2T\}\), which is compact in \(G\) by finite nets and completeness. After arbitrary rotations the normalized profiles still form a precompact family. The corresponding cross-Wigner envelopes are precompact in \(L^1\) by the bilinear bound. Their common \(L^1\) translation modulus \(\omega_{T,B}(\eta)\) tends to zero as \(\eta\downarrow0\). By the fringe averaging identity of Round 9 Eq. (2), for \(|z_i-z_j|>D\) the actual real cross term differs in norm from \(4\|W(h_i,U_{\theta_j-\theta_i}h_j)\|_1/\pi\) by at most \(2b_i b_j\omega_{T,B}(\pi/D)\).

**Choice of scales.** Given \(0<\epsilon<1/8\), choose \(B\) large enough that the radial term of (10) has limsup below \(\epsilon\). Fix an integer \(k_*>1/\epsilon\). Inductively choose \(k_*\) triples \((S_k,T_k,D_k)\) with \(S_k>1/\epsilon\), \(T_k>S_k/\epsilon\) and \(D_k\) large enough that \(\omega_{T_k,B}(\pi/D_k)<\epsilon\). Put \(U_k=4T_k+2D_k\) and choose \(S_{k+1}>U_k\). These are finite scales chosen before taking \(N\to\infty\). For independent angles sampled from \(\mu\), the probability that \(r_N d_{\mathrm{circ}}\) is in \([S_k,U_k]\) is at most \(1/k_*\) for at least one \(k\), because the intervals are disjoint. Use this \(k\) for the partition and then choose its shift by the omitted-mass averaging.

For distinct cells \(i,j\) with \(|z_i-z_j|\le D_k\), all pairs of angles in the nonzero supports of their symbols have \(r_N d_{\mathrm{circ}}\) in \([S_k,U_k]\). The gaps give the lower bound \(2S_k\). For the upper bound, the circular distance of the centers times \(r_N\) is at most \((\pi/2)D_k\) by the chord estimate. Adding the two cell radii costs at most \(4T_k\) for all sufficiently large \(N\). The supports are disjoint, so summing their product measures over distinct near cells counts a subset of this distance event without multiplicity. Using \(b_j\le2G(f)\mu(\operatorname{supp}\varphi_j)\) gives
\[
 \sum_{\substack{i<j\\|z_i-z_j|\le D_k}} b_i b_j
 \le 4G(f)^2/k_* .
\tag{11}
\]
Only cells with positive coefficient mass need to be retained. Taking \(N\to\infty\) after fixing the finite menu gives uniform errors even though the scale and shift can depend on \(f,N\).

The Wigner triangle inequality bounds \(L(F)\) by the sum of diagonal and actual real cross norms. For far pairs use the fringe average and sum the errors using \(\sum_j b_j\le2G(f)\). For near pairs the total real cross norms are at most \(4\|a\|_1^2\sum_{\rm near} b_i b_j\), by the bilinear bound. The model contributions of near pairs in (1) are nonnegative, so these near-term errors can be added to the whole model sum. The diagonal and the model cross terms together are at most \(\mathcal M(h)(\sum_jG(F_j))^2\). Finally \(|L(f)-L(F)|\le2(G(f)+G(F))G(f-F)\). Equations (10) and (11) now give
\[
 \limsup_{N\to\infty} S_N(C)\le \mathcal M(h)+O_\chi(\epsilon).
\]
The constant is independent of the finite scale menu, since reproduction, the commutator and the norm bounds in (10) use only the displayed \(S_k,T_k,B\) combinations and the fixed \(\chi\). At fixed \(h,\chi\), send \(\epsilon\downarrow0\). Then send \(h\downarrow C/\sqrt2\) using §2. This proves (2).

## 4. A harmonic bound and the certified threshold

Set \(h_*=157/500\), \(c=999/1000\) and \(a=1/100\) in this section. For any profiles in (1) supported in \([-h_*,h_*]\), Round 10 gives the diagonal cap \(L(f_i)/G(f_i)^2\le4h_*/\sqrt\pi\). For \(\theta=\theta_j-\theta_i\) write \(s=|\sin\theta|\). Its Gaussian synthesis and fractional Fourier estimates (3)–(4) respectively bound the off-diagonal entry
\[
 \frac{2\,\|W(f_i,U_\theta f_j)\|_1}{\pi G(f_i)G(f_j)}
\]
by \((2/\pi)e^{4h_*^2}(1+225s^2/64)^{1/4}\) and \((2/\pi)\sqrt{2s}\exp[h_*^2(1+\sqrt{1-s^2})/s]\), the latter for \(s>0\). The exact rational check in [round11_packets.py](round11_packets.py) bounds the first for \(0\le t\le49/400\) and the second for \(49/400\le t\le1\), where \(t=s/(1+\sqrt{1-s^2})\). Both are bounded in their stated domains by \(c-a\cos(2\theta)\). The diagonal cap fits under \(c-a\).

For the check use \(s=2t/(1+t^2)\), increasing on \([0,1]\), and \(\cos(2\theta)=1-2s^2\). On each rational interval, use the lower endpoint for the harmonic majorant and the upper endpoint for the increasing \(s\) prefactor. For the fractional Fourier exponential use the lower endpoint in \(h_*^2/t\). Raise to power four or two, respectively, with positive sides. The rational upper bound \(e^x\le[(1+x/32)/(1-x/32)]^{16}\) for \(0\le x<32\) follows from the positive \(\operatorname{artanh}\) series. A rational lower bound on \(\pi\) uses 12 alternating terms in each of the arctangents at \(1/2,1/3\) whose sum is \(\pi/4\). The script checks all 16,000 intervals and the diagonal with exact rational arithmetic.

With \(w_i=G(f_i)/\sum_j G(f_j)\), the resulting bound for (1) is
\[
 \sum_{i,j}w_iw_j\big[c-a\cos(2(\theta_j-\theta_i))\big]
 =c-a\left|\sum_i w_i e^{2i\theta_i}\right|^2\le c.
\tag{12}
\]
This uses the joint angular distribution of all packets. The chosen fractional Fourier envelope itself can exceed one near perpendicular quadratures. The harmonic correction allows those angles in the full quadratic form. Equation (2) and monotonicity prove \(\limsup_NS_N(C)\le 999/1000\) for \(0<C\le 157\sqrt2/500\), including the endpoint. The case \(C=0\) follows by band inclusion. This proves uniform eventual strictness at these widths.

## 5. Consequence for the unrestricted problem

The unrestricted supremum of \(L/G^2\) over finite-\(G\) states equals \(\sup_{h>0}\mathcal M(h)\). It suffices to consider pure states by the spectral-decomposition inequality in §1. For the upper bound, approximate any finite-\(G\) \(f\) by cutting it off in position with \(\xi(X/R)\), where \(\xi\in C_c^\infty(\mathbb R)\), \(\xi(0)=1\). Fourier inversion gives this as an absolutely integrable weighted integral of momentum displacements \(D(0,t/R)\). Strong continuity in \(G\) and dominated convergence give convergence to \(f\) in \(G\), so the ratios of these single packets converge to \(R(f)\). For the other direction, (2) realizes each \(\mathcal M(h)\) as a limit of suprema over restricted states. Equality classification remains open. The outstanding fixed-\(C\) problem is to bound the full quadratic form (1) at arbitrary widths, including its single-packet term.

## 6. Novelty and replay

On 2026-11-26 I opened Gagatsos arXiv:2611.30969 v1, which gives the general factor-two bound, and searched the identifier and title with “packet”, “photon band”, “variational”, “Wigner Husimi”, and “profile decomposition”. Indexed queries covered arXiv, GitHub including openai/math, Zenodo, Preprints.org, OpenReview, Hexagon Math, ResearchGate, Google Scholar and the author's institution. The public Zenodo API returned zero records for both the quoted identifier and the distinctive title phrase. The separate restricted DOI noted by the Round 10 referee gives no public text for comparison. Physics-Workbench's public research head remained 4937a80. The delta since 163eda5 changes campaign files, including coherent-band entry 180, marked screen_only, and leaves the pair manuscript unchanged. LAIF main remained at e7d6d73. The referee's delta since 1503f59 is a README change. I found no public solution or matching statement of (2) or (12) in the results checked. Private or unindexed work and priority remain unresolved. [Original paper](https://arxiv.org/abs/2611.30969) · [Zenodo identifier query](https://zenodo.org/api/records?q=%222611.30969%22) · [Physics-Workbench delta](https://github.com/shunyaekam/Physics-Workbench/compare/163eda5...4937a80) · [Entry 180](https://github.com/shunyaekam/Physics-Workbench/blob/4937a80/campaign/coherent-bands/00000180.json) · [LAIF delta](https://github.com/ssenge/LAIF/compare/1503f59...e7d6d73)

The separated-profile fringe law has a public predecessor in Stra–Svela–Trapasso Theorem 3.1 for \(L^p\) concentration on finite-measure domains, with the \(2/\pi\) factor at \(p=1\). Coherent localization and oscillator rotation kernels are standard tools. Round 9's finite-family result and spectral-window embedding supply the lower-bound mechanism. Round 10 supplies the relative \(G\)-norm localization and rotated cross estimates. The additions here are the upper variational limit from partitions with gaps at several scales, its exact-width endpoint via the angular deformation in §2, and the harmonic majorant of the joint packet interaction. [Stra–Svela–Trapasso §3](https://arxiv.org/html/2510.18683v3#S3) · [Daubechies](https://sites.math.duke.edu/~ingrid/publications/ieee34-1988.pdf) · [Namias](https://doi.org/10.1093/imamat/25.3.241) · [McBride–Kerr](https://doi.org/10.1093/imamat/39.2.159)

    'python3' -B round11_packets.py --screen

The script's rational checks certify the scalar inequalities in §4. A separate 8,000-interval exact replay used degree-14 Taylor sums with a geometric remainder and gave relative slack at least \(461/500000\) in the powered inequalities. The proof of (2) is analytic. The optional screens use three compact profiles at half-widths \(0.314\) and \(0.85\), two quadrature grids, and a simplex lattice of weights with denominator 32. The finer-grid sampled maxima were \(0.57645998\) and \(0.65639857\). Those grids also compare the two Fourier scalings in (5) and have no error enclosure. They produced no verified counterexample. The local Astra review attempt exited during app-server initialization with “Operation not permitted.” Independent referee and Lean verification of Round 11 remain pending. The next step is to seek stronger harmonic bounds for the rotated cross entries and control the diagonal once its current short-support cap approaches one.
