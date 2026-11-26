# Independent referee report on CODEX_ROUND2.md

26 November 2026. The highest-numbered manuscript is round 2. Its three mathematical results survive review. An independent exact certificate below proves the three-cycle upper bound on the entire closed weight simplex and identifies its equality case. The unrestricted \(3\times3\) value remains undetermined. One legacy exact-check script fails before completing its polynomial division.

## Verdicts

| Claim | Verdict | Finding |
|---|---|---|
| Exact \(c_p^{\rm sym}(m,2)\), \(1<p<\infty\), every \(m\ge2\), including the Frobenius cubic | **VALID** | Carptopus already gives the formula, constant and two-term attainment. The new dual argument proves sharpness at each gap. |
| Classification (5) of every extremal tuple in dimension two | **VALID** | Every nonzero original summand has rank one. A full-rank summand would force a nonunitary transport to be unitary. Line 68 needs the equality wording corrected below. |
| Dimension-free \(c_2^{\rm sym}(m,n)\le U=((1+\sqrt2)/2)^{1/4}\) | **VALID** | Both trace estimates hold for complex matrices and the factorization extends to singular polar data. Sharpness of \(U\) is undetermined. |
| \(L=\sqrt{3\sqrt2/4}\le c_2^{\rm sym}(m,3)\le U\) | **VALID** | The lower witness uses two terms. Carptopus already gives the sharp inequality on all totals of rank at most two. |
| Sharp \(L\) for weighted three-cycles with arbitrary summands, strict inequality for every invertible cycle, supremum \(L\) for fixed \(m\ge2\) | **VALID** | Only equal two-edge paths maximize the diagonal bound, up to scaling and permutation. Closing the path inside an existing summand gives the invertible limit. |
| Sharp dimension-two bound for reducible \(3\times3\) totals, sharp \(L\) for all monomial totals | **VALID** | The block-diagonal dual test allows summands that mix the reducing subspaces. |
| Account of the earlier proofs, lines 21–23 | **VALID WITH FIXES** | The second-branch trace correction is justified. The preprint's (1.5) is the optimized **norm** quotient. Its pre-maximization **squared** quotient appears in the proof of Corollary 1.2. |
| Legacy script as a complete executable check of the exact division | **INVALID** | The fatal step for `scripts/exact_R.py` is line 14. SymPy rejects the polynomial generator. The bound itself has the exact repair below. The round-two verifier passes. |

## Audit of the deductions

Line numbers refer to `CODEX_ROUND2.md`. Lines 3–11 agree with `STATEMENT.md` lines 7–16. A nonzero tuple has \(\operatorname{tr}D=\sum_j\|A_j\|_1>0\). Zero totals, zero summands and padding to a prescribed \(m\) cause no division or attainment problem.

**Lines 15–23 and the earlier proofs.** In Carptopus Proposition 2.1 a unitary rotation gives the traceless Hermitian \(X^*X-Y^*Y\) zero diagonal. This balances corresponding columns and preserves \(XY^*\). SVD refinement preserves \(T,D\) but can increase the term count. The two real rank-one blocks in (5.5) on the minimizing branch restore attainment for every original \(m\). In (3.12) the denominator is at least \(4(1-x^2)>0\). Substitution of \(z=h^2+x^2,\ r=hx\) verifies the factorization in (4.7). On the second branch the displayed direct sum has trace \(4\sqrt r+2e=8\sqrt r/(1+u)\). The preprint's stated \(4\sqrt r/(1+u)\) is \(\operatorname{tr}D\). For singular \(D\), positivity puts every nonzero left and right singular direction of every summand in its support. A one-dimensional support reduces the assertion to the scalar triangle inequality.

