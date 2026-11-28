PARTIAL RESULT
The unrestricted maximum is strictly below 11/18. The 7/12 converse holds for every real circuit with a reciprocal pair, and for balanced reciprocal pairs of real Gram at support four even with complex tail mixing.
The three-port construction attains 7/12. The unrestricted converse at support four or five remains open.

## Charging each unordered pair of detectors once

This round changes the counting method. A successful double has a symmetric two-rail minor weight times the intensity of its repeated port. Charging the pair once avoids counting both orientations. All statements concern positive Bell records in the static five-mode model of STATEMENT.md.

Order the ports by decreasing ancilla intensity, indexed from 1. Use the Round 6 row notation \((A_i^T,B_i^T,c_i)\), squared norms \(a_i,b_i,x_i\), signed imbalance \(\delta_i=a_i-b_i\) and \(D_1=\sum_i|\delta_i|\). For \(G=A,B\) write \(m^G_{ij}=|\det(G_i,G_j)|^2\), and put
\[
 q_{ij}=(m^A_{ij}+m^B_{ij})/2,\qquad w_{ij}=\sqrt{m^A_{ij}m^B_{ij}}.
\]
Column orthonormality gives \(\sum_{j\ne i}m^G_{ij}=\|G_i\|^2\) by resolving the component perpendicular to \(G_i\). Hence \(\deg_i=\sum_{j\ne i}q_{ij}=(1-x_i)/2\) and \(\sum_{i<j}q_{ij}=1\).

For a successful \(iij\), in local bases aligned with \(A_i,B_i\) the lower right reference entry vanishes. Both off-diagonal squared moduli equal \(p_{iij}/2\). The repeated-row formula in Round 6 gives
\[
 p_{iij}=x_i(a_i/b_i)m^B_{ij}=x_i(b_i/a_i)m^A_{ij}=x_i w_{ij}\le x_i q_{ij}.
\]
A zero rail norm or zero \(x_i\) precludes positive double success at \(i\). Triples always fail. The probability \(D\) of three distinct ports is
\[
 D=D_0+E,\qquad D_0=3/8-\sum_i x_i^2(5-6x_i)/8,\qquad E=\sum_i(1-6x_i)\delta_i^2/8.
\]
Indeed Round 6 gives \(D=1-\sum_i[(1/2-3x_i)a_i b_i+x_i(1-x_i)]\). Substitute \(4a_i b_i=(1-x_i)^2-\delta_i^2\).

A reciprocal pair has both \(iij\) and \(ijj\) successful. Without such a pair, double success is at most \(\sum_{i<j}x_i q_{ij}\). Charge the first two degrees. The pairs inside the bottom three have total weight \(1-\deg_1-\deg_2+q_{12}\), and pair 45 can be charged at \(x_4\). Expanding gives
\[
 P\le F(x)+E-(x_2-x_3)q_{12}-(x_3-x_4)q_{45},\qquad
 F=D_0+[x_1(1-x_1)+x_2(1-x_2)+x_3(x_1+x_2)]/2.                 \tag{1}
\]
This counts all distinct records as potential successes.

On the ordered simplex \(F\le7/12\), with equality only at \(x=(1,1,1,0,0)/3\). Here is the rational certificate. Write \(V_k\) for the vector uniform on the first \(k\) ports; \(x=\sum_{k=1}^5 k(x_k-x_{k+1})V_k\) with \(x_6=0\). Average the following expression over all six permutations of its three vector arguments:
\[
 H(u,v,z)=3/8+[u_1+u_2-u_1v_1-u_2v_2+u_3(v_1+v_2)]/2
                   +\sum_i u_i v_i(6z_i-5)/8 .
\]
It is affine in each argument, and \(H(x,x,x)=F(x)\). For the symmetrized \(H(V_i,V_j,V_k)\) the only unordered triples reaching \(7/12\) are \(133,233,333\). The largest of the other 32 coefficients is \(83/144\). The verifier evaluates all 35 with exact fractions. Any positive coefficient on another vertex gives positive weight to its strictly smaller pure triple.

## The extra edge for a balanced reciprocal pair

