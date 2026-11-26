# Independent referee report on round 3

**Overall verdict — VALID WITH FIXES.** The explicit infinite-dimensional theorem $\|W_\rho\|_1\le M(\rho)^2/(8\pi)$ for pure and mixed states is valid. In the chosen displaced photon basis, $\sum_{j\ge1}32^j\rho_{jj}\le4\cdot10^{-6}\rho_{00}$ suffices, with equality exactly for coherent states in this class. All four positive-degree leading charts, the stated constant-leading pieces, and the quartic truncated-coherent curve away from vacuum pass. The manuscript's single mixed-state test permits arbitrary coherences and implies strictness for $\rho_{00}\le1024/4153$. Further closed trees in this review improve that sufficient bound to $\rho_{00}\le2048/4697$. Both the full five-level case and the unrestricted conjecture remain open. A separate check below shows that the same local radius works with the weaker weight $20^j$. The manuscript also overlooks an explicit joint amplitude–separation condition already implied by its weighted theorem.

**Reproducibility correction, now incorporated — VALID.** The initial manuscript attributed 347 bridge intervals to the supplied verifier. Two unmodified replays returned **342** each, comprising 100 grid, 238 analytic type 4, four type 2, and zero type 3. The revised manuscript distinguishes the historical 347 from the reproducible final 342. I verified the latter tree and its sign conclusion. The older run's separate tally is historical testimony.

I reviewed `CODEX_ROUND3.md` against `STATEMENT.md`, `PROOF.md`, `STATUS.md`, rounds 1–2, and the Python/C++ called by the certificates. The author revised the manuscript during this review. The reference text for the line map below is SHA-256 `50ae0454b9fee6455c95fdf4820176a66218c4f27260c0c5752942330e997e58`. In that text the literature and conventions are lines 5–17, the radial chart 19–33, the grid and mixed criteria 35–96, the vacuum tests 98–106, the weighted theorem 108–149, coherent superpositions 151–163, and stability and first contact 165–185. `PROOF.md` proves the two-level result. The later entries in `STATUS.md` and round 2 record the full four-level theorem. That theorem is used for the compact-neighborhood and odd-parity corollaries. Neither earlier cutoff supplies the missing five-level charts. The first two referee reports are preserved at the end of this file.

## Five-level claims

**Bargmann normalization and signed mass — VALID.** With $z=\sqrt2(x-ip)$, the vacuum Wigner density gives independent $N(0,1)$ components. Taking the square root of the Husimi Gaussian gives the same law in the Bargmann argument. The dyad generator $e^{uz+v\bar z-uv}$ gives the alternating derivative squares. Angular integration leaves $j!\sum_k(-1)^k{j\choose k}2^{j-k}=j!$. Thus the normalized gap is $(G^2-n-2K)/n$, including the cross term and disk in Step 1 of `PROOF.md`.

**Haar screen, coherent truncations and the $1/8$ coefficient — VALID.** The seeded probe reproduced $0.888191009931343$ and $0.9999999867130229$ at $b=0.2$. These are quadrature outputs. For the asymptotic, the first missing exponential term has order five. In the square root its coefficient changes by $-1/(2\cdot5!)$. Parseval on a fixed zero-free disk in $bz$ gives the coefficient $(2^4-1)/5!=1/8$. Both the Gaussian complement and the odd-derivative negativity bound there are exponentially small in $1/|b|^2$. This coefficient was already implicit in the all-degree formula in round 2.

**Quartic-leading chart, including all relative phases — VALID.** In `round3_radial.py`, the Hardy factorization gives $|c_j|^2/(j+1)\le\sum_{i=0}^j|g_i h_{j-i}|^2$. Summing proves the angular minorant. The symmetric Hankel test also works on the absolute coefficients of the factors. Its positive comparison vector certifies the norm by the Schur test. Reversal, radial averaging and supporting planes preserve the lower-bound direction. The code uses nonnegative witnesses before squaring.

**Quartic Wigner majorant, interpolation and chart population threshold — VALID.** Sign-fixed shells integrate the diagonal with its sign. Other shells use $2|F|\le w+F^2/w$. Equal phase characters have the same coefficient product on every shell, so summation before taking the absolute value is legitimate. The diagonal terms keep their signs. The exterior integrates all derivative squares. In the box bound, convex second derivatives can lower a polynomial below its vertex interpolant by at most $h_i^2\sup(q_{ii})_+/8$. Replaying closed children covered the full modulus cube. A level-4 probability of $24/25$ suffices on levels 0–4 because the remaining total is at most $1/25$.

**Angular reconstruction, support planes and vertex transfer — VALID.** With $m=N-5$, discrete orthogonality selects only the intended Fourier mode since $m+4<N$. The positive kernel has constant coefficient one. The degree-eight radial Bernstein weights are positive and include their Gaussian masses. Convexity of the negative part gives an upper bound on $K$. The polar or Cartesian phase defines a single admissible linear lower bound throughout a box. Independent endpoint rounding of the parameter coordinates adds exactly $\sum V_j F_{z^j}$ in expectation. Moving this to the other side of the norm costs at most $\sum V_j\|F_{z^j}\|_1$.

**Machine bounds and optional chord — VALID WITH FIXES.** Dyadic endpoints have denominator $2^{24}$. Products, sums in the 25 real multipliers and their half ranges fit the binary64 significand. The scalar-roundoff sentence uses $\|p\|_\infty\le1$. At rectangular vertices this is true of the ten real coordinates. It is false of the five complex moduli: $p_2=1+i$ is a vertex value in the enclosing cubic chart. The correct bounds are $|p_j|\le\sqrt2$, each real multiplier at most four, and $n\le2\sum_{j=0}^4 j!=68$. The implementation uses real coordinates. On the finest grid, the packing bound gives $S<33000$, so even a crude bound on all ten variance terms is less than $7\cdot10^5$. At these magnitudes the final scalar roundoff is well below $10^{-6}$. There are at most $20\cdot9\cdot48=8640$ signed rows, so $(N+25)2^{-53}<10^{-12}$. Applying $\gamma_k=ku/(1-ku)$ to the 25 products and to the row reduction gives an error bounded by $4E+4\gamma_{N+25}(S+E)$ for the Wigner sum before its factor two. This fits inside the Arb packing test `round3_grid.py:22–37`. The $\ell$ slack is multiplied by $2t$, the exterior bounds $2K$, and the final margin is subtracted after the norm comparison. For a signed row on $[l,h]$, the maximum of $(-y)_++ty$ is at an endpoint. In the quadratic minorant, the vertex mean exceeds the point by the **signed diagonal coefficient** times the coordinate variance. Only its positive part must be paid. The row padding and extra $80\cdot10^{-6}$ cover the reductions in `chord_gap`. The 5,100 and 8,100 rational checks test these scalar operations. The whole-box proof also needs the packing bound and the traversal.

**Cubic- and quadratic-leading charts — VALID.** Global phase and optical rotation fix the chart coefficient and the phase of the reference coefficient. The residual rotation and conjugation place $p_1$ in a wedge of angle $\pi/j$ for $j=2,3$. The initial first quadrant contains it. Zeros and ties are included. Strict distance-from-disk pruning preserves every boundary point. Both stacks emptied with the counts below.

**Quartic truncated-coherent curve and the vacuum neighborhood — VALID for strictness.** With $E=A'-a_1A$, the stated recurrence successively bounds $e_1,\ldots,e_4$ by $(1,1/2,5/6,7/6)/2048$ if the first four curvature coefficients are all small. Since $e_4=-a_1a_4$, the forced truncated exponential coefficients contradict this. Rescaling and angular extraction give $H>s^5/4096$. The round-2 two-copy witness then gives $G^2-n>s^{10}/2^{27}$. The odd-derivative tail is smaller throughout $0<s\le1/32$ because $y^4e^{-y}$ decreases for $y\ge72$. The bridge uses exact rational parameter endpoints and outward $2^{-24}$ coefficient hulls. At $|b|\ge4$ the quartic coefficient is largest.

**Auxiliary curvature, Schur and square-root tests — VALID.** A successful reciprocal Schur recursion excludes roots in the indicated disk. Root clearance $u=33/8$ gives $16/u^2+96/u^6<1$. The missing radial moments of the truncated square-root series cost $e^{-y}\sum_{l=0}^{k-1} y^l/l!$ at degree $k$ after retaining the boundary circle mean outside. The code subtracts the loss using upper endpoints and uses Cartesian modulus floors for positive squares. Its alternative boxed $K$ calculation uses directed rounding in `round2_polar.cpp`.

**Mixed-state diagonal criteria — VALID.** For a single winning chart, the quadratic-form ensemble gives $|p_j|^2\ge\sum_{i\ne j}|p_i|^2$ per component. For the more general $\max(x_2,x_3,x_4)\ge\max(x_0,x_1)$, $x_i=\rho_{ii}/i!$, choose a winning high index $h$. Subtract each of the two Hermitian forms' mean diagonals. The numerical range of their complex sum contains zero by convexity. Compression to the orthogonal complement preserves zero trace, so induction gives a common basis with both diagonals zero. Every nonzero ensemble member then has some winning high coefficient, possibly different from $h$. The Wigner triangle inequality and the Minkowski argument in `PROOF.md` give mixed strictness.


A boundary test of the mixed criterion uses two unnormalized polynomial vectors $a=(1,0,3/5,i/5,1/6)$, $b=(0,1,4/5,1/4,i/6)$. Form the sum of their Fock projectors and normalize by its trace. Before that common normalization, $x_0=x_1=x_2=1$. The two displayed columns each have a low winner. Replacing them by $(a\pm ib)/\sqrt2$ preserves the density matrix and gives each column $|p_0|=|p_1|=|p_2|=1/\sqrt2$. Direct position-space integration of this mixed density, summing the signed Wigners before the absolute value and the Husimi probabilities before the square root, gave normalized gaps 0.89054672 and 0.89056202 on the two meshes described below.

**Second mixed criterion in the revised manuscript — VALID.** Set $x_j=\rho_{jj}/j!$. When $x_0\ge x_1$ and $\max(64x_3,1024x_4)\ge x_0$, choose a single $h=3$ or $4$ that satisfies the second comparison. Simultaneous diagonal equalization imposes both scalar inequalities on each subnormalized pure component. If a high coefficient is largest, a high chart applies. Otherwise $p_0$ can be taken largest. The second constraint then puts the component in the $p_4$ piece or the $p_3$ piece, including the shared boundary. If $p_0=0$, the first comparison forces $p_1=0$. This handles arbitrary coherences and excludes vacuum equality throughout this region.

**Alternative coordinates, parity sector and unfinished covers — VALID.** Fixing $p_1=1$ and $p_4\ge0$ leaves third-root rotations on $p_0$, hence a wedge of angle $\pi/3$. In the constant chart, fixing $p_4$ gives a $\pi/4$ wedge on $p_1$; fixing $p_3$ gives a $\pi/3$ wedge. The squared wedge pruning uses nonnegative coordinates and a strict inequality, so it discards no legal boundary. Part 2 of chart 0 fixes $p_1=p_3=0$, $p_2\ge0$ and $\Im p_4\ge0$. It certifies this constant-leading even slice. Combining the two high even charts with the old odd subspace $\{|1\rangle,|3\rangle\}$ covers five-level density matrices commuting with parity. Extending an unfinished low-leading stack to a theorem about all five levels would fail at the coverage step.

**Linear slab mixed criterion — VALID.** If $16|p_4|\ge\max(|p_0|,|p_1|)$, a low winning coefficient puts the vector in the corresponding linear slab or the already-certified constant piece; a high winner lies in a full high chart. For $\max(x_2,x_3,256x_4)\ge\max(x_0,x_1)$, choose whichever of the three left terms attains the maximum. The previous high-chart argument handles $x_2,x_3$. Choosing $256x_4$ gives two simultaneous quadratic comparisons after equalization and hence the pure condition above. The square factor $256$ and both weak inequalities are correct.

**Full linear chart, vacuum-free states and single mixed test — VALID.** For $p_1=1,\ |p_4|\le1/16$, fix $p_3\ge0$ on $|p_3|\ge1/8$. The residual half-turn and conjugation put $p_0$ in the first quadrant. On $|p_3|\le1/8$ fix $p_2\ge0$, then take $\Im p_0\ge0$. The eight dyadic slabs in each of these two gauges have adjoining closed endpoints. Together with the fifteen $|p_4|\ge1/16$ slabs, these cover all linear winners. Thus every state supported on levels 1–4 is strict, including mixed states. For the revised sufficient condition $\max(x_1,x_2,64x_3,1024x_4)\ge x_0$, equalize just the winning diagonal form. Each pure member has a positive-degree winner or satisfies one of the two completed constant-piece thresholds. In particular $1024x_4\ge x_0$ is exactly $\rho_{44}\ge(3/128)\rho_{00}$.

