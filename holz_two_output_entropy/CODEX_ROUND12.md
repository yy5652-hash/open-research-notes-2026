FULL PROOF DRAFT
The remaining CHSH support interval is proved, completing the sharp Holz two-output entropy curve on the full stated score range in the normal tensor-product model.
Independent review of Round 12 and optional formalization remain.

## 1. Sharp exact-score curve

Use the score \(\beta=\langle A_1 B_+ C_+-A_0 B_--A_0 C_--B_-C_-\rangle\), with \(B_\pm,C_\pm\) the half-sums and half-differences, and record the outcomes of \(A_0,B_0\). Write \(f=(\ln2)F\) for the least \(H(A_0B_0\mid E)\) in nats at exact score \(\beta\), and \(L(s)=\max_\beta[s\beta-f(\beta)]\). Round 4 gives the compact flagged hull and the qubit block variational reduction. The published Conjecture 1 was refuted in the earlier rounds. The formula here gives the sharp replacement on its full score interval. [Original conjecture](https://arxiv.org/html/2209.12828#S3.SS2) · [Round 4](CODEX_ROUND4.md) · [Round 10](CODEX_ROUND10.md)

Put \(j(r)=((1+r)\ln(1+r)+(1-r)\ln(1-r))/2\), with continuous endpoint values. For \(s>1\), let \(r_s\in(0,1)\) solve
\[
 s=\sqrt{1+r_s^2}\operatorname{atanh}(r_s)/r_s,\qquad
 L_{\rm bi}(s)=s\sqrt{1+r_s^2}-j(r_s).
\]
Let \(s_c\) be the unique crossing of the CHSH and tripartite support branches in \((5.76,5.77)\) as defined and certified in Round 10. Let \(\beta_L=\sqrt{1+r_{s_c}^2}\) and \(\beta_R=L'(s_c+)\). Their enclosures from Round 10 are

| Quantity | Center of a rigorous enclosure |
|---|---|
| \(s_c\) | \(5.7660027010071080623586015643029613993590300808571510971661771\), radius \(5.75\cdot10^{-62}\) |
| \(\beta_L\) | \(1.4138062245840389197667389443530677330430937071991918407657899\), radius \(5.11\cdot10^{-62}\) |
| \(\beta_R\) | \(1.482824792134385672404526137262410345520522758822944175187071\), radius \(4.30\cdot10^{-61}\) |

Then
\[
 f(\beta)=
 \begin{cases}
 j(\sqrt{\beta^2-1}),&1\le\beta\le\beta_L,\\
 s_c\beta-L_{\rm bi}(s_c),&\beta_L\le\beta\le\beta_R,\\
 s\beta-A(s),&\beta_R<\beta<3/2,\quad A'(s)=\beta,\ s>s_c,\\
 \ln 2+h_{\rm nat}(3/4),&\beta=3/2 .
 \end{cases}
\]
Here \(h_{\rm nat}(q)=-q\ln q-(1-q)\ln(1-q)\). For \(s>s_c\), \(A(s)\) is the maximum of
\[
 a(s,b,c,t_{\rm ref})=s z+\ln\frac{\cosh R_++\cosh R_-}{2\cosh t_{\rm ref}},
 \qquad
 R_\pm=\sqrt{(B[s(1-z)+t_{\rm ref}]\pm sp)^2+(Ut_{\rm ref})^2}
\]
on \([.29,.74]^2\times[0,1.5]\) in \((b,c,t_{\rm ref})\), where \(B=\sin b,\ U=\cos b,\ z=\sin c,\ V=\cos c,\ p=UV\). Round 11 specifies the smaller stationary boxes, proves uniqueness and analyticity of the maximizing triple, and proves \(A''>0\) and the exact range of \(A'\). The first interval is attained by a bipartite block with deterministic Bob, the affine interval by a two-block mixture with Eve holding the flag, and the last open interval by the positive Alice–Charlie parity Gibbs block. The maximal score is attained by GHZ. In particular \(\beta_L<\sqrt2<\beta_R\), and the previously certified gap at \(\sqrt2\) exceeds \(41/100000\) bits. [Round 10](CODEX_ROUND10.md) · [Round 11](CODEX_ROUND11.md)

The missing claim was \(L(s)=L_{\rm bi}(s)\) between the qualitative threshold result of Round 7 and the \(s=4.4\) anchor of Round 10. Sections 2–3 prove it for every \(1<s\le3/2\) by changing the order of the two trace inequalities and checking a rational operator inequality at one slope. Section 4 covers \([3/2,4.4]\). Round 10 continues the equality through \(s_c\) and gives the exposed affine interval. Round 11 covers every larger finite slope and the maximal score. The sharp curve follows by evaluating the supporting lines at these attainable scores.

## 2. Alice split and a single rational test

In the canonical qubit block let
\[
 W=M_A+\gamma N,\quad N=X_AX_BX_C,\quad \gamma=p\cos v,\qquad
 M_A=B\,ZZI+z\,ZIZ-Bz\,IZZ+p\sin v\,ZXX .
\]
The \(A_0\) recording is \(Z_A\) and the Bob axis is \(Z'=BZ_B-UX_B=-B_0\). Positive full-rank recorded references suffice by regularizing any singular reference. For each such \(\sigma\), Golden–Thompson with the whole \(M_A\) inside the first exponential gives
\[
 \operatorname{Tr}e^{\log\sigma+sW}
 \le\cosh(s\gamma)\operatorname{Tr}e^{\log\sigma+sM_A}.
 \tag{1}
\]
Indeed \(\log\sigma+sM_A\) commutes with \(Z_A\), \(N\) flips it and \(N^2=I\), so the \(\sinh(s\gamma)\) trace vanishes. The \(Y_AY_BX_C\) symmetry makes the Alice-minus block of \(M_A\) equivalent to the Alice-plus block \(M\) while permuting recorded Bob. Thus each block of the second trace in (1) uses the same bound with its corresponding reference trace as a prefactor. [Round 4, §1](CODEX_ROUND4.md) · [Round 7, §4](CODEX_ROUND7.md)

Set \(q=\sqrt{1-\gamma^2}\) and define the self-adjoint linear operator \(\mathcal A:H\mapsto((M-qI)H+H(M-qI))/2\) on real symmetric \(4\times4\) matrices with the Hilbert–Schmidt inner product. The symmetric variational reduction of Round 4 suffices. Write \(P_{\rm d}\) for the orthogonal projection onto matrices diagonal in recorded Bob's two blocks. We certify
\[
 P_{\rm d}\,e^{s_*\mathcal A}\,P_{\rm d}\preceq P_{\rm d},\qquad s_*=3/2.
 \tag{2}
\]
For any unit \(H\) in that subspace the spectral measure of \(\mathcal A\) is a probability measure. Scalar Jensen for the power \(s/s_*\) therefore extends (2) to all \(0\le s\le s_*\). The two-step dyadic trace bound applied to \(M\) and a normalized pinched reference \(S\), with \(H=\sqrt S\), gives
\[
 \operatorname{Tr}e^{\log S+sM}\le e^{sq}\langle H,e^{s\mathcal A}H\rangle\le e^{sq}.
\]
Use (1) to obtain \(L(s)\le \max_{0\le\gamma\le1}[s\sqrt{1-\gamma^2}+\ln\cosh(s\gamma)]\). This equals \(s\) for \(0\le s\le1\), by \(\ln\cosh x\le x^2/2\) and \(1-\sqrt{1-\gamma^2}\ge\gamma^2/2\). For \(s>1\) the objective increases for small positive \(\gamma\) and decreases near \(\gamma=1\). Its interior maximizer satisfies \(r=\gamma/q=\tanh(s\gamma)\). The slope equation in §1 is strictly increasing in \(r\), so the critical point is unique. The identity \(\ln\cosh(s\gamma)=s\gamma r-j(r)\) gives \(L_{\rm bi}\). It is attained at \(b=v=0,\ z=q\), with Bob an \(X_B\) eigenstate of eigenvalue \(+1\) and Alice–Charlie a mixture of \(\lvert\Phi^+\rangle,\lvert\Phi^-\rangle\) of weights \((1\pm r)/2\), purified by Eve. The score is \(q+\gamma r=\sqrt{1+r^2}\), and pinching Alice increases entropy by \(j(r)\). [Dyadic trace bound, Round 7, Eq. (4)](CODEX_ROUND7.md)

For (2) use the upper envelope \(R_0(y)=(1+2y/3+y^2/6)/(1-y/3)\) for \(e^y\) on \(y<3\). The difference after multiplication by \(1-y/3\) vanishes through second order at zero and its third derivative is \(y e^y/3\). The signed integral of this derivative three times is nonnegative for either sign of \(y\). Also \(M\preceq I\) since in the \(Z_BZ_C=j_0\) sector its top energy is \(-j_0 Bz+\sqrt{(1+j_0Bz)^2-\gamma^2}\le1\). Thus \(s_*\mathcal A\) lies in the range of the envelope. Write
\[
 \mathcal A=
 \begin{pmatrix}-D_{\rm d}&C_0^\top\\ C_0&-D_{\rm o}\end{pmatrix},\qquad
 g(d)=\frac{d(2/s_*-d/3)}{1-s_*d/9}.
\]
The first space has dimension six, and the off-diagonal Bob-block space dimension four. Section 3 gives \(D_{\rm d}>0,\ D_{\rm o}>0\) in the open parameter cube and \(\lambda_{\max}(D_{\rm d})<4\) there. From \(R_0(y)=-y/2-7/2+(9/2)/(1-y/3)\), the diagonal compression is at most the identity precisely when the diagonal block of \((I-s_*\mathcal A/3)^{-1}\) is at most \(I-s_*D_{\rm d}/9\). This last matrix is positive. Invert that comparison using the Schur formula for the diagonal block and the identity
\[
 I+s_* D_{\rm d}/3-(I-s_*D_{\rm d}/9)^{-1}= (s_*^2/9) g(D_{\rm d}).
\]
The result, after a second Schur complement, is
\[
 C_0\,g(D_{\rm d})^{-1}C_0^\top \preceq I+s_* D_{\rm o}/3 .
 \tag{3}
\]
Thus (3) implies (2). The normalized comparison (3) is checked on the open cube, and (2) extends to the closed cube by continuity of the original compressed exponential. [Rational envelope, Round 6, §3](CODEX_ROUND6.md)

## 3. Normalizing the four-dimensional Schur comparison

For this section put \(m=B^2,\ \mu=1-m,\ t=\sqrt{z^2+(V\sin v)^2},\ x=z^2/t^2\). This \(t\) is distinct from \(t_{\rm ref}\). The reconstruction \(z=t\sqrt x,\ V\sin v=t\sqrt{1-x}\) ranges over the nonnegative canonical angles, and \(q=\sqrt{m+\mu t^2}\). The sign of the tilt is removable by \(Z_C\) conjugation. The recorded Bob blocks \(D_+,D_-\) of \(M\) and the off-diagonal \(O\) are
\[
 \begin{split}
 D_+&=m I+\mu(zZ_C-V\sin v X_C),\\
 D_-&=-m I+(1+m)zZ_C+\mu V\sin v X_C,\\
 O&=\sqrt{m\mu}(I-zZ_C+V\sin v X_C).
 \end{split}
\]
Put \(R_1=\sqrt{\mu^2+4mx}\). The two eigenvalues of \(D_+\) are \(\lambda_{+,g/e}=m\pm\mu t\), and those of \(D_-\) are \(\lambda_{-,g/e}=-m\pm tR_1\), with \(g\) indexing the greater eigenvalue. Denote the deficits by \(d_{\pm,i}=q-\lambda_{\pm,i}\). The plus ground deficit is \(m\mu(1-t)^2/(q+\lambda_{+,g})\). The plus-to-minus ground gap follows by subtracting \(tR_1\) from \(2m+\mu t\) and rationalizing
\[
 \lambda_{+,g}-\lambda_{-,g}
 =\frac{4m[(m+t)(1-t)+t^2(1-x)]}{2m+\mu t+tR_1}.
 \tag{4}
\]
All deficits are strictly positive in the open cube. They are less than \(4\) as \(d_{-,e}\le2+2m\) and the other three are at most \(2\).

The plus Charlie basis diagonalizes \(O\), with \(o_g=\sqrt{m\mu}(1-t)\), \(o_e=\sqrt{m\mu}(1+t)\). The relative rotation of the two Charlie eigenbases can be taken as \(\left(\begin{smallmatrix} C&-S\\S&C\end{smallmatrix}\right)\) with \(S^2=\theta=(1-x)J_1,\ C^2=1-\theta\), where \(J_1=(R_1+\mu)/(R_1(R_1+1+m))\). The dot product of the two Bloch axes is \((2x-\mu)/R_1\). Taking the half-angle and using \(R_1^2-(2x-\mu)^2=4x(1-x)\) gives the factored formula for \(\theta\). Also \(0<J_1\le1\) since \(R_1\ge\mu\) and \(R_1^2+mR_1-\mu\ge0\).

In these bases \(D_{\rm d}\) acts by divided sums of the deficits on each real symmetric Charlie block, with the off-diagonal basis vector normalized by \(1/\sqrt2\). Represent an off-diagonal Bob-block matrix by its upper-right Charlie matrix times \(\sqrt2\). Then \(D_{\rm o}\) is diagonal with entries \((d_{+,i}+d_{-,j})/2\), and \(C_0\) sends \((H_+,H_-)\) to \((H_+O+OH_-)/\sqrt2\), with \(O\) represented in the two different Charlie bases. Consequently the six columns of \(C_0g(D_{\rm d})^{-1/2}\) are obtained by flattening the products with \(O\) for the two diagonal units and the symmetric off-diagonal unit of each Bob block, and dividing each by \(\sqrt{2g(d)}\) at the corresponding deficit or mean deficit. The checker writes these columns explicitly in the order \(gg,ge,eg,ee\) for the rows.

The enclosures use \(d/g(d)=1/2+1/(4-d)\). For the plus diagonal columns use \(o_i^2/d_{+,i}=q+\lambda_{+,i}\). For the plus off-diagonal column cancel \(\mu\) via \(q-m=\mu(m+t^2)/(q+m)\). On the minus excited column cancel its potential pole with \(\mu/(4-d_{-,e})\le1/2\), from \(d_{-,e}\le2+2m\). For the minus off-diagonal and excited columns use \(m/(q+m)\le\sqrt m\) and \(m/d_{-,e}\le\sqrt m\). For the minus ground column, divide (4) and the plus ground deficit by \(m\) before taking each ratio. Since \(2m+\mu t+tR_1\le2(m+t)\), the ground-component ratio \(o_g^2 C^2/d_{-,g}\) is bounded by \(\mu(1-t) C^2/2\). For the excited-component ratio \(o_e^2 S^2/d_{-,g}\), either the \(t^2(1-x)\) term of (4) or its \((m+t)(1-t)\) term gives the respective bounds
\[
 \frac{\mu(1+t)^2 J_1(2m+\mu t+tR_1)}{4t^2},
 \qquad \frac{\mu(1+t)^2\theta}{2(1-t)} .
\]
These inequalities permit boxes touching a vanishing denominator. Every accepted box proves (3) by positive interval LDL pivots or by bounding the plus squared operator norm and adding the minus squared Frobenius norm to obtain a number below \(1\). For the plus norm, one may also use the plus basis on the column index of the Charlie output. Its three normalized columns then have disjoint supports, so their largest squared norm gives the bound without enclosing the rotation. The checker accepted 1,558 leaves out of 3,115 rational boxes. A separately implemented recorded-basis \(10\times10\) construction verified the characteristic-polynomial invariants of (3) within \(10^{-60}\) and checked the compressed rational bound at four rational parameter triples. The point tests check the formulas and the box tests establish the continuum. [Certificate](verify_holz_split_round12.py)

## 4. Intermediate slopes by common CHSH tangents

For the full \(W\) use the Round 9 map \(\mathcal T=\frac12 P_{\rm d}\sum_{\tau=\pm1} E_\tau(\cdot)E_\tau\) on the six-dimensional recorded space, with \(E_\tau=e^{sK_\tau/2}\) and \(K_\tau=M-\tau p\cos v\,Z_B\). Its largest eigenvalue upper bounds the positive partition. For each closed slope band \([l,h]\) the exterior uses one affine CHSH tangent at \(u=(l+h)/2\), with values \(\ell(s)=s\sqrt{1+r_u^2}-j(r_u)\). At both endpoints of the band and at angular corners, the checker bounds the log partition by \(\ell(s)-s(5h_b^2+(5/2)h_c^2+h_v^2)/8\), where \(h_b,h_c,h_v\) are the angular box widths. The second-derivative bounds \(5,5/2,1\) are for \(W\) in the recorded axes, as in Round 9. Convexity in \(W\) and its norm interpolation remainder give the common \(\ell\) bound over the whole angular box at the two slopes. Convexity of the fixed-angle support in \(s\) then gives the same bound across the band. This uses \(\ell\le L_{\rm bi}\) everywhere. [Round 9, §§2–4](CODEX_ROUND9.md)

The local rectangle has \(0\le b\le r_b,\ 0\le v\le r_v\). Its \(c\) interval is obtained by rounding the CHSH angles at \(h,l\) outward to a \(10^{-4}\) mesh and padding each side by the specified margin. Define \(m_0=e^{sz}\cosh(sV)\), \(\mathcal M=\mathcal T/m_0\), and \(w=I_B\otimes |0\rangle\langle0|_C/\sqrt2\). We check \(I-\mathcal M\succeq0\) in this rectangle, which suffices because \(\ln m_0\le L_{\rm bi}\).

At \(v=0\), the formulas in Round 9 give \(\ln\mathcal M_{00}\le-K b_{\sin}^2\), where \(b_{\sin}=\sin b\) and \(K=s[V\tanh(sV\cos r_b)-s(1-z)^2]/2>0\). This follows by integrating the increasing \(\tanh\) from \(sp\) to \(sV\) and using \(\ln\cosh x\le x^2/2\). Then \(1-\mathcal M_{00}\ge K\cos^2(r_b)b^2/(1+K r_b^2)\). The only nonzero complementary entry of \(\mathcal M w\) there is the Bob difference in the Charlie-plus diagonal. Its magnitude is bounded by \(k_b b^2\), with \(k_b=s(1-z)\cosh(s(1-z)r_b)\).

In the recorded basis used by the checker the four Charlie-diagonal coordinates are even under \(Z_C\) conjugation, and the two Charlie-off-diagonal coordinates are odd. This conjugation reverses \(v\). The checker bounds the half-second derivatives of \(\mathcal M_{iw}\) on the even coordinates and the first derivatives on the odd ones. It certifies a common positive lower bound \(a_v\) on \(-\partial_v^2\mathcal M_{ww}/2\) and bounds \(k_i\) on the relevant complementary derivatives. It also certifies the lower diagonal comparison \(I-Q\mathcal M Q\succeq\operatorname{diag}(g_i)>0\) on the complement \(Q=I-|w\rangle\langle w|\) using off-diagonal row sums. Integrating from \(v=0\) gives the extra \(a_v v^2\) in the first diagonal deficit. The complementary entries are bounded by \(k_b b^2+k_1v^2\) for the Bob difference, \(k_i v^2\) for the other even coordinates, and \(k_i v\) for the two odd coordinates. Using the diagonal inverse bound and \((a+b)^2\le2a^2+2b^2\), their squared Schur penalty is at most
\[
 \frac{2k_b^2 r_b^2}{g_1}b^2
 +\left(2r_v^2\sum_{\rm even}\frac{k_i^2}{g_i}+
       \sum_{\rm odd}\frac{k_i^2}{g_i}\right)v^2.
\]
The checked inequalities make each coefficient smaller than the corresponding deficit coefficient. This retains the exact equality face at \(b=v=0\). In particular the estimate uses different complement gaps for the odd and even contributions. Derivatives come from the two anticommuting Pauli terms in each physical parity sector, with the entire \(\cosh\sqrt{\cdot}\) and \(\sinh\sqrt{\cdot}/\sqrt{\cdot}\) functions evaluated using positive series coefficients. Common derivative bounds hold on the union of the accepted rational cells for each rectangle, so the integrations may cross cell boundaries.

| Closed slope range | Step | \(r_b=r_v\) | \(c\) margin | Bands |
|---|---|---|---|---|
| \([3/2,2]\) | \(1/20\) | \(3/50\) | \(1/50\) | 10 |
| \([2,22/5]\) | \(1/5\) | \(3/40\) | \(1/25\) | 12 |

The exterior boxes include the faces of every rectangle. The final endpoint \(22/5\) is the Round 10 anchor. Four independently assembled rotated-matrix point tests verified the derivative formulas within \(10^{-60}\). [Band certificate](verify_holz_chsh_round12.py)

## 5. Replay, referee fix and novelty

Run each following argument list with the prescribed Python 3.12 interpreter and `-B` in this directory.

- `verify_holz_split_round12.py all` runs the all-angle certificate and the independent recorded-basis point tests.
- `verify_holz_chsh_round12.py all` runs the four derivative checks and the 22 band certificates. The continuum arithmetic uses python-flint 0.9.0 at 80 digits. Point proposals may choose rational bounds, and each such bound is checked on intervals before use.
- `verify_holz_chsh_round12.py sweep` addresses the Round 11 referee's reproducibility request with a fresh specified replay. Its 16 slopes are printed and listed in the script. At each slope it uses the tensor grid of 17 equally spaced nodes on each of \(b,c,v\in[0,\pi/2]\), plus \(b,v\in\{0,10^{-4},10^{-3},.01,.03\}\) and \(c=c_s\) or a feasible shift of \(c_s\) by the four nonzero offsets with either sign. It checks 5,138 points per slope. In NumPy 2.5.5 the largest sampled excess of the log spectral bound over the CHSH support was \(2.22\cdot10^{-16}\) nats. This replaces the undocumented exploratory settings from Round 11 and serves as a numerical check. The proof uses (2) and the band inequalities. [Round 11 referee](REVIEW_of_CODEX_ROUND11.md)
- The Round 9 anchor, Round 10 localization and transition, and Round 11 parity and compactified stationary exclusions and Hessian certificates also reproduced. The three transition enclosures in §1 match the replay. [Anchor checker](verify_holz_affine_round9.py) · [Localization checker](verify_holz_dual_round10.py) · [Transition checker](verify_holz_gibbs_transition_round10.py) · [High-score parity checker](verify_holz_high_score_round11.py) · [Stationary branch checker](verify_holz_branch_round11.py)

Context7 returned a quota error. The relevant official primary references for the existing installations are the Arb interval and matrix interfaces and NumPy's Hermitian eigensolver. The independent verification ran locally. [Arb](https://python-flint.readthedocs.io/en/latest/arb.html) · [Arb matrices](https://python-flint.readthedocs.io/en/latest/arb_mat.html) · [NumPy 2.5](https://numpy.org/doc/2.5/reference/generated/numpy.linalg.eigvalsh.html)

On 2026-11-27, the literature-first and post-proof checks used “Holz inequality” or “2209.12828” with “joint entropy,” “two-outcome,” “sharp,” “CHSH,” “Gibbs,” “Golden–Thompson,” and “Schur complement.” Coverage included arXiv 2024–2026 and public indexing of Zenodo, GitHub including OpenAI Math and DeepMind Formal Conjectures, OpenReview, Preprints.org, HexagonMath, ResearchGate, Scholar and author pages. Grasselli et al. give the original numerical splice. Brown–Fawzi–Fawzi's Holz figure treats Alice's one-output entropy. The cited 2026 conference-key papers concern adjacent protocol and game questions. I found no matching joint-entropy curve or split rational comparison in the sources checked. Priority remains unverified, and coverage for Scholar and GitHub was limited to public indexing. Locally, Round 7 already used the Alice split followed by ordinary Golden–Thompson and Round 6 supplied the scalar rational envelope. This round applies the envelope to the Bob-block symmetrized multiplication operator after the Alice split, and certifies its normalized Schur comparison at a single slope. [Grasselli et al.](https://arxiv.org/html/2209.12828) · [Brown–Fawzi–Fawzi](https://arxiv.org/html/2106.13692) · [Parity-Extended Games](https://arxiv.org/abs/2610.01025) · [From Claws to Conferences](https://arxiv.org/abs/2611.05509)
