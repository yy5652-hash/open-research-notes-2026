# Independent referee report on CODEX_ROUND5.md

**Verdict on the main theorem: VALID WITH FIXES.** The proof and replay support Marcus (5,2) for every ten-vector complex unit-norm tight frame and every pairing. The result uses Lieb's block inequality and the three- and four-quadratic-packet theorems of Tubbenhauer v1. I found no fatal mathematical step in the theorem. The unqualified claim about the descent minimum fails on a starting frame. The fixes concern explicit hypotheses, rounding and reproducibility. The general five-pair problem remains open in the sources checked. [Tubbenhauer v1](https://arxiv.org/html/2611.22058v1), [Lieb](https://doi.org/10.1512/iumj.1967.16.16008).

## Claim-by-claim verdicts

Line numbers refer to `CODEX_ROUND5.md`.

| Lines | Claim | Verdict |
|---|---|---|
| 1–19 | Marcus (5,2) formulation, unit normalization and exact probe | **VALID WITH FIXES.** The statement agrees with `STATEMENT.md` and the Gram argument in `PROOF.md`. Name the filter in line 19. `audit.py` uses all five \(c_i<1/2\). Applying \(c_i<12/25\) to the same deterministic sample also retains the same 87 inputs. All exact gaps are positive. |
| 21–68 | Two-packet identity, oriented triple and both averaged bounds | **VALID.** The cross derivative produces the trace in (2) with coefficient 16. Averaging and the line-graph clique bound give exactly the coefficients in (1) and the stated square-root loss. |
| 70–90 | Arbitrary-rank \(L\le3/2\) and strictness for nonzero cross-packet coupling | **VALID.** The two-form derivative bound and all 826 closed angle cells pass. The \(T=0\) case follows separately from a single nonzero exchange and Lieb. |
| 92–144 | Rank five \(L\le129/64\), rank six \(L\le17/10\), and all tight frames | **VALID WITH FIXES.** The squared-density identity, trace minimization and all closed graph bins pass. Identify the sections and scripts used for the inherited ranks one through four. Spell out the integer rounding and the contradiction hypothesis for the cut tests. |
| 146 | Rank five \(20\le s\le20+1/400\) | **VALID WITH FIXES.** The row bound is valid per packet. The driver uses the uniform, weaker version with \(d_i=5/4\) followed by the integer angle refinements. State this distinction. The exact graph cover passes. |
| 148–158 | \(L\le5/3\) at any rank, including positive-definite equality | **VALID WITH FIXES.** The graph cover is strict on coupled inputs with all \(c_i\le1/2\). With a larger marked angle, the residual after subtracting \(tI\) is certified by the marked-angle theorem. Name that branch, since the renormalized residual can exceed the original frame cap. |
| 160–167 | One angle \(c_i\ge12/25\) in any rank | **VALID.** The inverse-diagonal test is an equality for the new covariance choice. All 14 interval cells give positive pivots in the positive binary degrees. Round 4 handles \(c_i\ge1/2\), including a square packet. |
| 168–184 | Three normalized row-cap criteria | **VALID.** The trace estimate, the one-edge reduction and the directed-row multiaffine extension all hold. The 43,923 representatives give the three reported rational margins. |
| 186–211 | Purity \(s\ge33\) in any rank and \(s\ge30\) at rank at most five | **VALID WITH FIXES.** The tilt, Brégman bound and closed spectral covers pass. Add an exact monotonicity check for the integer exponents proposed in floating point before using summation by parts. I checked the order separately on all 110,878 proposals in the two successful covers. |
| 213–240 | Exact examples, filtered descent results, rank reduction and scope | **VALID.** The benchmark values, specified filters, accepted-move count and rank-at-most-eight reduction check out. I reproduced both terminal failures. The historical timeout at the exploratory frame cap was not repeated. |
| 219 | “Lowest visited ratio,” if it includes the starting frames | **INVALID as worded.** The fatal step is initializing each local best to `None` in `codex_round5_descent.py` line 73 and evaluating ratios only after the filter on line 81. One of the three starting frames has a strictly smaller exact ratio. Replace the claim with “lowest ratio among proposals that passed all three filters.” |

