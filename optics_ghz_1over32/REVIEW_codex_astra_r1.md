# Referee report on the six-photon GHZ claim

**Overall verdict — VALID WITH FIXES.** The maximum summed, Pauli-correctable heralding probability on shape \((3,3)\) is \(1/54\). I found two incomplete inferences, at lines 54 and 192, and give the missing arguments below. Neither changes the census. The attaining circuit and its two \(1/108\) heralds have a published antecedent from 2020. The result for which I found no earlier proof is the upper bound over the whole support class.

I reviewed the first-round manuscript with SHA-256 `3445f90b95a3953f0336d3c529ec0f8e304083f7dc0f0fc506ec229415259971`. The folder contains no file matching `PROOF*.md`. The earlier proofs are in `THEORY.md`. I used its hypotheses, the fixed physical rail pairing in `STATEMENT.md`, the first-round entries in `STATUS.md`, and the actual check programs. The 129 open cases below are the remainder **of this manuscript**. The separate, later `CODEX_ROUND2.md` claims a global result and requires its own review.

## Verdicts by claim

| Manuscript claim | Verdict | Finding |
|---|---|---|
| Lines 7–15, reduction to complementary permanents on distinct detectors | VALID | The reduction uses the fixed local-Pauli target family and applies also when the detector Gram matrix is singular. |
| §I, mixed-sector classification and upper bound \(1/54\) on \((3,3)\) | VALID WITH FIXES | Line 54 needs a pure-sector zero to deduce independence. The norm bound and the sum over all compatible heralds are valid over \(\mathbb C\). |
| §I, attainment of \(1/54\) | VALID | An independent whole-state calculation gives exactly two events of probability \(1/108\). Relabelling the witness realizes all five listed support IDs. |
| §I, zero probability for \((1,2,3)\) and \((1,1,1,3)\) | VALID WITH FIXES | The regrouping is valid and uses the repaired proportional-column argument from line 54. |
| §II, \(P_{\rm acc}\le 1/32\) for \((2,4)\) and zero for balanced \((1,1,4)\) | VALID | The complementary index in (4), the four-block classification and the constants in the detector sum all check. Sharpness for \((2,4)\) is undetermined here. |
| §III, unbalanced \((1,1,4)\) | VALID WITH FIXES | Line 192 needs the classification of the restricted symmetric form on a plane. Type 5 obeys \(1/144\). Every other unbalanced type vanishes. |
| §IV, four private inputs | VALID | Eleven types vanish. Types 303 and 333 obey \(1/32\), including when several triples share a detector. |
| §V, selected-detector rank three | VALID | Exact minors cover 137 types before §VI, hence all 129 left afterward. The minors constrain rank only. |
| §VI, connected orbits of 307 and 59 | VALID | The radical argument eliminates all eight specified supports for arbitrary nonzero relative branch weight. |
| Lines 279–311, census and rankings | VALID | I recovered 183 new zeros, 14 other bounded types, and the reported priority order. The 150-start numerical summary refers to the first 150 log entries. |
| Lines 9 and 112, literature context | VALID WITH FIXES | Credit Gubarev et al. directly for the witness, click patterns and rates. The local novelty notes already identify the paper. |
| Lines 311–325, reproduction and the 342 example | VALID | Both data hashes, both scripts and the stated cut matrix check. The separate first-round status checksum was stale at intake. |

## Audit of the proof

**Lines 7–27.** In the creation-operator polynomial, selecting a surviving input triple \(J\) forces detection on \(J^c\). The repeated-mode factorial is one for the three distinct detectors supplied by Theorems 2 and 2′. The six independent partial derivatives of the target force \(A\) to be invertible. Squarefreeness after \(x=M\zeta\) gives the one-entry-per-color rule in Theorem 1. If a selected detector column vanishes, every surviving monomial contains its \(\zeta_i\). The target is irreducible since, as a polynomial linear in one rail, its two coefficients are coprime and it is primitive. For a square three-block, two same-color rows have disjoint nonempty supports. One is a singleton. Expanding their product in the stated ordering gives \(l=L(m_3,0,m_1)\). The first and third entries of \(\mu(l,v)\) are proportional to \((m_1,m_3)\), which excludes \(c\) by the local determinant.