**Largest stated mixed region and residual chart — VALID.** The extra slab $31/32\le|p_1|/|p_0|\le1$ permits replacing $x_1$ by $(32/31)^2x_1$ in the single-form test. If the ensemble member's largest coefficient is constant, the linear comparison puts it in that slab or one of the already closed large-$p_3$ or large-$p_4$ pieces. For a pure state still outside the listed sets, all inequalities $|p_1|<31/32,\ |p_2|<1,\ |p_3|<1/8,\ |p_4|<1/32$ are strict in $p_0=1$ normalization; threshold ties have been covered. Zero quartic coefficient invokes round 2. The residual split at $|p_2|=1/8$ uses the extra half-turn and conjugation when $p_2$ is fixed, and the original real-$p_1$ gauge in the other piece. Summing the four strict reverse diagonal inequalities would give $1<\rho_{00}(1+961/1024+2+6/64+24/1024)=(4153/1024)\rho_{00}$. Thus the stated vacuum-only condition $\rho_{00}\le1024/4153$ is sufficient, including the endpoint. A complete five-level inference requires closing every remaining slab.

## Infinite-dimensional claims

**Weighted neighborhood, pure states — VALID.** Write $U=L_2(f)^2$ for a centered tail. The evaluation kernel gives $|f(z)|\le L_s(f)e^{|z|^2/(2s)}$. Integrating $|f(z+u)|^2$ over the unit complex Gaussian sums the absolute derivative squares. This bounds the self-Wigner term by $(6/5)L_6(f)^2e^{|z|^2/5}$. Truncations converge pointwise in the Wigner representation by bounded displaced parity. Hölder interpolation at $6^2=2\cdot18$ and $4^3=2^2\cdot16$ then yields the stated bounds on $\mathbb E|V_f|^2$ and $\mathbb E|f|^3$. Centering removes photon degrees zero and one, so $L_1(f)^2\le U/4$.

Here is an independent check of the step determining the sign. Set $R=|1+w|-1$, $x=\Re w$, $y=\Im w$. Then $0\le R-x=(|w|^2-R^2)/2\le |w|^2/2$ and $|R+x|\le2|w|$. Thus
$$
|R-x-y^2/2|=|(R-x)(R+x)|/2\le |w|^3/2 .
$$
Also $(2u-1/2)_+\le (128/27)u^3$, by maximizing the quotient at $u=3/8$. Inserting these two estimates into the background split gives
$$
D(1+f)/U\ge \tfrac14-(4+1024/27)L_{18}(f)-(36/5)L_{18}(f)^2 .
$$
At $1/300$ this is $27886/253125>0$. The draft's more conservative $31/3125$ follows from its own two constants. When $U=0$ the state is vacuum.

**Displacement and the stated radius — VALID.** With $P(0)=1$ and $\delta=1/500$, the maximum coherent overlap exists, is at least one and implies $x=|v|^2\le4\delta$. At a maximizer $P'(v)=\bar vP(v)$. Direct differentiation of the kernel gives squared derivative norm $(1+x/32)e^{x/32}/32<1/25$, hence $x\le\delta^2/25$. The completed square in the translated Gaussian integral has squared-norm prefactor $32/18$ and exponential $e^{527x/14}$. Removing degrees zero and one from the displaced vacuum costs at most $18x$ in $L_{18}$. The denominator has modulus at least one. The centered tail is therefore bounded by $3\delta/2+18\delta^2/25<1/300$. This proves the displayed population threshold $\delta^2=4\cdot10^{-6}$ in the **displaced photon basis**. For the illustrative infinite vector the weighted tail is exactly $\delta^2\sum_{j\ge2}2^{-j}=\delta^2/2$.

**Is the weight $32$ essential? — VALID WITH FIXES.** The theorem states a sufficient condition. Read literally as necessity of its weight, the remark following the theorem is **INVALID**. The same radius works with $20^j$, even on states outside the $32$-weighted space. To check this, start with $L_{20}(P-1)\le\delta=1/500$. The same overlap maximum gives $x\le4\delta$. Derivative evaluation now costs at most $(1+x/20)e^{x/20}/20<1/16$ in squared norm, hence $x\le\delta^2/16=1/4000000$. For source weight $b$ and target weight $a<b$, completing the translation square gives the norm factor
$$
\sqrt{b/a}\exp\!\left[\frac{(a-1)(b-1)}{2(b-a)}x\right].
$$
At $a=18,b=20$ this is at most $\sqrt{20/18}/(1-323x/4)<3/2$. The projected centered tail is at most $3\delta/2+18x=6009/2000000<1/300$ at the endpoint, and the mixed ensemble proof carries over with $B=20^{\hat N/2}(I-P_0)$. For example, take $b_0=1,b_1=0,b_j=10^{-3}26^{-j/2}$ for $j\ge2$. Its $20$-weighted tail squared is $10^{-6}(100/39)$ and its $32$-weighted tail diverges. This identifies the precise correction; the existence of a Hilbert- or trace-norm neighborhood is a separate question.

**Mixed weighted neighborhood and equality — VALID.** The weighted trace controls the Hilbert–Schmidt norm of $B\sqrt\rho$, including the domain of the unbounded $B$. The two signs in each pair of the proposed ensemble cancel the off-diagonal entries. Their positive diagonal weights sum to one on each $e_i$ and $L/H$ on each $u_j$. The remaining diagonal weights are nonnegative. The resulting resolution of the identity converges strongly, and conjugating by $\sqrt\rho$ gives positive summands with traces adding to one. For all ensemble components together, the pointwise evaluation bound uses $\sum_i L_{32}(\psi_i)^2=\sum_j32^j\rho_{jj}$ for subnormalized $\psi_i$; the remaining Husimi Gaussian is integrable. Thus Minkowski applies in $\ell^2$. A strictly positive component gap survives summation. For coherent components equality in Minkowski requires proportional Gaussian envelopes, and normalization fixes their common center. As a check on the need for the ensemble, a vacuum/$|N\rangle$ mixture at $32^N p=\delta^2(1-p)$ has a spectral member violating the hypothesis. Its alternative two equiprobable vectors $\sqrt{1-p}|0\rangle\pm\sqrt p|N\rangle$ both saturate it.

**Directional expansion — VALID.** Circular averaging gives $\mathbb E f=\mathbb E f^2=0$, so the Husimi second moment of the imaginary perturbation is $U/2$ for every phase of $t$. The quadratic Taylor remainder has an integrable majorant proportional to $|f|^2$. In the two exceptional sets for negativity, $|f|^2$ and $|V_f|$ are integrable, the latter by Gagatsos's Proposition 2. Their tail integrals tend to zero uniformly in that phase. Normalization leaves the coefficient $\sum_{j\ge1}(2^{j-1}-1)|b_j|^2$. A nonzero pure one-photon direction has fourth-order strictness by `PROOF.md`. The new direction class assumes $U<\infty$.

**Separated coherent superpositions, the published example and the weak component — VALID.** A Voronoi cell contains its open disk of radius $d/2$; absolute summability permits summing the twice-leaked mass also for countably many centers. The square of the Husimi lower bound is used where $1-2e^{-d^2/8}>0$. For a Wigner cross pair the midpoint Gaussian has coordinate variance $1/4$ and the oscillation has gradient $2d_{ij}$. Its squared cosine has mean at most $(1+e^{-2d_{ij}^2})/2$. These facts give strictness at $d\ge\sqrt{8\log(16/q)}$, because $1-\chi(d)>1/4$. For two centers the actual probability lost across the bisector is $\Phi(-d/2)$. The 256-bit lower bound for the example agrees with the manuscript to the digits claimed. For fixed $x=d^2$, summing the directional coefficient gives $e^{-x}[(e^{2x}-1)/2-(e^x-1)]=\cosh x-1$. Removing the vacuum coefficient changes the small parameter only at second order. Mixtures inherit the non-strict inequality; statements about equality of finite values require finite Husimi integral.

**“A joint threshold as $d$ varies remains open” — INVALID in the literal two-parameter sense.** For $x=d^2>0$, the unnormalized weighted tail of $|0\rangle+c|d\rangle$ is exactly $|c|^2e^{-x}(e^{32x}-1)$, and its vacuum probability before normalization is $|1+ce^{-x/2}|^2$. Therefore the manuscript's own weighted theorem already proves strictness at every phase whenever
$$
0<|c|\le\frac{\delta e^{x/2}}{\sqrt{e^{32x}-1}+\delta},\qquad \delta=1/500 .
$$
Indeed the right side enforces $|c|e^{-x/2}\sqrt{e^{32x}-1}\le\delta(1-|c|e^{-x/2})$. Two distinct populated coherent centers cannot yield a single coherent vector, by linear independence of their Bargmann exponentials. The faulty step is turning the lack of a uniform error estimate in the fixed-$d$ Taylor expansion into nonexistence of an available joint sufficient threshold. A sharp threshold, or a weak-component bound independent of $d$, is a different question. The fixed-$d$ coefficient itself is valid.

**Husimi-norm radii and compact four-level neighborhood — VALID.** Polarization of the real Wigner cross term and the factor-two bound give $\|C\|_1\le8AB$. The reverse triangle for $G$, squared for $B\le A$, then costs $10AB+B^2$. Direct angular extraction gives $A>1/2$ in chart normalization and the sum of the five radial moments is less than 17. At the proposed linear tail radius $B=5\cdot10^{-11}$, the possible gap loss $170B+B^2$ is just above $8.5\cdot10^{-9}$. The referee's one-piece linear certificate gives only $3.2724\cdot10^{-9}$. The manuscript uses its sharper three-piece lower bound $8.87808\cdot10^{-9}$, which suffices. The same rational comparison works for the quadratic, cubic and quartic radii. Stirling gives the stated $j^{1/4}$ multiplier. On the low four-level unit sphere every nonvacuum point has a strict round-2 gap, and phase multiples of vacuum have a weighted open neighborhood. Compactness supplies a common positive radius. For the mixed extension, equalize the weighted tail constraint by the one-form ensemble. Rescaling the low part costs at most $32^{3/2}(1-\sqrt{1-\eta^2})$; this and the high tail tend to zero with $\eta$. The common $\varepsilon,\eta$ are existence statements.

**Filter, finite witnesses and first-contact identities — VALID.** In a displaced frame with $a=\rho_{00}>0$, the $j\ge1$ filtered weighted tail is at most $32r^2(1-a)$ when $32r^2\le1$. Relative inequalities are unchanged on normalizing. Substitution proves $G(f_r-f)\to0$, and polarization makes the gap continuous. For $r<1$, absolute convergence of the monomial $G$-norm series follows from Cauchy–Schwarz and $\sum_j r^{2j}O(\sqrt j)<\infty$. This transfers a strict negative gap to a polynomial. For a noncoherent polynomial witness the positive starting interval and continuity force a first positive-radius zero before the violation. An entire Bargmann function cannot become coherent under injective positive dilation unless it originally was coherent.

In physical amplitude measure $d^2\alpha$, differentiation after substitution gives $rA'/A=m_H-2$. The Weyl anticommutator gives the Laplacian term $-\Delta_\alpha W/8$, since $\Delta_{x,p}=\Delta_\alpha/2$. A polynomial times a Gaussian has integrable derivatives and a nonzero polynomial has a planar null zero set. Consequently $rL'=(2m_W-1)L+J/8$. Regularization gives $J\ge0$; for regular zeros the two sides of each nodal curve supply the factor two. At a contact reached from positive gaps, $D'\le0$, which gives the displayed direction $2(m_H-m_W)-3\le J/(8L)$. A coherent state centered at $\beta$ has $m_H=|\beta|^2+2$, $m_W=|\beta|^2+1/2$ and $J=0$, so both contact sides vanish. For one photon, setting $u=2|\alpha|^2$ reduces the Wigner radial density to $(2u-1)e^{-u}du$. Splitting at $1/2$ gives $L=4e^{-1/2}-1$, $Lm_W=5e^{-1/2}-3/2$, and the boundary gradient gives $J=16e^{-1/2}$. The first-contact test is necessary. Its exclusion, and equality for arbitrary infinite-support limits, remain open.