In `PROOF.md` L1 the maximizing unitary for \(|\operatorname{tr}(UM)|\) is the **adjoint** of the polar unitary of \(M\). L2–L5 give the claimed compression after ordering the diagonal of \(T^*T+TT^*\), as in `verify_lemmas.py` line 25. For L6 let \(y=c_*^2>1\) and \(\rho\) be the maximizing gap. The double zero gives \(f(P)=-(P-\rho)^2q(P)\). Direct evaluation gives \(q(1)=-4(y-1)/(1-\rho)^2<0\). Together with \(q(0)<0\), convexity proves the sign on the interval. In the lower witness \(\alpha-a=(b^2-a\gamma)^2/(4b^2\gamma)>0\), since \(\sqrt{\rho^2+(1-\rho)^2}>\rho\). These observations remove both decimal sign checks.

**Lines 27–56, duality and fixed-gap sharpness.** Balanced SVD terms add in both moduli. For each term the weighted trace is the arithmetic mean of the squared lengths of \(W^{1/2}x,W^{1/2}y\), and its weighted nuclear norm is their product of lengths. The trace-norm triangle inequality and Schatten Hölder give (1). With \(\|T\|_1=1\), Cayley–Hamilton gives the square-root identity. Subtraction of its diagonal entries gives \(r=|T_{11}|^2-|T_{22}|^2\). Expansion of the sandwich's Frobenius norm and determinant gives (2), including the nonnegative remainder. Doubling the normalization multiplies the squared certificate by four.

Direct multiplication in (3) gives \(XY^t=T_r\) and the stated \(D_r\). The column Gram difference has zero trace and zero off-diagonal, so the Hadamard rotation balances each pair. Strict convexity and divergence at both ends give a unique minimizing \(t_0\). The derivative divided by \(p\) at 1 is \((1-r)[(1-r)^{p-1}-(1+r)^{p-1}]<0\). At \(1/\sqrt r\) only the positive second term survives. The stationarity identity on line 52 gives \(u-v=u(1-t_0^{-2})/(1-r)>0\). The norming test and the constructed pair attain the same lower bound. At \(t=1\), \(D_r(1)=S(T_r)\). Strict improvement at \(t_0\) and the scalar and projection tests at \(r=0,1\) exclude both gap endpoints from a maximizer.

**Lines 58–79, scalar maximization and rigidity.** Stationarity gives \(2ry=(1-r)(1-y^p)\). The ratio \((1-y^p)/(2y)=r/(1-r)\) decreases strictly from infinity to zero. Substitution gives (4). For \(p=2\) both terms compared in line 64 are positive, since \(2r^3-3r^2+1=(1-r)^2(1+2r)\). Their squared difference is the printed cubic times \(2r(r-1)^2\). The cubic decreases strictly on \((0,1)\). At its root, \(R(\rho)=(1+\rho^2)(1+\rho)/(1+2\rho-\rho^2)\). I substituted this into \(R^3+16R^2-8R-10\) and cleared the denominator. Integer polynomial division by \(\rho^3-3\rho^2-\rho+1\) gives remainder zero. This recovers the unique positive squared constant of `PROOF.md`.

Line 68 should read **equality after discarding the remainder in (2)**. Equation (2) is an identity for every \(T\). Since \(u>v\), sharpness forces \(T_{22}=0\). The off-diagonal equation after fixing the phase of \(T_{11}\), followed by the trace-norm identity, yields \(T_r\) up to diagonal unitary conjugation. Hölder equality fixes the direction of \(D\), and its norm fixes the scale. For each balanced singular pair equality in
\[
\operatorname{Re}\langle ZW^{1/2}y,W^{1/2}x\rangle
\le \tfrac12(\|W^{1/2}y\|^2+\|W^{1/2}x\|^2)
\]
forces \(x=Fy\), with phase fixed. A full-rank summand would furnish an orthonormal basis carried to another by \(F\). Then \(Z^*W^{-1}Z=W^{-1}\), impossible for the displayed polar rotation because \(B>0\) and \(u\ne v\). Conversely \(R>0\) since \(T_r\) is invertible. Equation (5) gives \(FR=T_r\) and \(2D=FRF^*+R\), the same denominator as for the constructed pair. This proves both directions for the original summands.

