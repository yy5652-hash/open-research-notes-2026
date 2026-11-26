PARTIAL RESULT
Every five-ray qutrit measurement with weights (p,p,p,q,q), 0.44 ≤ p ≤ 0.46 and q=3(1−p)/2, passes at 4/5 for every complex orientation. Allowing all five weights to vary independently by at most 1/10000, with total trace three, still gives 0.7932.
General five- and six-effect measurements at the Hesse value and the global equality remain open. The unrestricted bracket is 0.7008 ≤ v₃ ≤ (1+4 cos(π/9))/6.

# Round 10 · 26 November 2026

Let h=(1+4 cos(π/9))/6, and Φ_t(X)=tX+(1−t)tr(X)I/3. All five inputs in the profile theorem have rank one. A ray's weight is its trace. Round 8 used single-ray deletion and round 9 certified particular three-plus-two bases and the two endpoint overlaps. Here we keep the two output pairs free simultaneously. A curvature estimate for a matrix-valued interpolant turns finitely many exact cone tests into a continuum result. The two continuous phases require no derivative estimate.

## Normal form covering all orientations

Put p=9/20, q=33/40, L=3p−1=7/20. In the eigenbasis of the heavy sum the three light columns are AU with A=diag(a,b,1), U unitary, and the two heavy columns come from diag(√(1−a²),√(1−b²)) times a two-dimensional unitary on the first two axes. This follows from polar completion, also when a=0. Order 0≤a≤b, so a²+b²=L. The equal heavy traces force their whitened pair onto the Bloch equator when a≠b. At a=b the heavy sum is scalar on its plane, and one can choose its eigenbasis to put the heavy pair on the equator too. Thus the heavy effects are H±G(ψ), where H=diag(1−a²,1−b²,0)/2, and the only nonzero upper entry of G is exp(iψ)√((1−a²)(1−b²))/2 in position 12. Diagonal rephasing changes only ψ in this representation.

Use these rephasings to make the first column of U real and nonnegative. Write its entries as (r c,r s,z), c²+s²=1. Define D=a²c²+b²s², r²=(1−p)/(1−D), z²=(p−D)/(1−D). These expressions follow from normalization and the first light trace. Since D≤L<p, all denominators and radicands are positive. Take the nonnegative roots. An orthonormal completion before applying A uses (−s,c,0) and (−zc,−zs,r). Denote the three filtered columns by u,V,W respectively. The singleton is S=uuᵀ and put K=(VVᵀ+WWᵀ)/2=(I−S−2H)/2.

Write d=‖W‖²−‖V‖², e=2VᵀW, n=√(d²+e²). Here d≥r²−L≥1−p−L=1/5. The other lights are exactly
$$
 K\pm( B\cos\phi+i C\sin\phi),\qquad
 B=\frac{d(VW^T+WV^T)+e(VV^T-WW^T)}{2n},\qquad C=(VW^T-WV^T)/2 .
$$
Indeed their columns are [V W] times a binary orthonormal basis. The difference of the two whitened projectors is a unit traceless Bloch operator. Equal traces impose e times its x-coordinate minus d times its z-coordinate equal to zero. The displayed real direction and the imaginary Pauli direction give the unit circle in this plane; reversing the sign convention for the latter only reverses φ. This argument works even when [V W] is singular. There are two independent phases φ,ψ. No real-frame assumption enters the two remaining scalar variables.

For a real parameter t write c(t)=(1−t²)/(1+t²), s(t)=2t/(1+t²). Take (a,b)=√L(s(x),c(x)) and (c,s)=(c(y),s(y)). All physical (x,y) occur in [0,√2−1]×[0,1], inside the tested rational rectangle [0,5/12]×[0,1]. Its small extra strip merely exchanges the relative order of a and b and preserves the formulas.

## Finite-to-continuous certificate

