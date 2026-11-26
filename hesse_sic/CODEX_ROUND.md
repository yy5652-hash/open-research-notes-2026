# Hesse local minimality and the Weyl–Heisenberg dual problem

**Outcome for the two requested targets: FULL PROOF DRAFT.** The interval certificate proves strict local minimality modulo simultaneous unitary conjugation. The completed WH cover proves $F(K)\ge h\lambda_{\max}(K)$ for every traceless Hermitian $K$. In the space of labelled POVMs, conjugation by $\operatorname{diag}(e^{it},1,1)$ gives distinct arbitrarily close POVMs at exactly the same visibility. Global minimality over arbitrary qutrit POVMs beyond the Weyl–Heisenberg (WH) family remains open.

## Local theorem

Let $h=(1+4\cos(\pi/9))/6$. In a neighbourhood of the Hesse orbit among rank-one qutrit POVMs with at most nine nonzero effects, $v^*(E)>h$ off the orbit and $v^*(E)=h$ on it. Relabellings can be included. More precisely, in the transverse unit-ray coordinates below there is a smooth feasible visibility with
$$
  v(x)\ \ge\ h+\tfrac1{10}\|x\|^2+O(\|x\|^3).
$$
In particular $v^*(E(x))\ge h+\|x\|^2/20$ on a sufficiently small slice. This is an existence statement for a neighbourhood. The implicit function theorem supplies the full-POVM neighbourhood without a numerical radius. The certified quadratic form belongs to a constructed simulation. Differentiability of the optimal SDP value is unnecessary.