**Lines 83–105, arbitrary dimension.** The positive SVD blocks have off-diagonal sum \(T\). Conjugating by \(\operatorname{diag}(U^*,I)\) changes it to \(A=|T|\). Diagonal regularization and compactness of the contraction ball justify the singular case. Inserting \(A=C^{1/2}JE^{1/2}\) twice gives \(z=\operatorname{tr}(JB_+JB_-)\) by cyclicity. Complex Hilbert–Schmidt Cauchy–Schwarz gives \(|\operatorname{tr}(MN)|\le\|M\|_F\|N\|_F\). The squared norms of \(B_+,B_-\) are \(x,y\), respectively. Setting \(U=I\) **in this trace calculation with \(C,E,J\) held fixed** gives \(a\le\operatorname{tr}(CE)\). Then \(\sqrt{xy}\le(tx+y/t)/2\) gives the first inequality of (6) because \(t/2-k=-u\). Skew-adjointness makes \((O-O^{-1})E\) orthogonal to \(E\). Positivity gives \(\langle OE,O^{-1}E\rangle\ge0\), hence \(\|E+u(O-O^{-1})E\|_F^2\le(1+2u^2)\|E\|_F^2\). Finally \(1+2u^2=k^2\), and the two Frobenius expansions on lines 100–104 give the asserted fourth root.

**Lines 109–132, interior cycle weights.** Both moduli of a weighted permutation are diagonal. Phases drop out of the singular values of every diagonal sandwich, which proves (7) even when summands mix all coordinates. Strict convexity of the Euclidean ball, concavity of the objective and positivity of the optimum give uniqueness of \(w\). Turning on a missing coordinate gains order \(\sqrt\epsilon\). Uniqueness and compactness justify the partial derivatives of \(B\). Degree-zero homogeneity makes the simplex multiplier zero. The two stationarity equations then give the proportionalities on lines 120–122. Substitution of \(a_{ij}=1-2s_k\) confirms line 126. Since \(w_i\) is proportional to \((1-s_i)^{-2}\), the three values of \(G\) coincide. Differentiation gives line 130. As \(24x-19<0\) on \([0,1/2]\), the quadratic has at most one zero there. Rolle's theorem excludes three distinct \(s_i\).

