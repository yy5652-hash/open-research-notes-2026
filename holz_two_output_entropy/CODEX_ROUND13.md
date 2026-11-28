FULL PROOF DRAFT
The sharp Holz curve has an exact two-term GHZ-endpoint expansion and an exponentially small entropy advantage over an explicit pure-state family.
Round 12 resolves the stated score interval in the normal tensor-product model. Independent review of the new endpoint analysis and formalization remain.

## 1. Endpoint result

Use the exact-score minimum \(f=(\ln 2)F\) in nats from [Round 12](CODEX_ROUND12.md), and put
\[
 M=\tfrac32,\quad \delta=M-\beta,\quad f_\star=\ln 2+h_{\rm nat}(3/4),\quad
 t_0=\tfrac12\ln 3,\quad C=\tfrac78 t_0^2,\quad D=\tfrac{49}{24}t_0^2-\tfrac{11}{8}t_0^3.
\]
As \(\delta\downarrow0\),
\[
 f(M-\delta)=f_\star-2\sqrt{C\delta}
                -\left(\tfrac73-\tfrac{11}{7}t_0\right)\delta
                +O(\delta^{3/2}).
\]
There is a family of pure three-qubit strategies whose entropy \(f_{\rm p}(M-\delta)\) satisfies
\[
 f_{\rm p}(M-\delta)-f(M-\delta)
 = e^{-7/6}3^{-6/7}
     \exp\!\left(-\frac{\sqrt C}{2\sqrt{\delta}}\right)
       \big[1+O(\sqrt{\delta})\big].
\]
In \(w=\sqrt{\delta}\), the pure family gives an analytic germ, and the sharp curve is smooth with exactly the same Taylor coefficients. The strictly positive difference implies that the sharp curve has no real-analytic extension across \(w=0\).