## Reproduction

I invoked `nice -n 10 python3 -B`. The compiler drivers normally create temporary libraries beside their source files, so I ran byte-identical source copies in a temporary directory. The environment was CPython 3.12.15, python-flint 0.9.0 and Apple clang 21.0.0 on arm64. The host denied `setpriority`, and an interpreter probe confirmed the inherited nice value was **15**. All outputs below were produced despite that warning. Binary64 had 53 significand bits and the default rounding mode was nearest. In particular, the standalone curve entry point bypasses the rounding-mode guard at the start of `solve_chart`; this run satisfied that prerequisite.

| Invocation or region | Observed result |
|---|---|
| `round3_checks.py`, `round3_vacuum.py` | Passed the local constants, coherent example, curve coefficient, 200 square identities, 15 trigonometric tests, chord/interpolation tests and, in the revised checker, the number-filter identity for 169 dyads. |
| `round3_radial.py` | 176 terminal boxes, 175 splits, 65 witnesses. Minimum lower endpoint exceeded 0.00040423435826363499. |
| `round3_grid.py 3` | 59,739 nodes. Positive leaves 1,301 / 27,886 / 17, exterior 666. Printed lower endpoint $4.6929075356\cdot10^{-6}$. |
| `round3_grid.py 2` | 599,037 nodes. Positive leaves 1,022 / 202,399 / 91,396, exterior 4,702. Printed lower endpoint $1.60146355872\cdot10^{-7}$. |
| `round3_grid.py 0 --curve` | PASS. The output map was `grid=100, analytic4=238, analytic2=4`. |
| `round3_grid.py 0 --part 2 --limit 200000` | PASS. 1,701 nodes, 172 / 443 / 166 grid leaves, 2 exterior, analytic counts 2 / 24 / 0 / 42. The minimum grid margin $5.34848647067\cdot10^{-7}$ excludes the analytic leaves touching vacuum. |
| Earlier controls | `cert_slice.py` certified 2,017 intervals. `codex_check3.py` passed its exact and Arb controls. `round2_verify.py check` and `round2_audit.py` reproduced the Fock and Cartesian checks. `codex_cert3.py` returned `CERTIFIED 11111`. The round-2 radial, interior, curve (445 / 10 / 5 / 1 intervals) and polar qutrit replays passed. I also replayed all four round-2 charts used by the compact-neighborhood corollary. Charts 0 / 1 / 2 / 3 drained at 653,619 / 107,037 / 16,103 / 447,943 nodes, totaling 1,224,702. The original 12-entry checksum manifest matched. The expanded 20-entry manifest also matched, including the final local round-3 source and a process-created archival copy of an earlier version of this report. My final review is at the requested `REVIEW_codex_astra.md` path. |

**Additional finite-sector certificates — VALID.** Each row below is from an actual completed tree or a complete union of such trees. Counts in the middle column are nodes, then positive leaves at the three spatial resolutions, then exterior leaves. Margins are lower bounds in the manuscript's chart normalization.

| Region or gauge | Counts | Lower gap |
|---|---|---:|
| Constant, $\lvert p_4\rvert\ge1/32$ | 3,134,233 · 2,399 / 268,083 / 1,217,080 · 79,555 | $>1.32207\cdot10^{-7}$ |
| Constant, $\lvert p_4\rvert\le1/32,\ \lvert p_3\rvert\ge1/8$, final source | 687,741 · 0 / 17,125 / 323,746 · 3,000 | $>5.77941\cdot10^{-8}$ |
| Constant, small $\lvert p_3\rvert,\lvert p_4\rvert$, $31/32\le p_1\le1$ | 251,093 · 0 / 16,299 / 107,229 · 2,019 | $>5.47042\cdot10^{-8}$ |
| Linear, $\lvert p_4\rvert\ge1/16$, 15 upper slabs | 1,075,389 · 423 / 258,840 / 253,467 · 24,972 | $>7.47069\cdot10^{-8}$ |
| Linear, $\lvert p_4\rvert\le1/16,\ \lvert p_3\rvert\le1/8$, 8 quadratic-coordinate slabs | 1,422,848 · 6 / 207,168 / 491,608 · 12,646 | $>1.01793\cdot10^{-8}$ |
| Linear, $\lvert p_4\rvert\le1/16,\ \lvert p_3\rvert\ge1/8$, 8 cubic-coordinate slabs | 1,095,458 · 25 / 125,239 / 416,245 · 6,224 | $>8.87808\cdot10^{-9}$ |

The **entire linear chart** follows from the last three rows, totaling 3,593,695 nodes across 31 closed slabs. The two eight-slab programs (`1 --part 2 --slices 8` and `1 --part 3 --slices 8`) both exited 0; a per-slab cap of 3,000,000 sufficed. On the 16-slab high-quartic run all upper indices 15 through 1 passed, and the remaining slab reported 1,500,000 nodes before a 20-minute overall replay cap. This last slab is covered by the two other gauges. For the constant $p_3$ piece, an earlier full-width run produced 616,769 nodes and the same margin. I verified both source versions. The earlier code pruned the third-root wedge and used the chord; the final 687,741-node run kept a wider quadrant and omitted the chord.

As an additional control, the alternate *unsliced* linear run exhausted its native stack in 5,908,473 nodes. Its positive-leaf counts were 1,347 / 894,198 / 1,978,470, exterior 80,222, and its lower gap exceeded $3.2724\cdot10^{-9}$. The tree identity $2(1347+894198+1978470+80222)=5908473+1$ holds exactly. I had sent an interrupt earlier. Python delivered it as the native call returned, so this **Python process exited 130** after printing the complete tree. The clean, closed slab certificates above establish the result independently of that exit.

I also completed a separate 32-slab check using just the quartic-coordinate gauge. The bounded batch closed indices 31 through 4 before timing out. Four individual invocations closed indices 3, 2, 1 and 0, each with exit 0. The last took 3,639,221 nodes. I checked the indices and the binary-tree leaf identity for every slab. Their union covers $0\le |p_4|\le1$ in the linear chart: 6,080,096 nodes, 1,583 / 964,651 / 1,984,943 positive leaves, 88,887 exterior, and a lower margin $>3.27241\cdot10^{-9}$. This gives another independent replay of the linear region's strictness. The 31-slab gauge combination supplies the larger margin used for the tail-radius statement.

**Unresolved searches and their interpretation — VALID.** The original linear coordinates hit 3,000,000 nodes with 15 boxes pending, exactly as recorded. My unsliced small-coefficient constant run used the stated 40-minute cutoff and reproduced the 2,750,000-node checkpoint with 18 boxes pending. I discarded the interrupted traversal. Each attempt at extending the quartic radial width to $5/4,9/8,17/16,33/32$ failed at depth 24 with `ArithmeticError: unresolved at ...`. These are failures of sufficient tests. The author-reported historical load readings provide no mathematical evidence.

A separate 20-minute current-driver run of the small-coefficient constant piece terminated by timeout (exit 124) after completing slabs 15 and 14 of 16, with a combined 1,175,784 nodes. These two closed trees certify $7/8\le p_1\le1$ within that piece. Shorter three-minute attempts at constant parts 1, 3, 4 reached 250,000 nodes and exited 124; the full positive outcomes for parts 3 and 4 are in the table. The even-sector prepass moved from part 4 to part 1 between driver versions.



**Additional constant-leading slabs proved in this review — VALID.** I ran the final two continuation commands with two-minute budgets. Both processes timed out with exit 124. I counted only fully closed trees, independently checking $2(\text{terminal leaves})=\text{nodes}+1$ for each. In the constant chart with $|p_3|\le1/8,\ |p_4|\le1/32$, part 5 closed indices 15 through 6 of 16. These cover $|p_2|\ge29/64$, since the sliced real coordinate ranges from $1/8$ to $1$. Their 99,824 nodes had 0 / 2,451 / 46,244 positive leaves, 1,222 exterior leaves, and lower margin $>1.92589\cdot10^{-8}$. Part 6 closed indices 31 through 19 of 32, covering $|p_1|\ge19/32$ when also $|p_2|\le1/8$. Its 313,807 nodes had 0 / 29,663 / 124,061 positive leaves, 3,186 exterior leaves, and lower margin $>4.46798\cdot10^{-8}$.

It follows from part 5, the two closed $|p_1|\ge7/8$ slabs, and the manuscript's other completed charts that
$$
\max\!\big((8/7)^2x_1,(64/29)^2x_2,64x_3,1024x_4\big)\ge x_0
$$
certifies strictness for any five-level density matrix, with $x_j=\rho_{jj}/j!$. Equalize the single diagonal comparison attaining the maximum in the decomposition. Each pure component has a positive-degree winner or satisfies at least one of the four constant-chart thresholds. If all four comparisons fail, summing the populations gives $1<\rho_{00}(1+49/64+2(29/64)^2+6/64+24/1024)=(4697/2048)\rho_{00}$. Thus $\rho_{00}\le2048/4697$ suffices. Part 6 narrows the residual pure region further when $|p_2|\le1/8$. Coverage of every residual slab remains unproved.

The initial grid driver was `f457a6c82e03…` with native source `bbda416d1e5e…`. The separately rerun wedge version was `53610ee4011f…`. The later 16-slab driver added an early signed-norm test that can only skip a witness. The driver that produced the low-quartic certificates was `7b0c576125d2…` with native source `5a3d66f4e1d5…`. The final driver `18eb3cd5fa4d…` additionally rejects invalid chart/part combinations. All invocations credited here use valid pairs. I reran the final arithmetic checker `aed77ad6509b…` including its new linear tail-radius comparison.

**Interrupted Python callbacks — VALID WITH FIXES for the verifier's failure handling.** During the 40-minute constant-chart replay a `KeyboardInterrupt` escaped the `ctypes` vacuum callback. `except Exception` excludes that exception. CPython logged an ignored callback exception; the native call yielded an incomplete chart and the verifier exited nonzero. In CPython 3.12.15, a null Python result takes the unraisable-error path and the integer result conversion runs only for a non-null result. A caller has no certified return tag from that invocation. The C++ routine treats tags 1–4 as proofs, so accepting a traversal after such a diagnostic would be **INVALID** at that callback. A persistent failure flag checked by the outer driver, plus returning the explicit failure tag on a callback interruption, would make the rejection reliable. I discarded the interrupted constant traversal. The completed positive runs credited here produced no such callback diagnostic. The unsliced linear chart has no vacuum callback. [CPython 3.12.15 callback result handling](https://github.com/python/cpython/blob/v3.12.15/Modules/_ctypes/callbacks.c#L202-L244)

## Independent checks written for this review

**An infinite-support state with genuine negativity.** Take $P(z)=1+t e^z$, which represents $|0\rangle+t e^{1/2}|\alpha=1\rangle$. Its norm squared is $n=1+2t+e t^2$. In vacuum coordinates $Z=X+iY$ its two coherent dyads give
$$
F=1+2t e^X\cos Y+t^2e^{2X-1}.
$$
At $Y=\pi,\ X=\log(1/t)$, $F=e^{-1}-1<0$, so a Wigner-positive shortcut could not certify this example. The weighted test becomes $t^2(e^{32}-1)\le (1+t)^2/500^2$. Both choices below satisfy it; the larger uses about 79% of its allowance.

The scalar identity proved above bounds $G$ on both sides by $1+t+t^2(e^2-1)/4$ with error at most $t^3e^{9/2}/2$, using $\mathbb E(\Im e^Z)^2=(e^2-1)/2$. Positivity of the self-dyad gives $0\le K\le\mathbb E(2te^X-1)_+\le8t^3e^{9/2}$. The following complete standard-library calculation uses rational Taylor enclosures for the exponentials. It imports no project module and compares rationals before printing.