## Mathematical audit and required edits

- **Lines 15, 23–51.** Independent rescaling of the atoms gives the same product of squared scaling factors in both permanents. A zero atom makes both vanish. The Gaussian squared norm of \(z^T S_i z/\sqrt2\) is \(\operatorname{tr}(S_iS_i^*)\). Phasing and taking the normalized sum and difference gives the two eigenvalue pairs. In those coordinates the commutator gives \(1+2\sum_s\lambda_s D_{u_s}^*D_{u_s}\) as the constant and first-order terms of \(M_q^*M_q\). The remaining operator is \(M_qM_q^*\). The rank bound on \(S_i^*S_j\) gives \(w^2\le z/2\), and taking absolute values in the overlap of the two Takagi expansions gives \(z\ge4\sqrt{h_i h_j}\,w\). The absolute permanent majorant preserves the fixed-point factors, which are all one.
- **Lines 53–68.** In \(\langle l_aq_b,l_bq_a\rangle\), commutation gives a scalar overlap term and \(\langle D_{l_b}q_b,D_{l_a}q_a\rangle\), where \(D_{l_i}q_i=2\Gamma_i u\). The real part and the first-order factor of two together yield \(16\Re\operatorname{tr}(\Gamma_a\Gamma_b\Gamma_c)\). Bounding the mixed term by the operator norm and applying \(2\sqrt{ab}\le a+b\) yields the alternative bound for (2). In the average, each edge is a complementary pair three times, a base pair three times and incident to the third packet six times. Each disjoint product occurs twice, and each unordered triple contributes three real parts. For the alternative use ordered adjacent edges. Cauchy–Schwarz gives the factor \(6Z\), and moving mass between nonadjacent vertices leaves an intersecting support of at most four. The resulting loss is \(\sqrt{(6Z)(3Z^2/4)}/30=Z\sqrt{Z/200}\).
- **Lines 74–90.** The two-form commutator and product rule bound the two first derivatives by \(x\|H\|,y\|H\|\), and the mixed one by \(xy\|H\|\). Removing factors costs at most one by Lieb. The matrix of raw absolute packet permanents satisfies \(b_{ij}\le2\operatorname{tr}(R_iR_j)\) by applying AM–GM separately to the two products, with equality on the diagonal. The resulting radii bound the normalized edges. At a rectangle threshold the computed radii dominate the true radii, and for feasible \(m\ge m_0\) the cost derivative is at most \(2xy-2x-2y\le0\). I counted the moved-vertex permutations directly and recovered \(10,20,45,44\). Averaging retained positions and relabeling yields the stated \(g\). The strict comparison uses \(F\le U\) and \(T>0\). For \(T=0\), a nonzero cross-packet block makes some \(z_{ij}>0\), since each density has the same support as its packet.
- **Lines 94–122.** With \(M=\Gamma-\sum_i\Gamma_i^2\), expanding the ordered distinct trace gives (5), including the linear \(3\operatorname{tr}(BM)\) term. The quadratic coefficient in \(\sqrt V\) is \(2k+\tfrac4{15}(2t-3-3q)\) and the linear loss is \(\tfrac25\sqrt r H\sqrt V\), giving exactly (6) on minimizing. The ratios on line 105 compare the operators on the same axes. The spectral-width bound follows by centering at the midpoint and then projecting onto the traceless part. The spherical floor follows by using \(b\ge1/r\) in `PROOF.md` (T2) and \(\prod d_i\le b_{\rm bin}^5\). For the matching floor, I independently enumerated intersecting families in `CODEX_ROUND3.md` §4. For family size 0 through 4 the maximum numbers of additional eligible half-coordinates are \(10,6,3,1,0\). This verifies \(5|I|+2N\le20\). The stated \(T/5\) increment follows from the two branch slopes.
- **Lines 124–156.** The chord \(\sqrt{1+v}\ge 1+0.47v\) on \([0,1/4]\) gives the row inequality on line 127, and the same chord on \([m,5/4]\) proves the pair floor. In `codex_round5_graph.cpp` lines 23–51, the downward-rounded required mass and outward-rounded capacities make both the aggregate greedy allocation and the per-vertex tightening relaxations. `constrainedUpper` uses a lower bound on the loss from the upper corner. Greedy allocation by slope is valid for each total or row budget. Each edge is in two rows, giving the division by two. Specify one common contradiction hypothesis \(F\le C\le U\) when combining the cut, disjoint-pair and local-triple tests. The cut removes exactly the internal permutations. Under this hypothesis \(z_e H_e\) is at most the remaining absolute sum, so the induced caps are valid. The conditional \(Z\) bound only needs \(F\le U\). The mesh divides closed boxes, and the endpoint ordering permits ties. In the small-edge closure, the matching average gives \(F\ge U\) with strictness for \(T>0\), while the \(T=0\) argument gives the equality criterion separately. The outward rounding checked in code is lower floors and exchanges rounded down, graph capacities and adverse roots rounded up. For the purity band, write the frame as \(2I+H\). On the traceless subspace the Frobenius norm of \(R_i-I/5\) is \(\sqrt{d_i/2-1/5}\). The exact total budget is \(s/2\).
- **Lines 144, 158 and 223.** The rank-five tight frame has \(L=2\), and the rank-six tight frame has \(L=5/3\). Ranks seven through ten fall under \(3/2\); ranks one through four use the earlier certificates. In the equality argument with \(c_i>1/2\), choose \(0<t<\lambda_{\min}(A)\). After subtracting and renormalizing, the marked angle is \(c_i/(1-t)\), so the marked-angle theorem applies to the residual. `CODEX_ROUND2.md` §3 supplies the positive \(t^8\sum_{i<j}\|A_{ij}\|_F^2\) term. `CODEX_ROUND.md` §2 projects the two atoms of one packet onto the span of the other eight and discards a PSD increment supported in that packet. This validates the rank reduction for a strict violation. It can change the normalized spectral and angle constraints.
- **Lines 162–184.** The covariance of Round 4 acts on all eight remaining atoms, so the comparison of the other four packets is between their fine and coarse norms at the same covariance. For the row test, apply \(\Gamma_i^2\preceq(1/2+\theta)\Gamma_i\) only to the cross terms \(\operatorname{tr}(\Gamma_j\Gamma_i^2)\), keeping the diagonal cubes exactly. If \(G_2=5/2+2H_2\), then \((G_2+Z/2)^2/5\ge5/4+2H_2+Z/2+Z^2/20\); this gives the lower bound on line 174. Once \(\mu\ge R/2\), the one-edge cost is \(2(1+\mu)(R-\mu)^2+(R-\mu)^4\), decreasing on the feasible interval. In the remaining region the disjoint products involve four distinct vertices, so the directed replacements are affine in each row. The row-sum constraint and the individual \(R/2\) caps give precisely the enumerated row vertices. The three reported minima certify the extended polynomial at those vertices.
- **Lines 188–211.** The coarse scale is \(D^5\), and the mean raw row bound after rescaling by \(D\) is \(s/(10D)\). The interpolated Brégman bound comes from independent row rounding, the binary row inequality and concavity of the rational envelope. In the fine bound the radial Jacobian contributes \(\det T\) and a denominator of degree \(d+10\). The beta moment of the tilt gives the factorial ratio and the harmonic terms. The transformed top \(r\) mass increases for nonincreasing \(t_j\). The tilted log-overlap chord from `CODEX_ROUND2.md` §1 then gives the nonnegative coefficient of \(\Lambda_r\). The greedy padded caps majorize each admissible spectrum even if the greedy vector violates lower endpoints. The partial-sum lower bounds use ordering alone. The two comparisons use outward rational log enclosures. Close the floating-proposal dependency by asserting `ns[-1] == 0` and `all(a >= b for a, b in zip(ns, ns[1:]))` before applying the coefficient-wise lower bound. All proposals in the replay satisfied both conditions.

