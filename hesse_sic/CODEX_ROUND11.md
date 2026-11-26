PARTIAL RESULT
Six-ray qutrit POVMs that split into three orthogonal equal-trace pairs pass at 83/100 for all complex orientations. The equatorial subfamily has exact threshold 144/169. Arbitrary-rank six-label POVMs within operator norm 3/500 per effect of the paired family pass at 1983/2500.
The sharp threshold over the full paired family, general five- and six-effect simulability at the Hesse value, and the unrestricted conjecture remain open.

# Codex round 11 · 26 November 2026

The last two rounds concentrated on a prescribed five-ray trace profile and its neighborhood. This round studies six rays. Pairing gives a product of Bloch disks whose finite rational enclosure needs no interpolation or trace flow. In the equatorial case, an explicit twelve-basis decomposition and a matching witness give an analytic endpoint.

## Scope and normal form

Suppose the six nonzero rank-one effects split into three orthogonal pairs with equal trace within each pair. If pair \(i\) has common trace \(w_i\), its sum is \(w_i(I-N_i)\), where \(N_i\) projects onto its normal line. Completeness gives \(2\sum_i w_i=3\) and \(\sum_i w_i N_i=I/2\). The square matrix of normal vectors scaled by \(\sqrt{2w_i}\) is unitary, so the three normals are orthogonal and every \(w_i=1/2\). In a coordinate basis label the pairs by the oriented edges \((0,1),(1,2),(2,0)\). On edge \((i,j)\) write \(Q_i=|i\rangle\langle i|+|j\rangle\langle j|\) and
$$
 B_i=z_i(|i\rangle\langle i|-|j\rangle\langle j|)
     +x_i(\gamma_i|i\rangle\langle j|+\overline{\gamma_i}|j\rangle\langle i|),
 \qquad E_{i,\pm}=(Q_i\pm B_i)/4 ,
$$
where \(x_i^2+z_i^2=1\), \(x_i\ge0\), and \(|\gamma_i|=1\). Swapping the two labels within an edge makes \(z_i\ge0\), with a phase sign change if needed. Diagonal unitary conjugation sets the first two \(\gamma_i\) to 1 because those edges form a tree. A zero coherence puts no restriction on the gauge. The third phase can be arbitrary.

## A uniform certificate at \(83/100\)

Enclose each \((x,z)\) in the intersection of the first quadrant with five half-planes. The center constraint is \(x+z\le99/70\). For \(u=1/13,6/25\), let \(a=(1-u^2)/(1+u^2), b=2u/(1+u^2)\). The other four constraints are \(ax+bz\le1\) and \(bx+az\le1\) for each \(u\). The inclusions follow from Cauchy–Schwarz and \((99/70)^2>2\). Exact line intersections give seven vertices including zero. The region is bounded since both coordinates are nonnegative and their sum is bounded.

Write a complex phase as \(x+\mathrm{i}\sqrt3\,y\). To enclose \(x^2+3y^2\le1\), use inequalities \(ax+3by\le d\). The initial physical normals are \((a,b,d)=(1,0,1),(c,\pm e,1),(1,1/3,97/84)\), where \(u=2/27\), \(c=(1-3u^2)/(1+3u^2)\), \(e=2u/(1+3u^2)\). Include their rotations by multiples of \(\pi/3\). The map on \((a,b)\) is \(((a-3b)/2,(a+b)/2)\). Each constraint satisfies \(d>0\) and \(d^2\ge a^2+3b^2\). The intersection is bounded by the rotated normals of \((1,0,1)\), and exact intersections give 24 vertices in 12 conjugate pairs.

The noisy target \(\bigl(t(Q_i\pm B_i)/4+(1-t)I/6\bigr)_{i,\pm}\) is affine in each meridian variable and in the phase variable separately. Expanding independent convex coordinates therefore represents it as a convex combination of the product vertices. At a zero meridian, the effects at that edge are the average of any one nonzero meridian choice and the same choice with that pair's labels swapped, holding all other variables fixed. This argument can be applied at each zero edge. Simultaneous complex conjugation fixes the first two phases and maps the other 12 phase vertices to the checked 12. Thus \(6^3\cdot12=2592\) controls suffice. Each noisy control has completeness and trace \(1/2\) per label, even when its corresponding pre-noise matrix is virtual.

At \(t=83/100\) all 2,592 controls passed. CLARABEL proposes one mass and two free Hermitian blocks per triple, and one mass and one free block per binary branch. The final block is the branch mass times \(I\) minus the other blocks. The replay rounds to dyadics with denominator \(2^{36}\), fixes triple traces, adjusts the last branch mass to make the sum one, and assigns the five exact marginal discrepancies to binary branches \(\{i,5\}\) with compensating opposite blocks at label 5. A common integer scale represents all corrected entries in \(\mathbb Q(\mathrm{i}\sqrt3)\). The verifier recomputes the six marginals, all 35 branch sums, every mass, every triple trace, and both blocks of each binary branch. Sylvester's criterion checks all blocks with integers, with determinant cross term \(+2\operatorname{Re}(M_{01}M_{12}\overline{M_{02}})\). Acceptance depends on those exact checks.

