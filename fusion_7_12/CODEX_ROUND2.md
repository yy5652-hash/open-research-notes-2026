PARTIAL RESULT
Proved the sharp 7/12 bound for every five-mode interferometer whose ancilla reaches at most three output ports, including unequal rail transmissivities.
Ancilla support four and five remain open. The unrestricted optimum is not established.

## A determinant bound for all three sectors

For a PNR outcome with unnormalized reference coefficient matrix K, put L(K)=2|det K|. Its probability is p=tr(KK†). The singular-value inequality gives L≤p, with equality on every successful outcome. Thus the *sum* of L over all outcomes bounds total success from above, even though p itself bounds L in the opposite direction. This weighted concurrence removes the need to classify individual successes at unequal angles.

Choose three output ports containing the support of the ancilla. After undoing the interferometer, their span contains the ancilla and a logical two-plane D. Diagonalize the A-rail projector compressed to D. For eigenvalues t₀,t₁ in [0,1], the A projections of the two eigenvectors are orthogonal, as are the B projections, with squared norms tⱼ and 1−tⱼ respectively. Normalize these projections, completing any zero directions to orthonormal input rail bases. D now has basis √tⱼ Aⱼ+√(1−tⱼ) Bⱼ, and its logical complement E has basis √(1−tⱼ) Aⱼ−√tⱼ Bⱼ. Local rail changes preserve singular values. Arbitrary output unitaries T on (D,anc) and W on E complete the description, including tⱼ=0,1. The number of detected photons in the three ports equals one plus the number of signal photons in D, so the three sectors are disjoint.

Write C=diag(√t₀,√t₁), S=diag(√(1−t₀),√(1−t₁)), g=det C det S, and d=t₀(1−t₁)+t₁(1−t₀). Let cᵢ be the ancilla amplitudes, xᵢ=|cᵢ|², and σ=Σᵢ<ⱼ xᵢxⱼ. We obtain the following bound, with the outer-sector contributions exact for L:

    P_success ≤ Σ L ≤ d/2 + 4g [1/8 + σ/2 + |4σ−1|/8].        (1)

**Both signal photons in E.** In either outer sector, relative to the circuit with the same T,W and t₀=t₁=1/2, K changes by left and right diagonal factors: K=2 S K_bal C in E and K=2 C K_bal S in D. This follows by factoring the A and B amplitudes from each permanent; the E sign is already in K_bal. Every L is therefore 4g times its balanced value, including singular endpoints. In E, a collision has zero determinant. For distinct E ports with orthonormal rows pᵀ,qᵀ, K_bal=−cᵢ(pqᵀ+qpᵀ)/4. The matrix in parentheses is a unitary congruence of the exchange matrix, so summing L over ancilla ports gives 1/8 before scaling.

**Both signal photons in D.** It suffices to compute the balanced determinants. Rephase the three output rows to make c real and nonnegative. Choose a real orthonormal basis V (a 3×2 matrix) for its perpendicular plane. Changing this basis for the actual signal columns is a unitary congruence of K_bal and preserves |det|. Write vᵢᵀ for row i of V. A triple collision is rank at most one. For a double click at i and a singleton j, with remaining port k, the normalized permanent gives
K_bal=(√2/4)[cⱼvᵢvᵢᵀ+cᵢ(vᵢvⱼᵀ+vⱼvᵢᵀ)]. Inside the brackets the determinant is −xᵢ det[vᵢ,vⱼ]²=−xᵢxₖ, by the cofactor identity for the orthogonal matrix [V,c]. Thus L=xᵢxₖ/4. Summing over the six ordered pairs gives σ/2.

For three distinct clicks let B have zero diagonal and Bᵢⱼ=cₖ for distinct i,j,k. Then 4K_bal=VᵀBV by the six permanent terms. Its determinant at this scale is cᵀadj(B)c, the last diagonal cofactor of [V,c]ᵀ B [V,c]. The adjugate has diagonal −xᵢ and off-diagonals cᵢcⱼ. Hence det(4K_bal)=−Σ xᵢ²+2σ=4σ−1. This outcome contributes |4σ−1|/8 and completes the D term of (1). These cofactor identities cover zero intensities without division.

**One signal photon in each block.** For a two-photon outcome n in the three-port, let hₙⱼ be the normalized amplitude for one Dⱼ photon and one ancilla photon to produce n. For an E click α, let qαⱼ=Wαⱼ. Regard h,q as columns. The two input states defining the columns of h are orthonormal and the two-photon network preserves their inner products. Thus Σₙ hₙhₙ†=I and Σα qαqα†=I. Summing the two assignments of the signal photons gives

    2K = (S q)(S h)ᵀ − (C h)(C q)ᵀ.

The determinant of a sum of two rank-one matrices factors, so L=(1/2)|det[S q,C h] det[S h,C q]|. Over all pairs (n,α), the squared moduli of the first determinant sum to d: expand |S₀₀ C₁₁ q₀ h₁ − S₁₁ C₀₀ q₁ h₀|² and use both frame identities. The cross term vanishes and each diagonal sum is one before its coefficient. Interchanging h and q gives d again for the second determinant. Cauchy–Schwarz gives d/2, which completes (1) for all complex output blocks.