At each rational scalar node enclose every real coefficient of S,K,B,C,H and the heavy transverse amplitude using dyadic outward arithmetic. The branch checker uses upper entries with imaginary part in units of √3. For each phase, use the twelve-gon obtained by conjugation and rotations through π/3 from 1+i√3·31/200. Its alternating edge distances from zero are 1 and 231√3/400≥1. The tuple is affine in each circle's two Cartesian coordinates and additive across circles, so the product of the two polygons encloses every pair of phases. Each independent sign flip exchanges the two labels in its pair, and simultaneous conjugation preserves simulability. This leaves 18 representative vertex pairs. These symmetries hold for the rationalized nodes as well.

We use the midpoints of the coefficient enclosures at the node. Set the final diagonal of S and H from traces p and q, respectively, set K=(I−S−2H)/2 exactly, and set B's final diagonal from tr B=0. C is skew and has zero diagonal. Each initial scalar interval has width at most 10⁻⁸, checked at every node. Thus the error before trace adjustment is at most 5·10⁻⁹ per entry. A corrected final diagonal has error at most 10⁻⁸. Each K entry has error at most 1.5·10⁻⁸. For physical unit phases the combined light-entry error is at most 3·10⁻⁸, including the imaginary part. Three times this bound divided by the smallest weight is below 10⁻⁶. The heavy bound is smaller. Thus every normalized operator-norm node error is at most 10⁻⁶. Exactly the original weights and completeness hold for every corrected node, including the phase polygon controls.

For an effect of weight w_i consider each scalar rectangle of side lengths Δx,Δy. Let M_j bound ‖∂²_j E_i‖/(2w_i), simultaneously for all labels and unit phases. The tensor product linear interpolant uses nonnegative weights summing to one. Its error in operator norm divided by w_i is at most
$$
 M_x\Delta x^2/4+M_y\Delta y^2/4.
$$
In one dimension this follows by the linear-interpolation error for the scalar quadratic form of a Hermitian matrix on each unit vector (or its Peano kernel). Applying the one-dimensional estimate twice and using the norm contraction of linear interpolation gives the formula with no mixed derivative. The extra node-rounding error adds at most 10⁻⁶.

The script propagates interval enclosures of (f,∂f,∂²f/2), separately in x and y, with 42 fractional bits and integers of unlimited size. Products use the Taylor coefficient convolution. The inverse follows by multiplying by f and matching coefficients; the square root follows by squaring and matching coefficients. Integer floor/ceiling division and integer square roots round outward. Any interval containing a denominator zero or failing strict positivity for a square root is subdivided. The largest sum of absolute values along a row bounds a Hermitian operator norm. In a light pair we sum entry bounds for K,B,C. In the heavy pair the sole off-diagonal phase has modulus one. This provides all the M_j used by the code.

Let F be the bilinear interpolation of corrected nodes at the same physical phases. Each Φ_s(F) has a projective simulation if every corresponding polygon control at visibility s does. Write ρ=1−t/s and choose a previously proved arbitrary-five visibility R. If ‖E_i−F_i‖/w_i≤ρR/(3t), the matrices
$$
 w_i I/3+(t/(R\rho))(E_i-F_i)
$$
are positive, sum to I and have traces w_i. Simulate this residual POVM at R and mix it with the interpolated simulator in proportions ρ and t/s. Each marginal is exactly Φ_t(E_i). This also works when the pre-noise rational controls are virtual. We use only their certified noisy versions. The initial mesh uses R=2/3, implied by the reviewed arbitrary-five lower bound 0.7405 in round 8.

## Referee corrections incorporated

