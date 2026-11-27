# Independent referee report on Marcus (5,2), round 3

**Verdict. VALID for the spectral cutoff and the sharp cyclic completion theorem.** For ten unit atoms of Gram rank at most four, \(s=\sum_{a,b}|A_{ab}|^2\ge37\) implies \(\operatorname{per}A>\operatorname{per}P\). For the three specified cyclic packets in \(\mathbb C^4\), the exact minimum over their parameter and both remaining nonzero quadratics is \(9-4\sqrt3\). I independently certified both continua. The remaining rank-four inputs with \(25\le s<37\) are only partly covered. Neither the optimal spectral cutoff nor the infimum over all failed-deletion inputs follows from the report.

I found one false auxiliary error bound in the dense-matrix checker and one coefficient discrepancy between the graph proof and its checker. Both have local repairs. The dense-completion and graph theorems survive. Line numbers below refer to `CODEX_ROUND3.md`, SHA-256 `f0c3774b1ea4c2fb29fb72bd7b992e081fb63848ac90a4041d497ad64250a519`. This was the highest numbered report present. The round-4 entry in `STATUS.md` was a progress note.

## Decisions by claim

| Claim and lines | Verdict | Decisive check |
|---|---|---|
| Scaling, positivity, deletion scope (3–9, 132) | **VALID** | Both permanents have the same multidegree. The deletion threshold 5 is a sufficient test inherited from round 2. |
| Search, 99 starts and 20 endpoints (15, 119–128) | **VALID** | Seed, exact minimum among starts, rounded winning point and all 20 endpoint filters reproduced. |
| Complex completion test and three monomials (19–32) | **VALID** | Conjugation of the second packet gives the stated partial transpose. All 1,100 blocks are positive definite. |
| Two monomials and a binomial (34–36) | **VALID** | All 4,950 ordered profiles covered, including the omitted direct test through a unitary on the complementary plane. |
| One-percent perturbations (7, 38) | **VALID** | The norm comparison is strict at the stated radius for actual Gram completions. The relative error is measured on each quadratic packet. |
| Cyclic lower bound for each \(h\), equality, and minimum (42–69) | **VALID** | Independent characteristic-polynomial tests gave 13 positive semidefinite coefficient matrices, each of rank 95. Complementary squares attain the bound at every \(h\). |
| Rank-four, \(s=26\), five deletion failures (71–72) | **VALID** | Direct two-packet expansion and the frame spectrum give all five deletions and the normalized correlation. |
| Tilted lower bound, row cap, and closed spectral band (76–93) | **VALID** | A second implementation covered the ordered spectrum, including \(s=37\), with 4,388 positive and 1,989 excluded tetrahedra. |
| Graph and nearly tight frame criteria (97–113) | **VALID WITH FIXES** | Use \(T_2/4\) on line 105 to match the checker. Line 103 proves this stronger bound. Both original covers replayed. |
| Mixed-angle obstruction (115–117) | **VALID** | The relaxed scalar data defeat the listed bounds. Their saturated rows preclude a tight Gram realization. |
| Dense example and \(11/10\) for all completions (121–130) | **VALID** | Independent integer permanents and off-block minor agree. The rounded Schur test has the one-sided order it needs. |
| Operator-norm loss in `codex_round3_fiber.py`, lines 45–59 | **INVALID** as a general auxiliary bound | The original comment bounds the loss after the diagonal subtraction by \(n\). A \(3\times3\) positive definite integer input gives loss \(10/3>3\) on its first step. |

## Line audit

