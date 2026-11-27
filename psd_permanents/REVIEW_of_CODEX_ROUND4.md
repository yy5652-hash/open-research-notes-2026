# Independent referee report on CODEX_ROUND4.md

**Main theorem — VALID.** Assuming Tubbenhauer’s four-quadratic-packet theorem, the proof establishes \(\operatorname{per}A\ge\operatorname{per}P\) for all complex PSD Grams of rank at most four with five packets of size two. All four spectral ranges meet at their stated endpoints. The low-angle branch is strict for nonzero atoms. The arbitrary-rank branch with one cosine at least \(1/2\) is valid with weak inequality, and equality can occur at exactly \(1/2\).

**Manuscript and reproduction — VALID WITH FIXES.** The simplex experiment contains **55** tight inputs, the graph code splits odd widths at a rounded midpoint, and the printed checksum command fails on two inherited paths. None enters a mathematical acceptance test. The unrestricted five-packet conjecture and the minimum ratio at rank four remain undetermined by this argument.

Reviewed on 26 November 2026. Line numbers below refer to the submitted file, SHA-256 `ca52feb6bda19bcb5edd1ac111ca1db5e08e7388de8c3a139267f70a1754fd72`.

## Claim-by-claim audit

| Lines | Verdict | Referee’s check |
|---|---|---|
| 3–19 | **VALID** | The block orientation and inequality agree with `STATEMENT.md`, lines 10–14. Rescaling an atom by \(a\) scales each side by \(\lvert a\rvert^2\). A zero atom kills a row on both sides. Otherwise the packet forms have a nonzero product in the outer polynomial space, so the ratio is defined. The normalized frame operator has trace ten, whence \(s\ge100/4\). A rank-four ten-by-ten matrix is singular, so the positive-definite equality clause is outside this rank claim. |
| 11–13, 86 | **VALID** | The inherited \(s\ge37\) conclusion comes from round 3 §3. I replayed that certificate. The cyclic example at \(s=26\) has two square packets by round 3, lines 65–71. Either one qualifies for insertion. The earlier round-3 correction to its separate graph bound is immaterial here. `PROOF.md`, Theorem 1, and the rank-three result in `STATUS.md` provide lower-rank context. The new cover allows zero-padded spectra directly. |
| 21–23 | **VALID WITH FIXES** | The 32 filtered cases out of 80, the printed rational minimum, the polynomial cross-check and the 88 low-angle cases all reproduce. Every one of the 88 has a successful deletion. Of the 44 derangements in each bump class, **44 unperturbed and 11 perturbed** have \(s=25\). The audit asserts tightness only for bump zero. “Including 44” is true as a lower bound. Give 55 if reporting the total. For example, when \(\pi(i)=i+2\bmod5\), the imaginary perturbation is parallel to the second atom at every vertex. |
| 25–42 | **VALID** | Wick contraction gives the two Gram permanents in their respective Gaussian spaces. Phasing the two atoms gives squared quadratic weights \((1\pm c)^2/[2(1+c^2)]\). On normalized square monomials the reciprocal-diagonal test is exactly \((1-h)/a+h/(t_2^2-1)\le1\). The chosen \(t_2\) satisfies it, with \(h=0\) checked separately. Tensor order preserves the comparison. On degree four the sum of single-slot projections is the number operator \(N_q\), and multiplication by the outer linear form has Gram operator \(I+N_q\). |
| 44–51 | **VALID** | Multiplication in the factorial-normalized basis gives the displayed diagonal and squared links. The first even pivot is proportional to \(h\), so dividing it and the *following squared link* by \(h\) preserves the Schur recurrence for \(h>0\). The other pivots use lower diagonals, upper squared links and positive lower previous pivots. Continuity gives PSD at zero. I also certified all 44 leading minors by a separate polynomial computation below. The comparisons compose as fine five \(\ge\) transformed fine four \(\ge\) transformed outer four \(\ge\) outer five. The middle inequality applies to transformed pairs at arbitrary rank. |
| 53–60 | **VALID** | \(2\operatorname{tr}R_iR_j\) is half the sum of the four squared cross overlaps. Applying \(2\lvert ab\rvert\le\lvert a\rvert^2+\lvert b\rvert^2\) to the two permanent terms bounds \(b_{ij}\), with equality on the diagonal. The row sum is at most \(10\operatorname{tr}R_iR\). Centering both matrices at \(I/4\) gives exactly the stated row cap and summing before centering gives \(s/2\). |
| 62–82 | **VALID** | The complex substitution contributes \(\det T\) and radial power \(N+4\). Under the tilted law the top-plane mass is \(\mathrm{Beta}(r+k,4-r)\). The one-direction binomial identity in round 2 §1 is concave by the second differences of \(H_j\). Averaging over directions *before* taking the chord gives endpoint increment \(H_{r+k-1}-H_{r-1}\). This yields lines 64–68 for both \(N=6,10\), including \(k>N\). See the radial and simplex checks below. |
| 84 | **VALID** | Fixing row sums gives an extremizer with at most one fractional entry in each row. Independent rounding gives the multiaffine interpolant of binary degree-profile maxima. The binary enumeration orders masks by degree and fixes the first row by column relabeling. The zero-degree case has permanent zero. On each cell the code either uses monotonicity or finds a common nonnegative slope \(b\) with \(U(x)\le\text{level}+b(\sum x-\text{total})\) at **every** corner. Sorting preserves the table. The child restrictions retain all ordered feasible points. The row upper uses \(s_1\), and the spectral lower is strict throughout \([s_0,s_1]\). |
| 86 | **VALID** | Independent Bernoulli row rounding followed by Brégman gives the concave row envelope. At \(p=29/100\) its argument is \(58/25\), inside the indicated piece. The tangent is affine in \(p\) with positive slope, hence **convex** in the spectrum through \(p=\sum\lambda_j^2\). Vertex comparisons with an affine lower witness therefore suffice. |
| 88–98 | **VALID** | Taking entry moduli gives \(U(W)\) as an upper bound. For factored quadratics, \(\operatorname{rank}(S_i^*S_j)\le2\), so \(\lvert\operatorname{tr}(S_i^*S_j)\rvert^2\le2\lVert S_i^*S_j\rVert_F^2\). The Wick expansion then gives at least \(1+3w_{ij}^2\). Applying Lieb to disjoint principal atom sets gives both product bounds. For a triple the raw sum is at least \(2\sum d_i+4\sum w_{ij}\sqrt{d_i d_j}\). Each vertex misses at most one edge of weight at most one. The square-root chord consequently gives precisely line 96, including \(x\le1\). Dividing by the **upper** mean endpoint cubed and minimizing over the triple’s own bins are safe. |
| 100–107 | **VALID** | For \(x,y\in[m,D]\) the chord gives \(\sqrt{xy}\ge m+(x+y-2m)/(1+\sqrt{D/m})\), whose coefficient exceeds 0.47. Each incident lower edge can be used in the extra diagonal costs. The tangent row cap uses \(\sqrt{1+2t_i}\le1+t_i\). All moved cost coefficients are nonnegative. Filling the cheapest available coordinates bounds the cost from below even if individual lower masses are omitted. Upper capacities and lower mandatory masses are rounded outwards. A strict test against the raw floor using AM–GM excludes a possible equality as well as a reversal. |
| 109–115 | **VALID** | The relabeling orders 01 first, then 02 among the crossing edges, then 03 over 04. Ties retain an ordered representative. Filling descending caps maximizes the sum of squares by transferring mass from a smaller entry to a larger one. Averaging the two retained positions over permutations gives counts \(10,20,45,44\) and equal weight per unoriented edge. The derivative majorant and its integer implementation are checked below. |
| 117–126 | **VALID WITH FIXES** | C++ line 232 splits at \(\lfloor(l+h)/2\rfloor\). At odd width the word “midpoint” is inexact. Both closed children share that interior integer point, so they cover all reals in the parent. Width one without a successful certificate returns failure. All 160 original parameter cells passed, and the 16 per-band counts match individually. |
| 128–144 | **VALID WITH FIXES** | All six named entry points and the inherited high-band check exited zero. The printed checksum command fails from this directory at the two parent-relative review paths. Applying the existing path correction in `STATUS.md` verifies all 31 hashes. The rank-five comments concern possible extensions. |

