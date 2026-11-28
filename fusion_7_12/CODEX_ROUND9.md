FULL PROOF DRAFT
The maximum success probability is exactly 7/12 for static passive five-mode fusion with one ancillary photon. A finite integer certificate closes the nonreciprocal case and gives strict inequality at support four or five.
No case of STATEMENT.md remains open in this computer-assisted draft. End-to-end independent reproduction and formal verification remain outstanding.

## Theorem and reduction

Two input dual-rail qubits are each maximally entangled with an untouched reference. A single ancillary photon and the two signal photons undergo an arbitrary complex \(U(5)\), followed by photon-number-resolving detection. A positive record succeeds exactly when its conditional reference state is maximally entangled, allowing record-dependent local bases. The maximum total probability of these records is \(7/12\).

Order output ports by decreasing ancilla intensities \(x_i\). Let \(a_i,b_i\) be their two signal-group weights, \(s_i=1-x_i=a_i+b_i\), \(\delta_i=a_i-b_i\), and \(L=\sum|\delta_i|\). Support counts positive \(x_i\). Write \(i\to j\) for a successful record with two clicks at \(i\) and one at \(j\). Reciprocity means both directions succeed on the same pair.

Round 2 proves the upper bound at support at most three. Round 8, using the corrected unequal-pair result of Round 7, proves it strictly at higher support with a reciprocal pair. The one-click bound \(P\le 2/3-L/12\) gives strict inequality when \(L>1\). It suffices to treat nonreciprocal circuits of support four or five with \(L\le1\). The method here projects the double-record Bell equations onto the ten real diagonals \((x_i,\delta_i)\). It covers real and nonreal circuits in the same calculation.

## Which directed doubles can contribute?

For an unordered pair form the two-by-two Gram matrices of its rail vectors in groups \(A,B\). Denote their determinants by \(m_A,m_B\). Rephase rows to make ancilla amplitudes nonnegative and write \(k=\sqrt{x_ix_j}\), \(\alpha=A_i^\dagger A_j,\ \beta=B_i^\dagger B_j\). Orthogonality gives \(\alpha+\beta=-k\). At a successful repeated port \(x_i,a_i,b_i>0\). Use local rail bases aligned to the repeated row. The bottom-right reference entry vanishes. For a positive Bell state the top-left entry then vanishes and the off-diagonal moduli agree. The permanent for \(iij\) gives, with \(t=\alpha/a_i,\ u=\beta/b_i\),
\[
t+u=-k/x_i,\qquad
m_A/a_i^2=m_B/b_i^2,\qquad
p_{iij}=x_i\sqrt{m_A m_B}.
\]
For example the top-left amplitude is proportional to \(c_j+ c_i(t+u)\). The squared off-diagonal amplitudes are \(x_i b_i m_A/(2a_i)\) and \(x_i a_i m_B/(2b_i)\).

The minor equality gives \(|t|^2-|u|^2=a_j/a_i-b_j/b_i\). Combining \(a_it+b_i u=-k\) with \(t+u=-k/x_i\) gives \(\delta_i(t-u)=k(1-3x_i)/x_i\). Taking the real part of \((t+u)\overline{\delta_i(t-u)}\) yields the necessary polynomial identity
\[
\boxed{2x_i\delta_i(s_i\delta_j-s_j\delta_i)
+(s_i^2-\delta_i^2)(1-3x_i)x_j=0.}\tag{1}
\]
This derivation covers \(\delta_i=0\) and \(x_j=0\) without division by either. A zero in (1) only retains a candidate direction. The proof never treats it as sufficient for success.