**Lines 134–167, remaining cycle cases.** For two equal edges the positive stationary point satisfies \(t^4+bt^3=2\). Substitution and differentiation give the displayed \(H,H'\). The last quartic is strictly increasing. The rational upper enclosure at its positive zero is below \(21/20\). The remaining endpoint and stationary values give the maximum only at \(b=0\). On the boundary the Hölder and scalar equality conditions are compatible. Differentiation gives the factor \(-3v^2(v-1)^3(v+1)\), so equality requires equal nonzero path weights. A single edge has \(N/B=1\). The factors on line 160 are balanced. Summing the two terms cancels the mixed entries, giving the claimed \(T,D\). The closing edge is orthogonal on both singular sides to the perturbed summand. The squared ratio on line 164 follows for \(\epsilon\ge0\), and the determinant is \(\epsilon\). Thus two actual summands suffice throughout the limiting construction.

**Lines 169–179, reducibility and remaining scope.** For \(T_2\oplus z\), scale the positive block tests by \(a,b\ge0\) with \(a^2+b^2=1\). Their sandwich trace norm is \(a\|\sqrt W T_2\sqrt W\|_1+b|z|\). Maximizing gives the Euclidean combination claimed on line 169, including zero blocks. The two-dimensional certificate comes from (1)–(3), so individual summands need not preserve the blocks. Every permutation on three letters outside the three-cycles decomposes into blocks of size at most two. The inequality proposed at line 179 would suffice by line 103. Its validity for all invertible irreducible totals remains unproved here. `STATUS.md` lines 33–39 give the correct mathematical scope. The earlier model-review attribution and historical timings have no role in these deductions.

## Independent exact check of the three-cycle theorem

This check uses two explicit dual tests and convexity. It covers the entire edge simplex without solving a stationarity equation for (7). Relabel and scale the edges to \(1,b,c\), with \(0\le c\le b\le1\). Vertex 0 joins the edges of weights \(1,b\). Write \(t=b^{1/3}\), \(N=\frac12\|(1+b,1+c,b+c)\|_2\), and \(g=(1+t^4)^{1/4}\).

A Frobenius-normalized diagonal test proportional to \((g^2,1,t^2)\) gives \(\|D\|_F\ge\ell_0=(g^5+ct)/\sqrt{2(1+t^4)}\). A second normalized test proportional to \((1,1,t^2)\) gives \(\ell_1=(1+(b+c)t)/\sqrt{2+t^4}\). Both are affine in \(c\) for fixed \(b\). Since \(N\) is convex in \(c\), it suffices to check \(N\le L\ell_0\) at \(c=0,b/2\), and \(N\le L\ell_1\) at \(c=b/2,b\).

At \(c=0\) the squared ratio is \(N^2/\ell_0^2=(1+t^3+t^6)/(1+t^4)^{3/2}\). Squaring the comparison to \(L^2\) gives
\[
9(1+t^4)^3-8(1+t^3+t^6)^2
=(1-t)^4(1+4t+10t^2+4t^3-2t^4+4t^5+10t^6+4t^7+t^8).
\]
The last factor is positive on \([0,1]\), since \(4t^3\ge2t^4\). Equality requires \(t=1\).

For the other three checks use \(K=53/50<L^2\) and \(g^5\ge1+5t^4/4+9t^8/100\). The latter follows since the second derivative of \((1+s)^{5/4}\) on \([0,1]\) exceeds \(9/50\). Below is the complete standard-library interval checker I wrote and ran. For \(c=fb\), \(q(t,f)=4N^2\). On each closed interval the checker evaluates the increasing positive part of each cleared inequality at the left endpoint and the increasing subtracted part at the right endpoint. A positive margin certifies \(N^2<K\ell_i^2\) for every real \(t\) in that interval.

~~~python
from fractions import Fraction as F

def q(t, f):
    return (1+t**3)**2 + (1+f*t**3)**2 + ((1+f)*t**3)**2

K, half, M = F(53, 50), F(1, 2), 4096
mins = [None]*3
for i in range(M):
    l, h = F(i, M), F(i+1, M)
    P = 1+F(7, 4)*l**4+F(9, 100)*l**8
    margins = [2*K*P**2 - q(h, half)*(1+h**4)]
    for f in (half, 1):
        margins.append(4*K*(1+(1+f)*l**4)**2 - q(h, f)*(2+h**4))
    assert min(margins) > 0, (i, margins)
    mins = [m if v is None else min(v, m) for v, m in zip(mins, margins)]
print(M, [round(float(v), 8) for v in mins])
~~~

Output was `4096 [0.02071659, 0.05189221, 0.00816189]`. All 12,288 inequalities were tested in exact rational arithmetic. Only the printed margins were rounded. Convexity now gives strict inequality for every \(c>0\). The explicit path witness establishes sharpness. This verifies the conclusion independently of the manuscript's interior stationary-point argument.

## Reproduction record

I invoked each script with `PYTHONDONTWRITEBYTECODE=1 nice -n 10 python`. The sandbox reported `nice: setpriority: Operation not permitted` and continued executing Python. A probe through the same wrapper read effective niceness **15**. The outcomes below were observed at that inherited priority.

| Script | Observed outcome |
|---|---|
| `scripts/codex_round2_verify.py` | Exit 0. Exact fraction tests passed. At 100-digit working precision the 12 dual identities, 4 stationary pairs, 18 polar tuples, 40 cycle tests and 3 witness values passed. Each of the 40 cycle tests uses a feasible diagonal weight. |
| `scripts/exact_R.py` | Exit 1 under SymPy 1.14.0. The discriminant and both zero minimal polynomials printed first. At line 14 a root of a polynomial in `P` is reused as a coefficient of a polynomial in that same generator, raising `PolynomialError`. The quotient and root diagnostics are never reached. |
| `scripts/exact_extremiser.py` | Exit 0. The minimal polynomial of \(R(\rho)-y_*\) was \(x\). The independently evaluated matrix ratio began \(1.0178984906691398705130915736170631972\). Line 14 disables the second minimal-polynomial computation with `if False`, so that particular output is numerical. |
| `scripts/verify_lemmas.py` | Exit 0. In 20,000 trials the largest L2 identity residual was \(5.68\cdot10^{-14}\). The final squared-ratio excess was at most \(-0.01243188\). |
| `scripts/codex_round2_search.py` | Exit 0. Eight real starts gave \(1.0298835709917475\), and four complex starts gave \(1.0298835557436408\). The corresponding smallest/largest singular-value ratios were \(9.12\cdot10^{-12}\) and \(1.50\cdot10^{-7}\). The factor model allows three terms. |

At intake, both SHA-256 manifests matched all listed files. At the closing check, the legacy manifest, the round-two manuscript and both round-two scripts still matched. Only `STATUS.md` differed from the round-two manifest after a concurrent round-three progress entry appeared. The highest-numbered manuscript was still `CODEX_ROUND2.md`, SHA-256 `56b5b1e863935a5201208626dfd72421139f8ec208970399c7e71b046959c1f8`. I also exercised the polar inequalities with fresh exact rational Gram examples, 20 each in dimensions 2, 3, 4 and 6. I used \(A=ZZ^t\) with alternating square and \(n\times(n-1)\) integer \(Z\), positive diagonal \(C\), \(E=AC^{-1}A\), and a rational Householder matrix times a cyclic permutation as \(U\). Scaling \(C,E\) reciprocally balances their traces. Both trace inequalities and the fourth-root bound passed for these trace-balanced data. The argument on lines 83–105 supplies the proof for all complex data.

## Novelty

Zhang posed this exact problem and gave the general Frobenius upper bound \(\sqrt2\). Colbrook's September GitHub result gives the sharp dimension-two operator endpoint. The October Bourin–Zhang survey restates the arithmetic symmetric modulus problem as Problem 7.14. [Zhang, Problem 1.17 and Theorem 8.1](https://arxiv.org/html/2603.01046v1#S8) · [Colbrook, MI-09](https://github.com/ajt60gaibb/OpenProblemsInNLA/blob/main/matrix-inequalities-and-norms/MI-09/README.md) · [Bourin–Zhang, §7.3](https://arxiv.org/html/2610.30538v1#S7.SS3)

Carptopus's 15 October preprint already states the entire dimension-two finite-\(p\) formula, its Frobenius cubic and two-real-summand witnesses in Theorem 1.1 and Corollary 1.2. Theorem 1.3 gives the sharp rank-at-most-two result. Section 7 treats the two-edge path. The live manuscript matches the local PDF hash. Its existence statement for extremizers leaves room for the classification of **every** extremizer. Continuity at the published path already gives the invertible-cycle lower limit by adding the missing edge to one summand. The contribution on cycles is the upper bound for arbitrary decompositions and strictness when all three edges are present. [Zenodo manuscript](https://doi.org/10.5281/zenodo.23395582) · [Author's GitHub materials](https://github.com/Carptopus/MathExplore-Notes/tree/master/research/arithmetic-symmetric-modulus-low-rank-phase-diagram)

A brief live arXiv abstract/title search, Zenodo phrase search and GitHub repository/issue search found no earlier statement of the all-summand rigidity, the dimension-free \(U\), or the strict three-edge bound. The separate Zenodo work on sums of ordinary moduli concerns a different inequality. Priority for the three additions remains unverified. The checked sources give no sharp unrestricted \(3\times3\) value. [Bourin–Lee, related hybrid inequalities](https://arxiv.org/abs/2606.29188) · [Ordinary-modulus preprint](https://doi.org/10.5281/zenodo.24237738)