### Bounds used in the continuous certificates

In the radial calculation write \(\delta_j=\lambda_j-1/4\) and \(t=1+N/4\). The cubic expansion of \(x\log(x/t)\) is a lower bound since its fourth derivative is positive. For \(Z=(N/t)\sum_j\delta_j|w_j|^2\) the second and third spherical moments are \((N/t)^2v/20\) and \((N/t)^3\sum\delta_j^3/60\). The cubic upper bound for \(\log(1+Z)\) and \(\sum\delta_j^3\le v^{3/2}/\sqrt3\) give exactly \(L_N,K_N\) on lines 79–80. Their radial exponents are increasing on the required interval. The hard-coded six-atom base is \(60480e^{-11}\) rounded down.

The sorted simplex has the four uniform-prefix spectra as vertices. Its maximum purity occurs at a vertex. Squared componentwise distances from \(1/4\) to the four coordinate intervals give a lower bound on its minimum variance. These facts justify both exclusion tests. The ten-atom witness dominates a convex quadratic in \(v\), itself convex and nondecreasing for \(v\ge0\). The capped six-atom target need not be convex. The checker separately proves the **uncapped** vertex comparison or the **constant** cap on the entire tetrahedron. The log-series remainders and the sign on the radial-log upper bound round in the correct directions. Floating point selects integer exponents only.