Every retained direction has the following upper bound on its possible success mass:
\[
4p_{iij}\le x_i\min\{1-x_i-x_j,\,
s_i s_j-\delta_i\delta_j-|s_i\delta_j-s_j\delta_i|\}. \tag{2}
\]
For the first entry, \(G_A+G_B\) has diagonal \((s_i,s_j)\), off-diagonal \(-k\), and determinant \(1-x_i-x_j\). For two positive semidefinite two-by-two matrices,
\(\sqrt{\det G_A}+\sqrt{\det G_B}\le\sqrt{\det(G_A+G_B)}\).
Indeed, after whitening an invertible \(G_A\), this reduces to \(2\sqrt{\lambda_1\lambda_2}\le\lambda_1+\lambda_2\) for the eigenvalues of the whitened \(G_B\). Continuity covers singular matrices. Squaring and using \(4\sqrt{m_A m_B}\le(\sqrt{m_A}+\sqrt{m_B})^2\) proves the bound. For the second entry use \(p_{iij}=x_i(b_i/a_i)m_A=x_i(a_i/b_i)m_B\) and \(m_A\le a_i a_j,\ m_B\le b_i b_j\). The resulting \(4\min(b_i a_j,a_i b_j)\) is the displayed expression.

Write \(u_{ij}\) for any upper bound on \(p_{iij}\), assigning zero to impossible directions. Summing the minor identities at a repeated port uses \(\sum_{j\ne i}m^A_{ij}=a_i\) and the corresponding identity for \(B\), by column orthonormality. The total successful double mass \(T\) therefore obeys
\[
T\le\min\left\{\sum_{i<j}\max(u_{ij},u_{ji}),\
\sum_i\min\left(\sum_{j\ne i}u_{ij},\,x_i(s_i-|\delta_i|)/2\right)\right\}. \tag{3}
\]
The first sum uses nonreciprocity. The second charges each successful double to its repeated port. Triple collisions have product reference states. Thus \(P\le D+T\), where \(D\) is the entire probability of three distinct outputs.

## Bounds used to certify leaves

The following are the inherited estimates used by the checker, with \(c=x_3,\ d=x_4\). Round 7 derives \(D=D_0+E\) from the collision moments and certifies \(F\le7/12\), strictly at support four or five:
\[
D_0=\tfrac38-\tfrac18\sum x_i^2(5-6x_i),\quad
E=\tfrac18\sum(1-6x_i)\delta_i^2,\quad
F=D_0+\tfrac12[x_1s_1+x_2s_2+c(x_1+x_2)].
\]
Round 5 excludes \(0<x_4+x_5\le1/625\) for the present nonreciprocal branch. Round 8 excludes at most four possible unordered success edges or at most two possible repeated ports, strictly even if every distinct record succeeds. Its two unused-edge estimates give
\[
P\le F+E-\max\left\{
 c\sum_i\delta_i^2/8,\
 (c-d)\bigl(|\delta_4-\delta_5|-2\sum_{i\le3}|\delta_i|\bigr)_+/2\right\}. \tag{4}
\]
For the second term, subtract the signed minor-degree identities at ports 4 and 5. Their common edge cancels. Top-to-bottom successes account for at most \(2\sum_{i\le3}|\delta_i|\) of the absolute cross-edge difference. Each remaining cross edge pays at least \((c-d)|m_A-m_B|/2\), as in the orientation-loss paragraph of Round 8. In particular (4) is usable before normalizing by \(L\). If \(8E\le c\sum\delta_i^2\), a leaf closes by the strict bound on \(F\). Also \(8E\le1/2\), since each sign of \(\delta\) has total magnitude \(L/2\le1/2\).

## Exact coverage of the continuum

Run the project Python with `-B verify_codex_round9.py`. It compiles `verify_codex_round9.cpp` locally with C++17 and abort-on-error undefined-behavior checking. All pruning uses integer endpoints in units of \(2^{-24}\). The regions between endpoints are continuous closed boxes. Signs, products, squares and quotients by the fixed scale are rounded outwards, including for negative products. In bounding \(D_0\), the minimum of \(x^2(5-6x)\) on an interval is at an endpoint, since its only interior turning point in \((0,1)\) is a maximum. The maximum of \(x(1-x)\) includes \(1/4\) whenever the interval contains \(1/2\).

