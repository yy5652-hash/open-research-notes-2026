# Codex round · PSD permanents · 2026-11-26

**PARTIAL RESULT.** Exact certificates close Marcus `(m,k)=(5,2),(6,2),(7,2),(8,2)` for complex Hermitian PSD matrices of rank at most three. At `(5,2)` in unrestricted rank, block-diagonal monotonicity reduces the remaining proof to ranks four through eight and certifies the family obtained by adding any PSD block-diagonal matrix to a rank-at-most-three example. No Marcus counterexample was found. For HK with two rank-three factors of order four, the old log lower bound minimizes at `-4.38197936…`. A rational pair near that minimum identifies the sphere Jensen step as the largest individual loss.

## Literature and refutation attempts

The Marcus inequality compares `per A` with `per P`, where `P_ij = per A_ij` for a partition of a Hermitian PSD matrix into equal square blocks. The HK inequality is `per(A∘B)^n ≤ per(A⊗B)` for Hermitian PSD factors of order `n`. The permanent is the unsigned sum of the permutation monomials. I checked the historical Marcus–Minc bibliographic record and Zhang's statement of both inequalities against `STATEMENT.md`. The historical Marcus–Minc full text and the 1992 Zhang–Liang–So report were unavailable in this round. [Marcus–Minc 1965](https://doi.org/10.1080/00029890.1965.11970575), [Zhang 2016](https://arxiv.org/abs/1608.02844).