## Replay and independent check

I ran all seven listed Python entry points with assertions enabled, `-Bu`, a 12-minute limit per entry point, and python3`. I used `nice -n 10` as requested. macOS returned `setpriority: Operation not permitted` and executed each script at its inherited priority. All seven exited zero. I ran unchanged copies in a temporary directory to keep the C++ build and logs outside the target folder. The nine Round 5 checksums and six imported-helper checksums matched. Extend the manuscript's checksum command to include the imported helpers when giving a standalone replay. I also replayed the earlier rank-three certificate, Round 3 spectral cover, and Round 4 audit, spectral, raw-row and angle/graph checks for the inherited low-rank and insertion steps.

| Replayed certificate | Result |
|---|---|
| Two-angle \(3/2\) cap and marked-angle insertion | 826 leaves, depth 15, with 14 insertion leaves |
| Rank five \(L\le129/64\) and rank six \(L\le17/10\) | 25/25 bins each, with 31,596,655 and 11,220,613 boxes |
| All ranks \(L\le5/3\) and rank five \(s\le20+1/400\) | 25/25 bins each, with 37,392,405 and 42,777,293 boxes |
| Purity \(s\ge33\) and \(s\ge30\) in dimensions ten and five | 8,685/1,664 and 36,220/10,729 positive/purity-excluded boxes |
| Wider purity and rank-five band trials | \(s\ge32\) stopped near (0.45453,0.31597,0.06918,0.05311), while \(s\le20+1/100\) stopped in mean bin 12 |
| Random probes and descent | 87 positive exact gaps and 2,100 proposals, 1,664 filtered, eight accepted |

From scratch I computed the fine and coarse permanents by subset expansion in \(\mathbb Z[x]/(x^4-x^3+x^2-x+1)\) at the primitive tenth root. This uses a different recurrence and basis from the supplied Fourier check. I took every pairing of ten columns for ten sets of orthogonal Fourier rows. These are actual tight frames since the Gram diagonal is \(r\) and the nonzero frame eigenvalues after normalization are \(10/r\). Across 9,450 pairings, 8,504 gaps were positive and 946 were zero. The zero gaps were all 945 pairings at rank ten and the rank-five pairing of coincident columns for the even frequency set. There were 6,445 pairings with every \(c_i\le12/25\), including 945 at rank six for one frequency set. The continuous claim rests on the proof and certificates. In a separate Gaussian-integer subset expansion, I reproduced the fine/coarse and maximum-deletion ratios for both cyclic benchmarks and the descent endpoint, as well as \(s=20,5942/289,468212/23409\), respectively.

The tight cyclic seed \([1,2,3,4,0]\) has \(L=2\) and ratio \(52861717621486/17022804655861\), strictly below \(1351421679794/429669398823\) by integer cross-multiplication. The seed fails the filter requiring the largest frame diagonal entry to exceed \(129/64\). The reported endpoint remains the minimum of the evaluated, filter-passing proposals. Each run accepts its first eligible proposal without comparing it to the seed, so the script's label “accepted improvements” should read “accepted moves.”

### Independent exact Fourier calculation

```python
from collections import Counter

