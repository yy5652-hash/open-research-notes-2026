# Global qutrit projective simulability, round 3

**PARTIAL RESULT.** Write $h=(1+4\cos(\pi/9))/6$. For arbitrary finite-outcome qutrit POVMs the bounds established here and by the Hesse example are
$$
                       \tfrac12 \le v_3 \le h.
$$
The lower bound comes from a single explicit protocol. At the higher visibility $5/6$, an exact rational cover proves simulability for **every rank-one qutrit POVM with at most four nonzero effects**, including non-Weyl–Heisenberg measurements. It follows also for every qutrit POVM with at most three outcomes of arbitrary ranks. In the general rank-one problem, four effects carrying all but $1/384$ of the total trace suffice for visibility $4/5>h$. A partial 28-dimensional cover leaves 4,795 cells unresolved. No counterexample to the conjecture was found.

## Literature and the target

For $E_a\succeq0, \sum_a E_a=I_3$, let $\Phi_t(E_a)=t E_a+(1-t)\operatorname{tr}(E_a)I_3/3$. Write $\mathcal P_n$ for the convex hull of orthonormal-basis measurements with their three columns assigned to $n$ labels, repetitions allowed. Random classical postprocessing is included by mixing deterministic assignments. This hull is compact. The visibility $v^*(E)$ is the largest $t\in[0,1]$ with $\Phi_t(E)\in\mathcal P_n$. Dilution with $\Phi_0(E)$ gives feasibility at every smaller $t$.