**Optimization and equality.** Since 0≤σ≤1/3, the D bracket contribution σ/2+|4σ−1|/8 equals 1/8 for σ≤1/4 and σ−1/8 otherwise. Its maximum is 5/24. The E and D contributions together are therefore at most 4g/3. Applying AM–GM to the two terms in d gives 2g≤d, and applying it to t₀t₁+(1−t₀)(1−t₁) gives 2g≤1−d. Consequently

    P_success ≤ d/2 + (2/3) min(d,1−d)
              = 7d/6 for d≤1/2, and 2/3−d/6 for d≥1/2.

The two branches meet at their unique maximum 7/12. Equality requires d=1/2 and g=1/4. Since each tⱼ(1−tⱼ)≤1/4, this forces t₀=t₁=1/2. Equality in the D bound also requires σ=1/3, hence x₀=x₁=x₂=1/3. Conversely Round 1 proves success 7/12 for these parameters and arbitrary remaining output bases. In particular every unequal pair gives a strict inequality. For support at most two the sharper Round 1 bound remains 1/2.

## Why the same relaxation fails on five supported ports

There exists a rational orthogonal U for which ΣL>7/12 and the actual success probability is zero. Starting at I₅, rotate output rows i,j by the real matrix [[a,b],[-b,a]]/n, in the following order. Row indices are zero-based and the fifth input is the ancilla.

    (i,j,a,b,n) = (0,2,12,5,13), (0,4,12,−5,13), (1,3,12,−5,13), (1,4,4,3,5),
                  (3,4,3,4,5), (1,2,3,4,5), (0,1,12,5,13), (0,3,5,12,13).

All five ancilla entries are nonzero. Exact summation over the 35 occupations gives

    ΣL = 30339751860159400763712 / 51985672592435925078125
       = 7/12 + 177314174861333617669 / 623828071109231100937500.

A numerical rotation search selected the circuit. Two exact computations in the verifier certify the sum, one using creation polynomials and one six-term permanents. Both also compute zero successful weight using the Gram test. This rules out ΣL≤7/12 as a universal upper certificate. The original conjecture still concerns only maximally entangled outcomes. The next case is support four, where exactly one output has zero ancilla amplitude. Group patterns by its photon count and retain the Gram equality when summing over the four supported ports. The example above shows why discarding that equality everywhere can lose the desired bound at full support.

## Referee fixes and verification

The new verifier handles the old constructor's singular ordering (0,0,1) by constructing the reversed intensities and restoring the requested output labels. It checks the actual ancilla distribution and the exact sector weights. It also asserts each of the original nine cross-block totals individually, including the balanced control. In the order of rotation cosines (1,3/5,1/√2) for both axes, its expected rows are (7/12,2/9,11/48), (5/24,1/36,1/36), and (11/48,1/36,1/36). These are finite fixtures. The previous round's hashed files retain their original contents.

Run python3 -B verify_codex_round2.py`. In addition to the regressions and full-support certificate, five exact 35-occupation fixtures test the sector identities and inequalities across both branches of the absolute value, complex output blocks, unequal complementary and noncomplementary angles, and endpoints. An independent read-only proof review checked the three-port derivation, normalization, endpoints and attainability. The requested local Sol CLI could not initialize its app-server in the sandbox, so the independent review used the session's reviewer agent. The verifier uses SymPy 1.14.0. Context7 returned a monthly quota error; the version tag was checked against the [official matrix source](https://github.com/sympy/sympy/blob/sympy-1.14.0/sympy/matrices/matrixbase.py).

## Short novelty re-check · 2026-11-27

Bartolucci et al. already give the one-ancilla construction attaining 7/12. Schmidt and van Loock study generalized fusion numerically, and Üstün et al. discuss the same achievable rate. This round adds the support-three converse and the full-support obstruction to this particular determinant argument. [Construction, §VII.3](https://arxiv.org/html/2106.13825) · [Optimization study, §III.1](https://arxiv.org/html/2410.20261v1) · [High-dimensional fusion](https://doi.org/10.1103/l7bg-hc8c)

Queries included “generalized fusion single ancillary photon upper bound”, “7/12 type-II fusion principal angles”, and “single photon fusion weighted concurrence determinant”, with indexed searches covering arXiv, author and journal pages, Scholar, ResearchGate, Zenodo, GitHub, OpenReview, Preprints.org and Hexagon. The OpenAlex citation query for the source returned five titles. The closest study treats variable-entanglement GHZ-like fusion in two specified schemes. This bounded check located neither a matching support-three converse nor a global resolution or an analysis of this five-port determinant obstruction. It cannot establish priority. [OpenAlex citing works](https://api.openalex.org/works?filter=cites:W4404313966) · [GHZ-like trade-offs](https://doi.org/10.1103/t375-mck9)