Definitions of depolarisation and projective simulation are in STATEMENT.md. Write $f=(0,1,-1)^T/\sqrt2$, $p\in\mathbb F_3^2$, $D_p=X^{p_0}Z^{p_1}$, $f_p=D_pf$, $P_p=f_pf_p^*$. Use the unnormalised linear functional $W(Y)=\sum_p\operatorname{tr}(P_pY_p)$. The Hesse POVM has effects $P_p/3$. The base simulation and witness value are known. Below are the base identities used by the certificate. [Cobucci et al., Eq. 9 and Supplemental Material](https://arxiv.org/abs/2508.03652)

### The 72 base measurements and their exact identities

For each unordered noncollinear triple of points in the affine plane, take the square matrix $C=[f_i,f_j,f_k]$, with any fixed column ordering, and $U=C(C^*C)^{-1/2}$. Give the three columns of $U$ their respective labels. Write $Q_t$ for this labelled PVM. Of the 84 distinct triples 12 are affine lines, leaving 72. The order-216 group $G=\mathbb F_3^2\rtimes\mathrm{SL}(2,3)$ preserves the Hesse rays and is transitive on unordered triangles. Indeed affine maps act transitively, and swapping two vertices can change the sign of the determinant to $+1$. Column phases and permutations in the polar construction leave the labelled projectors equivariant.

For the triangle $I,Z,X$, the eigenvalues of $C^*C$ are $s_j^2$ with $s_j=\sqrt2\,|\cos(j\pi/18)|$, $j=1,7,13$. This follows by taking the characteristic polynomial $z^3-3z^2+9z/4-3/8$ and substituting the three numbers. Transitivity gives the same spectrum on every triangle. Both the Gram matrix and its square have constant diagonal (all off-diagonal moduli are $1/2$). Polynomial interpolation of its positive square root shows that the latter has constant diagonal $d=(\sum s_j)/3$. Thus $W(Q_t)=3d^2=1+2h$, using $\sum s_j=2\sqrt2\cos(\pi/18)$.

The triangle basis maximises the three-label score. With $Z_t=d(CC^*)^{1/2}$, one has $f_j^*Z_t^{-1}f_j=1$ for each column, hence $Z_t\succeq P_j$ and the score is at most $\operatorname{tr}Z_t=3d^2$. All first basis derivatives of $W$ vanish. The three rays of a line lie in a plane (for the vertical line this is immediate, then use the group action), so its score is at most 2. With two distinct labels the score is at most $1+\lambda_{\max}(P_i-P_j)=1+\sqrt3/2$, by grouping the basis columns. One label scores 1. This proves the Hesse witness upper bound for all PVMs.

The mean of the $Q_t$ is exactly
$$
 \overline Q_p=(hP_p+(1-h)I/3)/3 .
$$
Indeed translation covariance gives equal trace $1/3$. At label zero the stabiliser commutes with the mean effect. Its two generators $I+(\omega-1)|0\rangle\langle0|$ and $I+(\omega-1)|\nu\rangle\langle\nu|$, $\nu=(1,\omega,\omega)/\sqrt3$, fix $f$. Their distinguished lines span $f^\perp$ and are nonorthogonal, so a commuting Hermitian matrix is scalar on that plane and on the orthogonal line. Covariance, trace and $W(\overline Q)=1+2h$ determine the displayed mean. Together with the upper bound this proves $v^*(E_H)=h$.

### Coordinates for all nearby POVMs

Use four real numbers at every label to describe $u_p\in f^\perp$ in the real orthonormal frame
$$
 e_0,\ i e_0,\ (e_1+e_2)/\sqrt2,\ i(e_1+e_2)/\sqrt2 .
$$
The 36 coefficients form $x$, with $\|x\|^2=\sum_p\|u_p\|^2$. Let $s_p(x)=D_p(f+u_p)/\sqrt{1+\|u_p\|^2}$ and $P_p(x)=s_p(x)s_p(x)^*$. The unique weights $w_p(x)$ solve $\sum_p w_p(x)P_p(x)=I$. At zero the Hermitian Gram of the nine projectors has diagonal 1 and off-diagonal $1/4$, hence is nonsingular. The weights are smooth and positive nearby, and sum to 3. These charts cover all nearby rank-one POVMs. Padding and labelling make any POVM with fewer outcomes a positive distance away, since each base effect has norm $1/3$.

Set $T(x,v)_p=w_p(x)[vP_p(x)+(1-v)I/3]$. In the affine output space with fixed sum $I$, retain the first eight Hermitian matrices (72 real coordinates). Put $B=\partial_x T(0,h)$ and $b=\partial_v T(0,h)$. The program differentiates the weight equation, including $\dot w$. In these coordinates $W$ on differences includes the eliminated ninth component. Exactly,
$$
 W(T(x,v))=1+2v-v\sum_p w_p(x)\frac{\|u_p\|^2}{1+\|u_p\|^2}.
$$
Consequently $WB=0$ and $Wb=2$.

### Constructing a smooth feasible visibility

In triangle $t$, perturb $U_t$ to $U_t\exp(A_t)$, with $A_t$ anti-Hermitian and zero diagonal in column coordinates. Its six real coordinates $a_t$ are the real and imaginary parts of the upper triangle. Let $Q_t(a_t)$ be the resulting PVM, $J_t=Q'_t(0)$, and $c_t=Q_t(0)-\overline Q$. Introduce real weight variables $r_t$. The simulation
$$
 S(r,a)=\frac1{72}\sum_t(1+r_t-\overline r)Q_t(a_t)
$$
uses positive weights in a neighbourhood of the origin. Write $H_t$ for the coefficient of second-order *loss* in $W(Q_t(a_t))$. If $L_i$ are the anti-Hermitian coordinate generators, $e_j$ the diagonal column projectors and $P'_j=U_t^*P_{p_j}U_t$, its entries are
$$
 (H_t)_{il}=-\tfrac14\sum_j\operatorname{tr}P'_j
 \big([L_i,[L_l,e_j]]+[L_l,[L_i,e_j]]\big).
$$
This follows by expanding the matrix exponential. Since each first derivative of the score vanishes and all base scores agree, the weight variables contribute nothing to the second-order loss.

Consider the derivative $L$ of $S(r,a)-T(0,h+\eta)$ in $(r,a,\eta)$. It maps these variables to
$$
 \tfrac1{72}\sum_t(c_t r_t+J_t a_t)-b\eta .
$$
Use the quadratic cost with matrix $D$ on the source
$$
 \tfrac1{72}\sum_t(a_t^TH_t a_t+r_t^2/1000)+\eta^2.
$$
The weight penalty is a finite positive choice made to obtain a right inverse. The interval program checks $H_t\succ0$ for every triangle and $M\succ0$, where
$$
 M=LD^{-1}L^T=bb^T+\tfrac1{72}\sum_t(J_tH_t^{-1}J_t^T+1000c_tc_t^T).
$$
Thus $R=D^{-1}L^TM^{-1}$ is a right inverse, and the squared cost of $Ry$ equals $y^TM^{-1}y$. Set the parameters $(r,a,\eta)=Ry$ and solve $S(r,a)-T(x,h+\eta)=0$ for $y$. The derivative in $y$ is the identity at the base point. The implicit function theorem gives an exact smooth solution with $y(x)=Bx+O(\|x\|^2)$. The ninth outcome follows from normalization. For $RBx=(r^{(1)},a^{(1)},\eta^{(1)})$, applying $W$ to $LRBx=Bx$ gives $\eta^{(1)}=0$. In particular the constructed visibility is $v=h+O(\|x\|^2)$, and remains between 0 and 1 nearby.

Comparing the two scores, smooth Taylor remainders uniform in direction give
$$
 2(v-h)=\tfrac h3\|x\|^2-\tfrac1{72}\sum_t (a_t^{(1)})^T H_t a_t^{(1)}
          +O(\|x\|^3)
 \ \ge\ x^T(\tfrac h3 I-B^TM^{-1}B)x+O(\|x\|^3).
$$
The inequality drops the nonnegative weight and visibility penalties. This is a lower bound on an actually simulable visibility.

### Removing the unitary directions and certifying positivity

Let $N$ be the $36\times9$ matrix sending a global anti-Hermitian generator $A$, expressed in a real Hilbert–Schmidt orthonormal basis of $\mathfrak u(3)$, to the ray velocities. In the specified frame its entries are $\mathrm{Re}\langle D_p t,A f_p\rangle$, where $t$ runs over the four frame elements. Its kernel consists of the scalar generator since the nine $P_p$ span the Hermitians. Hence $N$ has rank 8. Take the linear slice $N^Tx=0$ in the ray chart. The differential of simultaneous projective unitary conjugation times this slice is invertible at the origin. The inverse function theorem puts every nearby POVM onto the slice. Conjugation preserves $v^*$.

The certificate proves
$$
 Q=\tfrac h3 I-B^TM^{-1}B+NN^T\ \succ\ \tfrac15 I_{36}.
$$
On the 28-dimensional slice the added form vanishes. This yields the claimed lower bound. Constants are in the stated ray coordinates, with all nine squared norms summed.

For the group reduction, translations shift the nine co-moving frames by label. The stabiliser acts orthogonally in each real frame and permutes the labels by its linear action. The simulation cost is group invariant: a triangle column permutation and its phases push forward the six rotation velocities and their intrinsic loss form, and the group permutes the scalar weights. In the 72 output coordinates the group acts by an invertible matrix $V$, so $M$ transforms by congruence and the pullback $B^TM^{-1}B$ is invariant in ray coordinates. The gauge term is invariant by Hilbert–Schmidt orthogonality of the adjoint action. Hence translation Fourier transform splits $Q$ into nine Hermitian $4\times4$ blocks. For character $k$ the block is $\sum_p\omega^{k\cdot p} Q_{0,p}$, using $4\times4$ entries indexed by labels. The stabiliser permutes all eight nontrivial characters transitively. Two representative blocks suffice, without assuming they are scalars.

The following outward-rounded intervals are deliberately shortened. Each row gives the successive Hermitian LDL pivots after subtracting $I/5$.

| Character | Pivot 1 | Pivot 2 | Pivot 3 | Pivot 4 |
|---|---:|---:|---:|---:|
| $(0,0)$ | $(0.05267, 0.05268)$ | $(0.05267, 0.05268)$ | $(0.05267, 0.05268)$ | $(0.05267, 0.05268)$ |
| $(1,0)$ | $(0.05950, 0.05951)$ | $(0.05950, 0.05951)$ | $(0.05868, 0.05869)$ | $(2.04999, 2.05001)$ |

The checker also tests all 36 dimensions directly, with smallest shifted LDL pivot in $(0.07421,0.07423)$. Pivots certify positivity by Sylvester's criterion. They are not eigenvalues. The exact anchors, Hermitian symmetry and chart equivariance above are algebraic arguments. The program evaluates the polar factors by spectral interpolation, computes every matrix and performs all sign and solve tests in 320-bit Arb/Acb balls. No floating-point rank cutoff or SDP solver is used. It reports pivots to 55 significant digits. The independent review of the derivative, normalization, symmetry and slice found no missing term. The requested separate Astra CLI failed to initialise its local app-server under the filesystem sandbox, so it contributed no verdict.

Run in this directory with the project Python:

```sh
nice -n 10 'python3' -B codex_local_certificate.py
```

The local certificate completed in under one second. The process inherited nice 15 and the sandbox denied the attempted priority adjustment. Python 3.12 and python-flint 0.9.0 were used. Context7 indexed the official manual without a version selector; the installed version matches the public 0.9.0 manual. [Python-FLINT matrix solves](https://python-flint.readthedocs.io/en/latest/arb_mat.html)

## WH simulations and the dual inequality

**WH theorem.** For every qutrit WH fiducial $\phi$, one has $v^*(E(\phi))\ge h$, with equality exactly when its POVM is Hesse-equivalent. The bound also holds for any mixed WH seed by convexity. For the dual formulation, take a unit top eigenvector $\phi$ of any traceless Hermitian $K$. The certified membership $\Phi_h(P_\phi)\in\mathcal C$ gives
$$
 F(K)\ge \operatorname{tr}(K\Phi_h(P_\phi))=h\lambda_{\max}(K).
$$

Let $E(\phi)_p=D_pP_\phi D_p^*/3$. The convex body $\mathcal C$ of simulable trace-one WH seeds is exactly the convex hull of
$$
 R=\tfrac13\sum_{j=1}^3 D_{p_j}^* u_j u_j^* D_{p_j},
$$
over orthonormal bases and all label triples, allowing repetitions. Twirling a single labelled PVM gives this formula. Conversely any simulation of a covariant target can be twirled without changing the target. Refining a higher-rank outcome into basis vectors with the same label includes every projective measurement. Thus, for traceless Hermitian $K$, the support is $F(K)=\max_{R\in\mathcal C}\operatorname{tr}(KR)$. The proposed inequality $F(K)\ge h\lambda_{\max}(K)$ for every $K$ is equivalent, by convex separation, to $\Phi_h(P_\phi)\in\mathcal C$ for every unit vector $\phi$. Homogeneity allows $\lambda_{\max}(K)=1$ for nonzero $K$.

**Twelve branches.** A common label translation has no effect on the set of seeds for a triple. There are eight noncollinear translation classes and four line directions. For one noncollinear class with labels $p_j$ its support is exactly
$$
 \tfrac13\max_{A_j\succeq0,\ \operatorname{tr} A_j=1,\ \sum_j A_j=I}
       \sum_j\operatorname{tr}(D_{p_j}KD_{p_j}^* A_j).
$$
This uses the qutrit unit-trace three-outcome POVM lemma: its extremals are PVMs. One direct proof is as follows. If every effect has rank at least two, each has a space of traceless support-preserving Hermitian perturbations of dimension at least three. The sum maps at least nine real dimensions to the eight-dimensional traceless space, giving a nonzero two-sided perturbation. Otherwise a rank-one trace-one effect is a projector. Both remaining effects are supported on its orthogonal plane and sum to the identity there. Their simultaneous eigenbasis decomposes the two-outcome trace-one measurement into rank-one PVMs. Compact convexity finishes the argument. [Oszmaniec et al.](https://doi.org/10.1103/PhysRevLett.119.190501)

In a displacement eigenbasis associated with a line, its seeds have uniform diagonal, since the three back-translated projectors have the same diagonals as the three original projectors after removal of a common label translation. Conversely, for any flat unit vector $y$ in that basis, $y,Dy,D^2y$ form a labelled orthonormal basis with pure seed $P_y$. The convex set of PSD matrices with diagonal $1/3$ has only rank-one extreme points: a rank-$r$ supported Hermitian perturbation space has dimension $r^2$, with at most three real diagonal constraints. Hence the full line branch is exactly this spectrahedron. Triples with repeated labels also lie on a line and contribute no additional branch. This proves the exact reduction for unrestricted $K$.

**An exact local formula on a closed WH cap.** Write $P=ff^*$, $\beta=(1+2h)/3$, $q=1-|\langle f,\phi\rangle|^2$. The Hesse witness above gives $\operatorname{tr}(P R)\le\beta$ for all simulable WH seeds. Take the eight WH-twirled polar PVMs from the translation classes of noncollinear triangles, with vertices $R_i$. Their centroid is $C=\Phi_h(P)$ by the 72-PVM mean. Each lies in the supporting hyperplane. If $G_{ij}=\operatorname{tr}[(R_i-C)(R_j-C)]$ and $\Pi=\mathbf1\mathbf1^T/8$, the interval checker verifies $G+\Pi\succ0$. Hence the convex hull of the eight points is a seven-dimensional simplex in this plane. The squared distance from $C$ to the hyperplane opposite vertex $i$ is $1/[64((G+\Pi)^{-1}-\Pi)_{ii}]$. Indeed barycentric coordinate $i$ equals $1/8$ at $C$, and the squared norm of its linear part in the affine span equals $(G^+)_{ii}$. All eight distances exceed $9/500$ in Hilbert–Schmidt norm.

The ray $I/3+v(P_\phi-I/3)$ meets this plane at $v=h/(1-3q/2)$. By the plane equation its squared displacement from $C$ there is $(2/3)(v^2-h^2)$. For $0\le q\le1/4096$ the displacement is less than $9/500$ and $v<1$, both certified by ball arithmetic. The intersection belongs to the simplex, and the witness forbids any larger $v$. Therefore
$$
 \boxed{\displaystyle v^*(E(\phi))=\frac{h}{1-3q/2}
       \qquad (0\le q\le 1/4096).}
$$
All nine translated caps satisfy the corresponding formula. The certificate is in codex_wh_facet.py. In particular the SIC path $f_\theta=(0,1,-e^{i\theta})/\sqrt2$ has $q=\sin^2(\theta/2)$, giving the exact quadratic coefficient $3h/8$ around $\theta=0$.

**One spectral sector for arbitrary eigenvectors.** For every traceless $K$ in dimension three, $F(K)\ge\lambda_2(K)$, sorting eigenvalues in descending order. Choose a bottom eigenvector $b$. In the four WH displacement eigenbases the collision probabilities of $b$ sum to 2. To see this, subtract $I/3$ from $P_b$ and decompose the resulting traceless matrix into the four mutually orthogonal two-dimensional spaces of traceless diagonals in the four bases. These spaces exhaust the dimension eight, and the squared norms sum to $2/3$. Adding back $1/3$ in each basis gives the claimed 2. In some basis $\sum p_j^2\le1/2$. Heron's product for lengths $\sqrt{p_1},\sqrt{p_2},\sqrt{p_3}$ equals $1-2\sum p_j^2\ge0$, so phases can be chosen to close a triangle. Thus a flat vector $y$ in that basis is orthogonal to $b$; zero probabilities and collinearity are allowed. Its simulable seed scores at least $\lambda_2(K)$. This settles every witness with $\lambda_2(K)\ge h\lambda_{\max}(K)$. If the top eigenspace contains a flat vector in a WH eigenbasis, $F(K)=\lambda_{\max}(K)$.

### Interval covering argument for arbitrary WH fiducials

Use $\mathcal K=\mathcal C-I/3$ in the traceless Hermitian space and let $\gamma$ be its convex gauge. It is positively homogeneous and subadditive. The finite computation uses the following point and interpolation certificates.

**A ball and a point certificate.** For any traceless error $\Delta$, write $\pi_l$ for dephasing in WH eigenbasis $l$. On the traceless space $\sum_{l=1}^4\pi_l=\mathrm{id}$ by mutual unbiasedness and dimension. The matrices
$$
 A_l=I/12+(\Delta-\pi_l\Delta)/3
$$
sum to $I/3+\Delta$ and have constant diagonal in their respective bases. Each is positive if $\|\Delta\|_F\le b_0=3/(4\sqrt6)$, since $\|\Delta-\pi_l\Delta\|_F\le\|\Delta\|_F$ and $\|H\|_{\rm op}\le\sqrt{2/3}\|H\|_F$ for traceless Hermitian $3\times3$ matrices. Each $4A_l$ is then a valid line seed. Consequently $\gamma(Y)\le\|Y\|_F/b_0$ for any traceless $Y$.

For a particular target $R$, codex_wh_membership.py asks a numerical conic solver for branch masses $q$ and traceless perturbations $X,Y$ such that the three effects on that branch have the form $qI/3+X,\ qI/3+Y,\ qI/3-X-Y$. They sum to $qI$ and each has trace $q$. Every entry of $X,Y$ and each $q$ is then rounded to an explicitly represented dyadic rational, and $q$ is padded until all three Gaussian rational matrices pass exact positive leading principal-minor tests. Write $\ell=1-\sum q$. The code explicitly requires $\ell>0$ and rigorously bounds the error $e$ between the target and the resulting seed mixture with remaining weight $\ell$ at the centre. Hence
$$
 \gamma(R-I/3)\le 1-\ell+\|e\|_F/b_0 .
$$
In particular the returned positive lower endpoint $r\le b_0\ell-\|e\|_F$ certifies the *gauge margin* $1-\gamma(R-I/3)\ge r/b_0$. This implication uses the explicit decomposition. Only integer inequalities and ball arithmetic control acceptance. An unsuccessful proposal certifies nothing. CVXPY 1.9.3 and Clarabel 0.11.1 supply proposals. The solver does not determine any inequality sign in this proof. [CVXPY parametrized problems](https://www.cvxpy.org/tutorial/dpp/index.html)

**A single chart after symmetry.** Every pure state can be WH-translated so its largest Hesse overlap is at $f$. Indeed for $p_i=\operatorname{tr}(P_iP_\phi)$ we have $\sum_i p_i=3$, $\sum_i p_i^2=3/2$, so $\max_i p_i\ge1/2$. The second identity follows by expanding $P_\phi=(4/3)\sum p_iP_i-I$ in the SIC basis and taking its inner product with $P_\phi$. Represent the translated ray by
$$
 u(x)=f+\sum_{j=1}^4 x_j t_j,\qquad T(x)=1+\|x\|^2,\qquad P_\phi=u(x)u(x)^*/T(x)
$$
in the real frame above, with $\|x\|\le1$. Each of the other eight overlaps obeys $|f_p^*u(x)|\le1$. Among this chart's stabiliser orbit one can also maximise the real functional with coefficient vector $(3,2,1,-1)$. This gives valid linear halfspaces for every composition of the two stabiliser generators and conjugation. Floating keys only select a subset of bona fide group words to test. Removing any of these tests could only enlarge the domain.

**Box interpolation.** Let $A(x)=h(u(x)u(x)^*-T(x)I/3)$. The desired membership at $x$ is $\gamma(A(x))\le T(x)$. For a box of coordinate half-width $d$ and a point $x$ in it, put independent two-point distributions on its four pairs of coordinate endpoints having mean $x$. Write $V$ for the resulting random vertex, and $\sigma_j$ for each coordinate variance. Independence and $\|t_j\|=1$ give exactly
$$
 \mathbb E T(V)=T(x)+\sum_j\sigma_j,\qquad
 \mathbb E A(V)=A(x)+\sum_j\sigma_j h(P_{t_j}-I/3).
$$
Therefore
$$
 T(x)-\gamma(A(x))\ \ge\
 \min_{v\ {\rm corner}}\{T(v)-\gamma(A(v))\}
 -\sum_j\sigma_j[1+\gamma(-h(P_{t_j}-I/3))].
$$
A sharper bound uses the repeated axes. Put $P_0=e_0e_0^*$, $P_+=t_3t_3^*$ in the frame order above, and $a=\sigma_1+\sigma_2,\ b=\sigma_3+\sigma_4$. Each lies in $[0,2d^2]$. Keep the gauge of the sum of corrections before applying subadditivity. The loss to bound is
$$
 a+b+\gamma\big(-h[a(P_0-I/3)+b(P_+-I/3)]\big).
$$
It is convex on this rectangle. At a vertex with one nonzero coordinate it is at most $2d^2(1+8h/3)<25d^2/4$ by the inball. For the strict inequality $h<51/64$, use the increasing branch of the cubic $8c^3-6c-1$ at $c=\cos(\pi/9)$, or verify it directly by Arb. At the vertex with both coordinates nonzero the cost is $6d^2$, since $P_0+P_+=I-P_f$ and $\gamma(h(P_f-I/3))=1$ by the known Hesse visibility. At zero the cost is zero. Each checked corner contributes a rigorous lower bound $T(v)r/b_0$ by the point certificate. A strict lower bound above $25d^2/4$ at all 16 corners gives strict interior membership throughout the entire box. Interior membership permits some increase of visibility above $h$ by continuity. The interpolation controls the full continuum between checked points.

**Traversal.** Start at $[-1,1]^4$. Reject a box only if completely outside the unit ball, entirely outside a stabiliser halfspace, or if a rigorous lower bound for some other $|f_p^*u|$ exceeds 1. Accept a box contained in $4095\|x\|^2\le1$ by the cap theorem, in a certified secondary cap as described below, or by the 16-corner test. Otherwise split into 16 children. A depth-limit exception is an unresolved box. Depth at most 20 ensures exact binary64 dyadic arithmetic wherever the code uses native floats for box endpoints or the four-term squared-norm pruning test. All other acceptance tests use Arb enclosures or exact integers.

**Secondary Hesse caps.** The initial traversal stopped near a second equality rather than at a violating point. Put $\eta=e^{2\pi i/9}$, $V=\operatorname{diag}(1,\eta,\eta^2)$ and $f'=Vf$. Directly comparing the two nonzero components gives $V D_{a,b}f\propto D_{a,b-\mathbf1_{a=1}}f'$, so conjugation by $V$ followed by this row-dependent relabelling transports the complete 72-PVM construction and its witness. Imaginary phases common to a column do not change its projector. The 72 transported PVMs, WH-twirled, give ten branch seeds. Indeed common translation of a label triple conjugates its polar basis by the same displacement up to column phases and permutation; its resulting seed is unchanged. The multiplicities are 3 for three branches and 9 for seven. Their weighted centroid is $C'=\Phi_h(P_{f'})$ and each scores $\operatorname{tr}(P_{f'}R_j)=\beta$. The transported witness supplies the upper bound on the entire seed body.

In real Hilbert–Schmidt coordinates put $b_j=R_j-C'$, $w_j=m_j/72$, and $S=\sum_j w_j b_jb_j^T+\Pi_\perp$, where $\Pi_\perp$ is the orthogonal projector onto the span of $I$ and $P_{f'}-I/3$. The checker verifies $S\succ0$. For $x$ tangent to the contact hyperplane, the coefficients $w_j(1+\langle S^{-1}b_j,x\rangle)$ sum to 1 and represent $C'+x$ exactly. All are positive for $\|x\|_F<\min_j1/\|S^{-1}b_j\|_F$. The certified radius exceeds $0.01207298$. The displacement needed at infidelity $q'=1-|\langle f',\phi\rangle|^2=1/9000$ is less than $0.01182474$. Thus the same exact visibility formula holds with $q'$ throughout this second cap. Unitary and antiunitary WH normalisers preserve the formula at its orbit images.

In the first chart the coordinate of $f'$ is $-i\tan(\pi/9)(e_1+e_2)/\sqrt2$. For any chart point $y$ representing a secondary cap centre,
$$
 1-|\langle\phi(y),\phi(x)\rangle|^2
 =\|(I-P_{\phi(y)})u(x)\|^2/T(x) \le \|x-y\|^2 .
$$
This supplies a rigorous whole-box cap test. The covering proof needs no classification of all equality points in advance. A missed centre would make coverage harder and cannot make the verifier accept a false box.

### Completed finite certificate

The revised executable returned exit code 0 and printed the following final line.

~~~text
PASS: complete WH cover {'pruned': 4427, 'cap': 44, 'secondary': 65, 'interpolated': 2410, 'split': 463, 'corners': 7752}
~~~

All 16 closed root boxes completed. The 6,946 terminal boxes equal $1+15\cdot463$, as required for a tree in which every internal box splits into 16 children. This identity checks the accounting. The recursive inclusion tests provide the proof. The 7,752 distinct corner queries include preliminary queries from boxes that subsequently split. A positive margin rigorously verified at all 16 corners was required for every interpolation leaf.

Each fiducial has a symmetry representative in the domain. Every representative in an interpolation leaf has strict visibility above $h$. In either type of cap the explicit formula is strict except at the cap centre. Every cap centre is Hesse-equivalent by its construction, and all conjugates and relabellings of Hesse have visibility $h$. This proves both the WH inequality and the equality assertion. It establishes the global minimum within the WH family. The general nine-outcome theorem in this file is local.

For replay, use the project interpreter with python-flint 0.9.0, CVXPY 1.9.3 and Clarabel 0.11.1. Run the first command for the full-POVM local certificate, then the second for the WH theorem, including both cap checks. The cover was run in one process with inherited nice 15 at a starting one-minute load below 11. The optional flag for appending progress to STATUS.md is unnecessary for verification.

~~~sh
py='python3'
nice -n 10 "$py" -B codex_local_certificate.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 RAYON_NUM_THREADS=1 \
  nice -n 10 timeout 1800 "$py" -B -u codex_wh_cover.py
~~~

The WH verifier regenerates the dyadic witnesses on demand. Different solver proposals can change subdivisions. A successful replay must pass every exact positivity and rigorous margin check and finish the entire traversal.

### Literature and review scope

The local TeX sources and the 2026-11-26 public search returned the Hesse value, numerical searches for a qutrit minimum, and numerical WH slices. Searches combined “Hesse SIC”, “projective simulability”, “Weyl Heisenberg”, “local” and “proof”, including arXiv and public preprint/code repositories. I found no prior certification of the 28-dimensional quotient in those results. This was not an exhaustive priority check. The existing SIC proof remains separately hashed. [Cobucci et al.](https://arxiv.org/abs/2508.03652) · [Brinster et al.](https://arxiv.org/abs/2511.04446)

