# Qutrit projective simulation, round 8

**PARTIAL RESULT — 26 November 2026.** For five rank-one effects, the target $1983/2500=0.7932$ now holds unconditionally when the smallest trace lies in **[0, 0.268975] or [0.5545, 0.6]**. Two additional tests below certify continuous families across the intervening range. A gap remains for general five-ray frames. The global bound for all finite qutrit POVMs is now **438/625 = 0.7008**, with the Hesse upper endpoint $h=(1+4\cos(\pi/9))/6=0.793128413857\ldots$.

| Input class | Round 7 lower bound | Round 8 certified lower bound |
|---|---:|---:|
| At most five pure rays | 0.747 | **0.775** |
| At most six pure rays | — | **0.739** |
| At most five labels, arbitrary ranks | 0.7243 | **0.7405** |
| At most six labels, arbitrary ranks | 0.71084 | **0.72033** |
| At most seven / eight labels, arbitrary ranks | 0.70263 / 0.69679 | **0.72033 / 0.70862** |
| All finite qutrit POVMs | 0.69225 | **0.7008** |

Here $v^*(E)$ is the largest visibility $t$ such that $\Phi_t(E_i)=tE_i+(1-t)\operatorname{tr}(E_i)I/3$ can be obtained by random qutrit projective measurements and classical output assignment. All decimal constants in certificates are rationals.