The original article gives the Hesse value and numerical searches for the unrestricted minimizer. The 2017 simulation paper gives the qutrit trace-one characterization and the general $1/d$ construction. The dimension-independent simulation theorem and the later certification hierarchy concern related bounds. A public search on 2026-11-26 for the qutrit global threshold, Hesse minimization, four-outcome qutrit simulations and a universal half-visibility construction did not identify a resolution of the global conjecture. No priority claim is made. The local Hesse and complete WH theorems used as inputs are precisely the two results accepted in REVIEW_codex_astra.md. [Cobucci et al., Eq. 9 and surrounding discussion](https://arxiv.org/abs/2508.03652) · [Oszmaniec et al.](https://arxiv.org/abs/1609.06139) · [Kotowski and Oszmaniec](https://arxiv.org/abs/2501.09339) · [Brinster et al.](https://arxiv.org/abs/2511.04446)

## 1. Reduction to nine rays and attainment

Refine the effects spectrally, writing the resulting measurement as $w_a P_a$ with $P_a$ rank-one projectors. Any simulation of the refinement can be coarse-grained back to $E$. Hold these projectors fixed and decompose $w$ into vertices of the bounded polytope
$$
               t_a\ge0,\qquad \sum_a t_aP_a=I .
$$
At each vertex the projectors with positive coefficient are linearly independent over the reals. A dependence permits sufficiently small weight perturbations of either sign. There are at most nine independent Hermitians. At a fixed visibility, both depolarization and the mixing of the vertex simulations are linear. This proves equivalence of the universal bound to its restriction to at most nine rank-one effects. It also proves equality of the two infima. This elementary reduction uses the same extremality principle as the classification of discrete POVMs. [D’Ariano, Lo Presti and Perinotti](https://arxiv.org/abs/quant-ph/0408115)

For clarity about the word *minimum*, here is the continuity argument, including zero outcomes. Given probabilities $p_a>0$ and perturbations $D_a=p_a X_a$ with $\sum D_a=0, \|X_a\|_{\rm op}\le1/2$, the effects $p_a I+D_a$ are simulable. Draw $i,j$ independently from $p$. Use the binary effect $I/2+(X_i-X_j)/2$ for $i$, its complement for $j$. The expected effect for $a$ is exactly $p_a(I+X_a)$. Every binary effect is implemented in its eigenbasis with classical postprocessing. Thus whenever $0\le v<s\le1$ and $\Phi_s(E)$ is feasible, $\Phi_v(E)$ is interior on its positive-label affine space, by mixing at weight $v/s$ with the trivial POVM $p_a I$, $p_a=\operatorname{tr}(E_a)/3$.

If $E'\to E$ and labels missing at $E$ acquire total trace $\delta$, use probability $w'_j=\operatorname{tr}E'_j$ for each such nonzero label $j$. On that branch assign the binary effect $\Phi_v(E'_j)/w'_j$ to $j$, assigning failure to the original positive labels with probabilities $p_a$. For small $\delta$, the remaining target on those original labels, divided by $1-\delta$, sums to $I$ and tends to $\Phi_v(E)$. It lies in the interior just proved. This gives lower semicontinuity. Closedness of the simulable hull gives upper semicontinuity, by taking limits of feasible pairs. The padded set of nine effects of ranks at most one is compact, so its infimum is attained.

The source problem uses finite outcomes. If arbitrary standard Borel outcome spaces and shared randomness are allowed, any uniform finite-outcome visibility bound transfers as well. Embed the outcome space as a Borel subset of $[0,1]$, extend the POVM by zero, and approximate it weakly by finite partitions of mesh tending to zero. Simulations are probability measures on the compact space $U(3)\times[0,1]^3$. A weakly convergent subsequence represents the limit POVM, as is seen by testing continuous scalar functions against its matrix entries. Its trace measure gives zero mass outside the embedded outcome space, so almost surely all three assigned labels lie inside it.

## 2. What a global dual certificate must show

With paired unitary conjugations and label permutations $g$, the ordinary twirl satisfies $v^*(\sum_g p_g gE)\ge v^*(E)$. Indeed every superlevel set is convex and invariant. The reverse inequality fails even for the WH translation subgroup with its *usual* label action. Let $H_p$ be the Hesse effects, $p\in\mathbb F_3^2$, and set $E_p=H_{-p}$. Then $v^*(E)=h$, whereas
$$
  (\mathcal TE)_p=\tfrac19\sum_a D_a E_{p-a}D_a^*
                =\tfrac19\sum_a H_{-p+2a}=I/9.
$$
Multiplication by two is invertible here. The result has $v^*=1$ and is fixed by the rest of the Clifford action. This also gives a failure of quasiconvexity under group averaging. The verified WH bound on the twirled target cannot be pulled back by this argument.

For arbitrary Hermitian score operators $W_a$, set
$$
 H_{\rm bas}(W)=\max_{(u_1,u_2,u_3)\ {\rm ONB}}\sum_{k=1}^3\max_a u_k^*W_a u_k.
$$
The correct universal certificate at $t$ is the following inequality **for every tuple** on nine labels.
$$
 H_{\rm bas}(W)\ \ge\ \min_{Y\succeq\Phi_t(W_a)\ (\forall a)}\operatorname{tr}Y. \tag{1}
$$
The right side is the support of all depolarized POVMs by self-adjointness and SDP duality for optimization over POVMs. Strictly feasible primal and dual points exist. The left side is the support of the simulable hull. Convex separation proves the equivalence. For a single target, a separating witness gives an upper bound on visibility. A lower bound requires support domination in every direction or a feasible simulation.

There is a smaller description of the relevant witness tuples. For $t>0$, take positive semidefinite $Z_a$ for which some POVM $G$ satisfies $Z_aG_a=0$. Define $L_a=Z_a-(1-t)\operatorname{tr}(Z_a)I/3$. Then (1) is equivalent to
$$
            \min_{(u_k)\ {\rm ONB}}\sum_k\min_a u_k^*L_a u_k\ \le\ 0
            \quad\text{for every such tuple }Z . \tag{2}
$$
Indeed the slack operators $Z_a=Y-\Phi_t(W_a)$ of an optimum satisfy these contact constraints by complementarity. Inverting depolarization gives $W_a=\Phi_t^{-1}(Y)-L_a/t$. Conversely, take $W_a=-L_a/t$ and $Y=0$, whose optimality follows from $G$. Nonzero tuples can be normalized by $\sum_a\operatorname{tr}Z_a=1$. Both the slacks and the contact POVM then range over compact sets. Section 3 proves (1) at $t=1/2$. Its verification at $t=h$ on arbitrary contact tuples remains open.

## 3. An explicit universal simulation at one half

Let $E_a=w_aP_a$ be a rank-one refinement. Draw $i$ with probability $w_i/3$ and write $Q_i=I-P_i$. Conditional on $i$, put $B_j=Q_iE_jQ_i$, and draw $j$ with probability $\operatorname{tr}B_j/2$, omitting zeros. Measure the **single qutrit basis**
$$
          P_i,\qquad R_j=B_j/\operatorname{tr}B_j,\qquad Q_i-R_j.
$$
Give the first two columns labels $i,j$. For the last column output $a$ with probability $b_{ia}=\operatorname{tr}(P_iE_a)$. These probabilities sum to one. Every $R_j$ used has rank one because $E_j$ does. No ancilla or success conditioning is needed.

Given $i$, the average contribution on its orthogonal plane to label $a$ is $(Q_iE_aQ_i+b_{ia}Q_i)/2$, since $\sum_j B_j=Q_i$. Set $S_a=\sum_i w_i b_{ia}P_i$. Expanding $Q_i$ gives
$$
 \sum_i w_iQ_iE_aQ_i=E_a+S_a,\qquad
 \sum_i w_i b_{ia}Q_i=w_a I-S_a .
$$
The contribution of the first basis column is $E_a/3$. The three contributions sum to $E_a/2+w_a I/6=\Phi_{1/2}(E_a)$. This proves the global lower bound for every input, by coarse-graining. The accompanying exact test independently enumerates the labelled basis branches on complex rational frames of sizes 3, 4, 5 and 9 and a split frame with a zero effect. The identities above supply the proof for arbitrary frames.

## 4. Two finite-dimensional simulation lemmas

**Three labels with unit trace.** Any three positive qutrit effects of trace one summing to $I$ are mixtures of labelled bases. If every rank is at least two, the spaces of supported traceless Hermitian perturbations have total dimension at least nine and their sum maps into dimension eight. A nonzero kernel element contradicts extremality. Otherwise a rank-one effect is already a projector. The other two effects sum to the identity on its orthogonal plane and commute. Their two eigenvalues there are complementary, and mixing the two assignments of that plane basis gives the desired effects. This is the qutrit trace-one lemma. [Oszmaniec et al.](https://arxiv.org/abs/1609.06139)

**Near three large effects.** For a rank-one frame select three core effects $w_iP_i$. Write $d_i=1-w_i$, so $\sum_{i\in C}d_i=\sum_{j\notin C}w_j=\delta$. At visibility $t<1$, a sufficient condition is
$$
                 \delta\le 2(1-t)/(2+t),\qquad \delta<1. \tag{3}
$$
For $\delta=0$ the frame is projective. Otherwise, use probability $w_j$ for each tail label $j$. In that branch give $j$ the trace-one effect $A_j=\Phi_t(P_j)$. Omit one core label $k$ with probability $d_k/\delta$, giving each of the remaining two labels $(I-A_j)/2$. The unit-trace lemma implements this branch. Subtract these contributions from each core target. The balance has trace $1-\delta$ for each core label and sums to $(1-\delta)I$. Its least eigenvalue is at least
$$
     (1-t)(1-d_i)/3-(\delta-d_i)(2+t)/6\ \ge\ 0,
$$
by (3). Division by $1-\delta$ gives a second use of the same lemma. In particular (3) works on any number of labels.

## 5. Exact cover of all four-ray frames

Write the frame as a $3\times4$ row isometry, padding zeros if necessary. Its Gram matrix is the projection perpendicular to one unit null vector. Column phases and permutations allow that vector to be $(-z_1,-z_2,-z_3,z_4)$ with $z_4\ge z_1\ge z_2\ge z_3\ge0$. Put $x_i=z_i/(1+z_4)$, $s=1+x^Tx$. Then $z_{1:3}=2x/s, z_4=(1-x^Tx)/s$. The frame
$$
        V(x)=[I-2xx^T/s\mid 2x/s]
$$
has this null vector and orthonormal rows. Two such isometries with the same Gram are left-unitarily equivalent. Every required $x$ belongs to the tetrahedron $0\le x_3\le x_2\le x_1\le 1/2$ and satisfies $x^Tx+2x_1\le1$. These formulas also describe vanishing entries of the null vector. Thus the chart covers complex input frames.

At $t=5/6$, write the target in homogeneous coordinates as the mass $s^2$ and the four effects $s^2\Phi_t(V_j V_j^T)$. All components have degree at most four. Over each tetrahedron with vertices $v_1,\ldots,v_4$, polarize the quadratic numerator columns and the scalar denominator using
$$
 s(x,y)=1+x^T y,\quad
 b_j(x,y)=s(x,y)e_j-x_j y-y_j x,\quad b_4(x,y)=x+y
$$
for $j\le3$ in the middle expression. For each quadruple of vertices, average over its three pairings. Each pairing contributes the product of the two scalar denominators and, at each label, $\Phi_t((uv^T+vu^T)/2)$ for its two vector numerators. This is symmetric and affine in each of the four arguments; taking all arguments equal gives exactly the homogeneous target. Thus for barycentric coordinates $\lambda$ its value at $x$ is the weighted sum over four independently chosen vertices with law $\lambda$. Checking the 35 possible unordered quadruples certifies a whole tetrahedron.

The cone used in the test consists of nonnegative combinations of labelled real rational PVMs in these mass-and-effect coordinates. The first coordinate is one for a generator. Exact equality of the first three effects and total mass forces the fourth by completeness. A nonnegative conic representation of every control therefore proves membership at every point after dividing by $s^2>0$. The generator library uses rational rotations from integer quaternions, all 24 assignments to distinct labels, and four constant assignments. Each rotation is checked for exact orthogonality before use. A floating-point linear program proposes a support of at most 19 columns. The checker solves on selected rows over the rationals, checks all coefficient signs and multiplies back on **all 19 coordinates exactly**. Solver infeasibility and a failed reconstruction only request another library or subdivision.

Longest-edge bisection covers both closed children. A tetrahedron can also be discarded when the minimum-coordinate bound implies $x^Tx+2x_1>1$, or certified by (3) since the fourth weight is $4x^Tx/s^2\le4x^Tx$. The completed run gave the following counts.

| Tetrahedra visited | Bisections | Outside chart | Certified by (3) | Certified by conic membership | Maximum depth | Distinct successful controls |
|---:|---:|---:|---:|---:|---:|---:|
| 93 | 46 | 10 | 3 | 34 | 10 | 707 |

The 47 leaves exhaust the tree. The three PVM libraries used had 940, 3,484 and 9,724 labelled columns. The earlier $4/5$ target closed with the first library alone. A $5/6$ attempt with just the smaller libraries reached its depth limit; enlarging the generator set closed it. Neither bound claims sharpness for four effects.

**Corollary for arbitrary ranks and at most three labels.** In an extremal POVM two positive effects cannot have intersecting ranges: one can add and subtract a small multiple of the projector onto an intersection vector. Thus at most one effect has rank two or larger. A rank-three effect at an extreme point is the sole nonzero effect. All other extreme points with at most three labels have total rank at most four. Spectrally refine them, apply the four-ray bound, coarse-grain, and mix. This argument does not give the same corollary for four arbitrary-rank labels.

## 6. Four large effects in the general problem

Suppose a set of at most four core rays carries all but $\delta\le 1/384$ of the total trace. Then $v^*(E)\ge4/5$. Here is a uniform error estimate including arbitrarily small *individual* core weights.

Set $t=4/5, s=5/6, C=\sum_{i\in\mathrm{core}}E_i\succeq(1-\delta)I$. Whiten the core by $F_i=C^{-1/2}E_i C^{-1/2}$, let $f_i=\operatorname{tr}F_i$, $p_i=f_i/3$, and drop zero core labels. The $F_i$ are a normalized rank-one frame. Section 5 simulates $\Phi_s(F)$. The binary perturbation construction in Section 1 shows that any normalized perturbation of $\Phi_t(F)$ of operator norm at most $(1-t/s)f_i/6=f_i/150$ at each label is simulable.

Use branch probability $w_j$ for each tail effect. Measure the binary effect $\Phi_t(P_j)$ for label $j$, distributing the other outcome according to $p_i$. The remaining unnormalized core effects are $\Phi_t(E_i)-p_i B$ with $B=\sum_{j\in\mathrm{tail}}w_j(I-\Phi_t(P_j))$ and $0\preceq B\preceq\delta I$. Divide them by $1-\delta$ to get $M_i$ summing to $I$. In operator norm,
$$
 \|M_i-\Phi_t(F_i)\|
  \le f_i\frac{\delta/(1-\delta)+4\delta/3}{1-\delta}
  < f_i/150 .
$$
Indeed $\|C^{-1/2}-I\|\le(1-\delta)^{-1/2}-1$, so expanding the two factors gives $\|F_i-E_i\|\le[\delta/(1-\delta)]\|E_i\|\le[\delta/(1-\delta)] f_i$. The other two terms are bounded by $\delta f_i$ and $\delta f_i/3$; $\Phi_t$ contracts the Hermitian operator norm. The final rational inequality holds at $\delta=1/384$ and the bound is increasing. This completes the simulation. To check the strict comparison $4/5>h$, use $y=6h-1=4\cos(\pi/9)>2$, the unique root above two of $y^3-12y-8=0$. The polynomial is positive at $y=6(4/5)-1$.

## 7. Global chart and outstanding cells

Pad to nine columns, choose a triple of maximal absolute determinant, and put it first. A left unitary makes its block $A$ positive definite. Write the resulting frame $[A\mid B]$. With $X=(I+A)^{-1}B$ and $K=XX^*$, the identities $BB^*=I-A^2$ and $K=(I-A)(I+A)^{-1}$ give
$$
       V(X)=[(I+K)^{-1}(I-K)\mid 2(I+K)^{-1}X],\qquad K<I .
$$
Row and remaining column phases act as $X\mapsto D_1 X D_2$, using the corresponding rephasing of the core columns to keep $A$ positive. The first row and first column can both be made real, also when some entries vanish (these phase constraints form a tree with possibly missing edges). This leaves 28 real coordinates in $[-1,1]$. Relabelling is used to select the triple; residual copies in the chart cause no lost points.

Cramer's rule gives $|(A^{-1}B)_{ij}|\le1$. For $Z=A^{-1}B=2(I-K)^{-1}X$, the squared norm of each row of $Z$ is at most six and that of each column is at most three. With $f(u)=4u/(1-u)^2$, one has $ZZ^*=f(XX^*)$, $Z^*Z=f(X^*X)$. Scalar Jensen applied to the spectral measure of a coordinate gives $f(\sum_j|X_{ij}|^2)\le6$ and $f(\sum_i|X_{ij}|^2)\le3$. In particular each squared column norm is at most $1/3$.

The partial interval search processes the six extra columns. It rejects boxes whose coordinate lower bounds violate one of these inequalities. If at most one extra column can have a real or imaginary component exceeding $1/256$ in magnitude, put that column in the core with the first three. The tail trace is at most four times the sum of squared coordinate upper bounds in the remaining columns, since $\|(I+K)^{-1}\|\le1$. The checker verifies that this is at most $1/384$ on every accepted box. When two columns have left the central interval, this traversal records an unresolved cell unless the chart bounds already exclude it. Shared subdivision endpoints are harmless. Integer interval volumes independently check that the leaf volumes sum to the root volume.

| Chart-excluded boxes | Boxes certified at $4/5$ | Box certified at $h$ by local analysis | Unresolved boxes |
|---:|---:|---:|---:|
| 3,116 | 113 | 1 | **4,795** |

Before applying the local result there were 4,740 unresolved boxes. Section 8 removes one Hesse cell from the interior of one of these, leaving 56 surrounding rectangles in its place. The increase in cell count is solely a subdivision. Exact integer volume checks include this subtraction. The Hesse cell has positive 28-dimensional volume, albeit extremely small. Running the general checker with the option "--frontier" also prints the exact endpoints of every unresolved box as a JSON line, in units of $2^{-480}$.

The open step is to prove (2) at $h$ on all contact tuples or to certify the remaining general-frame regions. A next calculation is the five-ray stratum, which has eight generic real parameters after the same phase reduction. A strict margin there would allow the whitening estimate of Section 6 to remove neighborhoods of five-ray faces.

## 8. Turning the qualitative Hesse neighborhood into a certified box

Use the local chart and simulation of CODEX_ROUND.md, whose quadratic estimate was independently reviewed. Here $x$ denotes its **36 real ray coordinates**, not the three coordinates of Section 5. Write $N^Tx=0$ for the transverse slice. We derive a uniform remainder bound, with deliberately conservative constants.

**Linear data.** The 72-output map, right inverse and quadratic metric of the local proof are
$$
 F(x,y)=S(Ry)-T(x,h+\eta(Ry)),\qquad
 R=D^{-1}L^TM^{-1},\qquad M=LD^{-1}L^T .
$$
In $S(Ry)$ only the weight and basis coordinates of $Ry$ are used. The base satisfies $F(0,0)=0$, $D_yF(0,0)=I_{72}$. At 320-bit precision the new checker tests by interval LDL that $H_t>2^{-10}I$ on the representative triangle and that $M>2^{-20}I$. All triangles are Clifford translates and their six basis-generator coordinates transform orthogonally, so the lower bound holds for each $H_t$. The metric $D$ has triangle blocks $H_t/72$, scalar weight penalties $1/72000$, and visibility penalty one. Thus $D>2^{-18}I$. From $R^TDR=M^{-1}$ one obtains $\|R\|_{2\to2}<2^{19}$ and $\|R\|_{\infty\to\infty}<2^{23}$, including complexified arguments.

**Complex neighborhood.** Put $\rho=2^{-32}$. On the complex polydisc $\|x\|_\infty,\|y\|_\infty\le\rho$ the real-analytic formulas extend holomorphically, with $\|F\|_\infty<32$. To see this, extend the ray projector numerator $(f+u)(f+u)^*$ by retaining the conjugated frame coefficients in the second factor and extending its four real coordinate variables complex-linearly. The denominator becomes $1+\sum_{\ell=1}^4 x_\ell^2$. Each perturbation factor has Euclidean norm at most $4\rho$, including in the translated frames. Each projector consequently differs from its base by at most $(8\rho+20\rho^2)/(1-4\rho^2)<20\rho$ in Frobenius norm. The linear map taking nine weights to the sum of their projectors has base least singular value $\sqrt{3/4}$ in complex Hilbert–Schmidt norm, by the SIC Gram matrix. Its perturbation has operator norm at most $60\rho$, so its inverse has norm below two. The analytic weights solving for $I$ have absolute value below $2\sqrt3<4$ each.

Each coordinate of $Ry$ has modulus at most $2^{-9}$. The six matrix generators of a basis perturbation have individual operator norm one, so both exponentials $\exp(\pm A_t)$ have norm less than two. The complexified conjugation of a column projector is $\exp(A_t)e_j\exp(-A_t)$ in its base frame. Each complex branch weight factor $1+r_t-\overline r$ has modulus below two, where $\overline r$ is the **arithmetic mean** of the 72 weight coordinates. This bounds each component matrix of $S$ by eight. Each matrix of $T$ has norm below 20 using the weight bounds, projector norm below two and $|h+\eta|,|1-h-\eta|<2$. Forming the diagonal, symmetric and antisymmetric coordinate functionals used in the local stack preserves these bounds. This proves the stated bound on $F$.

**Uniform implicit solution and cubic remainder.** For a real unit direction $\xi$ on the slice put $G(t,y)=y-F(t\xi,y)$. On $|t|,\|y\|_\infty\le\rho$ its components have modulus below 64. On the concentric quarter-polydisc every first partial has modulus at most $128/\rho$ and every second partial at most $512/\rho^2$ by Cauchy's formula on radii $\rho/2$. Put $b=2^{-100}$, $a=2^{-150}$. On $|t|\le a,\|y\|_\infty\le b$, use $D_yG(0,0)=0$ and integrate its second derivatives along the segment from zero. The resulting operator norm is at most $72\cdot73 b\,512/\rho^2<1/2$. Also $\|G(t,0)\|_\infty\le128a/\rho<b/2$. The fixed-point iteration from zero therefore converges uniformly to a holomorphic solution $y(t)$ of $F(t\xi,y)=0$, with norm at most $b$. It is real for real $t$. The simulation weights are positive there and $h+\eta$ lies in $[0,1]$, because $|\eta|\le2^{23}b$.

The analytic scalar $\eta(t)$ has modulus below one on $|t|<a$. The local certificate gives zero constant and linear term and quadratic coefficient at least $1/10$ on every unit slice direction. This applies to this fixed point by local uniqueness. For $|t|\le a/2$, its Taylor series from degree three onward has modulus at most $2|t|^3/a^3$. Thus at $\|x\|_2=|t|\le2^{-460}$ on the slice the constructed visibility is at least $h+\|x\|_2^2/20$.

**Getting onto the slice without an unknown radius.** Suppose that with some labelling and unitary the starting chart coordinates have norm at most $2^{-461}$. Minimize $\sum_p-\log|\langle f_p,U\psi_p\rangle|^2$ over the compact unitary group, using the continuous product of squared overlaps to find the maximizer. The starting product is positive. At the minimizer, write the rays in the local chart as $f_p+u_p$ up to a nonzero scalar, in the physical translated frames. The directional derivative under $\exp(tA)$ is $2\sum_p\operatorname{Re}\langle Af_p,u_p\rangle$ for skew-Hermitian $A$. Hence the minimizing coordinates obey $N^Tx=0$ exactly. Their cost $\sum_p\log(1+\|u_p\|^2)$ is at most $2^{-922}$, the starting squared norm. Their new squared norm is bounded by $\exp(2^{-922})-1\le2\cdot2^{-922}<2^{-920}$, since the product of $1+\|u_p\|^2$ dominates one plus their sum. This gives the explicit cap in the original ray chart.

**One global-chart cell.** In the Hesse row isometry take the noncollinear core $(I,Z,X)$, whose determinant is maximal since all noncollinear triples have the same Gram spectrum and all other triples are singular. Let $C$ consist of these three weighted columns, let $V_r$ be the six remaining columns, and put $A=(C^*C)^{1/2}$. In the chart of Section 7 the Hesse point is $X_H=(I+A)^{-1}AC^{-1}V_r$, followed by the row and column phase fixing used there. The checker computes $A$ by spectral interpolation at the three positive singular values $\sqrt{2/3}\,|\cos(k\pi/18)|$, $k=1,7,13$, and encloses each phase divisor away from zero. At 1,024 bits it returns integers $m_i$ satisfying $|2^{480}(X_H)_i-m_i|<1$ in the 28 real coordinates.

Take the closed box $|2^{480}X_i-m_i|\le1$. Its distance from $X_H$ is at most $2\sqrt{28}\,2^{-480}$ in Frobenius norm. The construction $X\mapsto V(X)$ is 2-Lipschitz in operator norm: it is the top block row of the Cayley transform of the skew-Hermitian matrix with upper-right block $X$ and lower-left block $-X^*$. The resolvent identity and $\|(I-K_0)^{-1}\|\le1$ for skew-Hermitian $K_0$ give this bound. Each frame column therefore differs from its Hesse value by at most $d=4\sqrt{28}\,2^{-480}$. Its ray coordinate norm is at most $d/(1/\sqrt3-d)\le2d$, since its Hesse column has length $1/\sqrt3$. The total ray coordinate norm is at most $6d<2^{-461}$. The cell is covered by the explicit local theorem, including all of its boundary. This proof and the rational four-effect cover have different roles in the global traversal.

## Reproduction and review scope

Run in this directory, with the project Python and without Python optimization (the checkers use assertions).

```sh
P='python3'
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 timeout 5m "$P" -B codex_round3_four.py
timeout 120s "$P" -B codex_round3_protocol.py
timeout 120s "$P" -B codex_round3_general.py  # also checks the local constants and cell
```

SciPy 1.18.1 supplies LP support proposals; python-flint 0.9.0 verifies the rational identities. The checks ran locally, without priority adjustment. The requested independent Astra attack could not start its local app-server under the filesystem sandbox. There is no independent referee verdict on round 3. [SciPy v1.18.1 source documentation](https://github.com/scipy/scipy/blob/v1.18.1/doc/source/tutorial/optimize.rst) · [python-flint 0.9.0 rational matrices](https://python-flint.readthedocs.io/en/latest/fmpq_mat.html)