```python
from fractions import Fraction as Q
from math import factorial

def exp_bounds(x, n=220):
    term = total = Q(1)
    for k in range(1, n + 1):
        term *= x / k
        total += term
    next_term = term * x / (n + 1)
    return total, total + next_term / (1 - x / (n + 2))

elo, ehi = exp_bounds(Q(1))
blo, bhi = exp_bounds(Q(2))
_, c = exp_bounds(Q(9, 2))
_, weight = exp_bounds(Q(32))
for t in (Q(1, 10**16), Q(1, 5*10**9)):
    assert t*t*(weight - 1) < Q(1, 500**2)*(1 + t)**2
    glo = 1 + t + t*t*(blo - 1)/4 - t**3*c/2
    ghi = 1 + t + t*t*(bhi - 1)/4 + t**3*c/2
    nlo, nhi = 1 + 2*t + elo*t*t, 1 + 2*t + ehi*t*t
    lower = (glo*glo - nhi - 16*t**3*c)/(t*t*nhi)
    upper = (ghi*ghi - nlo)/(t*t*nlo)
    assert Q(1476245, 10**6) < lower <= upper < Q(1476247, 10**6)
    print(float(lower), float(upper))
```

Both rational enclosures lie strictly inside $(1.476245,1.476247)$ for the **normalized** gap divided by $t^2$. The larger-$t$ endpoints, rounded for display, are $1.47624591499644$ and $1.47624623905811$. This is an independently certified positive physical gap, small enough to disappear in ordinary subtraction near one.

**Five occupied levels.** I also evaluated three complex pure vectors using the position-space Wigner integral. Removing the vacuum Gaussian and shifting the Fourier–Gaussian contour gives
$$
F(X,Y)=\mathbb E_s\,h(X-iY-s)\,\bar h(X+iY+s),\qquad
h(w)=\sum p_j\mathrm{He}_j(w),\quad s\sim N(0,1).
$$
Here $\bar h$ conjugates the coefficients. The degree in $s$ is at most eight, so the five-node Gaussian rule integrates the polynomial exactly before binary64 rounding. I integrated the remaining absolute values on two Cartesian midpoint grids over $[-9,9]^2$. This route bypasses the certificate's radial Bernstein, derivative-square and angular-reconstruction code.

```python
from math import exp, factorial, fsum, pi, sqrt

def wave_poly(coeff, z):
    a, b = 1, z
    total = coeff[0] + coeff[1]*b
    for j in range(2, 5):
        a, b = b, z*b - (j-1)*a
        total += coeff[j]*b
    return total

u = sqrt(10)
nodes = [(0., 8/15)]
for sign in (-1, 1):
    for h in (-1, 1):
        nodes.append((sign*sqrt(5+h*u), (7-2*h*u)/60))

def check(p, m):
    q = [v.conjugate() for v in p]
    n = fsum(factorial(j)*abs(v)**2 for j,v in enumerate(p))
    G, W, mass = [], [], []
    for ix in range(-9*m, 9*m):
        x = (ix+.5)/m
        for iy in range(-9*m, 9*m):
            y = (iy+.5)/m
            z = complex(x,y)
            w = exp(-abs(z)**2/2)/(2*pi*m*m)
            F = sum(k*wave_poly(p,z.conjugate()-s)*wave_poly(q,z+s)
                    for s,k in nodes).real
            G.append(w*abs(sum(v*z**j for j,v in enumerate(p))))
            W.append(w*abs(F))
            mass.append(w*F)
    assert abs(fsum(mass)/n-1) < 2e-12
    return (fsum(G)**2-fsum(W))/n

base = [.25+.25j, -.25+.375j, .25j, -.375j, .25-.125j]
for chart in (2,3,4):
    p = base.copy()
    p[chart] = 1
    print(chart, *(round(check(p,m), 9) for m in (8,16)))
```

| Winning coefficient | Normalized gap at mesh $1/8$ | Normalized gap at mesh $1/16$ |
|---|---:|---:|
| $p_2$ | 0.444217732 | 0.444660987 |
| $p_3$ | 0.384252800 | 0.384035771 |
| $p_4$ | 0.515346905 | 0.515698966 |

Every signed Wigner integral agreed with $n$ within $2\cdot10^{-12}$ relative error. These last three comparisons are numerical checks of complex interference and normalization. The box certificates supply the uniform finite-sector bounds.

## Novelty and attribution, checked 26 November 2026