**Lines 3–15.** `STATEMENT.md` 10–21 agrees with Zhang §7 and `zhang.txt` 517–525. Five blocks of order two make \(A\) of order ten and \(P\) of order five. Rescaling atom \(u_a\) by \(c_a\) gives the factor \(\prod_a|c_a|^2\) on both sides. A zero atom forces a zero packet. Otherwise the outer permanent is the squared Gaussian norm of a product of nonzero linear forms in packet space and is positive. `PROOF.md` 14–24, 40–49 supplies the normalization and sphere identities. The positive-definite equality clause has no positive-definite input in this rank-four problem. Round 1 covers rank at most three. `CODEX_ROUND2.md` 25–57 supplies the old cutoff 45, and line 181 gives \(r\ge r_{\hat i}/5\) by Lieb and degree-five symmetrization. Thus five ratios below 5 leave the test inconclusive. The summary of current results agrees with `STATUS.md` 89–105. The cited DOI did not yield the original 1965 text when I checked. [Zhang, §7](https://arxiv.org/abs/1608.02844) · [1965 bibliographic record](https://doi.org/10.1080/00029890.1965.11970575)

For the search, fixing nine atoms makes the fine form multiplication by their degree-nine product followed by its Gram form. Expanding the outer permanent in the variable packet gives its diagonal term and the transpose of the four-packet permanental cofactor matrix in the cross term. The denominator form is positive definite since multiplication by the fixed nonzero partner is injective. Cholesky whitening therefore solves each coordinate minimization. From 200 starts, exactly 99 passed rank four, \(s<45\) and \(\max_i r_{\hat i}<5\). Their minimum was \(89106388794020157843650927157576/28742739009067568407768772496605\). The best rounded endpoint came from start 194, with unrounded ratio \(2.0718562896036907\). The experiment gives a feasible upper bound on the infimum.

**Lines 19–38.** In Fischer norm the physical monomial \(z_i z_j\) and the corresponding independent coarse mode both have norm squared \(1+\mathbf1_{i=j}\). Wick gives the two permanents when packets factor. For general quadratics the same construction defines the two norms. If \(D=K-RL\), then
\[
 (x\otimes\bar y)^*D^{\Gamma_2}(x\otimes\bar y)
 =\sum_{a,b,c,d}\bar x_a y_b D_{ad,cb}x_c\bar y_d
 =(x\otimes y)^*D(x\otimes y).
\]
The output weights are applied to an entire squared coefficient, including its cross terms. In the monomial case equality of fine exponents is exactly equality of the two difference labels, and equality of coarse outputs also requires equality of the mode multisets. The block dimensions sum to \(10+12\cdot4+42=100\). Enumeration gives 220 multisets and 20 coordinate-permutation classes. The 35 quartic weights used in each exceptional case lie in \([0,1000]\) before division by 1,000. Fraction-free pivots test the leading minors of the symmetric blocks.

For the binomial, a nonzero exponent difference allows a diagonal unitary to cancel any relative phase. Interchanging its two modes covers the closed parameter interval. Equality of physical exponents implies the quotient weight used by the script, and equality of coarse mode multisets implies equality of physical exponents. All retention choices depend on the final output exponent within a given certificate. The three quadratic Bernstein matrices are the endpoint values and the polarized middle value. I checked the ordered count \(55\cdot10\cdot9=4950\) and the exceptional representative. Its Takagi unitary acts only on axes 2 and 3, preserving the first two squares on axes 0 and 1. The resulting ordered square–square representative is among the 246 directly certified classes.

For stability, delete each subset of the unperturbed factors by Lieb, then insert its errors by the symmetric-product bound. The sum over the seven nonempty subsets gives fine relative loss at most \(\delta=(1.07)^3-1\) and outer norm at most \(\gamma=(1.0225)^3\) times its original value. Here \(7>\sqrt{45}\) and \(2.25>\sqrt5\). Since \(2(1-\delta)^2>\gamma^2\), both unperturbed families retain strictness throughout the stated closed perturbation balls. Line 38 specifies the actual Gram completions for this deletion argument.

**Lines 42–72.** Each prescribed atom pair multiplies to \(\omega^j q_j\). Multiplying the three linearized packets gives \(H=V^3-3h^2UVW+h^3(U^3+W^3)\). Substitution into the physical variables combines the first two terms into \((1-3h^2)x^3y^3\). Hence
\[
 N=36(1-3t)^2+1440t^3,\qquad D=6+36t^2+96t^3,\qquad t=h^2.
\]
The cyclic checker compares \(DK-NL\) after partial transpose. Complementary degree selects a single retention for each nonzero inner product. The complementary differences and the first exponent modulo 3 cannot couple different blocks. Multiplication by \(D\) and \(N\) gives degree at most 12. Nonnegative Bernstein weights and the zero-row check at a zero pivot justify semidefiniteness through both endpoints. The independent checker below uses all 10,000 matrix positions and derives the blocks from computed entries.

Complementary squares \(z_2^2,z_3^2\) multiply both norms squared by 4. In the displayed factorization of \(N-(9-4\sqrt3)D\), the linear factor is strictly positive and \(0<(\sqrt3-1)/4<1/4\). This proves sharpness including attainability. The six planar atoms have frame operator \(3I_2\) since the three phases sum to zero. The two complementary pairs contribute eigenvalues 2 and 2. Thus \(s=3^2+3^2+2^2+2^2=26\). Deleting a complementary square yields \(9-4\sqrt3<5\). For either two remaining cyclic quadratics, the physical norm is \(2(24t^2)+2(6t)+4(1-t)^2\). The coarse norm is \((1+4t)^2+(1-2t)^2\). Their ratio is the displayed deletion ratio, strictly below 5 throughout \(0\le t\le1/4\). The largest normalized cross correlation at the minimizer is \((\sqrt3-1)/2>19/100\).

**Lines 76–93.** Under the complex Gaussian change of variables the Jacobian is \(\det T\). The degree-ten radial moment contributes exponent \(4+10=14\) in the denominator. For the tilt \(q=(4)_k\|E_rw\|^{2k}/(r)_k\), the mean of the squared projected radius is \((r+k)/(4+k)\) and its mean log is \(H_{r+k-1}-H_{3+k}\). In round 2 the one-direction log moment averages \(H_J\) for a binomial \(J\). Its second differences are nonpositive, giving concavity also after averaging directions in the top plane. The chord used in line 80 has the stated endpoint values. Applying it to each normalized transformed atom is valid because the diagonal multipliers decrease. The term \(\log(u^*Tu)\) is bounded below by the weighted sum of the \(\log t_j\), while \(-14\,\mathbb E_q\log(w^*Tw)\ge-14\log\mathbb E_q(w^*Tw)\). Combining determinant, tilt entropy and all ten scale factors gives precisely lines 84–87, also when \(k=0\) or an eigenvalue vanishes.

Blockwise arithmetic–geometric mean gives \(|P_{ij}|\le2J_{ij}\) and \(\sum J_{ij}=25p\). Row-vertex interpolation, binary Brégman, AM–GM and the concavity of the verified rational envelope give \(\operatorname{per}J\le f(5p)^5\). This is the reduction in `CODEX_ROUND.md` 19–35. For the improved small-total bound, the sorted positive binary profiles include every row mask up to row/column permutations. An independent fractional rounding per row gives the multilinear interpolant. The affine comparison on a single integer box holds at the vertices and hence throughout the box. Intersecting the two children with ordered row sums preserves coverage. My separate enumeration below instead uses every multiset of nonzero binary rows, caps each coordinate by its remaining budget, and accepts only a monotone upper corner test. It proves \(21/5\) on the same domain.

The sorted spectrum is the convex hull of the four initial vertices. In fact their barycentric weights are \(j(\lambda_j-\lambda_{j+1})\), with \(\lambda_5=0\). For fixed witness the lower bound is affine. Maximum purity occurs at a vertex and the outer upper bounds are nondecreasing with purity, including the switch at \(25p=19/2\). Mid-edge bisection covers each parent including its faces. A cell touching \(p=37/100\) cannot pass the strict exclusion. The submitted rational logarithm uses the positive atanh series with an explicit geometric tail after range reduction. Floats choose only the witness. As a direct check on the boundary, place five atoms on \(e_0\), three on \(e_1\), one on \(e_2\), and the last along \(e_0+3e_3\). In the packet order given in the independent check, \(s=37\) and \(r=1800/11\) exactly.

**Lines 97–113.** The four-leg Wick identity is in `CODEX_ROUND2.md` 100–108. The rank-two trace inequality gives \(|\operatorname{tr}(S_i^*S_j)|^2\le 2\|S_i^*S_j\|_F^2\), hence \(e_{ij}\ge3w_{ij}^2\). The two squared singular values give \(g(d)=1/2+2(d-1)/d^2\) with \(g'(d)=2(2-d)/d^3\ge0\). Applying the four-dimensional trace bound to the sum of the five \(\Gamma_i\) gives \(S_0=25/2-2\sum_i g(d_i)\ge5/2\). Lieb applies to each of the 15 disjoint pairs of edges. At a fractional vertex of the logarithmic packing polytope, a tight connected component either has an odd cycle, forcing \(1/2\), or admits an alternating perturbation. For intersecting \(I\) the enumerated inequality \(5|I|+2N\le20\) bounds the convex objective at \(\sqrt M=3/2\). The slopes on either side give \(\sum e\le\max(10(\sqrt M-1),4(M-1))\). Inverting gives the reported minimum of two lower bounds, \(b\).

**Repair to line 105.** The \(T_2/5\) printed there is true but insufficient to justify the checker's cancellation by \(T_2/4\). For \(S\ge5/2\), the slopes of both branches of \(b\) are at least \(1/4\), so line 103 gives \(b(S_0+T_2)\ge b(S_0)+T_2/4\). In every bin used, \(25/2-10g(h)\ge5/2\). The checker therefore has the stronger bound at every use. Its separate Jensen floor is \((13!/6)e^{-55/3}>113/10\).

For the cover, the largest edge can be labeled 01 and the largest edge crossing to its complement can be labeled 02 without losing an orbit. Greedy saturation maximizes a row's squared sum under its upper caps. The permutation counts \(10,20,45,44\) give the four coefficients on line 107. In the disjoint-pair tests the cancelled monomials occur on both sides with the indicated multiplicities. For triangles, summing \(2w_{ik}w_{jk}\le w_{ik}^2+w_{jk}^2\) with the third edge gives \(3C_3\le2tT_2-2\sum_e w_e^3\). For longer directed cycles each occurs \(k\) times in the trace. Bounding the absolute eigenvalues by \(t\) gives the quoted trace upper bound even for \(k=5\). Each opposite-edge matching in a four-vertex set enters two undirected cycles, giving \(C_4\le2D_{22}\). The code keeps the other cycle types when it substitutes any trace bound. Cap ceilings enlarge the admissible domain, and strict integer tests against a ceiling are conservative.

The high-angle branch has row budget \((509/200)/(153/100)-1<2/3\). The 53 bins cover the other minima, with \(d_i\le(u+2)/100\). For \(p-1/4\le1/40000\), the raw row bound is at most \(5/2+\sqrt3/40<509/200\); at \(p=1/4\) it is at most \(5/2\). This also proves the separate exact-tight case with all \(d_i\ge3/2\), regardless of spread. The abandoned 2.59 trial makes no theorem claim.

**Lines 115–117.** For the relaxed data \(T_2=27/16\), \(S_0=11/2\), and the normalized outer permanent is \(1+3(3/4)^2+2(3/4)^3=113/32\). The two stated combinatorial lower bounds give \(179/64\) and \(43/16\); the unnormalized Jensen floor is divided by 4. For a tight Gram, low rows attain their raw cap, so each entrywise slack is zero there. Every coarse high–low entry is zero, forcing \(J_{ij}=0\) and thus every corresponding atom overlap to vanish. The two square packets also lie on mutually orthogonal lines. Either line then has frame eigenvalue 2, incompatible with \(5/2\).

**Lines 119–132.** Integer Glynn sign sums, with no modular reduction, reproduced both printed permanents. In packet order the five deletion ratios round to \(1.903400327,\ 2.071816076,\ 1.905001293,\ 2.071820181,\ 1.900566703\). The off-block determinant on rows 1–4 and columns 5–8 is
\[
 -764384864166968868334+204011009451711193208\,i.
\]
A packet-block-diagonal increment contributes zero to this minor's entire submatrix. Thus the nonzero determinant also excludes rank at most three for any proposed underlying core. I obtain \(s=26.00442599628092009\ldots\) and \(r=2.0718703038795751532458\ldots\). The submitted angular comparisons use the correct squared thresholds.

For the completion certificate, every mixed fine entry is bounded by \(10!\prod_{a=1}^6\|u_a\|^2\) by Cauchy–Schwarz and the norm of the symmetrizer. The corresponding outer bound \(5!\,2^5\prod\|u_a\|^2\) is smaller. The test against half the modulus therefore makes the real and imaginary lifts unique. Realification preserves the Hermitian quadratic form. With a positive pivot, let \(S\) be the true Schur complement and let \(m\) be its order. The code stores \(L=S+E-(m+1)I\), where \(E\) is real symmetric and each entry is in \([0,1)\). Thus \(\|E\|_2<m\) for \(m>0\), giving \(L\preceq S\). Positive pivots of these successive lower matrices imply positive definiteness by backwards induction. The first three dense packets consequently give strict ratio \(>11/10\) for every nonzero two-packet completion.

The comment in `positive_lower` overstates the two-sided norm estimate. Take the positive definite integer input \(\left(\begin{smallmatrix}3&1&2\\1&6&0\\2&0&6\end{smallmatrix}\right)\). On the first step \(S-L=\left(\begin{smallmatrix}8/3&-2/3\\-2/3&8/3\end{smallmatrix}\right)\) has largest eigenvalue \(10/3\). The row-sum argument bounds \(E\); subtracting the diagonal correction changes the operator norm. The one-sided proof above resolves the issue in the dense theorem.

## Prior art and novelty

**VALID WITH FIXES for the literature discussion on line 13.** The mathematical scope is accurately described. Two relevant public records and a five-packet obstruction deserve explicit attribution.

- **arXiv.** Tubbenhauer's Theorem 1A.1 proves the sign for four blocks of any size and for five of size at least three. It gives the sign on the isolated three-packet attaining example, since its two complementary packets factor out. Ma already uses subspace tilts, exact spectral covers and quadratic operators for the distinct Chollet inequality. The earlier local round already proves the cutoff 45. These are precedents for both the method and part of the parameter range. [Tubbenhauer](https://arxiv.org/abs/2611.22058) · [author's theorem summary](https://www.dtubbenhauer.com/blockpermanents.html) · [Ma](https://arxiv.org/abs/2609.37461)
- **Zenodo.** Yi, Gill and Bu's 24 November preprint proves the three-block quadratic case with a stability term. It already uses rational certificates based on partial transposes and treats Gaussian quadratic forms. Panorias proves a quantitative four-cycle case for every common block size. Lavi's author page separately reports a sharp **additive** rank-two result for three packets. These cover parts of the sign assertion and establish close methodological precedent. The fixed-\(h\) multiplicative minimum with two freely interacting packets is a different quantifier and objective. [Yi, Gill and Bu](https://zenodo.org/records/24520498) · [Panorias](https://zenodo.org/records/24270946) · [Lavi, Conjecture 9](https://yair-lavi.com/mincs-list/conjecture-9/index.html)
- **GitHub.** Tubbenhauer's repository contains a rational witness in dimension eight excluding a global representation by sums of whole-packet partial transposes of PSD operators. Fixing three packets, restricting dimension and discarding a nonnegative part of the fine norm are material differences in the present construction. The witness is compatible with these results. [Five-packet obstruction and exact pairing](https://github.com/dtubbenhauer/permanents/blob/main/code/computations/five-packet-obstruction/README.md)
- **Priority.** A brief search across these three services found no public theorem giving the \(37\) cutoff, the cyclic sharp completion constant, or the specific row-sum and near-tight thresholds. Zenodo's API identifies the priority record in `STATUS.md` as a restricted technical note, created 26 November at 03:24:18 UTC. Its public metadata supplies hashes and no theorem statement. It cannot establish which round-3 results, if any, it contains. [Restricted Zenodo record](https://zenodo.org/records/24548335)

## Reproduction and independent checks

**Lines 134–149, VALID for the reported certificate outputs.** I ran `codex_round3_{two_free,binomial,cyclic,spectrum,graph,fiber,search}.py` sequentially with `/usr/bin/nice -n 10 python3 -B` and assertions enabled. I also ran `codex_round3_rows.py` directly; the spectral verifier calls its row test internally. Every script exited zero. macOS printed `nice: setpriority: Operation not permitted` and continued executing the interpreter. A same-command probe measured effective nice **15**, Python **3.12.15**. The requested wrapper was used throughout. All 21 entries of `SHA256SUMS_codex.txt` matched.

| Submitted verifier | Observed output |
|---|---|
| `two_free`, `binomial` | 20 orbits, 220 cores, 1,100 positive blocks. 246 direct classes on 382 closed intervals, one Takagi reduction. |
| `cyclic` | All 13 Bernstein coefficient matrices PSD on one closed interval. |
| `rows`, `spectrum` | 128 row leaves. 4,380 positive and 2,208 excluded tetrahedra, depth 26, certified \(\log r\ge128290/10^9\) on positive leaves. |
| `graph` | Row cap alone gave 10,751 rank/absolute and 2,013 matching leaves. With the 53 bins the totals were 1,025,868 and 311,203. |
| `fiber`, `search` | Both integer permanents matched, the dense completion certificate passed, and 20/20 rounded endpoints passed the original filters. |

The independent programs below use only the Python standard library. The first three read no project files. The final one reads only the point coordinates, using `ast.literal_eval`. Each code block runs independently by passing it on standard input to the same interpreter.

**Spectral row bound.** I enumerated binary row multisets without fixing the first row by column symmetry. On fractional boxes I used only monotonicity and the total budget. All **43,127** surviving upper corners passed. Multilinearity extends the result from the binary table to every fractional row sum as justified above.

<details>
<summary>Independent program 1 · binary profiles and row cap</summary>

```python
from collections import Counter
from functools import cache
from itertools import combinations_with_replacement

# Work in units of 1/256 for each row sum. Unused discrete endpoints are exact.
grid = 256
maxper = Counter()
def enum(prefix, last, partial):
    if len(prefix) == 4:
        for mask in range(last, 32):
            key = tuple(sorted(prefix + (mask.bit_count(),)))
            score = sum(v for subset,v in partial.items() if mask & (31 ^ subset))
            maxper[key] = max(maxper[key], score)
        return
    for mask in range(last, 32):
        nxt = Counter()
        for subset, v in partial.items():
            free = mask & ~subset
            while free:
                bit = free & -free
                nxt[subset | bit] += v
                free -= bit
        enum(prefix + (mask.bit_count(),), mask, nxt)
enum((), 1, {0:1})
assert len(maxper) == 126
@cache
def top(row):
    for j,v in enumerate(row):
        d,r = divmod(v,grid)
        if r:
            rest = row[:j] + row[j+1:]
            def endpoint(q):
                return top(tuple(sorted(rest + (q*grid,))))
            z,rem = divmod((grid-r)*endpoint(d) + r*endpoint(d+1),grid)
            assert rem == 0
            return z
    return maxper[tuple(v//grid for v in row)] * grid**5
budget = 19*grid//2
boxes = [(x,tuple(v+grid for v in x)) for deg in combinations_with_replacement(range(5),5)
         for x in [tuple(d*grid for d in deg)] if sum(x)<=budget]
passed = 0
while boxes:
    low,high = boxes.pop()
    high = tuple(min(h, budget-sum(low)+v) for v,h in zip(low,high))
    if 5*top(tuple(sorted(high))) <= 21*grid**5:
        passed += 1
        continue
    j = max(range(5), key=lambda j:high[j]-low[j])
    assert high[j]-low[j]>=2, (low,high)
    m = (high[j]+low[j])//2
    boxes += [(low,high[:j]+(m,)+high[j+1:]), (low[:j]+(m,)+low[j+1:],high)]
print("row boxes",passed,flush=True)
```

</details>

**Spectral cutoff.** I used a different witness grid \(t_j=m_j/16\), an \(L^1\) longest-edge rule, and independent integer enclosures for the coefficients in units of \(10^{-9}\). The six row-envelope knots are checked directly by integer powers and second differences. For each positive rational argument, adjacent Decimal numbers bracket the division, then adjacent numbers bracket each correctly rounded logarithm. Only the decision about which witness to try uses unbounded floating-point error. Every accepted sign uses the conservative integer coefficients. This proof yielded 4,388 positive leaves, 1,989 leaves strictly below threshold, maximum accepted depth 27, and \(\log r\ge97505/10^9\) throughout the positive leaves.

<details>
<summary>Independent program 2 · closed spectral cover</summary>

```python
from decimal import Decimal, ROUND_FLOOR, ROUND_CEILING, getcontext
from fractions import Fraction as Q
from functools import cache
from itertools import combinations
from math import factorial, log

getcontext().prec = 48
unit = 10**9
@cache
def logs(q):
    q = Q(q)
    z = Decimal(q.numerator)/Decimal(q.denominator)
    a = z.next_minus().ln().next_minus() * unit
    b = z.next_plus().ln().next_plus() * unit
    return (int(a.to_integral_value(rounding=ROUND_FLOOR)),
            int(b.to_integral_value(rounding=ROUND_CEILING)))

H = [sum((Q(1,i) for i in range(1,n+1)),Q(0)) for n in range(14)]
types = []
for r in (1,2,3):
    for k in range(11):
        c = (logs(Q(factorial(13)*factorial(r+k-1),factorial(3+k)*factorial(r-1)))[0]
             - unit*((10-k)*H[3+k]+k*H[r+k-1]))
        slope = 10*(H[r+k-1]-H[r-1])
        # Integer weights w have sum den.
        w = tuple(r+(k if j<r else 0) for j in range(4))
        types.append((r,c//1,slope*unit,w,sum(w),float(c)/unit,float(slope)))
@cache
def support(r,base,slope,weight,den,m):
    lt = [logs(Q(x,16))[0] for x in m]
    avg = Q(sum(x*y for x,y in zip(m,weight)),16*den)
    intercept = int(base)+sum(lt)-14*logs(avg)[1]
    coeff = tuple(10*v + (int(slope//1) if j<r else 0) for j,v in enumerate(lt))
    return intercept,coeff
def propose(x):
    best, winner = -float('inf'), None
    for r,c,s,w,den,fc,fs in types:
        pools = []
        for j in range(4):
            pools.append([1+10*x[j],w[j],1])
            while len(pools)>=2 and pools[-2][0]*pools[-1][1]<pools[-1][0]*pools[-2][1]:
                a=pools.pop()
                pools[-1]=[u+v for u,v in zip(pools[-1],a)]
        last = pools[-1][0]/pools[-1][1]
        m=tuple(round(16*a/b/last) for a,b,n in pools for _ in range(n))
        assert m[-1]==16 and all(a>=b for a,b in zip(m,m[1:]))
        score=(fc+fs*sum(x[:r])+sum((1+10*a)*log(v/16) for a,v in zip(x,m))
               -14*log(sum(a*b for a,b in zip(w,m))/(16*den)))
        if score>best:
            best,winner=score,(r,c,s,w,den,m)
    return support(*winner)

roots=(0,1000000,1414214,1817121,2213364,2605172)
assert all(v**i>=factorial(i)*10**(6*i) for i,v in enumerate(roots) if i)
assert all(2*roots[j]>=roots[j-1]+roots[j+1] for j in range(1,5))
@cache
def coarse(p):
    x=5*p
    j=int(x)
    v=Q(roots[j],10**6)
    if j<5:
        v+=(x-j)*Q(roots[j+1]-roots[j],10**6)
    hi=5*logs(2*v)[1]
    return min(hi,logs(Q(672,5))[1]) if 50*p<=19 else hi

scale=12*2**44
start=tuple(tuple(scale//j if i<j else 0 for i in range(4)) for j in range(1,5))
stack=[(start,0)]
accepted=excluded=depth=0
margin=None
while stack:
    vs,level=stack.pop()
    p=Q(max(sum(t*t for t in v) for v in vs),scale**2)
    if 100*p<37:
        excluded+=1
        continue
    center=tuple(sum(col)/(4*scale) for col in zip(*vs))
    a,b=propose(center)
    gap=(a-coarse(p))*scale+min(sum(x*y for x,y in zip(b,v)) for v in vs)
    if gap>10000*scale:
        accepted+=1
        depth=max(depth,level)
        margin=gap if margin is None else min(gap,margin)
        continue
    i,j=max(combinations(range(4),2),
            key=lambda ij:sum(abs(x-y) for x,y in zip(vs[ij[0]],vs[ij[1]])))
    ends=list(zip(vs[i],vs[j]))
    assert level<60 and all((x+y)%2==0 for x,y in ends)
    mid=tuple((x+y)//2 for x,y in ends)
    for z in (i,j):
        stack.append((vs[:z]+(mid,)+vs[z+1:],level+1))
print("spectral leaves",accepted,excluded,"depth",depth,"floor(log margin * 1e9)",margin//scale)
```

</details>

**Cyclic family.** I replaced \(h\) by \(u/[2(1+u)]\) and multiplied each fixed packet by \(2(1+u)\). I generated the cores by multiplication in \(\mathbb Z[\omega]\), joined matching output monomials before transposing indices, and used the five submitted retention fractions as witness data. The resulting scaled matrix polynomial has degree at most 12. Exact Lagrange interpolation at the 13 integers \(0,\ldots,12\) recovers its power coefficients times \(12!\). Thus these evaluations determine the polynomial identically. For each coefficient \(B\) I computed the coefficients of \(\det(zI+B)\) by Newton's identities on its connected components. All were nonnegative. A real symmetric matrix with a negative eigenvalue would give this monic polynomial a positive root. Every coefficient matrix had rank **95 of 100**. Positive powers of \(u\) give the bound for \(0\le h<1/2\), and the leading coefficient or continuity gives \(h=1/2\).

<details>
<summary>Independent program 3 · full cyclic completion certificate</summary>

```python
from collections import Counter, defaultdict
from itertools import combinations_with_replacement, product
from math import comb, factorial, gcd, prod

pairs=list(combinations_with_replacement(range(4),2))
ids=list(product(range(10),repeat=2))
powers=((1,0),(0,1),(-1,-1))  # 1, omega, omega^2
def core(u, outer):
    terms={(): (1,0)}
    for j in range(3):
        step=defaultdict(lambda:[0,0])
        for word,(a,b) in terms.items():
            for p,k,(c,d) in [(0,u,powers[-j%3]),(1,2*(1+u),(1,0)),(4,u,powers[j%3])]:
                key=tuple(sorted(word+((p,) if outer else pairs[p])))
                accum=step[key]
                accum[0]+=k*(a*c-b*d)
                accum[1]+=k*(a*d+b*c-b*d)
        terms=step
    assert all(b==0 for a,b in terms.values())
    return {w:a for w,(a,b) in terms.items() if a}

def weight(w,outer):
    f=prod(factorial(n) for n in Counter(w).values())
    return f*2**sum(pairs[i][0]==pairs[i][1] for i in w) if outer else f
def sample(u):
    polys=[core(u,o) for o in (False,True)]
    N,D=(sum(c*c*weight(w,o) for w,c in f.items()) for o,f in enumerate(polys))
    mat=Counter()
    for o,f in enumerate(polys):
        buckets=defaultdict(list)
        for a,b in ids:
            suffix=(a,b) if o else pairs[a]+pairs[b]
            for w,c in f.items():
                buckets[tuple(sorted(w+suffix))].append((a,b,c))
        for w,entries in buckets.items():
            fac=weight(w,o)*(-100*N if o else D*(62,50,61,69,100)[sum(v>=2 for v in w)])
            for a,b,x in entries:
                for c,d,y in entries:
                    mat[10*a+d,10*c+b]+=fac*x*y
    return mat

samples=[sample(j) for j in range(13)]
coeff=[Counter() for _ in range(13)]
for j,ev in enumerate(samples):
    poly=[(-1)**(12-j)*comb(12,j)]
    for k in range(13):
        if k!=j:
            poly=[a-k*b for a,b in zip([0]+poly,poly+[0])]
    for d,w in enumerate(poly):
        for k,v in ev.items():
            coeff[d][k]+=w*v
def inertia_test(A):
    graph={i:{j for j in range(100) if A[i,j]} for i in range(100)}
    assert all(A[i,j]==A[j,i] for i,j in A.copy())
    unseen=set(range(100))
    rank=0
    while unseen:
        group=set()
        todo=[unseen.pop()]
        while todo:
            i=todo.pop()
            group.add(i)
            new=graph[i]&unseen
            unseen-=new
            todo.extend(new)
        I=sorted(group)
        B=[[A[i,j] for j in I] for i in I]
        n=len(I)
        common=gcd(*(x for row in B for x in row)) or 1
        B=[[x//common for x in row] for row in B]
        T=[[int(i==j) for j in range(n)] for i in range(n)]
        last=0
        for k in range(1,n+1):
            BT=[[sum(x*y for x,y in zip(row,col)) for col in zip(*T)] for row in B]
            e,rem=divmod(sum(BT[i][i] for i in range(n)),k)
            assert rem==0 and e>=0
            if e: last=k
            T=[[(e if i==j else 0)-BT[i][j] for j in range(n)] for i in range(n)]
        rank+=last
    return rank
print("ranks of 13 coefficients",*[inertia_test(a) for a in coeff])
```

</details>

**Direct Gram checks.** Integer Glynn sums independently reproduced the dense permanents and five deletions. Changing the final atom of the coordinate test to \(e_0+b e_3\) with \(b=2,3,4\) gave \((s,r)=(38,200),(37,1800/11),(622/17,440/3)\), respectively. This calculation exercises atom normalization and the exact spectral boundary directly.

<details>
<summary>Independent program 4 · signed-integer Gram checks</summary>

```python
import ast
from pathlib import Path
from fractions import Fraction as Q
from itertools import permutations
from math import prod
point=next(ast.literal_eval(x.value) for x in ast.parse(Path("codex_round3_fiber.py").read_text()).body
           if isinstance(x,ast.Assign) and getattr(x.targets[0],"id",None)=="POINT")
def add(x,y):
    return (x[0]+y[0],x[1]+y[1])
def mul(x,y):
    return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def gram(v,w):
    return (sum(a*c+b*d for (a,b),(c,d) in zip(v,w)),
            sum(a*d-b*c for (a,b),(c,d) in zip(v,w)))
def glynn(A):
    n=len(A)
    rr=ii=0
    for k in range(2**(n-1)):
        signs=[1]+[1-2*((k>>s)&1) for s in range(n-1)]
        z=(prod(signs),0)
        for col in zip(*A):
            z=mul(z,tuple(sum(t*w[j] for t,w in zip(signs,col)) for j in (0,1)))
        rr+=z[0]
        ii+=z[1]
    assert ii==0 and rr%2**(n-1)==0
    return rr//2**(n-1)
def data(point):
    A=[[gram(v,w) for w in point] for v in point]
    P=[[add(mul(A[i][j],A[i+1][j+1]),mul(A[i][j+1],A[i+1][j]))
        for j in range(0,10,2)] for i in range(0,10,2)]
    return A,P
def without(B,ids):
    return [[B[i][j] for j in range(len(B)) if j not in ids]
            for i in range(len(B)) if i not in ids]
A,P=data(point)
print('dense fine, coarse',glynn(A),glynn(P))
for k in range(5):
    q=Q(glynn(without(A,{2*k,2*k+1})),glynn(without(P,{k})))
    print(k+1,float(q),q<5)
delta=(0,0)
for p in permutations(range(4)):
    sign=(-1)**sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))
    term=(sign,0)
    for i,j in enumerate(p):
        term=mul(term,A[i][4+j])
    delta=add(delta,term)
print('off-block det',delta)
def mass(A):
    return sum(Q(a*a+b*b,A[i][i][0]*A[j][j][0]) for i,row in enumerate(A)
               for j,(a,b) in enumerate(row))
for n in (2,3,4):
    vectors=[[int(j==x) for j in range(4)] for x in (0,1,0,2,0,1,0,1,0)]
    vectors.append([1,0,0,n])
    A,P=data([[(a,0) for a in v] for v in vectors])
    print('boundary',mass(A),Q(glynn(A),glynn(P)))
```

</details>

---

<details>
<summary>Archived referee report on round 1, retained for the references in STATUS.md</summary>


# Referee report on the PSD permanent round

26 November 2026. The only matching submission is `CODEX_ROUND.md`, SHA-256 `9627f9ba304d4a80f31551ef5e7c91ba1b53ed6892e67d25ff9e4eeba01918eb`. Line references below refer to that file unless another is named.

**The four rank-three Marcus claims are VALID.** The tightest submitted certificate is the five-block one. I reproduced its 599 leaves and its lower ratio of \(1.000001123297\). The block-diagonal increment and rank-eight reduction are **VALID** given Tubbenhauer’s cited four-block theorem. The HK calculations survive, with two corrections to their presentation. An order-four open-problem inference is **INVALID** as a literature assessment. Lavi’s earlier order-four permanent-on-top preprint implies HK at that order for arbitrary complex PSD factors.

| Claim | Verdict | Decisive check |
|---|---|---|
| Marcus \((5,2)\), rank at most three | **VALID** | 599 closed rectangles, 334 requiring the extra row bound. Ratio \(\ge 1000001123297/10^{12}\). |
| Marcus \((6,2)\), same rank | **VALID** | 10 closed intervals. Ratio \(\ge 201960456283/200000000000\). |
| Marcus \((7,2)\), same rank | **VALID** | 5 closed intervals. Ratio \(\ge 1018354375621/10^{12}\). |
| Marcus \((8,2)\), same rank | **VALID** | 4 closed intervals. Ratio \(\ge 944314353209/500000000000\). |
| Monotonicity of the five-block gap under PSD block-diagonal increments | **VALID** | Both nonconstant coefficients for a one-block rank-one increment are nonnegative. |
| Rank-three-plus-block-diagonal family and reduction to ranks 4–8 | **VALID** | Orthogonal projection gives the required decomposition for every input of order ten. The unrestricted inequality and its positive-definite equality characterization are separate claims. |
| Minimum of the old order-four HK estimate | **VALID WITH FIXES** | \(p=40/151\). The eight-place decimal is rounded. |
| Two order-four HK witnesses and dominant Jensen loss | **VALID WITH FIXES** | All four permanents and the stated loss enclosures check. The row called “Carlen–Lieb–Loss” includes a further AM–GM loss. |
| No prior resolution found for order-four rank-three HK (line 9) | **INVALID** as an assessment of available results | The missed implication is order-four permanent-on-top \(\Rightarrow\) the normalized Hadamard bound \(\Rightarrow\) HK by Lieb. The narrower statement that the round’s own scalar estimate fails is **VALID**. |
| Refutation probes, line 13 | **VALID** as sampled observations | The seeded floating-point run reproduces all five minima. |

## Marcus proof audit

**Lines 7, 19–25. Normalization and packet comparison — VALID.** The two inequalities agree with `STATEMENT.md` §§1 and 2b. If \(\Lambda_i\) is the product of the rescalings in packet \(i\), then \(P_{ij}\) acquires \(\overline{\Lambda_i}\Lambda_j\). Both permanents scale by \(\prod_i|\Lambda_i|^2\). A zero atom gives a zero row in each matrix. For nonzero atoms the symmetrized pair represents a nonzero quadratic polynomial. Thus \(P\) is a Gram matrix of nonzero vectors and \(\operatorname{per}P>0\) by the Gaussian formula in `PROOF.md:40–46`. This justifies all the ratios above. The sum of the four squared moduli in a block is \(4H_{ij}\). Applying \(2|xy|\le |x|^2+|y|^2\) to both permanent terms gives the factor \(2\). The row sum is \(m\operatorname{tr}(R_iR)\), a convex combination of the eigenvalues of \(mR\), and summing the rows gives \(m^2p\).

**Lines 27–35. Fractional Brégman bound — VALID.** Hold each individual row sum fixed. Multilinearity permits simultaneous row vertices, and independent Bernoulli rounding of the possible fractional entries preserves the permanent in expectation. Applying the binary theorem inside that expectation gives the product of linearly interpolated factors, including a zero factor for a zero row. In `codex_rank3_certificate.py:49–75` the integer power tests bound the factorial roots from above. Monotonicity and discrete concavity are checked *after* rounding. AM–GM followed by concavity therefore gives \(F(\sum s_i/m)^m\). [Schrijver’s proof of Brégman’s theorem](https://ir.cwi.nl/pub/9892/9892D.pdf)

**Lines 37–60. Sphere and tilted lower bounds — VALID.** Wick contraction gives \(\operatorname{per}A\), and the radial moment is \((2m+2)!/2\) in complex dimension three, including when the frame lies in a proper subspace. Size-biasing the simplex distribution by coordinate \(j\) gives \(3E[|w_j|^2\log|w_1|^2]=\mathbf1_{j=1}-H_3\). Consequently \(E[q\log F_0]=2m(\operatorname{tr}TR-H_3)\). For \(T=R\), \(E[q^2]-1=(3p-1)/4\). Substitution yields exactly \(C_m\) and the slope \(2m-3/4\) in the round and in `PROOF.md` (T2). The exceptional sets where \(q\) or a linear form vanishes have sphere measure zero. For the two-eigenvector tilt, the double integral against simplex density 2 is the divided difference of \(2G\) at \(0,b,a\) with \(G''(x)=x\log x\). The two limiting Beta integrals give the displayed entropies. The verifier correctly takes the upper log at \(a\) and the lower log at \(b\) before subtraction. In the coordinate example, \(4!4!2!=1152\), \(\operatorname{per}H=2!2!=4\), \(\operatorname{per}P=128\), and the old lower bound for \(\operatorname{per}A/32\) is \(2.929987\ldots<4\).

**Lines 62–72. Five rows of degree at most two — VALID.** Take vertices at the *original fixed row sums*. This preserves the total and the lower row bound. With a positive matching placed on the diagonal, each row has at most one alternative edge. A feasible switch is exactly a union of directed cycles. The cycles are vertex-disjoint, and a row outside them has diagonal weight at most one. On a cycle with orientation weights \(a,b\), \((1-a)(1-b)\ge0\) gives \(a+b\le1+ab\), where \(ab=\prod t_i\). There can be at most two cycles. For two cycles, retain two rows on each even when the cycle lengths are 2 and 3. The unused fifth row still consumes at least \(\ell\). For the two means, \(1+u^2-2v+v^2\) decreases with \(v\in[0,1]\) at fixed sum \(u\). Concentrating the allowed sum up to the cap therefore bounds the product by the stated \(V\). The single-cycle term also bounds a matching with no cycle.

**Lines 74–85. Truncating high rows — VALID.** Strictly high rows have positive excess, so \(S\le10\) excludes \(h=5\). The clipped rows have sum two, still at least \(\ell\). Once \(j\) singleton columns are chosen distinctly, deleting the selected rows removes exactly \(2j\) from the clipped row total before deleting columns. The remaining minor therefore has mass at most \(S-\Delta-2j\le S-2j\). Repeated singleton columns give zero. Maclaurin’s bound for the elementary symmetric sum supplies the stated \(\binom hj(\Delta/h)^j\). In each of the eight intervals the low endpoint gives a valid upper estimate for the clipped term and the high endpoint for the residual. For the alternative estimate, raise the low group to the available budget if necessary, then transfer excess from the high mean down to two. The final low mean is \((S-2h)/(5-h)\le2\), so log concavity increases the product throughout the transfer. A zero row is immediate. `codex_rank3_certificate.py:120–145` takes the minimum within each \(h\) and the maximum over \(h\), in the required order.

**Lines 87–103. Domain, arithmetic and prior baseline — VALID.** The ordered trace-one simplex permits exactly \(-r/2\le s\le\min(r,1/3-r)\). Splitting at \(r=1/6\) makes both \(s\) and \(r+s\) bilinear, hence their extrema are attained at corners. In particular \(r+s\ge r/2\ge0\), which justifies squaring its lower endpoint in line 185 of the script. The interval for \(s^2\) includes zero whenever appropriate. The cap and total are rounded toward larger admissible sets and the row minimum toward a smaller one. The exp remainder uses the first omitted term divided by \(1-x/(d+2)\). The atanh remainder starts at power 41, including its denominator 41. The two children cover each entire parent, and acceptance requires a strict exact inequality. I also recomputed the *earlier* cell count in `PROOF.md:29–38` by comparing the squared factorial expression against \((2718/1000)^{3mk}\) and \((2719/1000)^{3mk}\). Exactly 41 of 45 pass, and the four failures are precisely the four rows above. `STATUS.md` lines 53–58 is the old baseline and lines 80–84 are the subsequent addendum.

**Lines 105–113. Block increments and projection — VALID given the cited theorem.** Write the exceptional pair product as \(f_0+\sqrt t\,wf_1+t w^2 f_2\). Independence and \(E[w^j\bar w^k]=\mathbf1_{j=k}j!\) give the two fine coefficients. Only \(P_{ii}\) changes, so the coarse coefficient uses the principal permanent with packet \(i\) deleted. After subtracting, the coefficient of \(t^j\) is
\[
 j!\big(\|f_jL\|^2-\|f_j\|^2\operatorname{per}P_{\hat i}\big).
\]
For the linear \(f_1\), Lieb gives \(\|f_1L\|^2\ge\|f_1\|^2\|L\|^2\). For scalar \(f_2\) this is equality. Theorem 5D.1 explicitly gives \(\|L\|^2\ge\operatorname{per}P_{\hat i}\) for the four remaining quadratic packets in arbitrary ambient dimension. Its two-plane condition concerns a *marked packet*. Summing rank-one increments proves monotonicity. Projecting both atoms of one packet onto the span of the other eight preserves all cross-block entries and leaves a positive Gram residual supported on that packet. Thus a negative gap descends to rank at most eight. Rank at most three is excluded above. A strict negative gap also persists under sufficiently small positive diagonal perturbations. In fact, for the inequality alone, ranks below eight are limits of rank-eight PSD matrices of this order. The projection argument gives no equality classification. [Tubbenhauer, Theorem 5D.1](https://arxiv.org/html/2611.22058v1#S5.SS4) · [Lieb’s block permanent inequality](https://doi.org/10.1512/iumj.1967.16.16008)

## Order-four Hadamard–Kronecker audit

**Lines 117–122. Scalar minimum — VALID WITH FIXES.** Put \(d=9,N=16\) in (T2). The tensor slope is \(16-9/10=151/10\). For correlation factors, \(u=\sum|a_{ij}b_{ij}|^2/16\le\min(\operatorname{tr}R_A^2,\operatorname{tr}R_B^2)\le\sqrt p\), which gives \(U=4\log(24p)\). Differentiating gives \(151/10-4/p\) and \(4/p^2>0\). The stationary point is attainable at rank exactly three. For the simplex Gram \(S\), take \(A=B=(1-t)S+tzz^*\) with \(z=(1,1,-1,-1)^T\). For \(0\le t<1\) the three nonzero eigenvalues of \(A/4\) are \((1+2t)/3,(1-t)/3,(1-t)/3\), and the purity \((1+2t^2)/3\) sweeps \([1/3,1)\). Thus \(p=40/151\) occurs before the rank drops. The minimum is \(-4.3819793587128249\ldots\), inside the printed enclosure. Line 3 should use \(\approx-4.38197936\) for the rounded value.

**Lines 124–141. Two witnesses — VALID WITH FIXES.** The near-minimum Gram has three independent directions since its fourth atom has a nonzero \(e_3\) component. The simplex has eigenvalues \(4/3,4/3,4/3,0\). I also recomputed the permanents by an integer Glynn sign sum, independently of the supplied subset DP and Ryser routines. The denominators after clearing the common Gram denominator \(s\) are \(s^4,s^8,s^{32}\) for the three permanent rows below.

| Quantity | Near-minimum pair | Simplex pair |
|---|---:|---:|
| \(p,\ u\) | \(1089/4096,\ 465/1024\) | \(1/9,\ 7/27\) |
| \(\operatorname{per}A\) | \(17/4\) | \(40/27\) |
| \(\operatorname{per}(A\circ B)\) | \(209/64\) | \(88/81\) |
| \(\operatorname{per}(A\otimes B)\) | \(1630145835381/2097152\) | \(6290678092496896/205891132094649\) |
| True log margin | 8.82979513 | 3.08792597 |
| Old smooth bound | −4.38195270 | −3.22890481 |
| Old tensor bound against exact Hadamard side | −1.70254622 | 0.36286157 |
| Exact tensor side against old Hadamard bound | 6.15038865 | −0.50384041 |
| CLL with actual column norms, log loss | 1.22873155 | 1.58125095 |
| Subsequent column-norm AM–GM loss | 0.43420389 | 0 |
| Purity substitution loss | 1.01647102 | 2.01051543 |
| Spherical Jensen loss | \(\approx 10.45901617\) | \(\approx 2.72506440\) |

The two middle column-norm losses add to the entry the round labels “Carlen–Lieb–Loss”. For the first witness the squared column norms of \(A\circ B\) are \(593/256,593/256,1,209/128\). For the simplex they are equal. This accounts for the entire labeling correction. The total upper loss is about 2.67941 on the first pair and 3.59177 on the second. Lieb applied to \(B\otimes A\), permutation-similar to \(A\otimes B\), gives \((\operatorname{per}A)^4\) because \(b_{jj}=1\). The exact single-factor row in the table verifies both comparisons in line 141. The first witness also has \(0\le A\circ A\le A\) entrywise. The simplex belongs to the earlier constant-off-diagonal HK case in `STATEMENT.md:31–33`. [Carlen–Lieb–Loss](https://arxiv.org/abs/math/0508096) · [Zhang’s survey](https://arxiv.org/abs/1608.02844)

I independently resolved the entropy interval on the first witness. If \(\lambda_i\) are the three nonzero eigenvalues of \(A/4\), put \(X=1-q/9\), \(b_{ij}=1-\lambda_i\lambda_j\), and \(M_k=E[X^k]=h_k(b)/\binom{k+8}{8}\), by the uniform simplex moments. Here \(h_k\) is the complete homogeneous symmetric polynomial. One eigenvalue is \(1/4\), and the remaining two have sum \(3/4\) and product \(7/128\). This makes every coefficient of \(\prod_{ij}(1-b_{ij}z)^{-1}=\sum h_k z^k\) rational. The first 450 terms of
\[
 E[q\log q]=\log9-9\sum_{k\ge1}(M_k-M_{k+1})/k
\]
leave a nonnegative subtracted tail at most \(9M_{451}/451<7.0\times10^{-11}\), by summing a geometric series pointwise. Bounding \(\log9=4\operatorname{atanh}(1/2)\) by 50 terms and its geometric tail gives \(0.06595704820<E[q\log q]<0.06595704828\). Thus the entropy relaxation loses about \(0.07332518\), and the Jensen loss in the table lies well inside the round’s original enclosure. This identifies the largest individual loss for this witness only.

## Prior art and novelty

**The missing order-four implication.** Lavi’s Theorem 3.1 states that for every complex PSD matrix \(A\) of order four its Schur power satisfies \(\Pi(A)\preceq(\operatorname{per}A)I_{24}\). For correlation \(B\), \(\Pi(B)^T\) is PSD with trace 24. In the trace expansion each permutation term for \(A\circ B\) occurs 24 times, so
\[
 \operatorname{per}(A\circ B)
 =\tfrac1{24}\operatorname{tr}\big(\Pi(A)\Pi(B)^T\big)
 \le\operatorname{per}A.
\]
Raising to the fourth power and applying the preceding Lieb inequality proves order-four HK. Normalizing positive diagonals preserves the inequality, and a zero diagonal gives a zero row on both sides. This is the argument already used at order three in `PROOF.md:81–84`. The September preprint predates this round. I verified its theorem statement and this deduction. Its external computer-assisted proof is an input here and was not replayed. [Lavi, Theorem 3.1](https://hexagonmath.org/pdf/2611.00429v1) · [Zenodo preprint](https://doi.org/10.5281/zenodo.23001182) · [proof supplement](https://doi.org/10.5281/zenodo.22976216)

**Marcus.** My brief search found no earlier public statement covering the four new complex rank-three cells, or explicitly stating this five-block gap monotonicity and rank-eight reduction. The earlier local proof supplies the Gaussian estimate and the rank-two cases. The five-row cycle estimate and its use in the five-block certificate are the clearest candidates for a new contribution. The rank reduction is a short consequence of the four-block theorem. No priority follows from this search.

- **arXiv.** Tubbenhauer v1, Theorem 1A.1, includes \(m\le4\) and \(m=5,k\ge3\). At \(k=2\) the general threshold also misses \(m=5,\ldots,8\). Section 9 gives a negative value for one marked closure. It supplies no counterexample to the matrix inequality. Ma’s Lemma 2.2 and §3 already use fractional Brégman interpolation and spectral sphere tilts for Chollet’s inequality. [Tubbenhauer](https://arxiv.org/html/2611.22058v1) · [Ma](https://arxiv.org/html/2609.37461v1)
- **Zenodo.** Direct record requests returned HTTP 403. I checked the registered Zenodo records through DataCite, including title searches for “block permanent”, “block permanents”, “per-in-per” and “Hadamard-Kronecker”. Nearby results include Yi–Gill–Bu on three quadratic blocks and Panorias on four-cycle support. DataCite dates Lavi’s order-four preprint to 27 September and its supplement to 26 September. The project’s own November deposit has a restricted, generic title. Its public metadata does not identify these four certificates. [Three quadratic blocks](https://doi.org/10.5281/zenodo.24520498) · [four-cycle support](https://doi.org/10.5281/zenodo.24270946) · [local project’s DOI metadata](https://api.datacite.org/dois/10.5281/zenodo.24548335)
- **GitHub.** I checked Tubbenhauer’s public theorem index and the MI-12 problem entry. Neither lists these four rank-three conclusions. Lavi’s public Minc list additionally reports the acyclic block-pattern case. These are overlaps on restricted inputs. [Theorem index](https://github.com/dtubbenhauer/permanents/blob/main/ai/theorem-index.md) · [MI-12](https://github.com/ajt60gaibb/OpenProblemsInNLA/blob/main/matrix-inequalities-and-norms/MI-12/README.md) · [Lavi’s list](https://yair-lavi.com/mincs-list/)

## Local reproduction

The five submitted SHA-256 entries matched. I ran the scripts below with assertions enabled using `nice -n 10 python3 -B`. All exited zero. macOS emitted `nice: setpriority: Operation not permitted` and executed Python at inherited niceness 15, verified before and inside the wrapper. The requested invocation was used and its priority adjustment was denied.

| Script | Observed result |
|---|---|
| `codex_rank3_certificate.py` | Four certificates and all fractions in the verdict table. |
| `codex_hk_diagnosis.py` | DP and Ryser agree on both sizes for both witnesses. The outward log intervals reproduce lines 122 and 130–137. |
| `codex_lemma_audit.py` | 600 row spot checks, 592 refined checks, six nonnegative increment polynomials. Universality comes from the proofs. |
| `cert_m3_rank2.py` | Earlier supporting test reproduced 216 and 27 vertex choices, interval gap \(>0.07757\), and the \(k=3\) factor \(>1.32765\). Its vertex-extrema tolerance and printed interval test are separate from the new rational verifier. |
| `codex_probe.py` | NumPy 2.5.5 and Numba 0.68.1. The five sampled minima in the submitted order were 2.2649666, 3.3675549, 4.9938506, 6.5946327 and 0.0099459737. |

## Independent check written for this review

I tested the *original Gram inequality* with integer arithmetic on **896 continuous families**. This check imports no project code and uses no row envelope, interval subdivision, numerical eigenvalues or submitted permanent routine.

Let \(z_1,z_2,z_3\) be standard independent complex Gaussians. Index the six quadratic monomials \(z^\alpha\) by \(11,12,13,22,23,33\). Choose any multiset of \(m-2\) coordinate-monomial packets, with multiplicities \(c_\alpha\) and total exponent \(d=\sum c_\alpha\alpha\). Use the fixed complex packet \(h=(z_1+i z_2+z_3)(z_1+z_2+(1+i)z_3)\) and allow the last packet \(q=\sum q_\beta z^\beta\) to vary over all complex quadratics. In particular this includes every product of two complex linear forms for that last packet.

For the fine permanent, expand \(z^dhq\). Monomial orthogonality gives a squared norm with weight \((d+\alpha+\beta)!\) and terms collide when \(\alpha+\beta\) agrees. For the coarse permanent, introduce six independent complex Gaussians \(g_\alpha\) of variances \(\alpha!\). Then \(\sum h_\alpha g_\alpha\) and \(\sum q_\alpha g_\alpha\) have precisely the packet Gram covariances by Wick. Expand the product with \(g^c\). Here terms collide when \(e_\alpha+e_\beta\) agrees, and exponent \(v\) has weight \(v!\prod(\alpha!)^{v_\alpha}\). Factorials of multi-indices denote products. Both norms become real symmetric \(12\times12\) forms in \((\Re q,\Im q)\). The checker finds the largest **integer** \(k\) for which the fine form minus \(k\) times the coarse form is positive definite throughout each row of the following table. It verifies every Bareiss division and every positive pivot.

| \(m\) | Multisets, each with a free \(q\) | Certified strict factor for \(q\ne0\) |
|---:|---:|---:|
| 5 | 56 | 9 |
| 6 | 126 | 36 |
| 7 | 252 | 149 |
| 8 | 462 | 662 |

These stronger factors apply to the specified families. The general four results use the full-domain certificates. Both Python blocks below can be replayed in order, without creating a script file.

```python
from itertools import combinations_with_replacement
from math import factorial, prod

def units(n):
    return [tuple(int(i == j) for i in range(n)) for j in range(n)]

def plus(a, b):
    return tuple(x+y for x, y in zip(a, b))

axes = units(3)
power = [plus(axes[i], axes[j]) for i, j in combinations_with_replacement(range(3), 2)]
labels = units(6)
h = [(1,0), (1,1), (2,1), (0,1), (0,1), (1,1)]

def coefficients(shifts):
    rows = {}
    for i, (a, b) in enumerate(h):
        for j in range(6):
            u, v = rows.setdefault(plus(shifts[i], shifts[j]), ([0]*12, [0]*12))
            u[j] += a
            u[6+j] -= b
            v[j] += b
            v[6+j] += a
    return {e: [[u[i]*u[j]+v[i]*v[j] for j in range(12)] for i in range(12)]
            for e, (u, v) in rows.items()}

fine, coarse = coefficients(power), coefficients(labels)

def form(table, base, variances):
    ans = [[0]*12 for _ in range(12)]
    for shift, matrix in table.items():
        weight = prod(factorial(k)*v**k for k, v in zip(plus(base, shift), variances))
        for i, row in enumerate(matrix):
            for j in range(i, 12):
                ans[i][j] += weight*row[j]
    return ans

def positive(a):
    previous = 1
    for j in range(12):
        pivot = a[j][j]
        if pivot <= 0:
            return False
        for r in range(j+1, 12):
            for s in range(r, 12):
                num = pivot*a[r][s] - a[j][r]*a[j][s]
                a[r][s], remainder = divmod(num, previous)
                assert remainder == 0
        previous = pivot
    return True

variance = [prod(map(factorial, v)) for v in power]
for m in range(5, 9):
    count, limit = 0, None
    for old in combinations_with_replacement(range(6), m-2):
        c = tuple(old.count(j) for j in range(6))
        d = tuple(sum(power[j][i] for j in old) for i in range(3))
        f, p = form(fine, d, (1,1,1)), form(coarse, c, variance)
        def test(k):
            return positive([[a-k*b for a,b in zip(x,y)] for x,y in zip(f,p)])
        count += 1
        if limit is not None and test(limit):
            continue
        hi = limit
        if hi is None:
            hi = 1
            while test(hi):
                hi *= 2
        lo = 0
        assert test(lo)
        while hi-lo > 1:
            mid = (hi+lo)//2
            if test(mid):
                lo = mid
            else:
                hi = mid
        limit = lo
    assert limit > 1
    print(m, count, limit)
```

## Second full-domain certificate retained and replayed

An earlier version of this review file contained the following alternative verifier. I audited and reran it separately from the new matrix-family test above. Its output was

| \(m\) | Regions | Ratio rounded down |
|---:|---:|---:|
| 5 | 589 | 1.001247 |
| 6 | 96 | 1.203913 |
| 7 | 96 | 2.648228 |
| 8 | 96 | 6.576984 |

The five-block cover uses the ordered eigenvalue triangle. Convexity gives a vertex maximum for purity, and the tangent at the centroid gives a lower bound. The tilt entropy majorant here follows by putting \(a=2t-1\). Under the simplex law, the sum of the top two coordinate masses is independent of their normalized difference \(g\), uniform on \([-1,1]\). Factoring the density as \((3/2)(|w_1|^2+|w_2|^2)(1+ag)\) gives
\[
 D_t=\log(3/2)-1/3+\sum_{k\ge1}\frac{a^{2k}}{(2k-1)(2k)(2k+1)}
 \le 0.073+a^2/6+0.027a^4.
\]
At \(a=1\) the sum from \(k=2\) onward is \(\log2-2/3\), and its terms are positive. Integer Taylor comparisons in the code certify the decimal upper constants. The second way of handling high rows scales each high row from \(2+\delta_i\) to 2, then applies the cycle bound at the scaled row sums. Restoring those rows costs at most \((1+\Delta/8)^4\) by AM–GM on at most four factors padded with ones. This supplies a full-domain cross-check independent of the submitted singleton-minor calculation.

```python
from fractions import Fraction as Q
from math import factorial

one = Q(1, 3)
roots = (0, 1000, 1415, 1818, 2214, 2606, 2994, 3381, 3765)
assert all(v**j >= factorial(j)*1000**j for j,v in enumerate(roots) if j)
assert all(roots[j] > roots[j-1] for j in range(1, 9))
assert all(2*roots[j] >= roots[j-1]+roots[j+1] for j in range(1, 8))

def row(x):
    j = int(x)
    if x == j:
        return Q(roots[j], 1000)
    return (roots[j] + (x-j)*(roots[j+1]-roots[j]))/1000

def exp16(x):
    assert x >= 0
    term = total = Q(1)
    for n in range(1, 17):
        term *= x/n
        total += term
    return total

e_hi = Q(271829, 100000)
assert sum(Q(1,factorial(j)) for j in range(11)) + Q(12,11*factorial(11)) < e_hi
assert exp16(Q(406,1000)) > Q(3,2) and exp16(Q(6935,10000)) > 2
def base(m):
    return Q(factorial(2*m+2), 2**(m+1))/e_hi**(3*m)

def cycle(cap, S, ell):
    C = cap-1
    B = max(Q(0), (S-4-ell)/2)
    x = min(C,B)
    y = min(C,B-x)
    return max(1+C*C, (1+x*x)*(1+y*y))

def five_upper(cap, S, ell):
    if cap <= 2:
        return cycle(cap,S,ell)
    D = max([Q(0)] + [min(h*(cap-2), S-2*h-(5-h)*ell) for h in range(1,5)])
    return max((1+D*(i+1)/32)**4 * cycle(2,S-D*i/4,ell) for i in range(4))

tilts = []
for j in range(4,9):
    t = Q(j,8)
    a = 2*t-1
    tilts.append((t, Q(73,1000) + a*a/6 + Q(27,1000)*a**4))

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def ratio(tri):
    z = tuple(sum(axis)/3 for axis in zip(*tri))
    p0 = max(one, min(2*dot(z,v)-dot(z,z) for v in tri))
    p1 = max(dot(v,v) for v in tri)
    gain = Q(37,4)*(p0-one)
    for t, cost in tilts:
        gain = max(gain, min(10*(t*x+(1-t)*y-one) for x,y,_ in tri)-cost)
    lower = base(5)*exp16(gain)
    upper = row(5*p1)**5
    cap, S, ell = 5*max(v[0] for v in tri), 25*p1, 5*min(v[2] for v in tri)
    if cap <= 3 and S <= 10:
        upper = min(upper, five_upper(cap,S,ell))
    return lower/upper

def midpoint(a,b):
    return tuple((x+y)/2 for x,y in zip(a,b))

stack = [(((one,one,one),(Q(1,2),Q(1,2),Q(0)),(Q(1),Q(0),Q(0))), 0)]
leaves = []
while stack:
    tri, depth = stack.pop()
    r = ratio(tri)
    if r > Q(1001,1000):
        leaves.append(r)
        continue
    assert depth < 18
    a,b,c = tri
    u,v,w = midpoint(a,b),midpoint(b,c),midpoint(c,a)
    stack.extend((child,depth+1) for child in ((a,u,w),(b,v,u),(c,w,v),(u,v,w)))
print(5, len(leaves), min(leaves)*10**6//1)

for m in (6,7,8):
    ratios = []
    for j in range(96):
        lo = one + Q(j,144)
        hi = lo + Q(1,144)
        ratios.append(base(m)*exp16((2*m-Q(3,4))*(lo-one))/row(m*hi)**m)
    assert min(ratios) > 1
    print(m, len(ratios), min(ratios)*10**6//1)
```

To replay both embedded checks from this directory:

```sh
awk '/^```python$/{p=1; next} /^```$/{p=0} p' REVIEW_codex_astra.md |
    nice -n 10 python3 -B -
```

</details>