Round 12 already completes the CHSH, affine and Gibbs branches. This round takes the large-slope limit by separating the top eigenvalue from the other three levels and applying the implicit-function theorem at inverse slope zero. The expansion uses the global Gibbs reduction of Rounds 11–12. Its endpoint argument has no further interval subdivisions. The original Conjecture 1 and its numerical construction are in §3.2 and Appendices A and D of the source paper. [Original statement](https://arxiv.org/html/2209.12828#S3.SS2) · [Round 11, §4](CODEX_ROUND11.md#4-uniqueness-and-an-exact-score-parametrization)

## 2. Separating the top level

Set \(\epsilon=1/s\), \(x=(B,z)\), \(B=\sin b,\ z=\sin c,\ U=\sqrt{1-B^2},\ V=\sqrt{1-z^2}\) and \(p=UV\). Use \(t\) for the Gibbs recording reference. Define
\[
 d=B(1-z)+p,\quad e=z+d,\qquad
 r_\pm=\sqrt{[B(1-z+\epsilon t)\pm p]^2+(U\epsilon t)^2}.
\]
The four levels of \(sW_++t\mathsf R_+\) are \(sz\pm r_+/\epsilon\) and \(sz\pm r_-/\epsilon\). Near \(x_0=(1/2,1/2)\), \(t=t_0\), and \(\epsilon=0\), the rescaled radii have \(r_+=1,\ r_-=1/2\) at the limiting point. The Round 11 objective separates exactly for \(\epsilon>0\) as
\[
 a=\bar a+\mathcal E,\qquad
 \bar a=\frac{z+r_+}{\epsilon}-\ln(4\cosh t),\qquad
 \mathcal E=\ln\left(1+e^{-(r_+-r_-)/\epsilon}
                    +e^{-2r_+/\epsilon}+e^{-(r_++r_-)/\epsilon}\right).
\]
The three decay rates are positive on a fixed neighborhood. Extending \(\mathcal E\) by zero for \(\epsilon\le0\) gives a smooth function there. Every derivative of each exponential is bounded by a polynomial in \(1/\epsilon\) times an exponential with rate bounded away from zero on a smaller closed neighborhood. All jets of \(\mathcal E\) at \(\epsilon=0\) vanish.

The global Gibbs maximizers tend to \((x_0,t_0)\). On the compact Round 12 domain, \(a=e/\epsilon+O(1)\) uniformly. Indeed \(r_+\ge r_-\) for \(t\ge0\), and \(r_+-d=O(\epsilon)\) by the norm triangle inequality. Also \(e=B+(1-B)z+UV\le B+\sqrt{2(1-B)}\). The latter function has its unique maximum \(3/2\) at \(B=1/2\) and the Cauchy–Schwarz equality then gives \(z=1/2\). Uniform convergence of \(\epsilon a\) gives \(x\to x_0\). Near \(x_0\), uniformly for \(0\le t\le3/2\), \(a=e/\epsilon+Bt-\ln(4\cosh t)+O(\epsilon)\). Comparing the maximizer to the reference \(t_0\) at the same \(x\) gives \(t\to t_0\), by the strict maximum of \(t/2-\ln(4\cosh t)\). The same argument applies to maximizers of \(\bar a\) on any sufficiently small closed product neighborhood with \((x_0,t_0)\) in its interior, using \(r_+-d=O(\epsilon)\) and the same reference comparison.

Write \(\bar a=e/\epsilon+q\), where \(q=(r_+-d)/\epsilon-\ln(4\cosh t)\) is analytic through \(\epsilon=0\) by analytic division. The two maximizers solve
\[
 \big(e_x+\epsilon(q_x+\mathcal E_x),\ q_t+\mathcal E_t\big)=0
\]
with \(\mathcal E\) present for \(a\) and zero for \(\bar a\). At \((0,x_0,t_0)\) the derivative in \((x,t)\) is block lower triangular with invertible diagonal blocks \(e_{xx}(x_0)\) and \(-3/4\). Explicitly,
\[
 e_{xx}(x_0)=-\tfrac23\begin{pmatrix}2&1\\1&2\end{pmatrix}.
\]
The smooth and analytic implicit-function theorems give unique local branches \(y(\epsilon)=(x,t)(\epsilon)\) and \(\bar y(\epsilon)\), respectively. The localization just proved identifies them with the respective maximizers for all sufficiently small positive \(\epsilon\). Their Taylor jets agree by implicit differentiation, since the equations have identical jets at zero and the Jacobian is invertible. The optimized supports \(L(s)=a(y)\), \(L_{\rm p}(s)=\bar a(\bar y)\) therefore have smooth and analytic regular parts \(G(\epsilon)=L(1/\epsilon)-M/\epsilon\) and \(G_{\rm p}(\epsilon)=L_{\rm p}(1/\epsilon)-M/\epsilon\) with identical jets. Dividing \((e(x(\epsilon))-M)\) by \(\epsilon\) preserves smoothness and equality of jets, by the integral identity for a smooth function vanishing at zero.

## 3. The two algebraic coefficients

At fixed \(x,t\), expansion of the positive root gives
\[
 q=g+\epsilon h+\epsilon^2 k+O(\epsilon^3),\quad
 g=Bt-\ln(4\cosh t),\quad h=\frac{U^2t^2}{2d},\quad
 k=-\frac{BU^2t^3}{2d^2}.
\]
For \(t\) fixed near \(t_0\), solve \(e_x+\epsilon q_x=0\) first. The linear displacement of \(x\) is \(\xi=(t,-t/2)=-e_{xx}^{-1}g_x\). The coefficient of \(\epsilon\) in the resulting support is
\[
 C(t)=h(x_0,t)+\tfrac12 g_x(x_0,t)\cdot\xi=\tfrac78t^2 .
\]
For the coefficient of \(\epsilon^2\), the second-order displacement of \(x\) cancels by \(e_{xx}\xi+g_x=0\). The cubic part of \(e\) in \(u=B-1/2,\ v=z-1/2\) is \(-4(u^3+v^3)/9+4(u^2v+uv^2)/9\), which follows by multiplying the two square-root expansions in \(UV\). On \(\xi\) it contributes \(-t^3/2\). The Hessian of \(g\) in \(x\) vanishes. Since \(d_x(x_0)=(0,-1)\) and \(d(x_0)=1\), \(h_x\cdot \xi=-11t^3/16\) and \(k(x_0,t)=-3t^3/16\). Thus the fixed-\(t\) coefficient is \(-11t^3/8\).

Maximizing over \(t\) gives \(t=t_0+(4/3)C'(t_0)\epsilon+O(\epsilon^2)=t_0+(7/3)t_0\epsilon+O(\epsilon^2)\), since \(g_{tt}(x_0,t_0)=-3/4\). The shift adds \((2/3)C'(t_0)^2=49t_0^2/24\) to the second coefficient. Also \(g(x_0,t_0)=-f_\star\). Hence
\[
 G(\epsilon)=-f_\star+C\epsilon+D\epsilon^2+O(\epsilon^3),
 \qquad
 \delta=\epsilon^2G'(\epsilon)=C\epsilon^2+2D\epsilon^3+O(\epsilon^4).
\]
The second equation follows from \(\beta=L'(s)\), and smoothness justifies differentiating the expansion. Inverting gives \(s=\sqrt{C/\delta}+D/C+O(\sqrt\delta)\). Using \(f=-G-\epsilon G'\) yields the algebraic expansion in §1. The same equations use \(G_{\rm p}\) for the pure branch. In both cases \(w=\epsilon\sqrt{G'(\epsilon)}\), with the appropriate regular part. This map has positive derivative \(\sqrt C\) at zero, so its inverse and the resulting curve have the corresponding smooth or analytic regularity. The implicit identities preserve equality of all jets.

## 4. Pure attainment and the exponentially small gap

At \(\bar y\) let the strategy's state be the nondegenerate top eigenvector of \(sW_++t\mathsf R_+\) in the positive \(Z_AZ_C\) sector. The involution \(Y_A Y_B X_C\) commutes with both terms and reverses both recorded outcomes. The state projector is invariant, so the two single-outcome marginals are uniform and the joint Shannon entropy is \(\ln(4\cosh t)-t\langle\mathsf R\rangle\) when \(\langle\mathsf R\rangle=\tanh t\). This last equality is the reference stationarity equation \(\bar a_t=0\), by the eigenvalue derivative. The state is pure and so gives this same conditional entropy with Eve trivial. The angular and reference stationarity equations and the eigenvalue derivative give its physical score \(\beta=L_{\rm p}'(s)\) and its entropy \(s\beta-L_{\rm p}(s)\). The expansion from §3 gives \(L_{\rm p}''(s)=2C/s^3+O(s^{-4})>0\) for sufficiently large \(s\), so this attains one pure point at each score sufficiently close to \(M\). This defines \(f_{\rm p}\).

On both optimizing branches, \(B=1/2+t_0\epsilon+O(\epsilon^2)\) and \(z=1/2-t_0\epsilon/2+O(\epsilon^2)\). The two signed arguments in the radii have opposite signs there, and the \(U\epsilon t\) term changes either radius by \(O(\epsilon^2)\). Therefore
\[
 r_+-r_-=2B(1-z+\epsilon t)+O(\epsilon^2)
         =\tfrac12+\tfrac52t_0\epsilon+O(\epsilon^2).
\]
The other decay rates tend to \(2\) and \(3/2\). It follows that \(\mathcal E=3^{-5/4}e^{-s/2}(1+O(1/s))\) evaluated at either maximizer. The two exact inequalities
\[
 \mathcal E(\bar y)\le L(s)-L_{\rm p}(s)\le \mathcal E(y)
\]
follow from evaluating each support at the other maximizer in the local box, and hence give the same asymptotic for the support gap.

For a fixed score \(M-\delta\), let \(s\) solve \(L'(s)=M-\delta\) and \(s_{\rm p}\) solve \(L_{\rm p}'(s_{\rm p})=M-\delta\). The tangents maximize their score objectives over sufficiently large slopes by strict convexity. Evaluating each objective at the other slope gives the bounds
\[
 L(s)-L_{\rm p}(s)
 \ \le\ f_{\rm p}(M-\delta)-f(M-\delta)\
 \le\ L(s_{\rm p})-L_{\rm p}(s_{\rm p}).
\]
Both slopes have the expansion in §3. Thus both bounds have the common prefactor \(3^{-5/4}e^{-D/(2C)}=e^{-7/6}3^{-6/7}\) multiplying \(\exp[-\sqrt C/(2\sqrt\delta)]\), with relative error \(O(\sqrt\delta)\). The gap is strictly positive and flat in \(w=\sqrt\delta\). If the sharp curve had a real-analytic extension at \(w=0\), the equal Taylor series would force it to agree with the analytic pure curve nearby, contradicting strict positivity.

## 5. Round 12 referee fixes

- **Rational compression.** Round 12 Eq. (3) is equivalent on the open cube to \(P_{\rm d}R_0(Y)P_{\rm d}\preceq P_{\rm d}\), where \(Y=s_*\mathcal A\). Indeed the partial fraction expansion makes the latter equivalent to \([(I-Y/3)^{-1}]_{\rm dd}\preceq I-s_*D_{\rm d}/9\). Both sides are positive definite on the recorded space. The inverse of the left side is \(I+s_*D_{\rm d}/3-(s_*^2/9)C_0^\top(I+s_*D_{\rm o}/3)^{-1}C_0\). Inversion reverses the order. Subtract \((I-s_*D_{\rm d}/9)^{-1}\), divide by \(s_*^2/9\) and use the identity in Round 12 to get \(g(D_{\rm d})\succeq C_0^\top(I+s_*D_{\rm o}/3)^{-1}C_0\). Its second Schur complement is Eq. (3). Separately \(e^Y\preceq R_0(Y)\) by scalar functional calculus, so compressing gives Round 12 Eq. (2). The original exponential compression extends to the faces by continuity.
- **Tilt symmetry.** For the full operator, \(G_{\rm tilt}=Z_AZ_C\) commutes with the recording projectors for \(A_0\) and \(B_0\). It fixes \(ZZI,ZIZ,IZZ,XXX\) under conjugation and negates \(ZXX\), giving \(G_{\rm tilt}W(v)G_{\rm tilt}=W(-v)\). Conjugating the state and the recorded reference preserves both the score and the partition value under this change of tilt. In the reduced \(K_\tau\) representation the conjugation is by \(Z_C\) alone, which commutes with the Bob axis and changes the sign of the Charlie \(X_C\) term. This justifies covering the nonnegative tilt half of the full domain. [Round 12 referee](REVIEW_of_CODEX_ROUND12.md)

## 6. Checks and novelty

Run `verify_holz_endpoint_round13.py` with `-B` and the prescribed local Python. An independent calculation using rational Taylor series in the angle coordinates checked the coefficients and gap shift at six rational parameter values. A separate 245-digit calculation diagonalized the physical parity subblocks at \(\epsilon=10^{-56}\). The recovered \(D\) and gap shift differed from the exact values by less than \(8.0\cdot10^{-58}\) and \(2.1\cdot10^{-56}\), respectively. Along the first-order parameter path, \(e^{s/2}\mathcal E\) was \(0.2467786092,0.2500120182,0.2516412129,0.2524588761\) at \(s=80,160,320,640\), compared to the predicted \(0.2532785619\ldots\). These point checks verify coefficients and signs. The Taylor derivation and implicit-function argument give the continuum statements. The new endpoint argument awaits independent review. [Checker](verify_holz_endpoint_round13.py)

On 2026-11-27, the literature-first and post-derivation searches combined “Holz inequality” or “2209.12828” with “joint entropy,” “two-outcome entropy,” “Gibbs,” “endpoint,” “square-root,” “exponential” and “GHZ.” I checked the original article and its publisher's citing list, arXiv results from 2024–2026, an author publication page and public web indexing of Zenodo, GitHub (including OpenAI Math and DeepMind Formal Conjectures), OpenReview, Preprints.org, HexagonMath, ResearchGate and Scholar. Grasselli et al. give the numerical splice and GHZ endpoint. Brown–Fawzi–Fawzi treat the one-output Holz entropy. The QCrypt 2026 noisy-preprocessing abstract treats a different key-rate optimization. The searches returned no matching endpoint coefficients, exponentially small pure-state comparison or nonanalyticity claim. GitHub code and Scholar coverage were limited to public indexing and priority remains unverified. Locally, Round 11 supplied the compactification and exact Gibbs objective. The endpoint expansion and pure-family gap are the additions here. [Grasselli et al. and citing list](https://quantum-journal.org/papers/q-2023-04-13-980/) · [Brown–Fawzi–Fawzi](https://arxiv.org/html/2106.13692) · [QCrypt abstract](https://qcrypt.net/2026/sessions/stuff/poster-even/) · [Murta publications](https://glauciamg.github.io/publications/)