I checked Tubbenhauer v1, Theorem 1A.1 and Sec. 9. Its five-packet theorem covers block size at least three. The negative example in Sec. 9 is for one marked closure. The author's project page also lists five quadratic blocks as remaining. The 2024–2026 searches used “Marcus per-in-per permanent rank three”, “five quadratic block permanent Marcus”, and “Hadamard-Kronecker permanent Zhang” with arXiv, GitHub, Zenodo, Preprints.org, OpenReview, Hexagon, and author-page filters. They did not turn up a closure of the five target cells or a resolution of rank-three HK. This is a bounded literature recheck and makes no priority claim. [Tubbenhauer v1](https://arxiv.org/html/2611.22058v1), [author project page](https://www.dtubbenhauer.com/blockpermanents.html), [Lavi's Minc list](https://yair-lavi.com/mincs-list/).

The fractional row bound and linear spectral tilts below are closely related to Ma's bounds for the distinct Chollet inequality. Ma's Secs. 2–3 and the binary Brégman bound supply relevant precedent. The five-row refinement below uses a two-entry row truncation and controls the permanent terms that use a truncated entry. [Ma, arXiv:2609.37461](https://arxiv.org/html/2609.37461v1), [Schrijver's proof of Brégman's theorem](https://ir.cwi.nl/pub/9892/9892D.pdf).

`codex_probe.py` tested 600 normalized complex Gram factors per cell before the proof search. The minimum sample log ratios in the order `(5,3),(6,3),(7,3),(8,3),(5,10)` of `(m,rank)` were approximately `2.26497, 3.36755, 4.99385, 6.59463, 0.009946`. These are numerical observations. The probe uses installed NumPy 2.5.5 and Numba 0.68.1 and reuses the existing Glynn implementation with its disk cache disabled. Context7 returned a quota error. [NumPy 2.5 manual](https://numpy.org/doc/2.5/reference/generated/numpy.linalg.vector_norm.html), [Numba 0.68.1 dispatcher](https://github.com/numba/numba/blob/0.68.1/numba/core/dispatcher.py).

## 1. Exact rank-three result

### Reduction to a nonnegative matrix

Scale the Gram atoms individually to unit length. Each side scales by the same product of squared lengths, and a zero atom makes both sides zero. Write the unit atoms as `u_i,v_i∈C³` for `1≤i≤m` and put
$$
R_i=(u_i u_i^*+v_i v_i^*)/2,\qquad
R=m^{-1}\sum_i R_i,\qquad p=\operatorname{tr}(R^2),\qquad
H_{ij}=\operatorname{tr}(R_iR_j).
$$
The entries of `H` are in `[0,1]` because the `R_i` are trace-one PSD. In a 2×2 block, the triangle inequality followed by `2|xy|≤|x|²+|y|²` gives `|P_ij|≤2 H_ij`. Expanding the outer permanent thus gives `per P≤2^m per H`. Each row sum `s_i` of `H` equals `m tr(R_iR)` and is in `[mλ₃,mλ₁]`, where `λ₁≥λ₂≥λ₃≥0` are the eigenvalues of `R`, padded to three. The total sum of `H` is `m²p`.

### Brégman bound with rational row-sum arguments

For a nonnegative matrix `X` with entries at most one and prescribed row sums, multilinearity lets us maximize over vertices of each row polytope. A vertex of row sum `j+t` has `j` ones and at most one fractional entry `t`. It is therefore a convex combination of binary rows with `j` and `j+1` ones. Independently expanding these combinations and using Brégman's theorem gives `per X≤∏ f(s_i)`, with `f(0)=0`, `f(j)=(j!)^(1/j)` for positive integers, and affine interpolation. A zero binary row has permanent zero and is covered by `f(0)=0`.

The checker replaces `f` by a rational affine interpolation `F` of upward-rounded integer root bounds, for `j=0,…,8`. Integer powers verify all root brackets. Second differences verify concavity directly for `F` and adjacent differences verify monotonicity. AM–GM and Jensen give
$$
\operatorname{per} X\le F\bigl(\textstyle\sum_i s_i/m\bigr)^m.
$$
For `H`, this is `F(mp)^m`. This suffices for `m=6,7,8` with the lower bound in the next subsection.

### Gaussian lower bounds

Let `N=2m`, `F_0(w)=∏_{j=1}^N |a_j^*w|²` for the `N` normalized atoms, and let `w` be uniform on the complex unit sphere in `C³`. Wick's formula and radial integration give `per A=(3)_N E F_0` with `(3)_N=(N+2)!/2`. For any density `q` of mean one used below, the change of measure and logarithmic Jensen give
$$
\log\operatorname{per} A\ge \log(3)_N+\mathbb E[q\log F_0]-\mathbb E[q\log q].
$$
The coordinate squares have the uniform simplex law. Rotating an atom to the first coordinate and integrating the phases and the Beta marginal gives
$$
\mathbb E[(3w^*Tw)\log|a^*w|^2]=a^*Ta-H_3
$$
for any trace-one PSD `T`. In fact the diagonal integrals `E[3|w_j|² log|w_1|²]` are `1−H₃` when `j=1` and `−H₃` otherwise. For `T=R`, the entropy satisfies `E[q log q]≤E[q²]−1=(3p−1)/4`. Thus, writing `C_m=(2m+2)! exp(−3m)/2^(m+1)`,
$$
\operatorname{per} A/2^m\ge C_m\exp[(2m-3/4)(p-1/3)].
$$
This recovers (T2) from `PROOF.md`. The density in the isotropic case is one.

For five blocks the checker also uses `T=t e₁e₁*+(1−t)e₂e₂*` for top two orthonormal eigenvectors of `R` and `t=j/50`, `25≤j≤50`. With `r=λ₁−1/3`, `s=λ₂−1/3`, the lower bound is
$$
\operatorname{per} A/32\ge C_5\exp[10(tr+(1-t)s)-D_t],
\quad D_t=\mathbb E[q\log q].
$$
For `1/2<t<1`, put `a=3t`, `b=3(1−t)` and `G(x)=x³(log(x)/6−5/36)`, with `G(0)=0`. Since `G''(x)=x log x`, integrating over the coordinate simplex gives `D_t=2(G(a)/a−G(b)/b)/(a−b)`. The endpoint entropies are `D_(1/2)=log(3/2)−1/3` and `D_1=log 3−5/6` by the Beta marginals. All these entropies are enclosed from above with rational logarithm bounds.

On the rank-three example with two pure packets on each of `e₁,e₂` and one pure packet on `e₃`, `p=9/25`, `per H=4`, `per A=1152`, and `per P=128`. The old sphere lower bound for `per A/32` is about 2.93. It is insufficient even with the exact `per H` on this example. The new certificate uses the eigenvalue tilts as well as the row refinement.

### Five rows with a small spectral cap

Suppose a 5×5 matrix has entries in `[0,1]`, row sums in `[ℓ,c]` and total at most `S`. In the application `5/3≤c≤3`, `0≤ℓ≤5/3` and `S≤10`. Maximize over row vertices as above.

First consider a matrix of row vertices for which the cap is `c₀≤2`. Every row has at most two nonzeros. Rows with two entries can be written `(1,t_i)` in some order with `0<t_i≤C=c₀−1`. Pick a positive diagonal by permuting columns, which is possible whenever the permanent is positive. Each row has at most one alternate column. View a row's alternate column as a directed edge from its own diagonal index. Changing diagonal choices in a nonzero permutation selects a union of disjoint directed cycles of length at least two. For a cycle, its two weights `a,b∈[0,1]` satisfy `ab=∏ t_i` over its rows, so their sum is at most `1+∏ t_i`. A row outside cycles contributes at most one. With five rows there are at most two cycles. Replacing each cycle's product by the product on any two of its rows increases the bound.

For two cycles, let `x₁,x₂` be the means of the corresponding pairs of `t_i`. Then `x₁,x₂≤C` and `x₁+x₂≤(S−4−ℓ)/2`, because the four selected rows have sums `1+t_i` and the fifth has sum at least `ℓ`. Pairwise AM–GM gives the bound `(1+x₁²)(1+x₂²)`. At fixed pair-mean sum `u`, this expression is `1+u²−2v+v²` with `v=x₁x₂≤1`, so it is largest when the means are as unequal as their cap permits. Monotonicity allows the largest feasible sum. Consequently an upper bound `V(c₀,S,ℓ)` is the larger of `1+C²` and `(1+x²)(1+y²)`, for
$$
B=(S-4-\ell)_+/2,\qquad x=\min(C,B),\qquad y=\min(C,B-x).
$$
This upper bound is nondecreasing in `S`. The first term handles a single cycle, including the case in which two cycles are infeasible.

For `2<c≤3`, classify a vertex matrix by the number `h` of rows with sum strictly above two. Since `S≤10`, `h≤4`. In an above-two row, split `(1,1,δ_i)` into a two-entry row and a singleton of size `δ_i`. The clipped matrix retains row sums at least `ℓ` and has total at most `S−Δ` where `Δ=∑δ_i`. The sum `Δ` lies in `[0,D_h]` with
$$
D_h=\min(h(c-2),S-2h-(5-h)\ell).
$$
For `h>0` only `D_h>0` need be considered. Expand by multilinearity in the singleton rows. The term with no singleton is bounded by `V(2,S−Δ,ℓ)`. For a fixed selection of `j≥1` singleton rows, repeated singleton columns give zero. Otherwise, expanding on these rows leaves a square minor of the clipped matrix with total at most `S−2j` and individual row sums at most two. The preceding row bound makes the contribution from all such selections at most
$$
{h\choose j}(\Delta/h)^j
 F\bigl(\min(2,(S-2j)/(5-j))\bigr)^{5-j}.
$$
Here the factor on the left majorizes the `j`th elementary symmetric sum of the `δ_i` by equalizing nonnegative variables at fixed sum. The checker encloses the sum of these terms and the no-singleton term on eight equal intervals of `[0,D_h]`, using the left endpoint for the clipped term and the right endpoint for every singleton term.

A second upper bound for fixed `h>0` is `F(2)^h F((S−2h)/(5−h))^(5−h)`. Apply concavity to the two groups of rows separately. Their means are bounded by `2+Δ/h` and `(S−2h−Δ)/(5−h)≤2`. With total `S≤10`, transferring the excess `Δ` from the high group to the low group until the high mean is two increases the product by log concavity of the positive function `F`. If the low bound is zero, the permanent is zero and the inequality still holds. The checker takes the lesser of these two upper bounds for each `h>0` and then the maximum over feasible `h`, including `h=0` with bound `V`.

### Closed-domain exact verification

For `m=6,7,8` the domain is `p∈[1/3,1]`. Each closed interval uses the lower endpoint for the (T2) exponential and the upper endpoint for `F(mp)^m`. For `m=5`, order the spectrum and parametrize with
$$
0\le r\le2/3,\quad 0\le v\le1,\quad
s=-r/2+v\bigl(\min(r,1/3-r)+r/2\bigr).
$$
The three eigenvalues are `1/3+r, 1/3+s, 1/3−r−s`. The inequalities `−r/2≤s≤min(r,1/3−r)` are equivalent to ordering and nonnegativity in this parametrization. Split at `r=1/6`. Both `s` and `r+s` are bilinear on each rectangle and their extrema are at the four corners. This gives rational bounds on `p=1/3+r²+s²+(r+s)²`, the spectral tilt exponents, and the parameters `c,S,ℓ` of the row bounds. In a rectangle use `c=5(1/3+r_hi)`, `S=25p_hi` and `ℓ=5(1/3−(r+s)_hi)`. With `c≤3` and `S≤10`, the refined upper bound may be used in addition to `F(5p_hi)^5`.

Each cover is made of dyadic splits of the declared rational starting domains. A leaf is accepted only if its rational lower bound for `per A/2^m` is strictly above its rational upper bound for `per H`. Powers of `e` use the Taylor sum and geometric upper bound on its positive tail. For `log x`, scale to `x∈[1,2]` by powers of two and sum the atanh series in `(x−1)/(x+1)` with a geometric tail. All rounding is outward in rational arithmetic. The verifier printed the following lower bounds on `per A/per P` when all atoms are nonzero.

| `m` | Accepted intervals or rectangles | Rectangles using the five-row refinement | Certified ratio lower bound |
|---:|---:|---:|---:|
| 5 | 599 | 334 | 1000001123297/1000000000000 |
| 6 | 10 | — | 201960456283/200000000000 |
| 7 | 5 | — | 1018354375621/1000000000000 |
| 8 | 4 | — | 944314353209/500000000000 |

## 2. Unrestricted-rank five quadratic blocks

**Block-diagonal increment lemma.** Define `G(A)=per A−per P(A)`. At `(5,2)`, `G(A+D)≥G(A)` for PSD `A` and PSD `D` supported on the five diagonal blocks. This uses the unrestricted four-block case from Tubbenhauer v1, Theorem 5D.1. [Tubbenhauer v1](https://arxiv.org/html/2611.22058v1).

It suffices to add `t vv*` with `t≥0` and `v` supported on a single block `i`. Represent the two atoms' linear forms as `a,b` in the old Gaussian variable `z` and the other eight atoms' product as `L(z)`. Enlarge the pair to `a+√t αw,b+√t βw` using an independent standard complex Gaussian `w`. The pair product has `w`-coefficients `f₀=ab`, `√t f₁=√t(αb+βa)` and `t f₂=tαβ`. Orthogonality of powers of `w` gives increments `∑_{j=1}^2 j!t^j ||f_j L||²` for the fine permanent, with squared norm the Gaussian squared norm in `z`. In the coarse matrix only `P_ii` changes, by `∑_{j=1}^2 j!t^j ||f_j||²`. The coarse permanent is affine in this entry, with coefficient `per P_{hat i}`.

For `j=1` the Gaussian norm `||f₁L||²` is the permanent of a Gram matrix of one linear form and eight other forms. Lieb's block inequality therefore gives `||f₁L||²≥||f₁||² ||L||²`. For `j=2` equality holds in this comparison because `f₂` is scalar. The four-block theorem gives `||L||²=per A_{hat i}≥per P_{hat i}`, where both deletions drop the entire block. Both nonconstant coefficients of the gap increment are nonnegative. Spectral decomposition of each PSD diagonal block proves the lemma for their sum. [Lieb's block permanent inequality](https://doi.org/10.1512/iumj.1967.16.16008).

The lemma proves `G(A)≥0` at any rank for `A=B+D` with `rank B≤3` and PSD `B,D`, provided `D` is block diagonal. To reduce arbitrary `A`, project the two atoms of any one block onto the span of its eight complementary atoms. The resulting Gram matrix `B` has rank at most eight, and the discarded orthogonal components contribute a PSD matrix supported on that single diagonal block. Thus any counterexample yields one of rank at most eight. Conversely a strict negative gap at a singular matrix persists at sufficiently small positive diagonal perturbation by continuity. The unrestricted five-block problem is equivalent to resolving ranks four through eight. A second pass of the projection need not reduce rank because the other eight atoms of each remaining block can already span the whole eight-dimensional space.

## 3. Rank-three HK at order four

For normalized factors put `p=tr(R_A²) tr(R_B²)`. As the tensor Gram lives in dimension nine, the prior smooth log lower bound, before any linearization of the logarithm, is
$$
L(p)-U(p)
 = \log(24!/8!) -16H_8 +(151/10)(p-1/9)-4\log(24p).
$$
Here `L` is the tensor lower bound and `U` is the upper bound on `4 log per(A∘B)`. The convex function has derivative `151/10−4/p`, so its minimum on `[1/9,1]` is at `p=40/151`. The rational enclosure in `codex_hk_diagnosis.py` gives `[-4.38197936,-4.38197935]`.

The near-minimum witness sets `A=B=(1/4)[[4,4,0,3],[4,4,0,3],[0,0,4,0],[3,3,0,4]]`, the Gram of `e₁,e₁,e₂,(3e₁+√7e₃)/4`. It has `p=1089/4096`. The second test is the regular simplex, the Gram matrix with diagonal one and off-diagonal `−1/3`. Both have rank exactly three. Exact integer subset dynamic programming and a separately written Ryser sum agree on all four permanent evaluations.

| Quantity | Near-minimum pair | Regular simplex pair |
|---|---:|---:|
| `per(A⊗B)` | 1630145835381/2097152 | 6290678092496896/205891132094649 |
| `per(A∘B)` | 209/64 | 88/81 |
| True log margin, approximate | 8.82980 | 3.08793 |
| Prior lower bound, approximate | −4.38195 | −3.22890 |
| Replace only the Hadamard side by its exact value, approximate | −1.70255 | 0.36286 |
| Replace only the tensor side by its exact value, approximate | 6.15039 | −0.50384 |
| Sphere Jensen loss, outward-rounded | [10.39305, 10.53235] | [2.72506, 2.72507] |
| Entropy relaxation loss, outward-rounded | [0, 0.13929] | 0 |
| Carlen–Lieb–Loss step, actual Hadamard purity | [1.66293, 1.66294] | [1.58125, 1.58126] |
| Hadamard-purity relaxation | [1.01647, 1.01648] | [2.01051, 2.01052] |

The lower-bound loss is exactly the Jensen loss under `q=9w*(R_A⊗R_B)w` plus the entropy slack `(9p−1)/10−E[q log q]`. The slack is nonnegative and bounded by `(9p−1)/10` because `E[q log q]≥0`. The upper loss is split by inserting the Carlen–Lieb–Loss bound with the actual Hadamard purity `u=∑|a_ij b_ij|²/16`, namely `4 log(24u²)`. Its difference from `U(p)` is the separate cost of replacing `u` by `√p`. [Carlen–Lieb–Loss](https://arxiv.org/abs/math/0508096).

On the near-minimum pair, the tensor-side Jensen loss is about four times the combined upper-bound loss. The old tensor lower bound gives a negative margin even with the exact Hadamard permanent. On the isotropic simplex the two upper-side losses add to about 3.59, and the exact Hadamard side already makes the old tensor bound sufficient. The tensor lower bound from Lieb's four row blocks, `per(A⊗B)≥(per A)^4` for normalized `B`, already beats the exact HK left side on both witnesses. These comparisons are specific to the two test matrices. A stronger tensor estimate should retain the rectangular block structure of `A⊗B`. The Hadamard monomials or their row sums offer a second way to tighten the comparison.

## Reproduction and remaining work

Run these from this folder using python3 -B`.

- `codex_rank3_certificate.py` verifies the four closed-domain certificates entirely with integers and fractions.
- `codex_hk_diagnosis.py` verifies the exact permanent values with two algorithms and prints outward rational logarithmic intervals.
- `codex_lemma_audit.py` makes 600 exact row-bound spot checks, including 592 uses of the refined bound, and checks six block-increment polynomials with exact Gaussian-rational permanents. These spot checks complement the written arguments.
- `codex_probe.py` reproduces the floating-point refutation attempts.

The local runs were short. The sandbox rejected the `nice -n 10` priority adjustment on attempted invocations. No long computation ran. The proof and certificate were locally checked. The external Astra helper was skipped under the no-upload instruction. The remaining Marcus task is the five-block quadratic inequality at ranks four through eight. A finite-rank certificate there needs structure beyond the single-block projection and rank-three spectral cover proved here.
