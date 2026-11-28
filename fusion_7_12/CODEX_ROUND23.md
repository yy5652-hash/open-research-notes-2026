FULL PROOF DRAFT — the reviewed five-mode optimum remains 7/12.
An imbalanced repeated port has at most two positive Bell targets. Two targets can attain its entire source mass cap for every positive imbalanced source profile.
The end-to-end Lean proof remains open. The revised exact high-support replay visits 798,712 fewer nodes.

## Referee correction

An empty Round 22 relaxation certifies absence of real optical profiles **in the branch L ≤ 1**. The referee's full-support Householder example has L = 160/50 and explains why this qualification matters. Round 9 bounds the L > 1 branch separately. The linear integer-witness theorem and its constructive proof retain their stated hypotheses. [Round 22 review](REVIEW_of_CODEX_ROUND22.md)

## Simultaneous targets at one repeated port

Rounds 21–22 treated traversal and linear box feasibility. Here we use the orthogonality of distinct successful rows to constrain which directed records can coexist. This theorem applies for every value of L.

Fix the repeated row of a five-mode unitary. Rotate within each rail pair and rephase to write it as (A,0,B,0,C), with A,B,C real and nonnegative. Write a=A², b=B² and x=C², so a+b+x=1. A target row is (p,f,r,g,G) in these same coordinates. Its aligned half-permanent matrix has rows (ABG+C(Bp+Ar), CAg) and (CBf, 0). For a positive Bell record the diagonal corner vanishes and the off-diagonal entries have equal nonzero modulus. The physical mass is xb|f|² = xa|g|². If abx=0 the matrix has rank at most one. We henceforth take abx>0 and a≠b. [Aligned matrix and normalization](CODEX_ROUND17.md)

**At most two targets.** Orthogonality to the source and vanishing of the corner impose two complex linear equations on (p,r,G). Their coefficient rows are (A,B,C) and (CB,CA,AB). The determinant on their first two columns is C(a−b)≠0. Their joint kernel in the three aligned coordinates is a line. Embed a unit vector n along that line in the five coordinates with f=g=0. Let e_f and e_g denote the orthogonal unit coordinate vectors of f and g. Every successful target lies in the same three-dimensional space W spanned by n,e_f,e_g, including targets with G=0.

Three distinct successful rows would be orthonormal and hence a basis of W. Parseval applied to e_f and e_g would give both Σ|f|²=1 and Σ|g|²=1 over those three rows. Summing the Bell condition b|f|²=a|g|² gives b=a, a contradiction. Counting positive records requires no assumption on the other rows or on whether any reverse direction succeeds.

**Sharp number and sharp mass at the same source.** Bessel's inequality for the two coordinate vectors bounds the total outgoing successful mass by x min(a,b). Suppose a<b. Set

    d = √(a/b) e_f + √(1−a/b) n,       r± = (e_g ± d)/√2.

The vectors e_g and d are orthonormal in W. Thus r+ and r− are orthonormal, perpendicular to the source, and satisfy the zero-corner condition. Each has |g|²=1/2 and |f|²=a/(2b), giving Bell mass xa/2. Complete the three optical rows to a unitary by any orthonormal completion. For b<a interchange the two rails. This proves simultaneous attainability of the count two and the mass x min(a,b) at each fixed positive imbalanced source profile. It optimizes that source alone.

An exact instance has source (3,0,5,0,5)/√59 and targets (0,±3/(5√2),±2/5,1/√2,∓2/5), with signs paired. The [rational fixture](verify_codex_round23.py) verifies their Gram entries and sums the six permanent terms before squaring. For each target the diagonal entries vanish and each squared off-diagonal reference amplitude is 225/13924. Their combined Bell mass is 225/3481 = xa.

## Exact certificate replay