**Lines 29–48.** Expansion on the detector coming from the other block gives \(F(C)^TD\) and \(F(D)^TC\) with the complementary input as row index. Each has rank one and nonzero scalar, while the pure permanents vanish. A missing row of \(D\) makes the corresponding row of \(C\) proportional to \(l\). The first mixed matrix then has image in \(\operatorname{im}\mu(l,\cdot)\), a contradiction. Rank one for \(C\) would put all its rows on the line of \(l\) and create a zero column. With two proportional columns, the direct and complementary coefficients scale in reciprocal directions. The determinant excludes the outer pair, and pairing with index 2 forces two singleton majority rails. For invertible \(C\), the zero permanent of a rank-one cofactor matrix forces one cofactor row to vanish. Its complementary two rows are independent on the same two-coordinate support. Multiplication by the third row gives two independent cofactor rows. In rank two, distinct column directions give a basis of binary quadratics through their three pair products. Pairing with the three nonzero coordinate restrictions gives rank at least two. For columns \(x,tx,u\), the nonzero contraction \(T(x,x,D_k)\) excludes one-coordinate \(x\). A dense \(x\) makes multiplication invertible, and a two-coordinate \(x\) would force a missing row if the products were parallel. Applying the rank estimate to the opposite mixed matrix leaves rank exactly two in both blocks.

**Lines 50–65.** One parallel pair against three distinct column lines would make \(T(x,\cdot,\cdot)\) vanish on a plane. This excludes dense \(x\), and \(T(x,x,u)=0\) excludes support two because the entire block would miss a row. With parallel pairs on both sides, \(T(x,y,\cdot)\) vanishes on \(x,y,u,z\). If they span three dimensions, \(\mu(x,y)=0\), and the same support argument applies. **The faulty inference at line 54 is that the two nonzero contractions alone prove \(x,y\) independent.** Use also \(\operatorname{per}D=0\). If \(y=t x\), \(t\ne0\), then \(T(y,y,z)=t^2T(x,x,z)\ne0\), contradicting the pure zero. In a two-dimensional span one can now expand \(u,z\) in the basis \(x,y\). The mixed zeros and pure zeros give \(u\parallel y,\ z\parallel x\). The remaining mixed coefficients kill both private minority entries in each block. This leaves six singleton components, excluded by Theorem 7.