ZERO, ONE, X = (0, 0, 0, 0), (1, 0, 0, 0), (0, 1, 0, 0)

def add(a, b):
    return tuple(x + y for x, y in zip(a, b))

def mul(a, b):
    c = [0] * 7
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] += x * y
    for k in range(6, 3, -1):
        for shift, sign in enumerate((1, -1, 1, -1), 1):
            c[k - shift] += sign * c[k]
    return tuple(c[:4])

def per(a):
    dp = [ONE] + [ZERO] * ((1 << len(a)) - 1)
    for mask in range(1, len(dp)):
        row = a[mask.bit_count() - 1]
        for j, value in enumerate(row):
            if mask & (1 << j):
                dp[mask] = add(dp[mask], mul(value, dp[mask ^ (1 << j)]))
    return dp[-1]

def pairings(indices):
    if not indices:
        yield ()
        return
    a, *tail = indices
    for j, b in enumerate(tail):
        for rest in pairings(tail[:j] + tail[j + 1:]):
            yield ((a, b),) + rest

def sign(x):
    return (x > 0) - (x < 0)

def real_sign(a):
    u, v, c, d = a
    assert v == 0 and c == -d
    # Twice the real value is (2*u-c) + c*sqrt(5).
    p, q = 2 * u - c, c
    if p * q >= 0:
        return sign(p or q)
    return sign(p) * sign(p * p - 5 * q * q)