On a box with 0 outside the closed imbalance interval for source i, sum the **two largest** directed weight bounds for that source. The theorem bounds the number of actual positive terms, even if all four candidate intervals admit a Bell event individually. Boxes touching zero keep the previous sum. The [replay script](replay_codex_round23.py) inserts this single change into a temporary copy of the Round 9 checker. Integer arithmetic, outward rounding, all other tests and the split rule are unchanged. Both undefined-behavior-sanitized runs returned CERTIFIED.

| High-support root | Round 9 nodes | Round 23 nodes | Round 23 leaves | Maximum depth |
| --- | ---: | ---: | ---: | ---: |
| Four | 2,516,713 | 2,329,445 | 1,164,723 | 88 |
| Enclosing five | 7,614,217 | 7,002,773 | 3,501,387 | 93 |

Across the two roots this removes 7.88% of visited nodes. The earlier counts come from the [referee replay](REVIEW_of_CODEX_ROUND22.md). These trees cover the remaining high-support branch under the inherited optical reductions. [Global argument](CODEX_ROUND9.md)

## Lean coverage

[CodexRound23.lean](CodexRound23.lean) verifies the original directed mass cap's fixed-point implementation over mathematical integers. Given real input coordinates in their boxes, nonnegative source intensity x, and inequality (2) of Round 9 for m=4p, weight_sound proves mQ ≤ weight. It covers the two differences of interval products, the absolute-value lower bound, the minimum of the two caps, clipping at zero, and the final rounded product. Thus a computed zero weight excludes positive mass. The optical input inequality is a hypothesis.

The separate gram_defect identity gives a direct derivation of its first cap. For normalized complex overlaps T and U, let h=m_A/a²=m_B/b², so the target rail weights are c=a(h+|T|²) and e=b(h+|U|²). The lemma expands the summed Gram determinant as (a+b)²h + ab|T−U|². Row orthogonality makes this determinant 1−x−y for target intensity y, while the Bell mass is xabh. Since (a+b)²≥4ab and h≥0, the first cap follows. The physical identifications and the joint-target argument above are paper derivations. The C++ machine-integer transfer, remaining leaf proofs and full Lean tree replay are still outstanding.

Both Lean theorems checked with the project's pinned Lean 4.36.0 and Mathlib environment. Both axiom reports contain only propext, Classical.choice and Quot.sound. Replay from this folder using the commands below, with a fresh local build directory.

    python3 -B verify_codex_round23.py
    python3 -B replay_codex_round23.py
    D="$PWD"
    B=$(mktemp -d "$D/.round23.XXXXXX")
    (cd ~/Developer/qproofs &&
      PATH="$HOME/.elan/bin:$PATH" lake env lean --root="$D" -o "$B/CodexRound19.olean" "$D/CodexRound19.lean" &&
      PATH="$HOME/.elan/bin:$PATH" lake env sh -c 'export LEAN_PATH="$1:$LEAN_PATH"; exec lean "$2/CodexRound23.lean"' sh "$B" "$D")

## Bounded novelty re-check, 2026-11-27

Searches combined “generalized fusion”, “7/12”, “optimality”, “single ancillary photon”, “repeated output port” and “at most two Bell detection patterns”, including a domain-filtered search across GitHub, Zenodo, OpenReview, Preprints.org, ResearchGate and Hexagon. Bartolucci et al. give the construction. Schmidt and van Loock discuss numerical optimality. A recent 5/8 type-I scheme uses two ancillary photons and intermediate control. The inspected results did not give this simultaneous-target bound or its fixed-source sharpness construction. Public priority remains undetermined. [Construction, §VII.3](https://arxiv.org/html/2106.13825#S7.SS3) · [Numerical optimality, §III.1](https://arxiv.org/html/2410.20261v1#S3.SS1) · [Two-ancilla type-I scheme](https://arxiv.org/abs/2610.34257)

The next formal step is to connect the aligned optical equations to the three-dimensional subspace and its Parseval identities in Lean, then certify the two-largest-weights aggregation.