At support four or five a reciprocal pair has \(x_1=x_2=1/3\) by Round 5. All other intensities are smaller, so this is the only possible reciprocal pair. In the balanced case its two rows satisfy \(a_i=b_i=1/3\). Equation (1) requires one extra charge \(x_2q_{12}\). Put \(c=x_3,\ d=x_4,\ e=x_5,\ s=d+e=1/3-c\). We prove
\[
                   F+cq_{12}-(c-d)q_{45}<7/12.                    \tag{2}
\]
Rephase the first two ancilla entries to \(1/\sqrt3\). By Round 6 the two rail overlaps are conjugates with real part \(-1/6\). For \(\omega=e^{2\pi i/3}\), independent rail unitaries put the two top rows in the form \(R_j=(A_j^T,B_j^T,1/\sqrt3)\), \(j=1,2\), with
\[
 A_j=(p\omega^j,r\omega^{-j})^T/\sqrt3,\qquad
 B_j=(r\omega^j,p\omega^{-j})^T/\sqrt3,\qquad p^2+r^2=1 .
\]
Indeed their Gram matrices agree with the prescribed ones when \((p^2-r^2)\sqrt3/6\) is the imaginary part of the A overlap. Positivity of the Gram matrices permits real nonnegative \(p,r\). Matching Gram matrices give the required unitaries. The same formula at \(j=0\) gives a formal third trine row \(R_0\). Together with \(H_1=(-r,0,p,0,0)\) and \(H_2=(0,-p,0,r,0)\), it gives an orthonormal basis of the tail subspace. The physical tail rows are a unitary \(V\) times this ordered basis. Let \((t,u,v)\) be its first row, so \(|t|^2=3c\).

Put \(g=pr\). The top minors give \(q_{12}=g^2/3\). On physical rows 4 and 5, the A and B determinants are the following linear forms in \((\bar t,\bar u,\bar v)\), up to a common factor \(\det V\):
\[
 (g,p^2/\sqrt3,r^2/\sqrt3),\qquad (g,-r^2/\sqrt3,-p^2/\sqrt3).
\]
These coefficient vectors are the signed two-row minors of the tail basis. The formula follows by Cauchy–Binet and the first-row cofactor identity for \(V\). The mean squared modulus dominates the squared modulus of the mean. Using \(|z+h|^2\ge |z|^2/2-|h|^2\) and \(|u-v|^2\le2(1-3c)\) gives
\[
 q_{45}\ge 3cg^2/2-(1-4g^2)s/2.                                 \tag{3}
\]
The resulting upper bound on \(cq_{12}-(c-d)q_{45}\) is affine in \(g^2\in[0,1/4]\). At zero it is \((c-d)s/2\le s/6\). At \(1/4\) it is \(c/12-3c(c-d)/8<s/6\). Indeed, using \(d\le s\), the numerator \(2c-9c(c-d)-4s\) is at most \(-1/3+3s-18s^2<0\). Finally,
\[
 F=7/12-s/6+[s^2-5(d^2+e^2)-6(s^3-d^3-e^3)]/8
       \le 7/12-s/6-3s^2/16 .
\]
Since \(s>0\), this proves (2). At support four with real reciprocal Gram (\(p=r\)), the zero-ancilla tail row lies in the span of \(H_1,H_2\) and has equal rail weights. The remaining two tail imbalances are opposites and their intensities sum to \(1/3\). Hence \(E=0\) exactly, proving strict \(P<7/12\) in this class with arbitrary complex tail mixing.

## Global consequence

At support four or five, without a reciprocal pair or with a balanced reciprocal pair, (1)–(2) give \(P<7/12+E\). In particular a violation requires \(\sum_{x_i<1/6}(1-6x_i)\delta_i^2>\sum_{x_i>1/6}(6x_i-1)\delta_i^2\). The positive and negative imbalances each have absolute sum \(D_1/2\), so \(E\le D_1^2/16\). The unequal reciprocal branch obeys \(P\le223/384\), and support at most three obeys \(P\le7/12\). Thus every circuit satisfies both \(P\le7/12+D_1^2/16\) and the Round 6 bound \(P\le2/3-D_1/12\). Their intersection is \(D_1=2/3,\ P=11/18\). Strictness there follows from (1)–(2) or the stronger bounds in the other branches. The maximum is attained by upper semicontinuity on compact \(U(5)\), as established in Round 6. Therefore \(7/12\le P_{\max}<11/18\). The interval has width \(1/36\).

## Real interferometers with a reciprocal pair

For real circuits the balanced top overlaps have imaginary part zero. Independent real rail rotations or reflections realize the Round 6 trines \(u_0=(1/2,\sqrt3/2), u_1=(1/2,-\sqrt3/2), u_2=(-1,0)\) at \(\alpha=\beta=1/\sqrt2\), relabelling the top pair as 0 and 1 in this paragraph. The tail rows have real coordinates \((t_k,h_k^T)\) in Round 6 Eq. (2). For each \(i=0,1\) take a real unit \(v_i\perp u_i\). For record \(iik\) both diagonal entries vanish and the off-diagonal entries are \(s_i+(v_i^Th_k)/6,\ s_i-(v_i^Th_k)/6\), where \(s_i=\pm t_k/(6\sqrt2)\). This follows from the repeated-row formula before Round 6 imposed unequal weights. For real entries with \(t_k\ne0\), success requires \(v_i^Th_k=0\) and has probability \(t_k^2/36\). The two lines spanned by the \(u_i\) are distinct, and \(h_k\ne0\) at support four or five. Thus a fixed nonzero \(t_k\) supplies at most one top double. The two reciprocal records weigh \(1/36\) each.