- **Literature attribution — VALID within the stated search scope.** The arXiv identifier returned v1, submitted 23 November. The primary paper already contains the conjecture with the $1/(8\pi)$ constant, the mixed-state reduction, the factor-two theorem and the $d=3\sqrt2$, amplitude-$0.2$ example. The filtered arXiv title/topic query returned the source paper. The OpenAlex record then listed zero citing works. [arXiv v1](https://arxiv.org/html/2611.30969v1) · [OpenAlex](https://openalex.org/W7239408307)
- **Prior results.** Physics-Workbench records the entire single-rail sector, all photon-number-diagonal states, and mixtures of two-sparse states on levels 0–5. Its research branch also gives fixed-cutoff mixed local strictness, strict finite witnesses (even with normalized Gaussian-integer amplitudes) and weak cubic-phase Gaussians at unbounded cutoff. Its paper on other orders already uses the midpoint interference of two separated coherent states. LAIF gives the finite-direction Hessian and local strictness at each fixed pure cutoff, and concerns other Rényi orders in a separate note. The two README searches for the identifier and for Gagatsos plus conjecture surfaced different repositories. I checked both directly. [Physics-Workbench verification](https://github.com/shunyaekam/Physics-Workbench/blob/a924c28f3fe9d7f3f7992ca778d1f16710070219/checks/optical-sprint.md) · [Diagonal theorem](https://github.com/shunyaekam/Physics-Workbench/blob/a924c28f3fe9d7f3f7992ca778d1f16710070219/papers/phase-invariant-wigner.tex) · [Research notebook](https://github.com/shunyaekam/Physics-Workbench/blob/b637dadc69137752d2830d0673e4c9c55a701a6b/discovery/coherent-optimality.md) · [Two-center precursor](https://github.com/shunyaekam/Physics-Workbench/blob/a924c28f3fe9d7f3f7992ca778d1f16710070219/papers/renyi-obstructions.tex) · [LAIF local results](https://github.com/ssenge/LAIF/blob/f097c814f19c646f6392442ff5500582ea2249e7/laif/phase-space-negativity-local-maximality/README.md) · [LAIF order window](https://github.com/ssenge/LAIF/blob/f097c814f19c646f6392442ff5500582ea2249e7/laif/phase-space-negativity-order-window/README.md)
- **Zenodo.** The public API returned zero for each of `"2611.30969"` and `Wigner AND Husimi AND conjecture`. A direct lookup found the restricted YY-2026-05 metadata, created at 02:57:10 UTC on 26 November. Its public description supplies bundle hashes. The assignment of that archive to the qubit work comes from `STATUS.md`. The files are restricted, and the public metadata cannot establish their mathematical contents. [Restricted record](https://zenodo.org/records/24547961) · [Identifier query](https://zenodo.org/api/records?q=%222611.30969%22) · [Topic query](https://zenodo.org/api/records?q=Wigner%20AND%20Husimi%20AND%20conjecture)
- I found no matching public proof of the explicit uniform weighted mixed/pure neighborhood, the full positive-degree chart coverage and its mixed-state tests with arbitrary coherences, or the stated countable-center separation criterion. The directional coefficient on finite support, low-rail theorem, finite-witness reduction, general truncated-exponential coefficient in the local round-2 report, and the paper's two-center example all have antecedents. The explicit threshold, enlarged domain or certified region is what the round adds. The first-contact test is an application of the number-operator anticommutator and a nodal integration identity. These searches do not establish first priority or exclude an unindexed result.

---

# Independent referee report on round 2

26 November 2026 · Reviewed `CODEX_ROUND2.md` against `PROOF.md`, `STATEMENT.md`, the dated entries in `STATUS.md`, round 1 and the certificate source.

**Four-level theorem — VALID as a computer-assisted theorem.** In the single optical mode with support on Fock levels $0,1,2,3$, every density matrix satisfies $\lVert W_\rho\rVert_1\le(\int\sqrt{Q_\rho})^2/(8\pi)$. Equality occurs exactly at the vacuum. The four covering runs closed with 592,840 accepted leaves and 19,513 leaves strictly outside the dominance disks. The smallest grid margin occurred in the constant-leading chart and exceeded $1.30698\times10^{-10}$ after outward rounding. I found no fatal step in the finite-sector proof. The step missing at arbitrary degree is a global upper bound on Wigner negativity by the actual Husimi surplus.

## Verdicts and derivations

Line numbers below refer to `CODEX_ROUND2.md`.

**3–10, 25–30 · Physical normalization — VALID**

With $z=\sqrt2(x-ip)$, the normalized vacuum Wigner measure gives unit variance in each component. In the Husimi integral use $z=\bar\alpha$, $dx\,dp=2\,d^2\alpha$ and the square root of the coherent-overlap Gaussian. This gives $M=\sqrt{8\pi/n}\,G$. Extracting coefficients of $\exp(uz+v\bar z-uv)$ gives the alternating derivative squares. Their signed mean is $n=\sum j!\lvert p_j\rvert^2$, since $\sum_k(-1)^k{j\choose k}2^{j-k}=1$. Hence the homogeneous gap is $G^2-n-2K$. Here $G=\mathbb E|P(Z)|$ and $K=\mathbb E\max(0,-F(Z))$. It reduces to the disk polynomial of `PROOF.md` on $p_2=p_3=0$.

**32–44, 48 · Two-copy estimate, curvature and higher modes — VALID**

For $B=PP''-(P')^2$ and $H=\mathbb E_w|B(w)|$, the claimed bound is $G^2\ge(1-t^2)n+tH$. Independent circular Gaussians $w,v$ with $\mathbb E|w|^2=1$ have independent sum and difference, each with the law of $Z$. After the two phase choices the multiplier has constant $1-t^2$, coefficient $t$ at $-2$, and no other negative mode. The angular pairing therefore extracts exactly the two stated terms. The endpoint follows by taking the limit in the inequality. For mode $2j$ the radial moment is $j!$ for $j\ge1$. The choices $t=0,1,H/(2G^2)$ give $n,H\le G^2$ and $G^2-n\ge H^2/(4G^2)$ for nonzero states. Cauchy–Schwarz gives $G^2\le U$. Coefficient extraction on each circle yields the gamma factor. Integrating the circle inequality also gives finiteness of $H$ under the stated entire-function hypotheses. $B=0$ forces $P'/P$ locally constant, and continuation gives an exponential.

**46–48 · Constant-$t$ surplus as an all-degree proof, or pointwise domination — INVALID**

The draft identifies both failures. For $P=z$, the optimized certificate surplus is $1/4$ and $2K=4e^{-1/2}-2>1/4$. The fatal step would be substituting that certified lower bound for the actual surplus $\pi/2-1$. For $\lvert w\rvert^2>2$, the proposed pointwise majorant is at most $\lvert w\rvert^2+1<2\lvert w\rvert^2-1$. The one-photon Husimi density also fails midpoint log-concavity.

**50–58 · Qutrit charts and near-vacuum test — VALID**

Phase, rotation and conjugation supply the stated charts, including zero coefficients. For $b=s$ use $2c-b^2$ when $\lvert c\rvert<s^2/4$, and $-2bc$ otherwise. For $2\lvert c\rvert=s^2$ split at $b=s/2$. These tests give $H\ge s^3/4$. At $s\le3/32$, $\lvert P\rvert\ge23/128>13s/8\ge\lvert P'\rvert$ on the disk. Angular integration of the derivative tail gives line 56. The worst exponential comparison is $768e^{-200/9}<(3/32)^4$, because $y^2e^{-y}$ decreases on the relevant range. Only $s=0$ has equality.

**60–66 · Qutrit root and square-root-series bounds — VALID**

The first three nonconstant coefficients of $\sqrt P$ give the displayed $k_j$ by Parseval. Expanding $L^2$ gives the stated two squares and the loss $2LT$. The reciprocal roots are $(-b\pm\sqrt D)/2$. For nearest-root distance at most 2, the other distance is at least $J-2$, and $1/(1+1/(J-3))+1/(J-2)=1$. Finally $F\ge(\lvert P\rvert-2\lvert c\rvert)^2-\lvert D\rvert-2\lvert c\rvert^2$. Missing roots and disks touching a root are covered by dropping the missing root and taking the interior radial limit, respectively.

**68–93 · Polar qutrit proof and extension to mixed states — VALID**

Differentiating $z^j$ gives exactly the stated $H_{ij}$ and off-diagonal signs. The radial recurrence follows by parts including the $I_{-1}$ base. The disk variation uses binomial translation of the Taylor coefficients. For a cell crossing zero, the secant bounds the conditional expectation of the negative part from above. Odd derivatives bound the exterior. Product interpolation cancels cross covariances, leaving $+\sum V_j\lVert F_{z^j}\rVert_1$ as a safe penalty. The inequality $G^2\ge2T\ell-T^2$ for $T\ge0$ gives the same affine lower bound throughout the box. All 7,447 terminal boxes closed, including the analytic vacuum leaves. In a nonvacuum mixed state at least one spectral component is nonvacuum. Its strict gap survives the Wigner triangle inequality and the vector-valued integral triangle inequality for $M$. A rank-one ray with three occupied levels cannot be decomposed into two-coordinate rays.

**95–113 · Explicit cubic vacuum neighborhood, pure and mixed — VALID**

The mixed-state statement uses the four-level support. Direct multiplication gives the five coefficients of $PP''-(P')^2$ in the draft. The split at $\lvert\gamma\rvert=1/4$ gives $H\ge s^4/8$ even if either of the first two coefficients cancels. The disk positivity and odd-tail estimates at $h=15/32,\ s=1/16$ pass. The endpoint inequality is $6144e^{-225/8}<16^{-6}$. Since $y^3e^{-y}$ decreases for $y\ge225/8$, it propagates to every smaller $s$. For mixed states the Fourier basis makes all diagonal entries of the displayed traceless operator zero. Each nonzero ensemble member consequently has the same vacuum probability $q$, and $6/(k!16^6)\le16^{-2k}$ for $k=1,2,3$.

**115–122 · Truncated-coherent asymptotic and sharp uniform local power — VALID**

Fix $d\ge1$. At $m=d+1$ the square-root coefficient changes from $2^{-m}/m!$ by $-1/(2m!)$. Squaring the coefficient, integrating the Gaussian moment, squaring $G$, then subtracting $n$ gives $(2^{m-1}-1)/m!$. The omitted root-series terms are uniformly bounded on a smaller fixed disk in $bz$. The complement costs an exponentially small tail. This recovers $b^6/2$ in round 1 and $7b^8/24$ here. If the first $d$ curvature coefficients vanished, integrating $(A'/A)'=O(z^d)$ twice would force $A=e^{A'(0)z}+O(z^{d+2})$. The absent degree-$d+1$ coefficient forces a constant, excluded by the compact normalization. Rescaling gives $H\gtrsim_d s^{d+1}$. The odd-derivative tail is exponentially small uniformly on this compact set. The exponent is attained along the truncated-coherent curve.

**124–146 · Radial neighborhoods, three interior boxes and cubic-leading chart — VALID**

At fixed radius the angular $L^2$ mean is $A_0^2+2\sum\lvert A_k\rvert^2$. If the constant dominates the other harmonics in magnitude the sign is fixed. The negative-part bound decreases in $A_0$. The interior boxes use conditional Jensen for $G$ and an upper chord for $K$, with opposite inequality directions as required. The cubic chart keeps a wedge of width $\pi/3$ inside the first quadrant, with the other complex coefficient unrestricted in phase. A level-3 probability of $6/7$ suffices because every other level has probability at most $1/7$.

**148–166 · Entire cubic truncated-coherent curve and bridge — VALID**

In the variable $w=bZ$, the density ratio to the upper-width Gaussian is at most $(B/a)^2$. The negative terms of the lower Wigner polynomial use $B$ and the positive derivative term uses $a$. The Schur recursion at $3/2$ passes. A boundary zero of the parent would also be a zero of the reduced polynomial, so the strict recursion excludes it. Parseval and monotone circular means bound the loss, including the exterior of the grid. The positive-coefficient $G_4^2-n$ can be evaluated at the left endpoint. The density comparison applies to the negative part and the positive part of the series loss because both integrands are nonnegative. The three remaining charts use outward dyadic hulls of monotone monomials. The interval totals from replay were 445, 10, 5 and 1.

**168–174 · Quadratic- and linear-leading charts — VALID**

For fixed $p_2=1$ the residual sign and conjugation place $p_1$ in the first quadrant. For $p_1=1$ conjugation fixes the sign of $\Im p_2$. The remaining complex coefficient ranges over its full disk in both cases. The box test discards only boxes whose minimum squared modulus already exceeds one.

**176–208 · Constant-leading chart, union of charts and equality — VALID**

Schur stability of the scaled reciprocal gives a common root-free disk. Distances $>25/8$ bound the two negative derivative terms by $9/(25/8)^2+6/(25/8)^6<1$. For the series test, $\sum_i h_i h_{k-i}=p_k$ and $\sum_i {k\choose i}=2^k$ give the weighted square identity. Retaining the circular mean at $R$ cancels the highest incomplete-gamma term. The Cartesian phase recurrence has the required $-it I_{k-1}$ term. The uniform-box branch uses concavity of $2T\ell-T^2-n$, so its vertex minimum is valid without a variance penalty. The alternate branch uses the penalty. The separate Cartesian distances to zero give a lower bound on complex modulus. Shared chart faces and repeated vertices are covered.

**210–234 · Controls and replay — VALID**

The Cartesian Laguerre controls verify the two necessary comparisons $K_{\rm Cart}^{-}<K_{\rm code}^{+}$ and $G_{\rm code}^{-}<G_{\rm Cart}^{+}$. The additional Bernstein chart-3 run shares its chart traversal, Husimi code and tail with the polar run. It tests a different interior Wigner integrator.



## Certificate implementation and replay

I audited the native interval reductions in `round2_polar.cpp:28–181`. For the chord, the numerator and negative lower endpoint round upward and the positive denominator rounds downward. The complex-disk Taylor cap is a second upper bound on $-F$. For the Husimi plane the phase proposal can be arbitrary. The denominator overestimates its length and each divided component rounds toward zero in magnitude. The resulting exact dyadic witness lies in the unit disk. Its signed pairings use the appropriate endpoint for each multiplier sign. In the Bernstein box kernel, if the basis coefficient interval straddles zero, the upper product is the maximum of the two opposite-endpoint products in line 179. On either side of zero the code selects the correct single multiplier endpoint.

I checked the table layout against the native loops. `round2_verify.py:92–152` stores the range and the conditional mean separately, in the same real/imaginary order in which they are consumed. `round2_bernstein.py:34–83` uses the tangent half-angle numerator of bidegree $(6,6)$. The integrated radial Bernstein weights are positive. Taking the negative part permits replacing $(1+t^2)^{-4}$ by one, giving $T/(7\pi)$ for each angular weight. `round2_carrier.py:10–49` integrates the modulated, mass-weighted monomial before phase normalization. All three use Arb-enclosed moments. The proof assumes correctly rounded binary64 operations, including square root. The native code checks its rounding environment at startup, and compilation disables contraction and fast math. These directed bounds address the archived round-1 objections about cancellation and assumed moment magnitudes.

I ran the exact-check scripts from byte-identical scratch copies with `nice -n 10 python3 -B`, to keep native compiler output outside the research folder. The sandbox reported `nice: setpriority: Operation not permitted`. The inherited niceness was **15**, also printed inside the archived verifier. The requested launch wrapper was used on every run. All 12 entries in `SHA256SUMS_codex.txt` matched. The native build used Apple clang 21.0.0 on arm64 and python-flint 0.9.0.

| Complete chart | Nodes | Accepted leaves | Exterior leaves | Smallest grid gap exceeded |
|---|---:|---:|---:|---:|
| Constant, Bernstein Wigner / Cartesian modulated Husimi | 653,619 | 325,562 | 1,248 | $1.30698\,10^{-10}$ |
| Linear, Bernstein Wigner / polar Husimi | 107,037 | 52,479 | 1,040 | $2.02505\,10^{-6}$ |
| Quadratic, Bernstein Wigner / polar Husimi | 16,103 | 7,745 | 307 | $1.60548\,10^{-5}$ |
| Cubic, polar | 447,943 | 207,054 | 16,918 | $8.4629\,10^{-8}$ |
| **Total** | **1,224,702** | **592,840** | **19,513** | |

Each traversal drained its stack. With four binary-tree roots, $2(592{,}840+19{,}513)-4=1{,}224{,}702$. I also compared the leaf counts by decision type and resolution with the manuscript. The minima above apply to grid leaves in each chart's homogeneous coordinates. Boxes meeting the vacuum have infimum zero.

- `round2_verify.py qutrit` returned 6,349 / 7,277 / 1,265 nodes and 3,175 / 3,639 / 633 leaves. All three margins in the manuscript's table reproduced. The alternate `chart4 --chart 3 --kernel bernstein` returned 3,097 nodes, 1,511 accepted leaves, 38 exterior leaves and grid gap $>0.00035221309$.
- `round2_curve.py` gave lower margins $>6.6081\,10^{-11},\,0.0016798,\,0.064883,\,0.17374$ in its four ranges. `round2_radial.py` reproduced $0.00109877,\,0.13666568,\,0.20810778$ as strict lower bounds and passed its rational coefficient checks for $1\le d\le16$. `round2_interior.py` reproduced the three reported lower bounds $0.69159,\,0.50908,\,0.22769$.
- `round2_verify.py check` reproduced the homogeneous $K(z^3)=2.930020145975114616387087053199282235118584582466380$ with printed radius $3.93\,10^{-52}$. The sign-change brackets exhaust all roots of each tested Laguerre polynomial by its degree. `round2_audit.py` passed all three complex examples.
- The predecessor scripts `cert_slice.py`, `codex_check3.py` and `codex_cert3.py` also exited successfully. The qubit middle range used 2,017 leaves. The archived qutrit traversal used 5,557 leaves and printed `CERTIFIED 11111`, its **node** count. The archived `wq.py` grid self-test also gave unit mass and purity to $1.1\times10^{-14}$, while its one-photon Wigner norm was 1.42603468 against the exact 1.42612264. The early “cutoff 3 or general: no proof” entry in `STATUS.md` is historical. Its final round-2 entry gives the four-level scope.

## Independent exact test on four occupied levels

I used integer Fock matrix elements and positive radial weights to bound the **absolute Wigner integral directly**. This calculation imports only the Python standard library. Its integrals reduce to factorials and rational square-root bounds.

Take the polynomial coefficient vectors $p=(1,1+i,-1+2i,8)$ and $q=(2-i,-1+i,i,8)$. For an ensemble of these unnormalized vectors, let $n$ be the sum of their Fock squared norms, and sum their unnormalized projectors before dividing by $n$. The two-vector example has rank two and weights $397/790,\ 393/790$ on the normalized rays. Write $F$ for its summed Wigner polynomial and $\mathcal G=\mathbb E\sqrt{\sum_s|P_s(Z)|^2}$. The homogeneous gap is $\mathcal G^2-\mathbb E|F|$. For each radius the norm of the third Fourier coefficient of the vector $(P_s)_s$ is at most its mean norm. Thus $\mathcal G^2\ge(9\pi/2)\sum_s|p_{s,3}|^2$.

For the upper bound, $u=|Z|^2/2$ has density $e^{-u}$. Split unity into the four positive weights $w_j={3\choose j}e^{-ju/4}(1-e^{-u/4})^{3-j}$. For any displayed tilt $t_j$, Cauchy–Schwarz gives
$$
 \mathbb E[w_j |F|]\le
 \sqrt{\mathbb E[w_j e^{t_j u}]\,\mathbb E[w_j |F|^2e^{-t_j u}]} .
$$
Both factors are rational since the angular mean of $|F|^2$ is a polynomial in $u$. The integer recursion for a matrix unit is $T_{0j}=\bar z^j,\ T_{i+1,j}=zT_{ij}-jT_{i,j-1}$, obtained by commuting a ladder operator through displaced parity, or by differentiating its exponential generating function. Equal angular frequencies survive in the square. The code rounds the four square roots upward using integer square roots. In `lap(s)`, the transform parameter includes the unit rate of the density of $u$. The rational lower bound on $\pi$ follows from Machin's identity and the alternating arctangent series.

| Input | $n$ | Upper bound on $\mathbb E\lvert F\rvert$ | Certified homogeneous gap exceeds |
|---|---:|---:|---:|
| $p$ | 397 | 897.634523 | 7.12019 |
| $q$ | 393 | 887.088246 | 17.66647 |
| $p,q$ | 790 | 1775.199691 | 34.30974 |

The rank-two row integrates the summed Wigner polynomial directly. These are exact certificates at the specified inputs. The chart traversals supply the universal quantifier.

<details>
<summary>Reproducible independent Python check</summary>

```python

from collections import defaultdict
from fractions import Fraction as Q
from functools import cache
from math import comb, factorial, isqrt

@cache
def unit(i, j):
    if i == 0:
        return {(0, j): 1}
    out = {(m+1, n): v for (m, n), v in unit(i-1, j).items()}
    if j:
        for key, v in unit(i-1, j-1).items():
            out[key] = out.get(key, 0) - j*v
    return out

def verify(states):
    # Each entry of a vector is (real, imaginary), both exact integers.
    re, im = defaultdict(int), defaultdict(int)
    for p in states:
        for i, (a, b) in enumerate(p):
            for j, (c, d) in enumerate(p):
                for k, h in unit(i, j).items():
                    re[k] += (a*c+b*d)*h
                    im[k] += (b*c-a*d)*h
    assert all(re[m,n] == re[n,m] and im[m,n] == -im[n,m] for m,n in list(re))
    rad = defaultdict(int)
    for m, n in re:
        for k, l in re:
            if m-n == k-l:
                e = m+l
                rad[e] += 2**e*(re[m,n]*re[k,l]+im[m,n]*im[k,l])
    def lap(s):
        return sum(Q(v*factorial(h),1)/s**(h+1) for h,v in rad.items())
    upper = 0
    for j, t in enumerate(map(Q, ("5/8","7/8","1","13/16"))):
        w = [(-1)**i*comb(3,j)*comb(3-j,i) for i in range(4-j)]
        a = sum(v/(1+Q(i+j,4)-t) for i,v in enumerate(w))
        b = sum(v*lap(1+Q(i+j,4)+t) for i,v in enumerate(w))
        x = a*b
        assert x >= 0
        upper += Q(isqrt(x.numerator*10**12//x.denominator)+1,10**6)
    top_power = sum(p[3][0]**2 + p[3][1]**2 for p in states)
    gap = Q(9*333,2*106)*top_power - upper  # pi > 333/106
    n = sum(factorial(j)*(a*a+b*b) for p in states for j,(a,b) in enumerate(p))
    assert gap > 0
    return n, upper, gap

atan5_lower = sum(Q((-1)**i, (2*i+1)*5**(2*i+1)) for i in range(4))
assert 16*atan5_lower - Q(4,239) > Q(333,106)
p = [(1,0),(1,1),(-1,2),(8,0)]
q = [(2,-1),(-1,1),(0,1),(8,0)]
for ensemble in ([p],[q],[p,q]):
    print(verify(ensemble))

```

</details>

As a separate numerical test of the tighter charts, I formed the oscillator position wavefunction from $H_0,\ldots,H_3$, Fourier-transformed the polynomial in $\psi(x+s)\overline{\psi(x-s)}e^{2iks}$ using Gaussian moments, and integrated $\lvert W\rvert$ and the coherent overlaps on physical Cartesian midpoint grids on $[-12,12]^2$. The signed integral of $W$ differed from one by less than $1.1\,10^{-13}$. On the cubic coherent curve, compensated summation on the 384² grid gave scaled deficits $(1-8\pi\lVert W\rVert_1/M^2)/b^8$ of 0.302178, 0.294274 and 0.292316 at $b=1/4,1/8,1/16$, approaching $7/24=0.291667\ldots$. The table entries are $8\pi\lVert W\rVert_1/M^2$ and are numerical cross-checks.

| Polynomial coefficients in ascending order | $192^2$ | $384^2$ | $768^2$ |
|---|---:|---:|---:|
| $1,\,1/4,\,1/32,\,1/384$ | 0.999995389135 | 0.999995389133 | 0.999995389133 |
| $1/2,\,1,\,-1/3+i/5,\,-1/7-i/9$ | 0.887423 | 0.887047 | 0.887051 |
| $1/3,\,1/4+i/5,\,1,\,-2/5+i/3$ | 0.840542 | 0.839960 | 0.839966 |

I also sampled 64 full-coherence states per dominant coefficient, using Python’s `Random(261130969)`, setting the dominant coefficient to one, and drawing the other coefficients uniformly from the complex unit disk. I ranked each chart’s 64 values on the $96^2$ grid and reintegrated the largest at $384^2$. Those four refined ratios were 0.928255, 0.884517, 0.883148 and 0.842313 in chart order 0–3.

## Novelty and provenance

**Lines 13–21 — VALID WITH FIXES on attribution.** Gagatsos v1, submitted 23 November, gives the pure-state reduction and the all-state bound at $1/(4\pi)$. The sharp all-state constant remains conjectural. An arXiv title/abstract search turned up no subsequent proof of the arbitrary four-level result. OpenAlex listed zero citations at its 25 November update. An index count cannot settle priority. [Gagatsos, Propositions 1–2 and Conjecture 1](https://arxiv.org/html/2611.30969v1) · [OpenAlex](https://openalex.org/W7239408307)

- Physics-Workbench's 25 November sources already cover all photon-number-diagonal states, the single-rail qubit and mixtures of rays each on two of the levels $0,\ldots,5$. Its notebook also states the mixed finite-cutoff neighborhood, finite witnesses for strict violations and weak cubic-phase results. LAIF Theorem 2 treats pure-state local strictness at each fixed cutoff, with the same physical scaling after the area convention is converted. Its proof already has the power $2d+2$ in ordinary excitation amplitude. The weighted size $s=\max_j|p_j|^{1/j}$ in line 122 can be larger. [Diagonal manuscript](https://github.com/shunyaekam/Physics-Workbench/blob/dc7238dc9c63e7ff080ff77d084e983529326fdf/papers/phase-invariant-wigner.tex) · [25 November sparse-state coverage](https://github.com/shunyaekam/Physics-Workbench/blob/57e8c058/checks/optical-sprint.md) · [Mixed-state notebook](https://github.com/shunyaekam/Physics-Workbench/blob/6b40f88ba77a5e46422f2ae94c4f5cd644aff386/discovery/coherent-optimality.md) · [LAIF Theorems 1–2](https://github.com/ssenge/LAIF/blob/07b1488b8af974d77c8d970c85bdcb154497a0fd/laif/phase-space-negativity-local-maximality/README.md)
- The optimized **single-circle coefficient inequality** in lines 38–48 has prior art. For $A=|a_0|,\ B=|a_k|$, optimizing the witness gives $A+B^2/(4A)$ for $0<B\le2A$, and $B$ for $B\ge2A$, with the zero cases obtained by continuity. This is precisely the sharp Beneteau–Korenblum $H^1$ fixed-constant-term coefficient bound after norm normalization. The two-copy Gaussian substitution and its $PP''-(P')^2$ application are the parts specific to this draft. The source also covers higher angular modes. [Brevig, Grepstad and Instanes, Theorems 8 and 14](https://doi.org/10.1007/s40315-022-00469-x)
- The power in line 122 also admits a short deduction from the earlier quantitative Wehrl bound. For small $s$, choose $k$ with $|p_k|=s^k$. A coherent amplitude $|\alpha|\ge s/4$ has probability $\gtrsim_d s^{2d+2}$ above cutoff by monotonicity of the Poisson tail. For $|\alpha|<s/4$, the normalized level-$k$ amplitudes differ in modulus by $\gtrsim_d s^k$, uniformly in phase since $n=1+O_d(s^2)$. Either case gives squared trace distance to the coherent orbit $\gtrsim_d s^{2d+2}$. Apply the stability theorem and the finite-cutoff Wigner tail. This is my deduction from the earlier result. The explicit curvature witness, cubic radius and exact asymptotic coefficients have more specific content. [Frank, Nicola and Tilli, Theorem 3](https://arxiv.org/abs/2307.14089)
- The public Zenodo records API returned zero results for `"2611.30969"` and for `Wigner AND Husimi AND conjecture`. The cited DOI resolves to a restricted record created at 02:57:10 UTC on 26 November. Its public title, description and two hashes do not disclose a three- or four-level theorem. In the public arXiv, Zenodo and GitHub sources checked, I found no earlier proof covering all complex four-level coherences. Round 1 already claimed the whole qutrit sector locally. The main addition over that archive is the fourth occupied level and all its relative phases. Priority remains unestablished. [Zenodo record](https://zenodo.org/records/24547961)

The local draft was created at 10:24:20 UTC and last modified at 11:00:17 UTC. These timestamps leave the original model’s generation time unverified.

---

<details>
<summary>Archived round-1 referee report, cited by CODEX_ROUND2.md</summary>

# Referee report on the finite-cutoff Wigner–Husimi inequality

26 November 2026. **The global three-level result is VALID WITH FIXES. The claim of no overlapping prior work is INVALID.** All 5,557 terminal boxes pass, the mixed-state deduction is sound, and I found no counterexample or fatal mathematical step. Two statements about floating-point errors need correction. The fixes below justify the existing padding on the reproduced run. The contribution that survives the priority check is the global result for states with genuine three-level coherence.

## Verdicts

Line numbers refer to `CODEX_ROUND.md`. A cutoff of three levels means \(|0\rangle,|1\rangle,|2\rangle\), hence \(d=2\) in Section 2.

| Lines | Claim | Verdict and reason |
|---|---|---|
| 3, 7, 11 | Gagatsos’s conjecture, the weaker bound, and the quantitative Wehrl input | **VALID.** The normalization, hypotheses and interpretation of Appendix D agree with the primary sources. |
| 9 | Absence of relevant follow-up work | **INVALID.** The fatal omission is a dated public proof of the same pure-state local theorem by the same method. A second repository also covers all three two-level faces of the proposed global theorem. |
| 15–42 | Strict vacuum local maximum in each fixed finite cutoff, including mixed states | **VALID.** The distance estimate is uniform over coherent projectors, and the Wigner tail decays faster than the positive power in the Husimi deficit. The radius may depend on the cutoff. |
| 46–66 | Phase-space formulas and the \(b^6/2\) tangent-curve deficit | **VALID.** The two Gaussian scales, the norm of the unnormalized state, the sign of the ratio correction and its coefficient all check. |
| 70–95 | Explicit punctured neighborhood, square-root truncation and root-separation test | **VALID.** The bounds include collisions, loss of degree and the outer Gaussian tail as specified below. |
| 99–152 | Three coefficient charts, interpolation, support plane, cellwise upper bound | **VALID.** The charts cover every pure state. The interpolation inequalities and the Gaussian cell integration point in the required directions. |
| 156–165 | Binary64 error justification | **VALID WITH FIXES.** Line 158 needs an absolute-error rule for signed expressions. Line 160 needs a justification of the range of the converted moments. Neither correction consumes the padding. |
| 167–182 | Completed finite cover and auxiliary checks | **VALID.** Counts, decisions, minimum grid margins and fingerprints reproduced. The Fock checks test one-sided enclosures. |
| 3, 184–186 | Global three-level inequality, unique vacuum equality, and scope | **VALID WITH FIXES** for the computer-assisted theorem, inheriting the arithmetic corrections. **VALID** for the mixed-state implication and equality argument. The unrestricted conjecture remains open in the sources reviewed. |

## Derivation audit

**Lines 7–42, equations (1)–(3).** Gagatsos’s Proposition 1 gives the pure-state reduction and Proposition 2 gives \(1/(4\pi)\). Section VII(i) poses the local question. Appendix D, Corollary 2(c), tests Eq. (39) on arbitrary two-mode wavefunctions. This resolves the uncertainty in `STATEMENT.md` line 25. Frank–Nicola–Tilli’s Theorem 3 takes every positive trace-one operator and a continuous nonlinear convex \(\Phi\) on \([0,1]\) with \(\Phi(0)=0\). It uses the full trace norm. The choice \(-\sqrt u\) satisfies these hypotheses, and its integral is finite in each cutoff. The coherent measure is \(dx\,dp/(2\pi)\), so \(\int\sqrt u=M/\sqrt{2\pi}=2\) at the vacuum. Squaring \(2+cD^2\) and dividing by four gives (1), including the sign and constant. [Gagatsos, original paper](https://arxiv.org/html/2611.30969v1) · [Frank–Nicola–Tilli, Theorem 3](https://arxiv.org/abs/2307.14089v3)

If \(D_z<\varepsilon/2\), the triangle inequality forces \(2|z|\ge\|\sigma_z-\rho_0\|_1>\varepsilon/2\). The projection onto \(S_d^\perp\) then detects the coherent state's Poisson tail. Its derivative is nonnegative, so evaluating the first tail term at \((\varepsilon/4)^2\) proves (2) even when \(z\) is large. Taking the infimum preserves the bound. The degree of each Wigner matrix element is \(m+n\le2d\), as in `wq.py`. On the inner disk its perturbation relative to the vacuum is at most \(1/2\). On the complement, a polynomial times \(e^{-r^2}\) has integral \(O_d(e^{-R^2/2})\). Since \(R\asymp_d\varepsilon^{-1/(2d)}\), (3) follows. Comparing this with \(\varepsilon^{4d+4}\) gives strictness for all sufficiently small nonzero \(\varepsilon\), including tangent directions. This completes the heuristic at `STATUS.md` lines 14–19. It supplies no cutoff-independent neighborhood.

**Lines 46–66, equations (4)–(6).** The Fock vector is \((a,b,\sqrt2c)\). The Husimi overlap uses \(\bar\alpha\), while displaced parity uses \(\sqrt2(x-ip)\). With their respective Gaussian weights both induce \(Z=X+iY\) with independent unit-variance coordinates. Expanding the cross term gives \(2\Re(\bar b c z)(|z|^2-2)\). The diagonal quartic has constant \(2|c|^2\). The identity \(\mathbb E F=n\) follows from \(\mathbb E|Z|^2=2,\ \mathbb E|Z|^4=8\). Setting \(c=0\) recovers the negative disk and the Husimi normalization in `PROOF.md` steps 1–2. On \(P=1+bz+b^2z^2/2\), squaring the proposed Taylor polynomial verifies the first four square-root coefficients. The nearest branch points in \(w=bz\) have modulus \(\sqrt2\), so Parseval has a uniform \(O(|w|^8)\) remainder for \(|w|\le1/2\). Replacing truncated moments by full Gaussian moments introduces an exponentially small error. With \(n=1+b^2+b^4/2\), the terms through \(b^4\) cancel and \(G^2/n=1+b^6/2+O(b^8)\). The Wigner tail in (9) makes the normalized ratio \(1-b^6/2+O(b^8)\).

**Lines 70–95, equations (7)–(10).** The first four coefficients of \(\sqrt P\) are \(1,b/2,e/2,-be/4\). The constant survives at every radius because the mean of \(P\) is 1. The relative Gaussian tail of its \(2k\)-th radial moment is \(e^{-y}\sum_{j=0}^{k}y^j/j!\). Thus \(G_3-T\ge1\) and (7) can be squared. In (8) the cancellation is \(t^2/4+4|e|^2-2|c|^2=2|\delta|^2\). The retained cross terms contribute \(8t|e|^2\). On the stated disk \(|P|\ge23/128\) exceeds \(|P'|\le39/256\). Integrating \(|P'|^2\) on the outer radial tail gives (9). If \(|\delta|<s^3/8\), then \(t>s^2/2\) and \(|e|>s^2/16\). Otherwise \(2|\delta|^2\ge s^6/32\). The penalties \(2G_3T+2K\) total at most \(10e^{-y}\). The worst endpoint of the comparison is \(y=200/9\), since \(y^3e^{-y}\) decreases there.

The maximum modulus of the two reciprocal roots gives (10). For separation \(J>4\), if the nearer distance lies between \(1+1/(J-3)\) and 2, the logarithmic derivative is bounded by \((J-3)/(J-2)+1/(J-2)=1\). For two distances at least 2 the bound is immediate. With one finite root there is only one summand. Repeated roots use the two-distance bound. In `codex_cert3.py` lines 159–211 the discriminant numerator and \(|c|\) denominator are bounded in opposite directions for the separation lower bound. The solver declines a nonpositive Wigner radius. A box whose analytic test fails is passed to the grid or subdivided.

**Lines 99–133, equations (11)–(12).** After scaling, phase and rotation make \(a,b\) real in charts 0 and 1 where needed. In chart 2 the alternate rotation reverses \(b\), and conjugation reverses its imaginary part. This also covers zero coefficients and ties. Let \(p=\sum\lambda_i p_i\) with the box's product weights. The quadratic identity is pointwise. Taking negative parts costs \(\sum\lambda_i(F_{p_i-p})_+\), whose integral is bounded using \(1,2,8\) for the moments of \(1,|Z|^2,|Z|^4\) and the extra \(2|c|^2\). Subtracting the exact variance of \(n\) gives penalties \(1,3,18\) for \(a,b,c\). These are the three chart-specific tuples in the program. Each cell witness of modulus at most one gives a linear lower bound, also after discarding the exterior of the integration square. For any \(T_0\ge0\), \(G^2\ge2T_0G-T_0^2\ge2T_0\ell-T_0^2\). The midpoint chosen for \(T_0\) is admissible. Strict vertex inequalities extend to the closed box by their product weights.

**Lines 135–152, equation (13).** Expanding \(P(m+q)=A+Bq+cq^2\) gives the printed identity, including the sign in \(L\). On the square, \(|q|\le h/\sqrt2<3h/4\). Dropping the positive square gives the lower endpoint, and dropping the negative radial term gives the upper one. The integration-by-parts recurrence and independence of the two conditional coordinates give exactly the real, imaginary, cubic and quartic moment arrays in `codex_cert3.py` lines 45–79 and 123–130. On a sign-changing cell the chord majorizes \([-F]_+\). Lowering the mean can only raise the resulting bound. Capping the chord at \(-l\) is safe. A wholly negative cell uses the negative conditional mean. Outside the square the nonnegative integrand can be bounded on the larger radial tail \(|Z|\ge8\). The coefficient there is at most \(2+8\cdot2(1+32)=530\).

**Lines 156–165, arithmetic corrections.**

1. A chain with signed additions can lose arbitrarily large *relative* accuracy near cancellation. Use a bound by \(\gamma_k\) times the **sum of the absolute expanded terms**, with input errors added separately. This follows by distributing the rounded operations before taking absolute values. For \(F(m)\), the componentwise sums for \(A,B\) are at most 273 and 33, so the expanded sum is at most \(2(273)^2+2(33)^2+4<2^{18}\). The expression for the conditional mean has the same conservative bound. The paths in lines 72–79 and 99–130 are shorter than 64 roundings including repeated factors from squaring. At most two converted input moments enter a monomial. Then \(2^{18}(\gamma_{64}+2^{-47})<2^{-27}\) is an **absolute** error. For the cell endpoints, \(|\Delta L_\mathrm{Re}|,|\Delta L_\mathrm{Im}|<2^{-29}\). Their contributions are multiplied by \(h\le1/4\). The norm routine has two squares, an addition and a square root, with depth three along each input path. The norm perturbations in \(|A|,|B|\) enter with \(d\le3/16\). Including the rounded endpoint additions keeps the total below \(2^{-25}\), within the \(2^{-22}\) pad.
2. The code rounds the midpoint of an Arb ball, then checks its error. Exact representability of \(8^k\) by itself establishes no bound on that midpoint. I inspected **every stored conditional moment** on all three actual grids. The maxima of their absolute values over the run were respectively \(7.966168,\ 63.460139,\ 505.539182,\ 4027.270773\) rounded **up**, all below \(8^k\). Thus the conversion test gives the stated absolute errors. A portable derivation can instead use \(|v|\le8^k/(1-2^{-49})\) from the conversion test for a stored \(v\), or explicitly check \(|v|\le8^k\) at grid construction.
3. The phase witness uses bounded inputs, a denominator floor and a \(1-2^{-40}\) shrink. When the floor is active at very small coordinates, it bounds the norm directly. Otherwise the shrink dominates the relative norm error. For the signed support sum, \(256\gamma_{131072}<3.73\cdot10^{-9}\). The moment and tensor-weight errors still fit the \(2^{-26}\) radius. For the positive chord sum, \(\gamma_{65536+16}+2^{-46}<7.30\cdot10^{-12}<2^{-34}\). The chord subtractions operate on the **selected padded numbers**. The positive denominator exceeds \(2^{-22}\). Clipping preserves the upper estimate with the roundoff allowance, and the \(2^{-50}\) addend covers absolute underflow errors. Each accepted gap already includes these allowances. This reasoning assumes IEEE binary64 round-to-nearest and the shown NumPy operations. The result is a computer-assisted proof under these assumptions.

**Lines 165–186.** Bisection partitions each closed parent into two closed children with a shared face. A depth or box limit yields failure. In the observed traversal all three stacks drained. Strictness at the vacuum is correctly excluded by the analytic rule. For mixed states the triangle inequality for \(W\) and the integral triangle inequality for the vector \((\sqrt{p_iQ_i})_i\) give \(M(\rho)^2\ge\sum p_iM_i^2\). A nonvacuum density matrix has positive ensemble weight on a nonvacuum vector. Its strict gap survives averaging. This is the argument of `PROOF.md` step 0 in the larger support.

## Reproduction

I ran `cert_slice.py`, `codex_check3.py` and `codex_cert3.py` with `nice -n 10` and `python3`, with bytecode writes disabled. I also reproduced the precise `OPENBLAS_NUM_THREADS=1 nice -n 10 timeout 600 … -B -u codex_cert3.py` command. All three checks exited 0. macOS denied the priority change and the verifier reported inherited **nice 15**. The run used arm64, Python 3.12.15, NumPy 2.5.5, python-flint 0.9.0, 200-bit Arb. The three hashes in `SHA256SUMS_codex.txt` and the six hashes at `STATUS.md` lines 25–30 matched.

| Chart | Local | Root tail | Grid 4 / 8 / 16 | Max depth | Smallest grid margin, rounded down | Pending / unresolved |
|---|---:|---:|---|---:|---:|---|
| 0 | 19 | 487 | 2,500 / 1,034 / 410 | 28 | \(3.8098490\cdot10^{-8}\) | 0 / 0 |
| 1 | 0 | 0 | 1,066 / 0 / 0 | 14 | \(7.2610272\cdot10^{-5}\) | 0 / 0 |
| 2 | 0 | 0 | 41 / 0 / 0 | 6 | \(0.0069635207\) | 0 / 0 |

The global verifier printed `CERTIFIED 11111`. This counts nodes in three binary trees, \(2(5557)-3=11111\). The grid margin bounds \(G^2-n-2K\) only on grid leaves. The earlier qubit certificate gave 2,017 middle intervals, minimum margin \(9.26776006089926\cdot10^{-5}\), and \(h(10)=0.169884802911812\). The auxiliary checker's rational curve coefficients, three one-sided Arb Fock endpoint tests and comparison with the older Laguerre evaluator passed. Its imports from the verifier matter when assessing independence. The older `search.py`, `coh.py` and `scan3.py` record sampled states and optimizer searches. Those data supply evidence on the sampled points.

In the earlier qubit proof the completed square gives a negative disk of radius \(1/\sqrt2\). Its angular integral yields the positive Bessel series, and the angular mean of \(|1+z|\) gives the positive incomplete-gamma series. In `cert_slice.py` the lower-gamma truncation is downward, the Bessel tail is upward, and the endpoint substitutions use the monotonicity of the full Husimi mean. The two terms of the large-\(y\) bound both decrease for \(y\ge10\). These checks account for the two regions outside the 2,017 intervals. I also reran the read-only `wq.py` and `slice.py` controls. The coherent-state check in the former gave a Wigner norm within \(1.4\cdot10^{-12}\) of one. For \(|1\rangle\) its default grid gave \(1.42603468\). The latter gave \(1.42612263885053=4e^{-1/2}-1\) there. Interior `slice.py` values included negligible imaginary roundoff (below \(10^{-85}\) in the printed values). Neither numerical evaluator is used in the interval proof.

## Independent check from scratch

I obtained a strict lower bound on a continuum that includes genuine three-level states with distinct roots. Write a monic Bargmann polynomial as \(P_v(z)=(z-w)^2+v\). For **every** \(w\in\mathbb C\) and \(|v|\le1/100\) I get
\[
G(P_v)^2-n(P_v)-2K(P_v)>1/25.
\]
The bound is homogeneous after restoring the squared modulus of the leading coefficient. It provides an independent test on a full-dimensional part of the quadratic parameter space, including arbitrarily large root centers. The reproduced certificate covers the remaining parameters.

Rotate \(w\) to \(r\ge0\), set \(Y=Z-r,\ U=|Y|^2,\ H=r^2+2,\ d=|v|\). At \(v=0\), \(G=H\), \(G^2-n=2\), and \([-F]_+=h(U)=[2-(U-2)^2]_+\). The Laplace transform of \(U\) is \((1+2s)^{-1}\exp[-r^2s/(1+2s)]\). Expansion gives a Poisson mixture of gamma densities with shape \(k+1\), scale 2 and mixing mean \(r^2/2\). The integral of \(h\) is \(A=8\sqrt2/3\). For \(k\ge1\) each density has supremum at most \(1/(2e)\), since the shape-2 density has that supremum and the others are its convolutions with probability densities. For \(k=0\), bound the exponential density above by its chord on \([2-\sqrt2,2+\sqrt2]\). Symmetry of \(h\) gives
\[
K(P_0)\le\max\left\{\frac{A}{2e},\,
 \frac A4\left(e^{-(2-\sqrt2)/2}+e^{-(2+\sqrt2)/2}\right)\right\}.
\]

For distinct roots, use the phase of \(Y^2\) as a Husimi witness. Then \(G(P_v)\ge H+\Re(vT)\), \(T=\mathbb E[\bar Y/Y]\). On a circle \(|Z|=s\) the angular mean of \(\bar Y/Y\) is \(1-s^2/r^2\) for \(s<r\) and zero for \(s>r\), by the geometric series. Hence \(T=1-(1-e^{-x})/x\), \(x=r^2/2>0\), with \(T=0\) at \(r=0\). Since \(e^{-x}\le(1-e^{-x})/x\le1\), one has \(|HT-r^2|\le2\). Using \(G^2\ge2HG-H^2\) and \(n(P_v)=|r^2+v|^2+4r^2+2\) gives \(G(P_v)^2-n(P_v)\ge2-4d-d^2\).

On \(U\ge4\), \(F_v\ge(U-d)^2-4U+2>0\). On \(U<4\), \(F_v-F_0=2\Re(\overline{Y^2}v)+d^2\ge-8d\). Thus \(K(P_v)\le K(P_0)+8d\). Combining the bounds gives \(2(1-K(P_0))-20d-d^2\). This standard-library checker evaluates the constants with rational arithmetic. I ran it from standard input.

```python
from fractions import Fraction as Q
from math import factorial

def exp_lower(x, order):
    return sum(x**j / factorial(j) for j in range(order + 1))

s_lo, s_hi = Q(7, 5), Q(99, 70)
assert s_lo**2 < 2 < s_hi**2
area = 8 * s_hi / 3
k0 = area / 4 * (1 / exp_lower((2 - s_hi) / 2, 4)
                 + 1 / exp_lower((2 + s_lo) / 2, 6))
kplus = area / (2 * exp_lower(Q(1), 4))
d = Q(1, 100)
assert (4 - d)**2 - 16 + 2 > 0 and 2*(4 - d) - 4 > 0
margin = 2*(1 - max(k0, kplus)) - 20*d - d*d
assert margin > Q(1, 25)
print(float(k0), float(kplus), float(margin))
```

It printed `0.8760707424429978 0.6962637362637363 0.04775851511400453`. The floats are for display after the exact comparison.

**Independent check of the physical normalization.** I also computed the *normalized* gap \(M^2/(8\pi)-\|W\|_1\) directly from the density matrix. For \(W\) I used \(D(2\alpha)\Pi\) in normal order. After extracting \(e^{-2|\alpha|^2}\), its \(mn\) entry is \(\sqrt{m!n!}\sum_{k\le\min(m,n)}(-1)^k(2\alpha)^{m-k}(2\bar\alpha)^{n-k}/[(m-k)!(n-k)!k!]\). For \(Q\) I used the coherent-projector matrix. Both traces were taken before applying the nonlinear operations. The independent Python implementation used only the standard library. It used \(N\) equally spaced phase angles and four-point Gauss–Legendre integration on each of \(N/2\) radial intervals covering \(0\le\sqrt{x^2+p^2}\le16\).

| State, given by \((a,b,c)\) before normalization | \(N=128\) | \(N=256\) |
|---|---:|---:|
| Vacuum | \(1.49\cdot10^{-11}\) | \(5.66\cdot10^{-14}\) |
| Tangent, \((1,1/8,1/128)\) | \(1.9148286\cdot10^{-6}\) | \(1.9148156\cdot10^{-6}\) |
| \(A=(1,33/128,(29+7i)/1024)\) | 0.00023360689 | 0.00023360702 |
| \(B=(3/4,1,(-2+3i)/5)\) | 0.17093896 | 0.17101834 |
| \(C=(1/4,(2+5i)/8,1)\) | 0.26707246 | 0.26713549 |
| \((2\rho_A+3\rho_B+\rho_C)/6\) | 0.55177161 | 0.55184280 |

The tangent prediction at leading order is \(b^6/2=1.9073486\cdot10^{-6}\). The vacuum row measures numerical integration error. The table supplies checks across all three charts and a mixed state.

## Smallest grid margin

A separate in-memory replay recording the minimizing box confirmed chart 0, density 8, \(b\in[1/4,33/128]\), \(\Re c\in[7/256,15/512]\), \(\Im c\in[3/512,1/128]\). I re-executed the rational check already present in the earlier version of this review. Its result on the **whole box** was \(G^2-n-2K>2.24556\cdot10^{-6}\). The following is the argument and replay code for that additional check.

Put \(\Delta=b^2-4c\). The rational inequalities below give \(|\Delta|<D=13/200\) and \(|\Re\sqrt\Delta|\le B=5/64\), since \(2|\Re\sqrt\Delta||\Im\sqrt\Delta|=|\Im\Delta|\) and \(|\Im\sqrt\Delta|^2\ge-\Re\Delta\). For either root \(r=2/(-b\pm\sqrt\Delta)\), its squared denominator is at most \(U=b_h^2+D+2b_hB\). Hence \(|r|>H=24/5\) and \(\Re r\le-2(b_l-B)/U<-2\). The roots are separated by more than \(13/2\). Logarithmic differentiation now gives \(F\ge0\) throughout the right half-plane and throughout \(|z|\le W=H-9/7\). For the disk, the nearer distance is at least \(9/7\) and, whenever it is below 2, the other exceeds \(9/2\).

The polynomial identity \(P'^2=4cP+\Delta\) yields
\[
 F\ge (|P|-2|c|)^2-|\Delta|-2|c|^2 .
\]
The remaining negative set occupies at most the *left half* of the Gaussian tail. Thus \(2K\le (D+2|c|_{\max}^2)e^{-W^2/2}\). For the Husimi side use the first four square-root coefficients on the zero-free disk of radius \(H\), as in (7)–(8). Every exponential upper bound below uses \(e^{-y}\le1/\sum_{j=0}^{40}y^j/j!\). The only float conversion is for printing after the exact assertion.

```python
from fractions import Fraction as Q
from math import factorial

bl, bh = Q(1,4), Q(33,128)
ul, uh = Q(7,256), Q(15,512)
vl, vh = Q(3,512), Q(1,128)
tlo, thi = bl**2, bh**2
c2 = uh**2 + vh**2
dmin, dmax = 4*ul-thi, 4*uh-tlo
D, B = Q(13,200), Q(5,64)
assert dmin > Q(1,25) and dmax**2 + (4*vh)**2 < D**2
assert (4*vh)**2 <= 4*B**2*dmin
U = thi + D + 2*bh*B
H = Q(24,5)
assert U*H**2 < 4 and U < bl-B
assert dmin > Q(13,2)**2*c2
W = H - Q(9,7)
yh, yw = H**2/2, W**2/2

def partial_exp(y, m):
    return sum(y**j/Q(factorial(j)) for j in range(m+1))

dlo, elo = tlo/2-uh, ul-thi/4
assert dlo > 0 and elo > 0
gain = 2*(dlo**2+vl**2) + 8*tlo*(elo**2+vl**2)
ehi2 = (uh-tlo/4)**2 + vh**2
k = (thi/2, 2*ehi2, 3*thi*ehi2)
loss_h = 2*(1+sum(k))*sum(v*partial_exp(yh,j)
          for j,v in enumerate(k,1))/partial_exp(yh,40)
loss_w = (D+2*c2)/partial_exp(yw,40)
margin = gain-loss_h-loss_w
assert margin > Q(2,10**6)
print(*(format(float(v), ".12g") for v in (gain,loss_h,loss_w,margin)))
```

The gain, Husimi loss, Wigner loss, and resulting lower margin printed as \(0.000150993582793,\ 9.68388345085\times10^{-6},\ 0.000139064138410,\ 2.24556093152\times10^{-6}\), respectively.

## Prior art and novelty

- **arXiv.** The submission history of 2611.30969 lists v1 on 23 November 2026. Its finite-cutoff samples and weaker constant agree with `STATEMENT.md`. A live title/abstract search for Wigner negativity and Husimi plus identifier and local-maximum searches yielded no earlier global three-level proof. FNT Theorem 3 supplies the quantitative Husimi bound used in Section 2. [Original record](https://arxiv.org/abs/2611.30969) · [Quantitative Wehrl bound](https://arxiv.org/abs/2307.14089v3)
- **GitHub, local theorem.** Theorem 2 of ssenge/LAIF already states strict local maximality on every fixed pure-state truncation. The path’s first commit is dated **25 November 2026, 00:01:09 UTC**. Its proof uses the same test function, coherent-state leakage above the cutoff and exponentially small Wigner tail. Its pure-state lower bound on \(D^2\) is even of order \(\varepsilon^{2d+2}\) in its amplitude convention. Its \(4\pi\) constant converts to \(8\pi\) with \(dx\,dp=2\,d^2\alpha\). It also reports a numerical sixth-order dip and three-level searches. [Dated commit](https://github.com/ssenge/LAIF/commit/07b1488b8af974d77c8d970c85bdcb154497a0fd) · [Theorems and proof](https://github.com/ssenge/LAIF/blob/07b1488b8af974d77c8d970c85bdcb154497a0fd/laif/phase-space-negativity-local-maximality/README.md)
- **Mixed-state locality follows from that pure theorem.** With \(q=\langle0|\rho|0\rangle\), the Hermitian matrix \(\sqrt\rho(P_0-qI)\sqrt\rho\) has trace zero, where \(P_0=|0\rangle\langle0|\). In the Fourier basis of any eigenbasis its diagonal vanishes. The nonzero vectors \(\sqrt\rho\,u_j\) therefore give an ensemble in which every normalized component has vacuum probability \(q\). All these pure components have trace distance \(2\sqrt{1-q}\) to the vacuum and enter the earlier pure-state neighborhood together. Minkowski gives strictness when \(q<1\). The draft offers a direct mixed-state proof.
- **GitHub, global subcases.** shunyaekam/Physics-Workbench has three dated manuscripts from **25 November 2026**. They claim the sharp bound for all photon-number-diagonal states, for arbitrary optical qubits on \(\{0,1\}\), and for mixtures of pure states each supported on at most two of levels 0–5. This overlaps `PROOF.md` and includes all three coordinate faces of the present qutrit theorem, including \(\{1,2\}\). A generic rank-one qutrit with three occupied levels cannot be a mixture of two-level pure states, since every vector in a decomposition of a rank-one state lies on the same ray. These public results leave a real gap for the new certificate. I checked the source statements and dated commits. This replay covered the certificates in the reviewed folder. [Diagonal states](https://github.com/shunyaekam/Physics-Workbench/blob/dc7238dc9c63e7ff080ff77d084e983529326fdf/papers/phase-invariant-wigner.tex) · [Single-rail theorem](https://github.com/shunyaekam/Physics-Workbench/blob/580708bdf1774f87317b1c6064eaef6f90055622/papers/single-rail-wigner.tex) · [All two-level pairs and verification scope](https://github.com/shunyaekam/Physics-Workbench/blob/a924c28f3fe9d7f3f7992ca778d1f16710070219/checks/optical-sprint.md)
- **Zenodo.** The public records API returned zero matches for the identifier or for Wigner + Husimi + conjecture. Direct lookup of the DOI in `STATUS.md` succeeded. Its public metadata identifies *Technical note YY-2026-05*, created 26 November 2026 at 02:57:10 UTC, with restricted files and hashes. The metadata leaves the theorem unspecified, so the timestamp cannot establish priority for the qutrit theorem. [Zenodo record](https://zenodo.org/records/24547961)

**Novelty judgment.** Credit the 25 November public work for finite-cutoff pure-state locality, the earlier qubit theorem and the two-level global subcases. The exact \(b^6/2\) coefficient on the specified curve, the explicit neighborhood, and a closed certificate for arbitrary three-level coherences extend the located sources. I found no earlier proof of the full three-level statement in the three services checked. This is a bounded search as of 26 November 2026.

</details>
