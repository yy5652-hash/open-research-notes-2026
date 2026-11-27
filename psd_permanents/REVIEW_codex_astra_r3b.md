# Independent referee report on Marcus’s five quadratic blocks

**Overall verdict — VALID WITH FIXES.** For ten nonzero atoms in complex dimension at most four, normalized to unit length, the proof establishes \(\operatorname{per}A>\operatorname{per}P\) whenever \(s=\sum_{ij}|A_{ij}|^2\ge37\). I also confirm the sharp value \(9-4\sqrt3\) for the specified cyclic core with two arbitrary quadratic completions. A different exact spectral cover and a fresh polynomial certificate for the cyclic inequality both passed. The graph proof needs a coefficient correction. The dense checker contains a false auxiliary error estimate, for which a one-sided estimate suffices. Rank four with \(25\le s<37\) remains only partly covered by this manuscript.

The reviewed file is **CODEX_ROUND3.md**, SHA-256 **f0c3774b1ea4c2fb29fb72bd7b992e081fb63848ac90a4041d497ad64250a519**. It was the highest numbered report at intake. The separate round-4 work was marked in progress in STATUS.md. Line references in the table are to the reviewed file.

## Verdicts by claim

| Lines | Claim | Verdict and decisive check |
|---|---|---|
| 3–9, 132 | Normalization, positivity, scope | **VALID.** Both permanents pick up the same factor. The denominator is positive for nonzero packets. Rank four forces \(s\ge25\). The infimum over the entire failed-deletion region has only an upper bound from the cyclic example. |
| 13 | Relation to earlier work | **VALID WITH FIXES.** The stated theorem ranges agree with the cited sources. The November 24 Zenodo preprint already uses exact partial-transpose certificates for quadratic packets. The GitHub five-packet obstruction also merits citation. |
| 15, 121–128 | Search and dense endpoint | **VALID** as finite observations. I reproduced 99 of 200 qualifying starts and 20 of 20 qualifying rounded endpoints. Direct signed-integer permanents reproduce the dense ratio and all five deletion tests. |
| 19–32 | Completion test and three monomials | **VALID.** Partial transposition gives the required complex quadratic form. All 1,100 monomial blocks are positive definite at ratio 2. |
| 34–36 | Two monomials and a third supported on two modes | **VALID.** The ordered parameter profiles number 4,950. All 246 direct classes pass. A unitary on the complementary plane maps the last class to a checked class. |
| 7, 38 | One-percent stability | **VALID** for the stated quadratic Gaussian norm and actual Gram completions. The deletion estimate applies to the original factored packets. |
| 42–69 | Sharp two-completion bound for each \(h\) and global cyclic minimum | **VALID.** Independent interpolation and exact elimination give rank 95 and positive semidefiniteness for each of 13 coefficient matrices. Two complementary squares attain the bound, including the endpoints. |
| 71–72 | Extremizer at \(s=26\), five failed deletions | **VALID.** The frame spectrum is \((3,3,2,2)\). Both types of deletion have ratio strictly below 5. |
| 76–93 | Spectral lower bound, row envelope and full band \(s\ge37\) | **VALID.** The covariance Jacobian and entropy have the stated signs. A separate exact cover using different log enclosures, multipliers and subdivisions includes the boundary \(s=37\). |
| 97–103 | Two-packet excess and matching lemma | **VALID.** The Wick contraction, rank-two trace inequality and half-integral matching argument give the stronger lower bound \(b(S_0)+T_2/4\). |
| 105–113 | Graph and near-tight criteria | **VALID WITH FIXES.** Line 105 prints \(T_2/5\), whereas the checker cancels \(T_2/4\). Line 103 proves the latter coefficient on every required bin. Both covers reproduce with the stronger justification. |
| 115–117 | Mixed-angle obstruction | **VALID.** The proposed scalar data defeat the three stated estimates. Their saturated rows contradict the spectrum of a tight physical frame. |
| 128–130 | Off-block minor and \(11/10\) uniform dense completion | **VALID WITH FIXES** to the checker commentary. The minor excludes a rank-three core plus a packet-block-diagonal increment. The one-sided rounded Schur test certifies strict positivity. |
| Fiber script lines 45–59 | Total operator-norm loss bounded by the matrix size | **INVALID.** The fatal step is applying the pre-shift rounding-error bound after subtracting a diagonal matrix. An explicit positive definite \(3\times3\) input gives loss \(18/5>3\). |
| 134–149 | Reproduction as printed | **VALID WITH FIXES.** All eight round-3 Python entry points passed. The current manifest has one later path relative to the parent directory. The printed hash command fails from the prescribed working directory on that entry. |