I checked the source statement and its numerical search, the subsequent hierarchy paper and a current search on the Hesse projective-simulation conjecture. The first paper gives the upper endpoint and conjectures equality. I found no resolution in the sources checked and make no priority claim. Two fresh floating SDP probes used random_rank1 with NumPy seeds 8105 and 8106. They returned 0.85627424 and 0.90676604, with respective minimum traces 0.52281998 and 0.40244535. A solver accuracy warning was emitted. Neither value is used below. [Cobucci et al., Eq. (9)](https://journals.aps.org/prl/abstract/10.1103/slt1-gfv6) · [Brinster et al.](https://arxiv.org/abs/2511.04446)

## 1. A one-dimensional family through any deleted ray

Write the selected effect as $wP$, $Q=I-P$, and $y=\sqrt{1-w}$. For $w<1$, whitening the other effects by $(Q+yP)^{-1}$ gives a normalized survivor POVM $G_i$. Keeping $P,G$ fixed defines actual POVMs
\[
 E_i(v)=(Q+vP)G_i(Q+vP),\qquad E_*(v)=(1-v^2)P,\quad 0\le v\le1.
\]
In particular one may call a smaller-ray theorem at $v=1$ or a same-size theorem at another amplitude. At $w=1$ the input is flagged. Zero effects can be dropped.

The proof also uses tuples obtained by sending $G_i$ through the following linear map on Hermitians, with six real coefficients:
\[
 L(X)=uQXQ+k(PXQ+QXP)
     +[A\operatorname{tr}(QX)+B\operatorname{tr}(PX)]Q
     +[C\operatorname{tr}(QX)+D\operatorname{tr}(PX)]P .
\]
The extra output is $I-L(I)$. The physical target $\Phi_t(E(v))$ has coefficients
\[
 (t,tv,a,av^2,a,(a+t)v^2),\qquad a=(1-t)/3 .
\]
Changing $v,v^2$ in this formula independently to $Y,Z$ defines a testable tuple. Some simulable tuples have $Y^2>Z$. For example $Y=1.03, Z=0.96, t=0.78$ works for **any** survivor measurement with visibility at least 0.846. This assertion concerns the resulting measurement on these inputs.

**Exact four-label test.** Take a projective simulation of $\Phi_r(G)$. For its three rank-one basis slots $U_l$ use core operators $L(\Phi_r^{-1}(U_l))$ and fourth output $I-L(I)$. If this tuple is simulable for every basis, assigning each core slot its prescribed survivor label and averaging produces $L(G_i)$ exactly. Stochastic assignments may be sampled first. After phases and basis permutations the erased axis is the real vector $(2x,2z,1-x^2-z^2)/(1+x^2+z^2)$, with its largest absolute component last and all components nonnegative. The inverse coordinates lie in $[0,1/2]^2$. For example the first is the first component divided by one plus the last.

Multiply the tuple by $(1+x^2+z^2)^4$. It then has degree at most eight in each coordinate, including the term $PU_lP$. The box verifier reconstructs all 81 tensor Bernstein coefficients from the exact nine-by-nine interpolation grid and bisects by de Casteljau when needed. Each accepted control has positive mass and an exact four-output conic decomposition checked by the round-7 rational matrix verifier. Positive unit-trace qutrit triples are projectively simulable, and positive binary pairs with scalar sum are diagonalizable. Convex interpolation and division by the positive mass finish the test. The 1.03 example took three leaves. This two-dimensional check can also be applied to a difference of two radial targets. [Oszmaniec et al.](https://arxiv.org/abs/1609.06139)

**Positive residual test.** Other atoms come from simulators on the radial family and block-diagonal measurements. An axial or planar output can be routed to the core labels with probabilities $d_i=\operatorname{tr}(PG_i)$ or $e_i=\operatorname{tr}(QG_i)/2$, or retained at the extra label. The planar POVM $QG_iQ$ can be implemented with qubit visibility $q=0.81649<\sqrt{2/3}$. Swapping the two basis outcomes gives the planar tuple at $-q$. Conjugating by $Q-P$ reverses the coherence sign. When $x_i=d_i/\operatorname{tr}G_i\le X<1$, $X>1/3$, the additional distribution $(X\operatorname{tr}G_i-d_i)/(3X-1)$ is nonnegative and sums to one. [Hirsch et al., qubit simulation](https://arxiv.org/abs/1609.06114)

Subtract a nonnegative mixture of atoms from a target control. Denote its residual coefficients by $u,k,A,B,C,D$, its residual mass by $m$, and the available arbitrary-rank visibility by $s$. It suffices to check $m>0$ and positivity after inverse depolarization at $s$. Summation then gives a normalized POVM after division by $m$. For a rank-one core of trace $g$, divide by $g$ and put $x=\operatorname{tr}(PG_i)/g$. The two planar diagonals and the axial diagonal before the trace shift are
\[
 A(1-x)+Bx,\quad (u+A)(1-x)+Bx,\quad C(1-x)+Dx .
\]
The last two coordinates couple with off-diagonal magnitude $|k|\sqrt{x(1-x)}$. Subtract $(1-s)/3$ times the sum of the diagonals from each. The diagonals are affine in $x$, and the coupled determinant is quadratic. The verifier checks both endpoints and the interior vertex when needed. For the extra label it tests the two eigenvalues $m-u-2A-B, m-2C-D$ with the same trace shift. These tests include all complex core phases. On an amplitude interval the three target controls use $v=(l+r)/2, v^2=lr$ for endpoint pairs $(l,r)$ with repetition. Different controls can use different decompositions. The LP guesses masses, which are rounded to nonnegative rationals. Only the exact mass, matrix and interval inequalities accept.

**Recursion.** A proposed atom can call the same visibility theorem on another pure frame of the same size. Each accepted control leaves a *known* positive residual mass. The finite atlas gives a uniform positive lower bound $\epsilon$ on that mass outside strata already settled. At each depth the total weight of unresolved calls is at most $(1-\epsilon)^d$. Truncate by any projective protocol and pass to the limit in the compact convex hull of labelled projective measurements. This proves the assertion for every input. There is no assumption that the new minimum trace increases. This distinction matters because a different label can become the smallest after the filter.

## 2. Five rays at 0.7932

The lower cutoff uses the certified unconditional five-ray value 0.775 from §3. For $171/200\le y\le439/500$, reserve probability $2/5$ for simulating $E(7/10)$ at 0.775. On the other $3/5$, use the four-label test in §1 with $r=0.846$ and the map whose tuple is
\[
 [\Phi_{0.7932}(E(y))-(2/5)\Phi_{0.775}(E(7/10))]/(3/5).
\]
Here the formula specifies the core map by its action on each $G_i$, and specifies its fourth output by complementation. The three quadratic controls in $y$ closed on 8, 1 and 4 orientation boxes. This reaches $w=1-(171/200)^2=0.268975$, overlapping the previous cutoff at 0.23. The upper cutoff 0.5545 passes the round-7 exact surplus test with slope $13233/10^6$.

**A checkable family crossing the whole middle.** For any choice of erased label, suppose the four normalized survivors have maximum trace at most 0.86 and the five effects in $E(0.64)$ all have trace at least 0.585. The whole amplitude interval $[0.632,0.878]$ passes at 0.7932. The endpoint inputs are the round-7 four-ray bound 0.865, an exact five-ray floor at 0.8035, and the 0.23 small-trace theorem. Four radial intervals and nine distinct controls suffice. There is no restriction on the survivor overlaps here. For an explicit example take the regular real tetrahedral four-frame with columns $(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)$ divided by two, and let $P$ be the first coordinate axis. The core traces are 0.75 before filtering and $(3-w)/4$ afterwards. Both conditions are strict at the test endpoint. Varying $w$ realizes **every** middle minimum trace and small Parseval perturbations preserve the test.

**Paths through an equal-weight frame.** If $E(\sqrt{0.4})$ is equal-weight and $\max\operatorname{tr}G_i\le0.96$, the same whole amplitude interval passes. A new four-ray cover at visibility 0.853 under the 0.96 cap took 963 nodes and 4,420 exact controls. If $g_i=\operatorname{tr}G_i$, then $g_i(1-0.6x_i)=0.6$ gives $x_i\le2/3$ since $g_i\le1$. The equal-weight visibility $67975/84006$ supplies the second anchor. To keep it rational we slightly reduce its coherence by mixing the two reflection signs, while retaining the exact squared amplitude 0.4. The five radial leaves required eleven distinct controls.

**Remaining gap.** The unconditional trace interval still open at 0.7932 is **(0.268975, 0.5545)**, with subfamilies covered as above or in earlier rounds. For example, traces $(0.45,0.45,0.45,0.825,0.825)$ are admissible by the projection-diagonal criterion. Lowering a heavy trace to 0.5904 releases only 0.2346, while the three light traces would need 0.405 in total to reach 0.585. Raising a light trace decreases the other four. Thus no choice of the radial axis gives the first tube test for this profile. This is an obstruction to that test, not a separating witness. Direct applications of the old uniform deletion lift at cutoffs 0.233 and 0.24 reached its depth limit. Several more aggressive extrapolated residuals also left unresolved boxes.

## 3. Unconditional bounds and their dependency order

The following steps avoid using an arbitrary-rank result as an unproved recursive input.

1. For five rays, the inherited surplus test gives 0.769 at minimum trace 0.482 or greater. Below this floor, down to the old 0.23 cutoff, the positive residual test uses the four-ray 0.846 endpoint, a recursive 0.769 source at erased trace 0.51, and the old arbitrary-five 0.7243 residual. All three amplitude controls pass. Thus every five-ray frame passes at 0.769.
2. For five arbitrary labels an extreme optimizer refines to at most six rays. With six, delete a trace at most 0.375 using 0.769, or use the six-ray surplus floor at 0.737. The round-7 contact deletion factor is $L(d)=1-3[(1-\sqrt{1-d})/(1+\sqrt{1-d})]^2$. Both cases yield 0.737. For six arbitrary labels with seven refined rays there are five native pure effects and one rank-two effect. Delete a native pure trace at most 0.315 using 0.737, or delete the whole rank-two effect if its norm is at most 0.45 using 0.769. Otherwise, if its smaller eigenvalue is at most 0.16, delete that component and apply the six-ray floor 0.7214 at minimum trace 0.315. The larger eigenvalue is preserved and whitening raises the other traces. In the last case the equal split has both traces at least 0.305, giving the seven-ray floor 0.7178. The four guarantees, including angular losses where needed, exceed 0.717. Optimizers with at most six refined rays use the preceding six-contact argument.
3. The five-ray target **0.775** uses the surplus floor 0.50. Below it, just two radial sources suffice in addition to the elementary atoms: the four-label virtual atom $(Y,Z,t)=(1.03,0.96,0.78)$ and the recursive 0.775 input at erased trace 0.51. The arbitrary-five residual is now known at 0.737. A single amplitude interval, with three controls, suffices. The minimum terminal residual mass in the recorded run was $17011/125000000>0$. Repeating the six-contact dichotomy at 0.387 with the new five-ray value establishes **0.7405 for five arbitrary labels**.
4. For six pure rays prove 0.737 first, using the 0.375 floor, the five-ray endpoint at 0.771 by dilution, a recursive 0.737 source at trace 0.39, and the 0.717 arbitrary-six residual. This gives 0.71933 on up to seven arbitrary labels by §4. Now prove **0.739 for six pure rays**, using the 0.382 floor, the five-ray endpoint at 0.775, a recursive 0.739 source at trace 0.40 and the established 0.71933 residual. In both six-ray rows the radial verification goes up to amplitude 0.995. For smaller deleted traces the round-6 analytic lift applies: $b=2(1-w)/(2+w)$, $t\le rb$, $(1-t/b)(1-w+(1-r)w/3)\ge1-r$. Both tests pass at $w=1-0.995^2$ and improve towards zero.

## 4. Paying the overlap term with a classical postprocessing

Write $E_i=3p_iP_i$ and $x_{ij}=\operatorname{tr}(P_iP_j)$. The original round-4 kernel has signal $c=0.659$; the reciprocal pair in round 7 has scalar $q(x)=Q_0+Q_s x$ and difference coefficient $b(x)=B_0+B_1 x$, where $B_1=-4383/50000$ and $B_0=322523/450000$ is the **unshifted** intercept. For $z\le\min p_i$, remove the common matched weight in full. Its total traceless part at label $i$ is exactly
\[
 zB_0(E_i-p_i I)+zB_1(E_i-S_i)/3,\qquad S_i=\sum_j\operatorname{tr}(P_jE_i)E_j .
\]
This follows from completeness and $\sum_jp_jx_{ij}=1/3$. The transition probabilities from $j$ to $i$ sum to one and $\operatorname{tr}S_i=3p_i$. Hence $\Phi_s(S)$ is a postprocessing of $\Phi_s(E)$, available at $s=2769/4000$. The residual has coefficient $-k$ on $S_i$, where $k=-zB_1/3>0$. Adding mass $k/s$ of this simulable tuple cancels that term exactly. The new signal is $c'=c-z(B_0+B_1/3)$. Relative to the old shifted round-7 scalar reserve polynomial the correction is
\[
 -3zB_1(1-p_i)/4+zB_1/(3s).
\]
The first term restores the uniform scalar reserve lost in the shifted comparison. The second pays for the postprocessing. The resulting tuple has precisely the round-7 repair form $c'E_i+(1-c'-a_i)p_iI$. The previous ranked reserve and binary repair proof therefore apply with these changed polynomials. A separately written matrix replay sums the actual ordered reciprocal branches and checks all marginal identities on complex rational frames of sizes 5, 6 and 9.

For clarity, the numerical support-line slopes in the profile test only propose rationals. On every sorted-weight subinterval it bounds both branches of
\[
 p\{a-\ell-3c'(\ell-a)_+/(1-c'-a)\},\qquad \ell=1-c'/t ,
\]
minus the same linear function of $p$, by rational Bernstein coefficients with positive denominator. Summing the rank minima establishes the repair budget. Partition the smallest $p$ into bands of width $1/600$. Below a band cutoff $d$ in trace units one can delete the smallest contact and use the previous guarantee times $L(d)$. For seven refined contacts the immediately smaller simulator is the **pure six-ray** one, since the survivors are pure. An extreme optimizer on up to seven native labels has at most seven refined rays: two rank-two ranges would intersect, and the sum of squared ranks is at most nine. For eight and nine use the preceding arbitrary-label bound. For fewer contacts one can use the corresponding prior guarantee directly.

| Contacts | Smaller simulator | Target | Deletion bands | Exact repair bands |
|---:|---:|---:|---:|---:|
| 7 | 0.739 | 0.72033 | 61 | 25 |
| 8 | 0.72033 | 0.70862 | 51 | 24 |
| 9 | 0.70862 | **0.70080** | 43 | 24 |

No second-weight splits were needed. The round-7 referee found an inward-rounded endpoint in the previous profile helper when both partial sums were empty. This round starts both interval numerators with a rational one, asserts rational endpoint types and rechecks all four band runs, including the equal-weight ends. The referee separately repaired the inherited 0.69225 bound used as the stochastic source. The preliminary seven-contact run used band width $1/300$, with 30 deletion and 13 repair bands. Contact deletion is a support-function argument on an extreme optimal POVM, as in round 7. The bounds on arbitrary input POVMs follow by separation. For any finite number of labels, refine spectrally and decompose the weights on the fixed rays into vertices of the normalization polytope. Each vertex has at most nine positive rays. Mixing the simulators and undoing the refinement gives the unrestricted claim.

## Reproduction and limits

From this directory, with assertions enabled:

~~~sh
p='python3'
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1
timeout 120 "$p" -Bu codex_round7_lift.py 1 853/1000 3/4 1/2 --max-four 24/25
timeout 120 "$p" -Bu codex_round8_main.py
timeout 30 "$p" -Bu codex_round8_replay.py
~~~

The first command supplies the conditional four-ray cap. The main script rechecks the new positive residuals, recursive bounds, angular comparisons, and the full global induction. It imports already certified round-7 inputs. SciPy 1.18.1 HiGHS and the inherited CVXPY/CLARABEL code propose coefficients. Matrix reconstruction, PSD acceptance, root bounds and coverage use rationals. Context7 returned a quota error; the version-tagged SciPy source and the public LP reference were checked. The separate radial and pair scripts are exploratory. The local Astra client failed to initialize its in-process app server, so there is no independent referee verdict or Lean formalization. [SciPy 1.18.1 source](https://github.com/scipy/scipy/blob/v1.18.1/scipy/optimize/_linprog.py)

The next test I would prioritize is a joint change of two traces on profiles with several light labels. The explicit 0.45/0.825 profile shows why extending the single-axis balanced-endpoint cover alone cannot settle the remainder.