powers = [ONE]
for _ in range(10):
    powers.append(mul(powers[-1], X))
assert powers[10] == ONE and powers[5] == (-1, 0, 0, 0)
masks = [(0, 1, 2, 3, 4), (0, 1, 3, 6, 8), (0, 2, 4, 6, 8),
         (0, 1, 2, 3, 4, 5), (0, 1, 3, 5, 7, 8), (0, 2, 4, 5, 7, 9)]
masks.extend(tuple(range(r)) for r in range(7, 11))
matchings = list(pairings(list(range(10))))
assert len(matchings) == 945
for freq in masks:
    r = len(freq)
    offsets = [tuple(map(sum, zip(*(powers[(k * f) % 10] for f in freq))))
               for k in range(10)]
    a = [[offsets[(j - i) % 10] for j in range(10)] for i in range(10)]
    fine = per(a)
    gaps = Counter()
    low_angles = 0
    for blocks in matchings:
        p = [[add(mul(a[i][k], a[j][l]), mul(a[i][l], a[j][k]))
              for k, l in blocks] for i, j in blocks]
        gaps[real_sign(add(fine, tuple(-x for x in per(p))))] += 1
        low_angles += all(real_sign(add((144 * r * r, 0, 0, 0), tuple(
            -625 * x for x in mul(a[i][j], a[j][i])))) >= 0 for i, j in blocks)
    assert not gaps[-1], (freq, gaps)
    print(freq, gaps[1], gaps[0], low_angles)
```

## Novelty

The brief arXiv, Zenodo and GitHub check found no prior theorem covering all ten-vector complex unit-norm tight frames with arbitrary pairing or the specific high-rank thresholds here. Tubbenhauer's current arXiv record lists v1. Its four-quadratic-packet result is an input, and its five-packet theorem requires packet size at least three. The GitHub theorem index makes the same distinction and records the negative single-marked witness for five quadratic packets. [arXiv record](https://arxiv.org/abs/2611.22058), [GitHub theorem index](https://github.com/dtubbenhauer/permanents/blob/main/ai/theorem-index.md), [Zhang's survey §7](https://arxiv.org/abs/1608.02844).

Zenodo title searches for `block permanent`, `block-permanent`, `per-in-per` and `Marcus-Minc` surfaced two relevant records, the four-cycle and the three quadratic packets. Lavi also documents neighborhoods of positive definite diagonal matrices and sparse support cases, so the low-frame-cap result has qualitative overlap there. The local record already covers tight ranks one through four and the \(1/2\) marked angle. The distinct contributions here appear to be unrestricted pairing on tight frames above rank four, the specific frame and purity bounds and the extension of the marked angle to \(12/25\). This search establishes no priority claim. [Zenodo four-cycle](https://zenodo.org/records/24270946), [Zenodo three packets](https://zenodo.org/records/24520498), [Lavi's Conjecture 9 overview](https://yair-lavi.com/mincs-list/conjecture-9/index.html).