## Proof audit

**Lines 3–15.** STATEMENT.md lines 10–21 and Zhang §7 give the same \(10\times10\) to \(5\times5\) comparison. The positive-definite equality clause does not apply to a rank-four matrix of order ten. PROOF.md, (T1) and the packet-Gram construction, give positivity as the Gaussian squared norm of a nonzero polynomial. Under \(u_a\mapsto c_a u_a\), each side is multiplied by \(\prod_a |c_a|^2\). A zero atom forces both sides to vanish. Writing \(F=\sum uu^*\) gives \(s=\operatorname{tr}F^2\ge(\operatorname{tr}F)^2/4=25\). CODEX_ROUND.md treats rank at most three in this cell. CODEX_ROUND2.md §1 gives the old rank-four threshold 45. Its line 181 gives \(r\ge r_{\hat i}/5\) by Lieb and degree-five symmetrization, so a deletion ratio below 5 leaves that test inconclusive. These scopes agree with STATUS.md lines 80–105. [Zhang’s survey](https://arxiv.org/abs/1608.02844)

For the numerical descent the other nine forms have nonzero product, and the fixed partner in the variable packet is nonzero. Multiplication by it, then by the remaining linearized outer packets, is injective. The denominator form in the four variable coordinates is therefore positive definite. Expansion on the variable row and column gives the transposed permanental cofactor matrix used in the search. Cholesky reduction of the generalized Rayleigh quotient is valid. The replay reproduced the minimum starting ratio \(89106388794020157843650927157576/28742739009067568407768772496605\), winning start 194 and unrounded endpoint ratio \(2.0718562896036907\). Exact endpoint comparisons give the reported filters. The count of trials supplies no universal lower bound.

**Lines 19–38.** Wick’s rule gives \(\|z^\alpha\|^2=\alpha!\) and the variance \(d_a=1+\mathbf1_{i=j}\) of the corresponding outer mode. For \(D=K-RL\), evaluating \(D_{ad,cb}\) on \(x\otimes\bar y\) gives \(\sum\bar x_a y_b D_{ad,cb}x_c\bar y_d\). Interchanging \(b,d\) gives the form of \(D\) on \(x\otimes y\). A retained weight multiplies the entire squared output coefficient, including its cross terms. Equality of fine exponents gives the difference blocks. Matching coarse exponents additionally requires equal mode multisets. Their dimensions sum to \(10+12\cdot4+42=100\). The verifier checks 20 representatives of the 220 core multisets, verifies the allowed range of all 35-entry weight tables, and tests positive leading minors in each block.

For the binomial, a nonzero integer exponent difference permits any desired relative phase by diagonal unitaries. The larger coefficient can be normalized to one. The three interval controls are the two endpoint matrices and the polarization at one copy of each endpoint. Their convex combination gives the whole quadratic pencil. The implementation’s weight depends only on the final fine exponent in each pencil. The count is \(\binom{11}{2}\,10\cdot9=4,950\). The sole indirect representative fixes \(z_0^2,z_1^2\). Takagi factorization on coordinates 2 and 3 preserves both fixed packets and diagonalizes the third there. The resulting square–square profile occurs in the direct enumeration.

For stability, insert each error by the symmetric-product norm bound \(\sqrt{\binom{k}{2}}\) with \(k\le10\). Delete each subset of the original factored packets by Lieb, then sum the seven nonempty error terms. The relative fine loss is at most \(\delta=(107/100)^3-1\) and the outer gain is at most \(\gamma=(409/400)^3\). Since \(7>\sqrt{45}\), \(9/4>\sqrt5\), and \(2(1-\delta)^2>\gamma^2\), the claimed strictness holds even on the specified closed error balls.

**Lines 42–72.** The two unit forms in packet \(j\) multiply to \(\omega^j q_j\). With \(t=h^2\), multiplying the three packets gives the two products on lines 52–53. Their squared norms are \(N=36(1-3t)^2+1440t^3\) and \(D=6+36t^2+96t^3>0\). The complementary degree and first-coordinate difference modulo three agree across every nonzero partially transposed entry. The supplied zero pivot rule is valid for a symmetric positive semidefinite matrix only with a zero residual row, which the code checks. My independent computation below uses all 100 modes of the two-packet coefficient space without assuming this block decomposition.

The squares \(z_2^2,z_3^2\) multiply both squared norms by four and are actual factored packets. The line-67 factorization has positive last factor on \(0\le t\le1/4\) and its double root \(t_0=(\sqrt3-1)/4\) lies inside that interval. This proves attainment for fixed \(h\) and the overall cyclic minimum. Each of the two plane coordinates receives frame mass 3, and the mixed frame entry vanishes by summing cube roots of unity. The complementary masses are 2 each. Deleting a complementary square preserves \(N/D\). For two surviving cyclic packets, direct multiplication gives fine norm \(4(1-t)^2+12t+48t^2\) and coarse norm \((1+4t)^2+(1-2t)^2\). Each coefficient of the expanded fine norm is less than five times the corresponding coarse coefficient. The maximum off-diagonal normalized modulus is \((1-2t_0)/(1+4t_0)>19/100\), and the squared within-packet overlaps are \(4t_0,4t_0,4t_0,1,1\).

**Lines 76–93.** The change \(z=T^{1/2}y\) contributes the complex Jacobian \(\det T\), and the radial moment has denominator exponent \(4+10=14\). Under the density proportional to \(X^k\), \(X=\|E_rw\|^2\) has beta parameters \(r+k,4-r\). The one-direction tilt gives a binomial average of \(H_j\) by Dirichlet moments. Its concavity follows from the nonpositive second differences of \(H_j\). Mixing directions in the top plane and taking the chord therefore gives the lower bound on the log overlap in line 80, including \(k=0\). The normalized transformed atom gains top-plane mass since the upper multipliers dominate all the lower ones. Concavity of log bounds each \(\log(u^*Tu)\) from below by the coordinate-weighted log terms. For the denominator the negative coefficient gives \(-14E\log(w^*Tw)\ge-14\log E(w^*Tw)\). Finally \(E_q\log X=H_{r+k-1}-H_{3+k}\); subtracting the tilt entropy gives exactly lines 84–87. Padding a lower-rank frame causes no division by a zero frame eigenvalue.

For the outer side, applying \(2|xy|\le |x|^2+|y|^2\) to both terms in a packet permanent yields \(|P_{ij}|\le2J_{ij}\). The total of \(J\) is \(25p\). The concave Brégman interpolation in round 1 bounds \(\operatorname{per}J\) by \(f(5p)^5\). Maximizing separately at fixed row sums and independently rounding the one fractional entry of each row gives a multiaffine upper bound per integer row box. Binary profile maxima are nondecreasing under increasing a row degree, since one may add an entry to a maximizing row. Both the submitted affine corner tests and my monotone upper-corner tests are justified by this construction. Sorting row degrees preserves the permanent maxima. My separate enumeration certifies the \(21/5\) bound for total at most \(19/2\).

The ordered spectrum has barycentric coordinates \(j(\lambda_j-\lambda_{j+1})\) on the four stated vertices, with \(\lambda_5=0\). The fine log bound for a specified witness is affine. The maximum purity occurs at a vertex and both pieces of the coarse upper envelope are nondecreasing, including at the switch. Splitting an edge covers the whole parent, and strict exclusion \(p_{\max}<37/100\) preserves its boundary. The submitted proof gives log margin at least \(128290/10^9\). My independent test gives a slightly different positive margin in the same domain.

**Lines 97–113.** Wick contraction yields \(1+4\operatorname{tr}(\Gamma_i\Gamma_j)+w_{ij}^2\). The matrix \(S_i^*S_j\) has rank at most two, giving \(|\operatorname{tr}(S_i^*S_j)|^2\le2\|S_i^*S_j\|_F^2\). The two squared singular values yield \(g(d)=1/2+2(d-1)/d^2\), with \(g'(d)=2(2-d)/d^3\ge0\). Cauchy–Schwarz on four eigenvalues gives \(\operatorname{tr}(\sum\Gamma_i)^2\ge25/4\). These facts imply both \(e_{ij}\ge3w_{ij}^2\) and the sum bound on line 101. Lieb gives all 15 disjoint-edge products. In a fractional tight component of the log polytope an alternating perturbation is possible unless an odd cycle forces every value to \(1/2\). For the intersecting set \(I\) and unused intersecting edges counted by \(N\), the 1,024-subset check gives \(5|I|+2N\le20\). At \(\sqrt M=3/2\) this bounds \(|I|(\sqrt M+1)+N\) by 10. On the lower side it can only decrease, and on the upper side its slope is at most four. Multiplying by \(\sqrt M-1\) and inverting the two increasing bounds gives the stated minimum \(b\). The case \(M=1\) is immediate.

The graph checker uses the lower coefficient \(1/4\) in **every** bin. The \(1/5\) on line 105 is a true weaker inequality and cannot justify that subtraction by itself. On \(S\ge5/2\), each branch of \(b\) has slope at least \(1/4\), and \(25/2-10g(h)\ge5/2\) throughout the bins. Thus line 103 supplies precisely \(b(25/2-10g(h))+T_2/4\). This repairs the discrepancy without changing any leaf test.

The symmetry ordering can be achieved by labeling the largest edge 01, the largest cross edge 02, then ordering 03 and 04. Greedy filling of the largest entry caps maximizes the row square sum. The numbers of permutations moving \(2,3,4,5\) indices are \(10,20,45,44\), which give the coefficients on line 107 after averaging over moved edges. In the pair-product test the cancelled square and quartic monomials are present in the outer expansion. The bounds on \(C_3,C_4,C_5\) count directed simple cycles with their respective multiplicities. Summing the two-squares bound over the third triangle vertex gives the cubic subtraction in line 109. The absolute spectral-radius estimate also works for odd fifth powers. Pairing opposite edges of each four-cycle gives \(C_4\le2D_{22}\). The script keeps the disjoint-cycle contributions at degrees four and five and uses conservative ceilings in its strict comparisons.

For \(\min d_i\ge1.53\), the normalized row cap is at most \(2.545/1.53-1<2/3\). Otherwise the 53 bins cover the full possible minimum, and the spread hypothesis gives \(d_i\le(u+2)/100\) there. With \(s-25\le1/400\), traceless Cauchy–Schwarz gives raw row sum at most \(5/2+\sqrt3/40<509/200\). At exact tightness the cap is \(5/2\), which also proves the arbitrary-spread corollary when every \(d_i\ge3/2\). The abandoned raw-cap 2.59 run supplies no certificate.

**Lines 115–132.** In the relaxed configuration \(T_2=27/16\) and \(S_0=11/2\). The three-edge outer permanent is \(1+3(3/4)^2+2(3/4)^3=113/32\), against \(179/64\), \(43/16\) and a spherical floor of about 2.8314. A low row exhausts its raw cap, so its entrywise nonnegative slacks vanish. Every high–low overlap is then zero even at the atom level. The two square packets span orthogonal lines of frame mass 2, which contradicts tightness at \(5/2\).

For the dense point my signed Gaussian-integer Ryser sum gives \(s=26.00442599628092\ldots\), the stated permanent ratio \(2.071870303879575\ldots\), and deletion ratios \(1.9034003265,\ 2.0718160755,\ 1.9050012926,\ 2.0718201813,\ 1.9005667026\) in packet order. The submitted checker also verifies both printed permanent integers by polynomial multiplication, the angular filters and a nonzero \(4\times4\) off-block minor. A packet-block-diagonal increment is zero on that entire submatrix, so it cannot repair the rank of a proposed rank-three core.

The modular lift of a dense completion entry is unique. The fine bound is \(10!\prod_{j=1}^6\|u_j\|^2\) by the product norm bound, and the outer bound \(5!2^5\prod_{j=1}^6\|u_j\|^2\) is smaller. The actual check includes the numerator and denominator of \(11/10\) and the factor of two needed to center the lift. For its subsequent real symmetric elimination, let \(S\) be the true Schur complement of a positive pivot and \(m\) its remaining order. The stored integer matrix is \(L=S+E-(m+1)I\) with \(E=E^T\) and \(0\le E_{ij}<1\). Therefore \(\|E\|_2<m\) for \(m>0\) and \(L\preceq S\). Backward induction on the positive pivots proves the required positive definiteness.

The stronger two-sided loss bound in the function comment is false. Use the positive definite input
\[
\begin{pmatrix}5&1&-1\\1&5&0\\-1&0&5\end{pmatrix}.
\]
On its first step \(S-L=\frac15\begin{pmatrix}14&-4\\-4&14\end{pmatrix}\), with largest eigenvalue \(18/5\). The proof only needs \(L\preceq S\).

## Reproduction

I ran the eight entry points in the reviewed folder, with assertions enabled and the literal prefix `/usr/bin/nice -n 10 python3 -B`. All exited zero. macOS printed `nice: setpriority: Operation not permitted` and continued into Python. The same invocation measured inherited effective niceness 15. The requested adjustment did not take effect.

| Script suffix after `codex_round3_` | Observed output |
|---|---|
| `two_free.py` | 20 orbits, 220 cores, 1,100 positive blocks |
| `binomial.py` | 246 direct classes, 382 intervals, one Takagi class, 4,950 profiles |
| `cyclic.py` | All 13 polynomial controls PSD on the single closed interval |
| `rows.py` | \(21/5\) upper bound, 128 leaves |
| `spectrum.py` | 4,380 positive and 2,208 excluded tetrahedra, positive depth 26 |
| `graph.py` | At cap \(2/3\), 10,751 rank/absolute and 2,013 matching leaves. Including the 53 other bins, totals 1,025,868 and 311,203 |
| `fiber.py` | Both published integers reproduced, and the \(11/10\) completion test passed |
| `search.py` | 99 qualifying starts, all 20 rounded endpoints retained |

I also replayed the two existing binary degree-table enumerations and compared all 126 positive-degree profiles. All 21 report/script entries in the current SHA256SUMS_codex.txt matched from this directory. Line 22 names `psd_permanents/REVIEW_codex_astra_r3.md`; that file resolves and its hash matches from the **parent** directory. This later addition explains the nonzero result of the manuscript’s literal checksum command.

## Novelty

- **arXiv.** Tubbenhauer’s Theorem 1A.1 covers four packets of any size and five packets of size at least three. For \((5,2)\) the general cutoff also fails, since \(2^2-1=3<15\). The two isolated complementary squares reduce the sign of the cyclic example to a three-packet case already covered. Ma explicitly uses spectral-subspace tilts for a rank-four Chollet inequality. These precedents matter for the sign on that subfamily and the analytic method. [Tubbenhauer](https://arxiv.org/abs/2611.22058) · [Ma](https://arxiv.org/abs/2609.37461)
- **Zenodo.** A public title search for “block permanents”, “per-in-per” and “block-permanent” found Yi, Gill and Bu’s November 24 three-block quadratic preprint and Panorias’s November 16 four-cycle result. Yi, Gill and Bu explicitly describe exact rational partial-transpose certificates for complex quadratic forms and an additive stability estimate. Lavi separately states an optimal additive rank-two bound for three packets. These are prior art for the method and isolated-packet sign. The local priority DOI exposes a restricted record and file hashes. Its public metadata do not identify either round-3 theorem. [Yi, Gill and Bu](https://zenodo.org/records/24520498) · [Panorias](https://zenodo.org/records/24270946) · [Lavi, Conjecture 9](https://yair-lavi.com/mincs-list/conjecture-9/index.html) · [Restricted record](https://zenodo.org/records/24548335)
- **GitHub.** Tubbenhauer’s project contains a dimension-eight witness excluding a global sum of whole-packet partial transposes of PSD operators. It tests a different representation from the two-free-packet test with a fixed core in dimension four. The public MI-12 catalogue gives the parent problem and older bibliography. In this bounded search I found no earlier matching theorem for the \(s\ge37\) rank-four region or the fixed-\(h\) multiplicative optimum with two freely interacting quadratics. Priority for those statements remains unestablished. [Five-packet obstruction](https://github.com/dtubbenhauer/permanents/blob/main/code/computations/five-packet-obstruction/README.md) · [MI-12](https://github.com/ajt60gaibb/OpenProblemsInNLA/blob/main/matrix-inequalities-and-norms/MI-12/README.md)

## Independent checks from scratch

Each Python block below was executed locally through standard input. They use only the standard library. The permanent witness check reads the published vectors as literal input data. The spectral and cyclic certificates import no project modules.

**1. The \(21/5\) row cap.** I counted admissible permutations using intersections of 120-bit sets for every multiset of five nonzero binary rows. This gives the binary maximum for each degree profile, since permuting rows preserves the permanent. Independent Bernoulli rounding in a row-vertex box gives the multiaffine degree interpolant. The upper corner majorizes it by monotonicity. Tightening each upper coordinate by the total budget and bisecting gives **126 binary profiles and 43,127 accepted boxes**. A zero row contributes zero.

```python
from functools import cache
from itertools import combinations_with_replacement, permutations

# One bit per bijection. Intersection counts the supported bijections.
perms = list(permutations(range(5)))
supports = [[sum(1<<j for j,p in enumerate(perms) if mask & (1<<p[i]))
             for mask in range(32)] for i in range(5)]
table = {}
for rows in combinations_with_replacement(range(1,32),5):
    bits = (1<<120)-1
    for i,mask in enumerate(rows):
        bits &= supports[i][mask]
    key = tuple(sorted(x.bit_count() for x in rows))
    table[key] = max(table.get(key,0),bits.bit_count())

mesh = 1024
budget = 19*mesh//2
@cache
def interpolate(rows):
    for i,v in enumerate(rows):
        a,b = divmod(v,mesh)
        if b:
            def change(x):
                return tuple(sorted(rows[:i]+(x,)+rows[i+1:]))
            num = ((mesh-b)*interpolate(change(a*mesh))+
                   b*interpolate(change((a+1)*mesh)))
            assert num%mesh==0
            return num//mesh
    return mesh**5*table.get(tuple(x//mesh for x in rows),0)

stack = [(tuple(a*mesh for a in js),tuple((a+1)*mesh for a in js))
         for js in combinations_with_replacement(range(5),5)]
accepted = 0
while stack:
    low,high = stack.pop()
    left = budget-sum(low)
    if left<0:
        continue
    high = tuple(min(b,a+left) for a,b in zip(low,high))
    if 5*interpolate(tuple(sorted(high)))<=21*mesh**5:
        accepted+=1
        continue
    j=max(range(5),key=lambda i:high[i]-low[i])
    assert high[j]-low[j]>1
    mid=(high[j]+low[j])//2
    stack.append((low,high[:j]+(mid,)+high[j+1:]))
    stack.append((low[:j]+(mid,)+low[j+1:],high))
print("binary types and accepted row boxes:",len(table),accepted)
```

**2. Full spectral domain.** For the submitted analytic inequality I constructed new affine witnesses with integer covariance multipliers, bisected an edge of greatest \(\ell^1\) length, and used independently rounded upper bounds for the five Brégman roots. For positive integer \(n\), Decimal’s correctly rounded \(\ln n\) lies between the adjacent representable values used below. Subtracting outward enclosures for the numerator and denominator encloses every rational logarithm. All comparisons and all spectrum vertices are rational. Floating point chooses witness parameters. Multiplying all the \(t_j\) by one common positive factor leaves the affine bound invariant. This permits the last multiplier to be 16. The replay gave **4,390 positive leaves, 1,996 excluded, maximum positive depth 27, and log margin at least \(109141/10^9\)**.

```python
from decimal import Decimal, getcontext
from fractions import Fraction as Q
from functools import cache
from itertools import combinations
from math import factorial, log

getcontext().prec = 44
@cache
def ilog(n):
    v = Decimal(n).ln()
    return Q(v.next_minus()) if n > 1 else Q(0), Q(v.next_plus()) if n > 1 else Q(0)

@cache
def logs(x):
    a, b = ilog(x.numerator), ilog(x.denominator)
    scale = 10**10
    lo, hi = (a[0]-b[1])*scale, (a[1]-b[0])*scale
    return Q(lo//1,scale), -Q((-hi)//1,scale)

h = [sum((Q(1,i) for i in range(1,j+1)), Q(0)) for j in range(14)]
types = []
for r in range(1,4):
    for k in range(11):
        c = logs(Q(factorial(13)*factorial(r+k-1),factorial(3+k)*factorial(r-1)))[0]
        c -= (10-k)*h[3+k]+k*h[r+k-1]
        a = 10*(h[r+k-1]-h[r-1])
        b = tuple((1+(Q(k,r) if j<r else 0))/(4+Q(k)) for j in range(4))
        types.append((r, c, a, b))

# Proposal only. For a monotonically constrained fit, a pooled group has
# multiplier proportional to the sum of its atom weights / its tilted mass.
proposal = [(r,float(c),float(a),list(map(float,b))) for r,c,a,b in types]
def choose(v):
    x = list(map(float,v))
    weights = [1+10*w for w in x]
    best = None
    for no,(r,c,a,b) in enumerate(proposal):
        groups = []
        for w,p in zip(weights,b):
            groups.append((w,p,1))
            while len(groups)>1 and groups[-2][0]/groups[-2][1] < groups[-1][0]/groups[-1][1]:
                g = groups.pop()
                groups[-1] = tuple(i+j for i,j in zip(groups[-1], g))
        ls = [w/p for w,p,n in groups for _ in range(n)]
        ts = tuple(max(16,round(16*y/ls[-1])) for y in ls)
        score = c+a*sum(x[:r])+sum(w*log(t) for w,t in zip(weights,ts))-14*log(sum(p*t for p,t in zip(b,ts)))
        if best is None or score > best[0]:
            best = score,no,ts
    return best[1:]

@cache
def support(no,ts):
    r,c,a,b = types[no]
    assert all(x>=y>0 for x,y in zip(ts,ts[1:]))
    ell = [logs(Q(t))[0] for t in ts]
    intercept = c + sum(ell)-14*logs(sum(w*t for w,t in zip(b,ts)))[1]
    return intercept, [10*ell[j]+a*(j<r) for j in range(4)]

roots = [Q(n,10**6) for n in (0,1000000,1414214,1817121,2213364,2605172)]
assert all(roots[k]**k>=factorial(k) for k in range(1,6))
assert all(2*roots[j]>=roots[j-1]+roots[j+1] for j in range(1,5))
@cache
def upper(p):
    x = 5*p
    k = int(x)
    y = roots[k] if x==k else roots[k]+(x-k)*(roots[k+1]-roots[k])
    cap = (2*y)**5
    if p <= Q(19,50):
        cap = min(cap,Q(672,5))
    return logs(cap)[1]

@cache
def purity(v):
    return sum(t*t for t in v)

vs = [tuple(Q(int(i<j),j) for i in range(4)) for j in range(1,5)]
stack = [(vs,0)]
positive = excluded = depth = 0
margin = None
while stack:
    vs,k = stack.pop()
    p = max(map(purity,vs))
    if p<Q(37,100):
        excluded+=1
        continue
    c,w = support(*choose([sum(col)/4 for col in zip(*vs)]))
    gap = min(c+sum(a*b for a,b in zip(w,v)) for v in vs)-upper(p)
    if gap>Q(1,10000):
        positive+=1
        margin = gap if margin is None else min(margin,gap)
        depth=max(depth,k)
        continue
    assert k<55
    i,j = max(combinations(range(4),2),key=lambda ij:sum(abs(a-b) for a,b in zip(vs[ij[0]],vs[ij[1]])))
    v = tuple((a+b)/2 for a,b in zip(vs[i],vs[j]))
    for m in (i,j):
        stack.append((vs[:m]+[v]+vs[m+1:],k+1))
print("spectral leaves, excluded, positive depth, margin in nanounits:",positive,excluded,depth,(10**9*margin)//1)
```

**3. Cyclic sharpness for the entire interval.** I multiplied the original three quadratic packets in \(\mathbb Z[\omega]\), using both the physical variables and the independent outer modes. I substituted \(h=k/[2(1+k)]\) and multiplied each packet by \(2(1+k)\). For these scaled packets each of \(N,D,K,L\) has degree at most six in \(k\). Hence \(100(DK_{\rm retained}-NL)^{\Gamma_2}\) has degree at most twelve. The code forms the whole \(100\times100\) matrix at 13 integer nodes. It then recovers \(12!\) times **every monomial coefficient** by Lagrange interpolation. Each resulting matrix is PSD of rank **95** by exact rational elimination. A sum with weights \(k^j\) is PSD on \(k\ge0\). The leading coefficient gives the endpoint \(h=1/2\) after rescaling, equivalently by continuity. The retention fractions are the submitted witness data. The matrix construction, interpolation and sign checks are independent.

```python
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
from math import comb, factorial, prod

modes = list(combinations_with_replacement(range(4), 2))
slots = list(product(range(10), repeat=2))
roots = [(1, 0), (0, 1), (-1, -1)]

def cubic(k, coarse):
    terms = {(): (1, 0)}
    for j in range(3):
        step = defaultdict(lambda: (0, 0))
        for word, (a, b) in terms.items():
            for v, scale, (c, d) in [(0, k, roots[-j]), (1, 2*(1+k), roots[0]),
                                     (4, k, roots[j])]:
                out = tuple(sorted(word + ((v,) if coarse else modes[v])))
                x, y = step[out]
                step[out] = (x + scale*(a*c-b*d), y + scale*(a*d+b*c-b*d))
        terms = step
    assert all(b == 0 for a, b in terms.values())
    return {s: a for s, (a, _) in terms.items() if a}

def weight(word, coarse):
    value = prod(factorial(word.count(v)) for v in set(word))
    return value * (2**sum(modes[v][0] == modes[v][1] for v in word) if coarse else 1)

def gram(k, coarse):
    core = cubic(k, coarse)
    norm = sum(a*a*weight(w, coarse) for w, a in core.items())
    buckets = defaultdict(list)
    for x, y in slots:
        suffix = (x, y) if coarse else modes[x]+modes[y]
        for w, a in core.items():
            buckets[tuple(sorted(w+suffix))].append((x, y, a))
    mat = defaultdict(int)
    for w, terms in buckets.items():
        keep = 100 if coarse else (62, 50, 61, 69, 100)[sum(i >= 2 for i in w)]
        scale = keep*weight(w, coarse)
        for x, y, a in terms:
            for u, v, b in terms:
                mat[10*x+v, 10*u+y] += scale*a*b
    return norm, mat

def psd_rank(matrix):
    b = [list(map(Q, row)) for row in matrix]
    rank = 0
    for i in range(len(b)):
        p = b[i][i]
        assert p >= 0
        if p == 0:
            assert not any(b[i][i:])
            continue
        rank += 1
        for j in range(i+1, len(b)):
            c = b[j][i]/p
            for m in range(i+1, len(b)):
                b[j][m] -= c*b[i][m]
    return rank

samples = []
for k in range(13):
    n, f = gram(k, False)
    d, g = gram(k, True)
    samples.append({ij: d*f[ij]-n*g[ij] for ij in f.keys()|g.keys()})
# 12! times each Lagrange cardinal polynomial for nodes 0,...,12.
basis = []
for k in range(13):
    c = [(-1)**(12-k)*comb(12, k)]
    for t in range(13):
        if t != k:
            c = [a-t*b for a, b in zip([0]+c, c+[0])]
    basis.append(c)
ranks = []
for power in range(13):
    m = [[sum(b[power]*s.get((i,j), 0) for b,s in zip(basis,samples))
          for j in range(100)] for i in range(100)]
    assert all(m[i][j] == m[j][i] for i in range(100) for j in range(i))
    ranks.append(psd_rank(m))
print("coefficient ranks:", ranks)
```

**4. Direct exact checks on atoms.** Signed Ryser sums over Gaussian integers give \((s,r)=(14002/381,25720/127),(37,210),(15682/421,91560/421)\) for three full-rank frames on opposite sides of and exactly on the boundary. Out of 72 other seeded full-rank frames, 24 landed in \(37\le s<45\). Their smallest ratio was \(3225222876552/36358513393\). These finite computations also check the five dense deletions quoted above. The proof of the spectral domain comes from check 2.

```python
from ast import Assign, Name, literal_eval, parse
from fractions import Fraction as Q
from itertools import permutations
from math import prod
from pathlib import Path
from random import Random

def add(z, w):
    return z[0]+w[0], z[1]+w[1]

def mul(z, w):
    return z[0]*w[0]-z[1]*w[1], z[0]*w[1]+z[1]*w[0]

def sums(zs):
    zs = list(zs)
    return sum(z[0] for z in zs), sum(z[1] for z in zs)

def per(a):
    n = len(a)
    z = (0, 0)
    for mask in range(1, 1 << n):
        p = (1 if (n-mask.bit_count())%2 == 0 else -1, 0)
        for row in a:
            p = mul(p, sums(row[j] for j in range(n) if mask >> j & 1))
        z = add(z, p)
    assert z[1] == 0 and z[0] > 0
    return z[0]

def check(v):
    a = [[sums(mul((x,-y), w) for (x,y), w in zip(s,t)) for t in v] for s in v]
    m = range(0, len(a), 2)
    b = [[add(mul(a[i][j],a[i+1][j+1]), mul(a[i][j+1],a[i+1][j])) for j in m] for i in m]
    s = sum(Q(x*x+y*y,a[i][i][0]*a[j][j][0])
            for i,row in enumerate(a) for j,(x,y) in enumerate(row))
    return s, Q(per(a), per(b))

def axes(j):
    return [(int(i==j), 0) for i in range(4)]

# Normalize only in s. Both raw permanents have the same scale.
fixed = [axes(j) for j in (0,1,0,2,0,0,1,0,3)]
for x in (9,10,11):
    s,r = check(fixed+[[(x,0),(10,10),(0,10),(0,0)]])
    assert (s>37)-(s<37) == (x>10)-(x<10) and r>1
    print("boundary:", s, r)
tree = parse(Path("codex_round3_fiber.py").read_text())
dense = next(literal_eval(t.value) for t in tree.body if isinstance(t,Assign)
             and isinstance(t.targets[0],Name) and t.targets[0].id=="POINT")
print("dense:", float(check(dense)[0]), check(dense)[1])
print("deletions:", [round(float(check(dense[:2*i]+dense[2*i+2:])[1]),10) for i in range(5)])

rng = Random(61783)
test = []
for j in range(72):
    # Four independent directions are supplied explicitly in every frame.
    v = [axes(i) for i in range(4)]
    for _ in range(6):
        v.append([(rng.randrange(-2,3)+(j%8)*int(i==0), rng.randrange(-2,3)) for i in range(4)])
    rng.shuffle(v)
    s,r = check(v)
    if 37 <= s < 45:
        test.append(r)
assert test and min(test)>1
print("band witnesses:", len(test), "min ratio:", min(test), float(min(test)))
```