The root contains every sorted intensity vector with \(x_i\le1/i\), using one-based indexing. Each \(\delta_i\) belongs to \([-1/2,1/2]\). Exchanging the signal groups permits \(\delta_5\ge0\). Intersections use sorted order, \(\sum x_i=1\), \(\sum\delta_i=0\), \(|\delta_i|\le s_i\), and the \(1/2\) budget of each sign. For a sum constraint, subtract the interval sum of all *other* coordinates from the required total. For a sign budget, subtract the lower bounds on consumption at all other coordinates. These operations preserve all physical points.

A box closes if it has no admissible points, an inherited strict exclusion applies, or (3) or (4) bounds \(P\) strictly below \(7/12\) throughout it. The implementation also tries the sum of the source caps in (3) before evaluating the directions. It discards direction \(i\to j\) if \(x_i=0\), zero lies outside the interval for (1), or (2) gives zero allowed weight. All other candidate directions can contribute independently up to their enclosed upper bounds in (3). Loosening these joint constraints is safe for an upper bound. In the code, `d8` bounds \(8D\) and directed weights bound \(4p\). An enclosed upper bound \(U\) on \(8P\) passes when \(3U<14\).

Every undecided box splits at a midpoint into two closed boxes covering their parent. Internal nodes require both children to pass. A node limit, depth limit, or unsplittable unresolved interval returns failure. The successful runs were:

| Root | Nodes visited | Certified leaves, including empty boxes | Maximum depth |
|---|---:|---:|---:|
| \(x_5=0\) | 2,516,713 | 1,258,357 | 88 |
| \(x_5\ge0\) | 7,614,217 | 3,807,109 | 93 |

The second run includes the first root's boundary. Leaves at \(x_4+x_5=0\) are assigned to the support-at-most-three theorem. Strictness here applies when \(x_4+x_5>0\). This proves the remaining nonreciprocal case. Together with the reciprocal and low-support theorems it gives the unrestricted upper bound. For the reverse inequality, the published one-photon construction attains \(7/12\). The driver also checks an explicit five-mode unitary over all 35 occupations, with 20 positive Bell records summing to \(7/12\). [Bartolucci et al., §VII.3](https://arxiv.org/html/2106.13825#S7.SS3)

## Referee fixes, verification and novelty

The Round 8 referee requested one missing scale argument. If \(A\) bounds a normalized correction on a cell, then \(P\le F+(L^2/8)A\le\max\{F,F+(2/25)A\}\) for \(0<L\le4/5\). This covers both signs of \(A\); the existing independent bound controls \(F\). The new driver asserts all four individual masses \(16/625\) in the complex reciprocal fixture and computes \(S_k=0\) from the two rail minors at each incident top edge, alongside \(\delta_k=-1008/12025\). It also checks (1) and (2) against exact permanents, including an unbalanced, full-support directed double of weight \(1/63\). The independent in-session audit rederived (1) and (2) and checked the interval logic. A separate end-to-end referee replay of this round is pending.

Novelty re-check, 2026-11-27. Searches combined “generalized fusion”, “one ancillary photon”, “five modes”, “7/12”, “optimality”, and “upper bound” across indexed arXiv, Zenodo, GitHub, OpenReview, Preprints.org, Hexagon, ResearchGate, Scholar and Mainz results. The direct Zenodo API request was unavailable. Schmidt and van Loock give the numerical optimization and accompanying simulator. Recent work on auxiliary Schmidt rank concerns Bell-label readout, and the pairwise qudit-fusion result uses a different resource model. This bounded search located no earlier proof of the upper bound for this precise five-mode problem. Public priority remains undetermined. [Schmidt and van Loock, §III.1](https://arxiv.org/html/2410.20261v1#S3.SS1) · [Companion simulator](https://github.com/schmidtfrk/GeneralizedFusions) · [Auxiliary Schmidt rank](https://arxiv.org/abs/2606.24591) · [Pairwise qudit fusion](https://arxiv.org/abs/2606.29432)