At support five all three \(t_k\) are nonzero. Count all distinct records, add the two reciprocals and at most \(1/36\) from the top-to-tail doubles, and bound tail repeated-port success by \(\sum x_k\min(a_k,b_k)\) as in Round 6. Substituting the two top rows gives \(P\le3/4-\sum_{\rm tail}\Psi_k\) with \(\Psi=(1/2-3x)ab+x\max(a,b)\). At \(D_1\le1\) the corrected scalar estimate below gives \(P\le149/288\). For \(D_1>1\) the one-click bound gives strict \(P<7/12\). Support four follows from \(E=0\) above, lower support from Round 2, and the unequal reciprocal case from the referee's correction. Real circuits with no reciprocal pair are still open.

## Round 6 referee corrections

The former \(671/1152\) cap is not sharp. The referee proves \(223/384=7/12-1/384\) for every unequal-weight reciprocal pair at support four or five. Its actual optimum is unknown. For tail imbalances clipped at \(1/2\), keep \(\phi(x)=x^2(9-6x)\) in Round 6's estimate. If \(m\) of the three tail intensities are below \(1/14\), with sum \(z\), the lower bound on \(\sum\Psi\) is \(5/24+\sum\phi/8-m/32+7z/16\). For \(m=0\) convexity gives \(20/81\). For \(m=1\) the convex lower bound using \(\phi(z)+2\phi((1/3-z)/2)\) has slope \(1/8\) at zero and minimum \(67/288\). For \(m=2\) the earlier quadratic gives \(91/384\). The uniform \(67/288\) in Round 6 Eq. (5) gives \(55/96\). If \(h=D_1-1>0\), unclipping costs at most \(h/4\). The lines \(55/96+h/4\) and \(7/12-h/12\) meet at \(h=1/32\), proving the correction. Calsamiglia's detector-resolved two-input-photon POVM argument is a methodological precursor to the one-click marginal bound. [Calsamiglia, Eqs. (19)–(21)](https://arxiv.org/pdf/quant-ph/0108108)

## Exact checks, literature and next step

The verifier multiplies three single-photon polynomials independently of the minor formulas. It enumerated all 35 occupations for 19 exact circuits. These include both signs of the imaginary reciprocal Gram parameter, four- and five-port support, complex tail mixing, a real positive top-to-tail double, a full-support example whose only Bell record is a directed double of probability \(4/225\), and the attaining \(7/12\) control. It separately checks the 35 simplex coefficients and the referee constants. The circuit checks are regressions; the inequalities above carry the universal quantifiers. Run the prescribed project Python with \(-B\) and verify_codex_round7.py. The verifier uses SymPy 1.14.0 for exact radicals; Context7 reported its monthly quota reached, so the versioned official source and documentation were checked directly. A separate local read-only Sol review attempt stopped at app-server initialization with “Operation not permitted”. Round 7 has no independent referee verdict yet. [SymPy 1.14.0](https://github.com/sympy/sympy/tree/1.14.0)

Novelty re-check, 2026-11-27. Bartolucci et al. give the attainable \(7/12\) circuit. Schmidt and van Loock §III.1 explicitly describe numerical evidence for its optimality. A November 2026 paper on optimal measurement rounds treats adaptive encoded fusion of stabilizer blocks. [Construction, §VII.3](https://arxiv.org/html/2106.13825#S7.SS3) · [Original optimization, §III.1](https://arxiv.org/html/2410.20261v1#S3.SS1) · [Encoded measurement rounds](https://arxiv.org/abs/2611.22412)

Queries combined “one ancillary photon generalized fusion”, “7/12”, “11/18”, “upper bound”, “reciprocal”, “real interferometer” and “two rail minors”, including indexed searches across arXiv, Zenodo, GitHub, OpenReview, Preprints.org, Hexagon, ResearchGate and Scholar. The companion simulator repository was checked. No source located in this short search established the five-mode converse, the \(11/18\) bound or these reciprocal subclasses. Priority remains unestablished. [Companion repository](https://github.com/schmidtfrk/GeneralizedFusions)

For the remaining cases, (1) counts all three-distinct records. A counterexample would need \(E>0\) and enough successful distinct weight to spend this excess. A next attack is to lower-bound the failure probability of distinct records incident to the low-intensity ports carrying the positive terms of \(E\), keeping the two minor terms in (1).