A positive binary branch is simulated by measuring its common eigenbasis and routing according to the normalized eigenvalues. Each normalized triple is a three-outcome unit-trace qutrit POVM, which is projectively simulable by the qutrit lemma. This establishes the continuum result and permits any classical post-processing of the certified measurements. [Oszmaniec et al., Lemma 8](https://arxiv.org/html/1609.06139)

## Sharp analytic endpoint for equatorial pairs

Here \(z_i=0\) on every edge. For any choice of the three phases, set \(c=12/13\), \(s=5/13\), and \(t_*=c^2=144/169\).

**Simulation.** Choose two distinct edges \(A,B\) in order and a sign \(\epsilon=\pm1\), all 12 choices equiprobable. Let \(y\) be their shared coordinate and \(x,z\) the other coordinates of \(A,B\), respectively. Write \(\alpha\) for the phase on the directed edge \(xy\) and \(\beta\) for the phase on \(yz\), conjugating the original phase when reversing an edge. Define
$$
 u=s e_y+\epsilon c\,\overline\beta e_z,\qquad
 v=c e_y-\epsilon s\,\overline\beta e_z .
$$
The labelled orthonormal basis is \((e_x+\overline\alpha v)/\sqrt2,\ (e_x-\overline\alpha v)/\sqrt2,\ u\), with labels \(A_+,A_-,B_\epsilon\). For an edge effect, averaging over the singleton sign in the two choices with its edge doubled cancels all off-plane terms. For either label its two on-plane diagonals from these choices are \((1+c^2)/12\) each, its missing diagonal is \(s^2/6\), and its on-plane coherence is the original signed phase times \(c/6\). The two branches in which this label is the singleton add \(1/12\) to each on-plane diagonal and signed-phase coherence \(sc/6\). Since \(s^2=1-t_*\) and \(c(1+s)/6=t_*/4\), these are exactly the marginals of \(\Phi_{t_*}(E)\).

**Witness.** For label \(i,\eta\) take \(W_{i,\eta}=\eta B_i/2-\kappa(I-Q_i)\), with \(\kappa=9/20\). For a labelled basis let \(D\) be the sum of the three missing-coordinate probabilities and \(C\) the sum of the three signed, phase-aligned on-plane coherences. The witness value is \(C-\kappa D\), at most \(63/52\) in every branch.

- If a label is repeated twice, the score is \(-\kappa+\langle u|(W_B-W_A)|u\rangle\) for the remaining basis vector. Both operators have spectrum in \([-1/2,1/2]\), so the score is at most \(1-\kappa\). Using the same label three times gives \(-\kappa\). This covers repeated labels after refining any labelled projective measurement to a basis.
- If there is one label per edge, permute the basis columns to put each missing coordinate on the diagonal of its unitary \(U\). Write \(D=\sum_i|U_{ii}|^2\). The arithmetic-geometric mean bound on each coherence gives \(C\le(3-D)/2\). For rows \(j,k\), orthogonality bounds \(|U_{ji}U_{ki}|\) at the third column \(i\) by \(|U_{jj}U_{kj}|+|U_{jk}U_{kk}|\). Summing and applying Cauchy–Schwarz gives \(C\le\sqrt{2D(3-D)}\). For \(D\le1/3\) the tangent line to this concave square root at \(1/3\) has slope \(7/4>\kappa\). For \(D\ge1/3\) use the decreasing line \((3-D)/2-\kappa D\). The resulting bound in both regions is \(4/3-\kappa/3=71/60<63/52\).
- If one edge is doubled and the other is a singleton, rephase along their two-edge path so their phases are 1, absorbing the singleton sign into its phase. In order \(x,y,z\) take the common upper bound
  $$
   Z=\begin{pmatrix}
       c/2&0&0\\
       0&c(1+s)/2&(c^2-s)/2\\
       0&(c^2-s)/2&-\kappa s^2+sc/2
      \end{pmatrix}.
  $$
  For the doubled labels, \(Z-W_{A,\pm}\) annihilates \((1,\pm c,\mp s)\) and has positive definite leading \(2\times2\) block, since \(c/2>0\) and \(c^2(1+s)>1\). Hence its Schur complement is zero. For the singleton, \(Z-W_B\) has positive first diagonal and a trailing block with positive first diagonal and kernel \((s,c)\), so that block is positive semidefinite. Thus the score is bounded by \(\operatorname{tr}Z=63/52\).

The functional on \(\Phi_t(E)\) equals \(3t/2-\kappa(1-t)\), strictly increasing and equal to \(63/52\) at \(t=t_*\). This proves the upper bound and the exact endpoint for all equatorial phase choices. The rational script separately checks the common upper bound and expands the 12 bases for real and nontrivial Gaussian-rational phases. The formulas above establish the result for arbitrary unit phases.

## An arbitrary-rank neighborhood at the Hesse visibility

Let \(F\) belong to the paired family. Suppose an arbitrary-rank six-label POVM \(E\) satisfies \(\|D_i\|_{\mathrm{op}}\le3/500\) for every \(i\), where \(D_i=E_i-F_i\) after a common choice of ordering. Set \(t=1983/2500\), \(s_0=83/100\), \(\rho=1-t/s_0\), and \(R=18/25\). Use the simulated \(F\) at \(s_0\) with mass \(t/s_0\). The remaining unnormalized preimage under \(\Phi_R\) is
$$
 A_i=\rho I/6+(t/R)D_i+(1-t/R)\operatorname{tr}(D_i)I/3 .
$$
These matrices sum to \(\rho I\), and \(\Phi_R(A_i)=\Phi_t(E_i)-(t/s_0)\Phi_{s_0}(F_i)\). The trace bound \(|\operatorname{tr}D_i|\le3\|D_i\|_{\mathrm{op}}\) yields the exact lower eigenvalue bound \(\rho/6-(2t/R-1)(3/500)=2111/12450000>0\). Normalize by \(\rho\) and apply the reviewed round-8 arbitrary-rank bound \(0.72033>R\) for six labels. The comparison \(h<t\) follows by evaluating \(8x^3-6x-1>0\) at \(x=(6t-1)/4>1/2\), on the increasing branch containing \(\cos(\pi/9)\).

## Round-10 referee fixes carried forward

- The round-10 heavy sum has rank two since it is bounded by \(I\) and has trace \(2q>1\). With distinct heavy eigenvalues, equal Rayleigh quotients force the whitened pair onto the equator. At a degenerate planar eigenvalue choose an equatorial gauge. Diagonal rephasing changes only \(\psi\) within the heavy block. It also acts on the light \(U\) and makes its first column real.
- In the round-10 profile script the 12 vertices lie outside the circle, and their polygon circumscribes it. The stored imaginary coordinate is the physical imaginary part divided by \(\sqrt3\). The squared distances of the two edge types are \(1\) and \(160083/160000\). This supersedes the misleading comment in the hashed script.
- The round-10 twenty-frame probe calls the existing vstar_fast and gives sampled estimates. The indexed literature search does not establish priority. The independent referee confirmed the continuum theorem using the rational checks.
- The round-10 \(4/5\) replay requires the successful base segment run with identical mesh parameters. The flags *--mesh --audit --upgrade 4/5* reconstruct that mesh and check only the 594 new controls. Together the runs check 34,884 controls over 1,146 final leaves. The referee's priority request was denied by the sandbox, and the programs ran at inherited priority. These clarifications preserve the hashed files.

## Diagnostics, literature, and replay

Before the proof I sampled 31 paired frames using the existing full rank-vector SDP. The sample included five equatorial fluxes, six common-tilt cases and twenty general draws. Estimated thresholds ranged from \(0.8520710064\) to \(0.9835712655\). This search gave no Hesse violation and suggested \(144/169\). An initial coarser rational enclosure passed at \(4/5\) and left its first virtual control uncertified at \(41/50\). The finer enclosure above passes at \(83/100\).

On 26 November 2026 I checked the original conjecture, the recent certification hierarchy and the authors' code before starting the search. The subsequent novelty queries included “qutrit projective simulability six outcomes orthogonal pairs”, “equatorial coordinate planes”, “144/169”, and “0.852071”, with arXiv, Scholar/author terms and domain variants for Zenodo, GitHub including openai/math, Preprints.org, OpenReview, hexagonmath.org and ResearchGate. I found the original individual-measurement criterion, the Hesse conjecture and general simulation results, plus work on a different nine-outcome measurement with orthogonal pairs. I found no matching uniform six-ray bound or equatorial endpoint in the public sources inspected. Priority remains undetermined. [Cobucci et al.](https://arxiv.org/html/2508.03652v2) · [Brinster et al.](https://arxiv.org/abs/2511.04446) · [Kotowski and Oszmaniec](https://arxiv.org/abs/2501.09339) · [Authors' repository](https://github.com/GabrieleCobucci/POVM_simulation)

The exact full run took 81.3 seconds. Installed versions were CVXPY 1.9.3, CLARABEL 0.11.1 and NumPy 2.5.5. Context7 reported a quota error, so I checked the official constraint guide. The equatorial argument requires only rational arithmetic and the written inequalities. No Lean formalization or independent referee verdict for round 11. [CVXPY constraints](https://www.cvxpy.org/tutorial/constraints/index.html)

~~~sh
p='python3'
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
timeout 300 "$p" -Bu codex_round11_planes.py
timeout 10 "$p" -Bu codex_round11_equator.py
~~~

The unrestricted bracket remains \(438/625\le v_3\le (1+4\cos(\pi/9))/6\). A next step is to allow three coordinate-plane pairs with arbitrary diagonal pair sums and then remove the shared coordinate-plane assumption.

For the paired family itself, its worst-case threshold is between \(83/100\) and \(144/169\), inclusive. The upper endpoint follows by taking any equatorial member.