- The round-9 orthogonal-pair theorem allowed **three rank-one survivors**. Its proof did not cover arbitrary-rank survivors. Our profile has five rank-one effects throughout.
- In every binary branch measure the common eigenbasis and route each eigenvector to the first output with probability equal to the eigenvalue of its normalized first effect. The alternate output receives the remaining probability. The three effects of a normalized triple have trace one, so the published qutrit lemma applies. The branch masses and proposed non-star matrices are dyadic; the four star residual matrices use the exact target denominators. Both operators of each affected pair are checked on reuse. The Hermitian determinant includes +2 Re(M₀₁M₁₂ conjugate(M₀₂)). [Oszmaniec et al., Lemma 8](https://arxiv.org/abs/1609.06139)
- The equatorial/diagonal inheritance tests in round 9 use the **physical** strata and the bands in CODEX_ROUND8.md, lines 52–58, as checked in REVIEW_of_CODEX_ROUND8.md. Singular Fourier columns are limits of interior points in that same stratum. The convex hull of labelled PVMs is compact. Polar completion covers singular filters directly in the present chart.
- The round-9 rotation probes returned 0.8622201427, 0.8678742771 and 0.8704819955 in the referee's separate implementation, with an accuracy warning on the last. The round-9 replay imports functions under test and is a selected reference cross-check. Uniform certification comes from the exact atlas runs. Priority is undetermined.
- The proposed uniform 0.8 on the enlarged round-9 Fourier square is **false**. At a=0,b²=1/2,z=1 the physical flagged SIC has threshold between 0.798452204471 and 0.798452204472. The different expanded-plane failure at vertex 2671 was a virtual control. Neither failed extrapolation is an assumption here.

## Literature and diagnostics

On 26 November 2026 I rechecked the original Eq. (9), the published hierarchy paper, and the authors' general simulation repository. Public searches used “qutrit five outcome projective measurement simulability Hesse conjecture”, “equal traces heavy pair Hesse”, and variants with tight frames, uniform critical visibility, arXiv, Zenodo, GitHub/openai/math, Preprints.org, OpenReview, hexagonmath.org, ResearchGate and Scholar/author terms. The primary sources give the conjecture, a decision criterion for individual qutrit measurements and a certification hierarchy. I found no matching all-orientations theorem at the stated trace profile or proof of the unrestricted conjecture in the sources inspected. A final search adding “prescribed trace”, “four fifths”, “0.45” and “0.825” also returned the dimension-independent simulation theorem of Kotowski and Oszmaniec. I found no matching weight-segment or trace-neighborhood bound. These short indexed searches do not establish priority. [Kotowski and Oszmaniec](https://arxiv.org/abs/2501.09339) [Cobucci et al.](https://journals.aps.org/prl/abstract/10.1103/slt1-gfv6) · [Brinster et al.](https://journals.aps.org/prxquantum/abstract/10.1103/nsjr-vnmg) · [Authors' repository](https://github.com/GabrieleCobucci/POVM_simulation)

Before the atlas, an independent frame construction diagonalized the compressed two-column Gram and sampled 20 physical inputs with NumPy seed 101023. Completeness and all five weights agreed within 10⁻¹². The five-label floating SDP estimates ranged from 0.8512643897 to 0.9003759529. This search found no counterexample. It supplies no bound on the continuous family. The exact checker reuses the reviewed round-9 cone recovery (CVXPY 1.9.3, CLARABEL); the numerical solver only proposes matrices. Context7 returned its monthly quota error, so I checked the official constraint guide. [CVXPY constraints](https://www.cvxpy.org/tutorial/constraints/index.html)

## Moving all five traces independently

There is a uniform way to carry a threshold from an entire fixed-weight family to neighboring weight vectors. This step avoids choosing a nearest frame or aligning a nearly degenerate heavy eigenspace. It also applies to unequal heavy traces. The projection diagonal and tight-frame scaling are established topics. The following explicit constants are derived here for the simulability application. [Kwok, Lau, Lee and Ramachandran](https://arxiv.org/abs/1904.03213)

Write X for a 3-by-5 matrix of frame columns with XX* = I, P₀=X*X, and w=diag(P₀). Below P₀ varies along the flow. Use the graph with edge weights |(P₀)ᵢⱼ|² and Laplacian L₀. For every nonempty proper subset J, the total crossing weight is tr(A−A²), with A the J principal submatrix of P₀; this follows by expanding P₀²=P₀ on that block. Its eigenvalues lie in [0,1]. If the fractional part of the sum of the traces in J is b, then tr(A−A²)≥b(1−b). Indeed, at prescribed sum the largest sum of squared eigenvalues is attained with at most one fractional eigenvalue, by moving mass between two fractional coordinates to an endpoint.

Along a line between a nominal vector (p,p,p,q,q), p∈[11/25,23/50], q=3(1−p)/2, and a vector of the same total trace differing by at most δ=1/10000 in each coordinate, every cut has distance at least 3/40 from an integer in its trace sum. It suffices to check subsets of size one or two, since the total is three. The nominal subset sums have distance at least 2/25, attained at two lights at the upper endpoint. Such sums change by at most 2δ. Hence every cut has weight at least c=(3/40)(37/40).

For a zero-mean real vector z, sort its coordinates and put gₖ=zₖ₊₁−zₖ. Summing the nonnegative cross terms in squared gaps gives zᵀL₀z≥c Σgₖ², since each consecutive threshold cut carries weight ≥c. Also
$$
 \|z\|_2^2=\tfrac15\sum_{i<j}(z_j-z_i)^2
 \le \sum_{k=1}^4\tfrac{k(5-k)}2g_k^2\le3\sum_k g_k^2 .
$$
The first inequality follows by applying Cauchy–Schwarz on the j−i consecutive gaps and summing. Thus the smallest eigenvalue on the zero-mean subspace is at least c/3≥(3/20)².

Start from the actual frame and move to the nominal traces with constant prescribed velocity v. At each X solve 2L₀d=v with Σdᵢ=0. For D=diag(d) set X′=XD(I−P₀). The derivative of XX* vanishes on the Parseval manifold, and diag((X*X)′)=2L₀d=v. The squared Frobenius speed is tr(P₀D(I−P₀)D)=dᵀL₀d≤‖v‖₂²/(4λ₂). The inverse on the zero-mean subspace is smooth wherever λ₂>0. The prescribed trace line stays in the stated cut bound, so compactness of the Parseval manifold and ordinary ODE continuation give the full unit-time trajectory. The endpoint F is an exact nominal frame and ‖X(1)−X(0)‖_F≤(10/3)‖v‖₂. For each label, both endpoint columns have norm ≤1. Expanding their outer-product difference gives ‖Eᵢ−Fᵢ‖≤(20/3)‖v‖₂≤15δ, using √5<9/4. For a light label both column norms are at most 7/10 because 23/50+δ<(7/10)². Its effect error is therefore at most (21/2)δ.

The upgraded segment certificate below supplies s₀=4/5 on every nominal profile. Use the nominal simulation with mass t/s₀, t=1983/2500. With fᵢ=tr Fᵢ, Dᵢ=Eᵢ−Fᵢ and ρ=1−t/s₀, the exact inverse-depolarized residual before normalization is
$$
 \rho f_i I/3+(t/R)D_i+(1-t/R)\operatorname{tr}(D_i)I/3,
 \qquad R=1481/2000 .
$$
It sums to ρI. For a light label subtract (t/R)(21/2)δ+(t/R−1)δ/3 from ρ(11/25)/3. For a heavy label subtract (t/R)15δ+(t/R−1)δ/3 from ρ(81/100)/3. The two positive rational slacks are 4427/37025000 and 609469/888600000. The reviewed arbitrary-five bound at R completes the simulation. The script checks this inequality, all subset-sum intervals, and the exact tangent, energy and 30 cut identities on a rational five-column Parseval example. The general proof is the argument above.

## Three-dimensional certificate and replay

The two-dimensional run at p=9/20 accepted 528 rectangles, 586 distinct scalar nodes and 10,548 phase-pair controls at s=33/40. The scalar-to-physical interpolation certifies t=1983/2500. It includes every heavy overlap from 0 to 7/33 with every compatible complex orientation.

For the trace segment add p as the third coordinate. Then a²+b²=3p−1 and q=3(1−p)/2. The same chart works on [11/25,23/50] because 3p−1<p and d≥2−4p>0 throughout. The third interpolation term is MₚΔp²/4. Trace interpolation is exact since both p and q are affine in the new coordinate. For each node the denominator in the norm error uses its actual effect weight. For a cell use its smallest p or q as appropriate. The integer interval checker first splits each candidate box in half along all three axes solely to bound the pure second derivatives, keeping the original interpolation vertices. Here R=1481/2000 is the **arbitrary-rank five-label** result from CODEX_ROUND8.md and REVIEW_of_CODEX_ROUND8.md, as required by the residual.

The segment run closed all 1,120 leaves of a 2,239-node subdivision tree. It certified 1,905 distinct scalar vertices and 34,290 phase-pair controls at s=33/40, with 34,230 solver proposals and the rest accepted by exact reuse. Elapsed time was 640.7 seconds. This first interpolation gives 159/200 = 0.795 for every orientation throughout the segment.

For example take p=9/20, x=1/5, y=1/2 and phases (3+4i)/5 and (5+12i)/13. The heavy overlap is strictly interior, the three light columns span three dimensions, and the first whitened light column has first-to-second squared-modulus ratio 9/16. This is a complex example away from the Fourier and endpoint loci.

A second error estimate uses the same rational node certificates. In a light off-diagonal entry the real-pair direction and the imaginary-pair direction differ by a factor of i. Hence their combined derivative at any physical phase has magnitude at most the greater of the two bounds. Add the center contribution. Apply the one-dimensional interpolation kernel entrywise, and add the three nonnegative error matrices weighted by Δ²/4. For any Hermitian error with entrywise absolute values bounded by a symmetric nonnegative matrix N, the operator norm is at most the spectral radius of N, by the quadratic form on the entrywise absolute value of a unit vector. Every positive vector v gives the upper bound maxᵢ(Nv)ᵢ/vᵢ. The implementation tries four exact vectors, starting from the all-ones vector and iterating N plus a positive diagonal shift. The zero matrix is handled directly. The earlier 10⁻⁶ rounding allowance is added after dividing the spectral bound by the effect weight. A tighter target may reuse all certified original nodes, and requires separate cone checks for any newly introduced nodes.

On the unchanged mesh the sharper error estimate alone gave 79771/100000 after downward rounding. For t=4/5 exactly 26 of the 1,120 leaves needed refinement. Bisection replaced them by 52 certified children. Of their scalar vertices, 33 were new and all 594 additional rational phase-pair controls passed at s=33/40. The complete upgraded proof uses 1,146 final leaves and 34,884 tested controls across the two runs. The audit and additional solves took 38.7 seconds. This establishes 4/5 throughout the entire segment, including the referee profile, and proves the 1/10000 trace neighborhood above at 1983/2500. Either result permits arbitrary relabelling. The flagged SIC has weights (1/2,1/2,1/2,1/2,1) and lies outside this segment.

The selected reference check independently diagonalizes the two-column metric using a real rotation and computes the matrices at 85 decimal digits. All 1,620 comparisons of values, first derivatives and half second derivatives passed at five points, including singular-filter and angular endpoints. Its centered differences are diagnostics. The continuum proof uses outward dyadic Taylor arithmetic and rational PSD checks.

From this directory use the project interpreter, one numerical thread, assertions enabled and the following commands. The first two numerical packages are CVXPY 1.9.3 and CLARABEL 0.11.1; the separate sampling script uses NumPy 2.5.5. The local read-only Astra review client failed to initialize its in-process app server with “Operation not permitted”. There is no independent round-10 referee verdict or Lean verification.

~~~sh
p='python3'
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
timeout 100 "$p" -Bu codex_round10_probe.py
timeout 30 "$p" -Bu codex_round10_check.py
timeout 30 "$p" -Bu codex_round10_transport.py
timeout 600 "$p" -Bu codex_round10_profile.py
timeout 1100 "$p" -Bu codex_round10_segment.py
timeout 480 "$p" -Bu codex_round10_segment.py --mesh --audit --upgrade 4/5
~~~

The last command consumes the preceding segment theorem logically. It reconstructs exactly the same mesh, reuses its already certified vertices, and tests only the additional ones. The fixed-p run is a separate route to the original referee profile and is unnecessary for the segment proof. The unrestricted bracket remains 438/625 ≤ v₃ ≤ h. A next target is to allow the two pair splits to move off their equal-trace Bloch equators over a substantial range, especially when the heavy-sum eigenvalues nearly coincide.