For the graph majorant, expand around \(l\) in \(y_e=(w_e-l_e)/(h_e-l_e)\), omitting constant coordinates. Bounding each monomial by the arithmetic mean of its repeated factors gives the integral derivative in line 113. If the derivative along the segment is \(d(t)=\sum_{j=0}^{k-1}a_jt^j\) with \(a_j\ge0\), then \(\int_0^1d(t)\,dt\ge[d(1)+(k-1)d(0)]/k\). Hence rounding the slopes **down** and subtracting the cheapest mandatory deficit gives an upper bound. Summing the independent row losses counts each actual edge loss twice. The code takes the larger of the global and halved row losses. A vanishing high-end monomial can be dropped from the gradient without increasing the subtracted loss. With \(B=128\), the direct permanent is at most \(120B^5\), and the quick test’s left side is at most \(1200B^5<2^{46}\). Products in the matching bound are promoted before multiplication. The fifth-power mean test uses 128-bit intermediates. The 1,024 built-in spot checks are supplementary.

## Replay

I ran `nice -n 10 timeout 20m python3 -u -B SCRIPT` with assertions enabled. The one-minute load at launch was 3.35. The sandbox denied the priority change. A same-command probe reported effective niceness **15**. All listed checks completed under the inherited lower scheduling priority.

| Entry point | Observed |
|---|---|
| `codex_round4_audit.py` | 135 polynomial tests. 32 qualifying probes, same exact minimum as line 22. 88 simplex inputs, zero with all five deletion ratios below five. |
| `codex_round4_transfer.py` | 12 closed intervals, maximum depth 9 |
| `codex_round4_subframe.py` | 859 six-atom leaves |
| `codex_round4_spectrum.py` | Upper band 408 excluded, 482 affine. Ten-atom floor 45 excluded, 4 radial, 140 affine. |
| `codex_round4_band.py` | 16 bins, 2,579 row leaves, 2,986 spectral tetrahedra |
| `codex_round4_angles.py` | 160 cells, 16,109,444 graph boxes |
| `codex_round3_spectrum.py` | 128 row leaves, 4,380 positive tetrahedra, 2,208 excluded. Certified log margin at least \(128290/10^9\). |

The eight round-4 hashes pass verbatim. The full manifest passes with `sed 's|  psd_permanents/REVIEW_codex_astra_r3|  REVIEW_codex_astra_r3|' SHA256SUMS_codex.txt | shasum -a 256 -c -`.

## Independent checks from scratch

**Continuous insertion check.** I replaced interval Schur pivots by integer polynomial determinants. Set \(h=u/[10(1+u)]\), so \(t_2=(3220+4581u)/(3220+4020u)\). Multiply each parity block of the difference in line 44 by \(E=20^{n+1}(1+u)(3220+4020u)^n>0\). Write \(D=3220+4020u,\ F=3220+4581u,\ I=i(i+3),\ J=j(j+3)\). Its scaled diagonal and squared link are
\[
a_i=20^nD^n[20+10I+(20+9I+J)u]-20^{n+1-i}31^i(1+u)F^jD^i,\qquad
b_i=20^{2n}D^{2n}u(10+9u)i(i-1)(j+1)(j+2).
\]
For each parity start with \((p_{\rm old},p_{\rm prev})=(0,1)\) and recurse \(p=a_i p_{\rm prev}-b_i p_{\rm old}\). Integer coefficient convolution gave **44 of 44** nonzero leading-minor polynomials with every coefficient nonnegative, over \(1\le n\le8\). Thus every minor is positive for \(0<u<\infty\). Continuity gives PSD at both \(h=0\) and \(h=1/10\). Degree zero gives equality separately.

**Direct check of the two permanents.** The standalone code below uses signed Gaussian-integer arithmetic and Glynn’s formula on both matrices. It imports no project code. The first input is a dense complex tight frame made from two regular simplices differing by a unitary rotation. The next four have orthogonal partners inside every packet and span four dimensions. The last has rank ten and attains equality at the insertion threshold.

| Input | \(s\) | \(\max c_i^2\) | Exact \(\operatorname{per}A/\operatorname{per}P\) |
|---|---:|---:|---:|
| Dense tight frame | 25 | 1/16 | 19513280/668449 |
| \((a,b)=(1,1)\) | 26 | 0 | 162/5 |
| \((5,4)\) | 45650/1681 | 0 | 55281137298537960/1085704702023283 |
| \((3,2)\) | 4994/169 | 0 | 2596410277656/32326227965 |
| \((3,1)\) | 1034/25 | 0 | 34160742150/289471271 |
| Marked packet, rank ten | 21/2 | 1/4 | 1 |