With three distinct column lines, three distinct row lines would make the cofactor pairing invertible. Hence each block has a parallel pair of rows. Different paired indices across the blocks give a rank-two mixed matrix by independence of the two binary quadratic factors and the two opposite row directions. Common paired indices give the cancellation \(a_i b_j+a_j b_i=0\). The remaining mixed products force \(d\parallel l,\ e\parallel l'\) and \(x_jx_k=h c_i\). The pure zero then gives \(c_1m_3=-c_3m_1\ne0\). Thus \(x\) is dense, \(c_2\ne0\), and the local row degrees are \(3,1,2\). The common line, the exceptional line and the unordered split are fixed across successful triples. Regrouping either smaller partition leaves one disconnected three-block, which fails this necessary condition.

**Lines 67–98.** Compressing participating detector rows with conjugate coefficients of unit norm gives a contraction on each input block. The ordinary and exceptional compressions use disjoint physical rows. The branch magnitudes yield the factor 8 in (2), including the Fock probability factor 2. Ordinary pairs join opposite nonzero ratios \(b_i/a_i\), so each connected piece of the allowed-pair graph is bipartite. The edge-weight sum is at most the product of the total weights on the two sides, hence at most \(1/4\). The exceptional sum is at most one. This bounds the whole accepted set for both signs.

Inverting the local block gives the three displayed signal rows. After rephasing, the outer columns are \(r_1 v,r_3 Jv\) and the middle column \(w\) obeys \(Jw=w\). Averaging the output Gram with its \(J\)-conjugate gives outer squared lengths \((r_1^2+r_3^2)/2\) and keeps the contraction. Both amplitude expressions in line 90 involve one entry of each outer column, so the balanced product can only increase. In the sum/difference basis, the antisymmetric column gives \(|md_0|\le1/2\). Vanishing of the singleton leakage gives \(vu=-sb/2\), including the factor two. The objective reduces to \(|md_0 s u a b|\).

**Lines 100–112.** The off-diagonal Gram entry has modulus \(|b|\,|2Y-X|/(2\sqrt Y)\), also for complex phases. Taking the Schur complement for \(Z>0\) gives exactly \(K\) in line 103, and AM–GM gives \(|suab|^2\le XY/(4K)\). As an independent check of the sharp inequality, put \(t=Z/(1-Y)\), so \(0\le t\le1\) in every nonzero case. Direct quadratic interpolation in \(t\) gives
\[
X+4Y-9XY-27XY^2 Z
=(1-t)^2(3Y-1)^2
+t(1-t)(3Y-1)^2(1+4Y-3Y^2)+4Yt^2.
\]
Every term is nonnegative. At \(Z=0\), positivity forces the off-diagonal Gram entry to vanish, hence \(X=2Y,\ Y=1/3\). The first-column norm then yields \(|suab|^2\le1/27\) directly. This proves \(|hk|^2\le1/108\) per block. Substitution in (2) gives \(1/54\). The exact equality check is below.

**Lines 114–142.** The two branches have independent factors on each side of the \(2+4\) cut, forcing the two small detector columns to be independent. A detected pair of small inputs or a detected triple of large inputs leaves the wrong occupation, giving (3). For two parallel large columns, taking complements gives a common nonzero ratio in both rail quadratics. If the indices meet different factors of one color, that color must vanish outside the two indices, leaving at most two edges to connect four rails. All other admissible cases give proportional columns of \(M\). Four distinct lines in a plane have complementary triple products spanning its symmetric cube, by evaluation at the omitted root. The pure zero makes the plane coordinate, so one detector must supply the sole small detected photon and the small signal factor is fixed. This contradicts rank two. Thus the large columns span three dimensions and force \(\mu(x,y)=0\).

Equation (4) follows by eliminating the two independent small factors. If the exceptional row \(r\) has one zero, a triangle on the other three indices forces both independent \(w\)'s to vanish at the missing entry. Two zeros give the forbidden column ratio. Three zeros require three distinct pairwise orthogonal lines in the nondegenerate off-diagonal form on a two-plane. With \(r\) dense, complementary matching sums agree after normalization. Missing an index would leave an unoccupied matching and an incompatible nonzero matching. A \(1+3\) partition gives the stated \(p\). In the \(2+2\) partition the rank-one cross matrix has determinant \(\pm4uv\), giving a difference \(q\). The ten lines give 45 unordered distinct pairs. Twelve are invertible and connected, all represented by \(M_0\). The two pure polarizations \(1pp\) and \(1qq\) are independent and the cross polarization vanishes. Hence one actual row is on each line. Their independent small factors point along opposite signal rails. The inverse of \(A_s\sigma_x\) consequently has dense columns, excluding a small block made of two singletons.

**Lines 144–172.** The degree-three rail fixes three ratios of \(r\) up to common scale, and the degree-two indicator relates the fourth entry. Thus \(Z,P,Q\) label consistent disjoint detector groups even if a small-axis pairing is exchanged. Equation (4) supplies raw multipliers 2 and 1. From \(M_0^{-T}\) the squared column norms are the stated \(G_j\). Multiplying \(G_1G_4\ge8ad ef\) and \(G_2G_3\ge4bc eg\) gives \(H\le1/16\). For an accepted triple, the product of the two small amplitudes has modulus equal to the displayed minor of \(X_s\), as its columns lie on opposite axes. Cauchy–Schwarz on \(P\times Q\) counts every selected unordered pair once. Cauchy–Binet gives \(\sqrt{\det(X_sX_s^\dagger)}\le1/4\), since both eigenvalue factors satisfy \(s(1-s)\le1/4\). The factor 2 in the probability on line 166 gives \(1/32\).

**Lines 174–190.** Matching the three occupation sectors gives the stated pure and mixed equations with nonzero branch multipliers. The support of \(l\) is one or two. For independent \(x,y\), all unlike large-column products lie on a common line. A three-vector basis would force the fourth column to vanish, since multiplication by a nonzero vector has rank at least two. A one-dimensional span gives \(l\) empty or dense. In a plane, pair products span its symmetric square unless the multiplicities are \(3+1\). In the spanning case the two-dimensional pencil of forms must be supported on a coordinate plane, forcing all columns to miss one detector. In the exceptional multiplicity case the repeated line has zero \(l_i\), the three leaves are private, and invertibility forces \(T(v,v,v)\ne0\). Multiplication by dense \(v\) contradicts the common-line requirement. Thus \(x,y\) are proportional. A common direction of support one makes \(l=0\). For support two, the columns with zero third entry are on \((u_1,-u_2,0)\). A sole nonzero \(l_i\) contradicts the private-leaf cube. Two nonzero entries give \(c_i/c_j=m_i/m_j\) by line 188 and make the signal block singular.

**Lines 192–200.** **The missing step at line 192 is why four pairwise orthogonal vectors in their two-dimensional span have multiplicities \(3+1\).** The restriction of \(T(u,\cdot,\cdot)\) to the plane has rank one or two, since a nondegenerate form in three dimensions has no totally isotropic plane. In rank two, three distinct lines cannot be pairwise perpendicular. A repeated line would be isotropic and equal to its own perpendicular, preventing any independent column. In rank one, at most one vector can lie off the radical, and at least one must for the columns to span the plane. The other three share its radical line. This proves the asserted multiplicities.

The pure coefficient on the extra index makes the repeated direction \(v\) dense. The mixed zeros make the first two elementary symmetric functions of the three ratios \(u_i/v_i\) vanish. Their cubes agree, and the ratios are distinct. The annihilator of \(T(u,v,\cdot)\) contains \(u,v,w\), giving rank two for the full selected triple with every pair of rows independent. Five private signal columns have distinct single-rail directions, so their full detector columns are mutually orthogonal and nonzero. The detector left nullspace has dimension at most one. A successful triple has a left relation with exactly that support, proving uniqueness. The chosen complementary coefficients use reciprocal diagonal signal entries. Each detected set consists of three orthogonal global detector columns. The permanent of their normalized restriction is a normalized Fock overlap of modulus at most one. The private-leaf restriction has rank one, improving its factor to \(6/27=2/9\). Hence \(2(2/9)(1/2)^6=1/144\).

**Lines 202–216.** Opposite private inputs cannot occur together in a detected triple with nonzero coefficient. On \(H_Z\), the two same-pair functionals are independent by the central minor of \(M\). If both private pairs spanned planes, neither plane could contain a dense vector, since multiplication by it would take the other plane to dimension two. Equal coordinate planes violate independence of the same-pair functionals. Different coordinate planes have at least two independent mixed products. If only one pair spanned a plane, the opposite repeated vector has support two, and \(T(v,v,X_i)=0\) forces the same coordinate plane, again violating independence. Thus the private pairs each repeat one line. The mixed cubics force dense \(u,v\) and the cube-root ratios. They span \(H_Z\). On \(X\cup Z\) only the pure \(f\) product survives. Its complementary products force the central row to have either four entries or only the opposite \(Z\) entry. The latter leaves two singleton components, impossible in either shape under consideration. Applying this argument on both sides yields exactly the support of 303 and 333.

**Lines 218–245.** On its four-input support, \(f_j\) is proportional to the reciprocal of its central-row entry, and likewise for \(g\). The private coordinates fix the two row multipliers uniquely wherever accepted triples overlap. This justifies the *single* decomposition on their union in line 220. On any participating pair the ratio phases differ by \(120^\circ\) and their moduli agree, giving the squared wedge minor \(3w_iw_j\). Counting each triple at three pairs and using \(\sum w_k\le1\) gives (5). On \(Z\), the swapped \(f,g\) directions are the respective central rows. Multiplication by \(A_0\) therefore gives the two diagonal branch factors with product \(|\det A_0|\,|\det[f_Z;g_Z]|\). This recovers 72 in the probability identity. Bessel on the two full orthogonal columns of each private pair gives a factor \(1/8\) per pair. Gram monotonicity on the two central columns gives \(\delta|\det[f_Z;g_Z]|\,|\det A_0|\le1/4\), including singular deficit. The result is \(\delta/32\le1/32\).

**Lines 247–257.** The cut matrix factors through the selected three columns by contraction with the opposite complementary pairs. Row/column scaling along a spanning forest preserves rank, and the branch scalar \(\rho\) absorbs independent color-row scales. A column scaling on \(M\) is reciprocal on the detector side, with only a common product on complementary triples. I independently evaluated cut determinants on the integer grid \(0\le\eta,\rho\le3\) and interpolated their coefficients. This is exact because one chord occurs at most once in a branch product, each entry is affine in each variable, and a cut determinant has degree at most three in each. I used the signed six-column determinant to identify the excluded root. There are 134 one-minor certificates. The other three IDs are 360, 361, 372. Their first cut forces \(\rho=-1\), and then a second cut forces the forbidden \(\eta=1\) if it vanishes. The examples for 307, 332 and 342 have the quoted signs in the manuscript's ordering.

**Lines 259–277.** Subtracting the two indexed slices of the tabulated tensor kills all six off-diagonal pairs among \(2,3,4,5\) except 23. The surviving value is \(1-\eta\) or \(\rho\), always nonzero. The zero/nonzero pairs in row 0 establish independence within each of \(H,K\). Orthogonal planes force rank deficiency of \(F\), and a nonzero coordinate of \(w\) gives a nonzero principal two-minor. In the rank-two quotient both images are lines. The \(H\) line is nonisotropic, hence so is its orthogonal line. Vanishing on 45 puts one column in the radical. The simultaneous swap preserves both tables. Calling the radical column \(n=z_4\), direct multiplication gives \(\operatorname{rad}T(n,\cdot,\cdot)=\langle w\rangle\). Expanding \(T(n,w,z_0)\) and using \(T_{014}=0\) gives isotropy of \(z_0\). Its nonzero pairing with \(z_3\) yields a quotient basis. Orthogonality to both puts \(z_2\) on \(w\). With one-coordinate \(w\) the 23 pairing now vanishes. With two-coordinate \(w\), \(H\) contains both \(w\) and \(n\) and is their coordinate plane, which gives the same contradiction. Neither step divides by the potentially vanishing table entries \(1+\rho\) or \(1+\eta\rho\). All rail permutations give exactly the two reported four-element orbits.

**Lines 279–318.** I regenerated the catalogue by choosing each of the \(4^6\) extensions of a diagonal matching and quotienting column order, six qubit permutations and simultaneous color exchange. Each candidate already has a matching, so no floating-point invertibility test is needed. This gives the same 373 orbits as the stored catalogue. Reapplying the degree and coloring tests and the two full rail-permutation orbits gives the following independent count.

| Shape | New zeros | Other newly bounded | Open after this round |
|---|---:|---:|---:|
| \((3,3)\) | 19 | 5 | 0 |
| \((1,2,3)\) | 45 | 0 | 0 |
| \((1,1,1,3)\) | 8 | 0 | 0 |
| \((2,4)\) | 63 | 6 | 0 |
| \((1,1,4)\) | 29 | 1 | 0 |
| \((6)\) | 10 | 2 | 80 |
| \((1,5)\) | 9 | 0 | 49 |
| **Total** | **183** | **14** | **129** |

Adding the earlier 47 to \(183+14\) gives 244 fixed-split catalogue types. This count assigns no measure to interferometers. The queue contains one record per ID and yields tiers \(32,33,261\) before elimination and \(7,12,110\) afterward. The first six residual IDs are 342, 305, 278, 306, 58, 304. The support-only optimizer compares normalized coefficient vectors and permits small support entries. Its objective supplies neither isometry nor a success probability. The first 150 entries of the full-isometry log give 40 completed runs, as quoted. The longer log available during this review contained 630 entries and 131 completed runs, with seven values rounding to \(1/32\). Neither count establishes optimality.

**Lines 320–325.** I expanded the two color products independently for ID 342 with the chord at row 3, column 2 (zero-based). In the specified pair order the three rows of \(K\) are \((\rho,1+\eta\rho,1+\rho)\), \((\rho,\eta\rho,\rho)\) and \((1,0,0)\). The pure coefficients on 035 and 124 are 0 and 1. Thus \(\det K=\rho(1-\eta)\ne0\), \(C\) is invertible, and the opposite pair-product columns are \(C^{-T}K\) after absorbing the herald scalar. This last identity leaves the reverse mixed equations and the common-isometry bound unsolved in the reviewed text.

## Execution record

All commands below used `nice -n 10 python3 -B` from the target directory and exited zero. The host printed `nice: setpriority: Operation not permitted`. A same-command probe of `os.getpriority(os.PRIO_PROCESS, 0)` returned **15**. The requested wrapper ran and the effective priority retained by the host was 15.

| Script and arguments | Fresh result |
|---|---|
| `codex_verify.py --rank` | Census and queue reproduced. The four-block test gave 10 lines, 45 pairs and 12 connected invertible pairs. The exact witness gave two times \(1/108\). |
| `codex_rank_filter.py --all` | 88 connected and 49 singleton-plus-five types passed before the orbit exclusions. |
| `verify_21.py` | 233,472 cases, 48 linear-filter survivors and 96 infeasible signed systems. The feasible list was empty. For this filter, a surviving single-color permanent is one monomial because each input meets at most one row of that color. |
| `checks.py` | All six exact affine Gröbner charts returned \([1]\). The separate floating-point Gram residual was \(8.05\times10^{-16}\). |
| `block_check.py logs/grow_test.jsonl logs/type_test.jsonl` | Five numerical block examples satisfied the bound. The program identified the \(1/54\) example as outside its block class. |

The support catalogue and queue SHA-256 values agree with line 318. The two first-round script hashes start with `305e8a82` and `bb018b16`. At intake the archived first-round manifest expected `7ca2d809` for `STATUS.md`, while the file already included a later-round update and hashed to `b878d7b9`. The paper and both first-round scripts matched at intake and on recheck. A later manifest in the shared folder also listed the previous version of this review, along with the second-round files. Its digest for the previous review does not authenticate this replacement.

## Independent exact check from scratch

I evaluated the full \(6\times6\) bosonic permanent directly by Ryser inclusion–exclusion for every one of the \(\binom{17}{6}=12{,}376\) output occupations. The program below uses integer row directions, exact rational squared scales and the repeated-output factorial. It imports no project code and makes no collision-free preselection. Both circuits have an exact identity column Gram and total probability one over the full Fock space.

In this ordering the rail pairs are \((0,1),(2,3),(4,5)\). The local inverse-transpose has row supports \(\{1,2,3\},\{2\},\{1,3\}\) using one-based local input indices. Thus the tested witness actually has shape \((3,3)\). The two signal occupations are \((0,3,5)\) and \((1,2,4)\). For the original circuit, detector triples 012 and 013 give relative signs \(-,+\), each with probability \(1/108\). As a separate check on the **sum** in (2), I split ordinary detector 0 and exceptional detector 2 into previously empty modes with amplitudes \(3/5,4/5\). This gives six accepted triples. In the order 012, 013, 015, 124, 134, 145 their probabilities are \(3/2500,\ 1/300,\ 4/1875,\ 4/1875,\ 4/675,\ 64/16875\), again summing exactly to \(1/54\).

I also assigned the three rails of the first surviving monomial bijectively to the reference even rails, and the complementary three to the odd rails. Canonicalizing these \(3!^2\) physical output relabellings gives IDs 320, 322, 347, 364 and 366. Each relabelled circuit still has exactly one photon in each physical qubit in each branch. This independently checks attainment on every permitted \((3,3)\) catalogue ID.

```python
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations_with_replacement
from math import factorial, prod

def verify(split):
    rows = []
    scales = []
    def add(left, right, scale):
        rows.append(left + right)
        scales.append(scale)

    zero, bright, dark = (0, 0, 0), (1, -1, 1), (1, 0, -1)
    for ray, scale in [((1, 0, 1), Q(1, 4)), ((1, 2, 1), Q(1, 12)),
                       (dark, Q(1, 4))]:
        add(ray, zero, scale)
        add(zero, ray, scale)
    for ray, sign, scale in [(bright, 1, Q(1, 12)), (bright, -1, Q(1, 12)),
                             (dark, 1, Q(1, 8)), (dark, -1, Q(1, 8))]:
        add(ray, tuple(sign * x for x in ray), scale)
    for source in (6, 8):
        rows.append(rows[source] if split else zero + zero)
        original = scales[source]
        scales.append(original * Q(16, 25) if split else Q(1))
        if split:
            scales[source] = original * Q(9, 25)
    col2 = (1, 2, 1, 1, 2, 1)
    for i in range(6):
        for j in range(6):
            gram = sum(s * r[i] * r[j] for s, r in zip(scales, rows))
            assert gram == (Q(1, col2[i]) if i == j else 0)

    # Ryser on the entire six-particle event, with repeated output rows.
    signs = [(-1)**mask.bit_count() for mask in range(1, 64)]
    sums = [[sum(r[j] for j in range(6) if mask & (1 << j))
             for mask in range(1, 64)] for r in rows]
    sectors = defaultdict(list)
    total = Q(0)
    for out in combinations_with_replacement(range(12), 6):
        integer = sum(s * prod(v) for s, v in zip(signs, zip(*(sums[i] for i in out))))
        if not integer:
            continue
        prob = Q(integer**2 * prod(col2), prod(factorial(n) for n in Counter(out).values()))
        prob *= prod(scales[i] for i in out)
        total += prob
        if out[2] < 6 <= out[3]:
            sectors[tuple(i - 6 for i in out[3:])].append((out[:3], integer, prob))
    assert total == 1
    hits = {}
    for det, states in sectors.items():
        if len(states) != 2:
            continue
        (s, a, p), (t, b, q) = states
        if (p == q and len(set(s + t)) == 6 and
                len({i // 2 for i in s}) == len({i // 2 for i in t}) == 3):
            hits[det] = (1 if a * b > 0 else -1, 2*p)
    return hits

for split in (False, True):
    hits = verify(split)
    assert sum(p for _, p in hits.values()) == Q(1, 54)
    print(split, sorted(hits.items()))
```

## Novelty and priority, 26 November 2026

**The \(1/54\) construction is established prior art.** Gubarev et al., §IV, Eq. (10), give two three-photon arms followed by two balanced detector mixers. Eqs. (14)–(15) give complementary GHZ monomials with opposite relative signs for the two choices of exceptional detector. Each probability is \(1/108\). Their Eq. (11) also shows the arm structure in the six occupied input factors. Two unused vacuum modes embed their ten-mode scheme in the present twelve-mode model. Their calculation evaluates a particular circuit. I found no upper bound there for arbitrary complex isometries of shape \((3,3)\). [Gubarev et al., full text](https://arxiv.org/html/2004.02691)

The Varnava–Browne–Rudolph circuit and the Bartolucci construction already supply the general \(1/32\) lower bound. Hartnett et al., Table I and §V, and Parellada, Table I, report numerical optimization at 3.125%. The lower bound of \(2n\) input photons in *Beyond Fidelity*, Appendix H, concerns a different optimization variable. None of those results resolves the class-specific probability question audited here. [Varnava et al.](https://arxiv.org/abs/quant-ph/0702044) · [Bartolucci et al.](https://arxiv.org/abs/2106.13825) · [Hartnett et al.](https://arxiv.org/html/2508.16505v2) · [Parellada](https://arxiv.org/abs/2609.07890v2) · [Beyond Fidelity](https://arxiv.org/html/2610.26603v1)

I searched Zenodo's public records for “heralded”, “GHZ” and “linear optics” together, and separately for the first two terms with “1/54”, “1/32” or “rail graph”. Both queries returned zero. A separate software search returned QOptCraft. I verified restricted record 24549253 through Zenodo and DataCite. It was created at 04:27:54 UTC on 26 November and exposes a generic title and file hashes. That metadata cannot establish which theorem the deposited files contain. [Zenodo priority record](https://zenodo.org/records/24549253) · [DataCite DOI metadata](https://api.datacite.org/dois/10.5281/zenodo.24549253) · [QOptCraft release](https://zenodo.org/records/20561598)

I also searched public GitHub repository READMEs for “GHZ”, “heralded” and “linear optics” together, and checked Parellada's companion repository and AutoQOptics. The relevant hits provide numerical optimization or circuit-design examples. This limited search found no earlier public proof of the sharp \((3,3)\) upper bound or of the stated support-class exclusions. Priority for those arguments remains unconfirmed. [Parellada's benchmark repository](https://github.com/pablovegan/riemannian-optimization-linear-optics) · [AutoQOptics](https://github.com/MiracleInvoker/AutoQOptics)