```python
from fractions import Fraction as F
from math import prod

def mul(z,w):
    a,b=z
    c,d=w
    return a*c-b*d, a*d+b*c

def add(z,w):
    return z[0]+w[0], z[1]+w[1]

def gram(V):
    def dot(u,v):
        terms=[mul((x,-y),w) for (x,y),w in zip(u,v)]
        return tuple(map(sum,zip(*terms)))
    return [[dot(u,v) for v in V] for u in V]

def permanent(A):
    # Glynn's sign formula with the first row sign fixed.
    n=len(A)
    total=(0,0)
    for m in range(1<<(n-1)):
        signs=[1]+[1-2*((m>>i)&1) for i in range(n-1)]
        term=(prod(signs),0)
        for col in zip(*A):
            term=mul(term,tuple(sum(s*x for s,x in zip(signs,part))
                                for part in zip(*col)))
        total=add(total,term)
    assert total[1]==0 and total[0]%(1<<(n-1))==0
    return total[0]//(1<<(n-1))

def evaluate(V):
    A=gram(V)
    P=[[add(mul(A[i][j],A[i+1][j+1]),mul(A[i][j+1],A[i+1][j]))
        for j in range(0,10,2)] for i in range(0,10,2)]
    fine,outer=permanent(A),permanent(P)
    def overlap(i,j):
        return F(sum(x*x for x in A[i][j]), A[i][i][0]*A[j][j][0])
    s=sum(overlap(i,j) for i in range(10) for j in range(10))
    c2=max(overlap(i,i+1) for i in range(0,10,2))
    assert fine>=outer>0
    return s,c2,F(fine,outer)

V=[]
basis=[[5*int(k==l)-1 for l in range(5)] for k in range(5)]
for k in range(5):
    v=basis[(k+2)%5]
    delta=v[0]-v[1]
    V.extend([[(2*x,0) for x in basis[k]],
              [(2*x-delta*d,delta*d) for x,d in zip(v,[1,-1,0,0,0])]])
print('tight',*evaluate(V))
phase=[(1,0),(0,1),(-1,0),(0,-1),(1,0)]
for a,b in [(1,1),(5,4),(3,2),(3,1)]:
    V=[]
    for i in range(5):
        u,v=phase[i],phase[(2*i+1)%5]
        V.extend([[(a,0),(b*u[0],b*u[1]),(0,0),(0,0)],
                  [(0,0),(0,0),(a,0),(b*v[0],b*v[1])]])
    print((a,b),*evaluate(V))

basis=lambda k:[(int(l==k),0) for l in range(11)]
V=[[add(x,y) for x,y in zip(basis(0),basis(k))] for k in (1,2)]
V.extend(basis(k) for k in range(3,11))
print('boundary',*evaluate(V))
```

## Novelty

I found no earlier public proof of either the complete **complex rank-four \((5,2)\)** case or the **arbitrary-rank one-packet \(c\ge1/2\)** criterion in the brief searches of 26 November 2026. Within this folder, the new scope is the residual rank-four region and the insertion criterion. Rank at most three and the \(s\ge37\) rank-four region have earlier local proofs. Priority remains unestablished.

- **arXiv.** Tubbenhauer v1, Theorems 1A.1 and 5D.1, supplies the precise four-packet input. Its five-block result starts at block size three. Lemma 9A.2 exhibits a negative individual marked closure while its average is positive. Round 4 compares full Gaussian norms and does not need positivity of that closure. Zhang §7 records the underlying conjecture. [Tubbenhauer](https://arxiv.org/html/2611.22058v1) · [Zhang](https://arxiv.org/html/1608.02844v1)
- **Zenodo.** The direct API returned HTTP 403. I searched Zenodo’s registered DOI titles through DataCite for “block permanents”, “block-permanent inequality”, “permanent of permanents” and “per-in-per”. The four hits represent two works, one on three quadratic blocks and one on four-cycle support. Neither abstract claims the scope reviewed here. [Three quadratic blocks](https://doi.org/10.5281/zenodo.24520498) · [Four-cycle support](https://doi.org/10.5281/zenodo.24270946)
- **GitHub and related work.** Tubbenhauer’s repository identifies its positive certificate as four-packet and its five-packet file as an obstruction to a proposed certificate class. Lavi’s listed forest, near-diagonal and rank-one-plus-diagonal cases overlap particular inputs. Neither source gives the two quantified conclusions above. [GitHub repository](https://github.com/dtubbenhauer/permanents) · [Lavi, conjecture 9](https://yair-lavi.com/mincs-list/conjecture-9/index.html)
