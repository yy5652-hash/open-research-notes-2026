# Referee report on CODEX_ROUND2.md

26 November 2026. The highest numbered report present at selection was CODEX_ROUND2.md, SHA-256 `fc9c88bdb9c024535e8238ff3a40121ff1b7409f8085cd6fd41cb6fe37814bbd`. Line numbers below refer to that file unless another file is named.

**Rank eight on three qubits per side — VALID.** The sorted computational state attains the maximum stabilizer purity for every normalized Schmidt spectrum and two independent complex local unitaries on this cut. The determinant term has the stated coefficient. The proof survives the complex-basis, normalization, and simultaneous-attainment checks. I found no fatal step in this theorem.

**Rank-seven audit — VALID WITH FIXES.** The 15 reported LP returns reproduce. The displayed pair cap needs an explicit support restriction. Without it, the formula already fails at the computational basis in dimension eight. The replay also uses a different reporting tolerance from one original search. Neither issue changes the classification of the 15 returns.

**Novelty.** The result with a plausible claim to novelty is the determinant-corrected compression inequality and its use to prove global optimality for general spectra on the $3\mid3$ cut. The diagonal purity, both occupation identities, and the rank-seven result have antecedents. The rank-eight overlap comparison also follows from Xiao’s earlier seven-label certificate by a shift. The round omits a public equal-register result covering six equal amplitudes and two exceptions in dimension eight. A brief search found no earlier proof of the full $3\mid3$ theorem. Priority remains unverified.

## Rank seven and the source record

| Round lines | Verdict | Verification or correction |
|---|---|---|
| 5, 9–13, 19–21 | VALID | The purity in §1 agrees with STATEMENT.md. Sierant’s master identity is rank-independent. His uncorrected compression theorem requires rank at most seven and his general overlap theorem requires rank at most six. For two independent local frames, the Hilbert–Schmidt Cauchy–Schwarz bound gives $P_2((U\otimes V)\Psi_{\rm CB})^2\le G(U)G(\bar V)$ in the physical convention. Each paired term is attainable. Padding preserves pointwise purity and embeds the smaller orbit into the larger one, with its sorted reference still attainable. |
| 15, prior-art coverage | VALID WITH FIXES | The negative finding for general rank eight survives. The search missed the Physics-Workbench two-exception theorem, a full-rank special case on the same cut. The scope and source appear under Prior-art check. |
| 23–27 | VALID | Substituting $Q=\eta c-\eta^2D_F$ and $c-c_{\rm CB}=\eta E$ gives $168E-\mathcal D-96D_F$. Both losses vanish at the sorted diagonal by Sierant’s Proposition 2 and Theorem 7. This agrees with the archived manuscript’s defect equation. Xiao’s supplement already gives a feasible example exceeding CB after adding the pair cap. |
| 29–31 | VALID WITH FIXES | Write $L_{ij}=\sum_{\{i,j\}\subset I\subseteq\{0,\ldots,6\},\,\lvert I\rvert=4}w_I$. With the pair fixed, every vertex of the **ambient** complement has degree one. The five selected vertices have internal edge mass $(5-\text{crossing mass})/2$. In Xiao’s tight frame, with $m=D/2$, the frame constant for the squared wedges is $3m/\eta$ and $\sum_\omega\lvert\langle u_i\wedge u_j,\omega\rangle\rvert^2=m$. The Schur complement and the kernel of the odd skew block therefore give crossing mass at least $1/3$ in normalized weights. **INVALID if the sum in line 30 includes all ambient four-sets.** That sum is $(D-2)/2$ by degree counting. At $D=8$, $3>7/3$. The scripts use the correct internal sum. |
| 33–49 | VALID WITH FIXES | All 98 rows, nonnegativity and positive excess are checked over the rationals. Full column rank on the positive support modulo 101 suffices because it exhibits a minor nonzero over the rationals. The mixed trials are 1014, 1570 and 1916. The spread trials are 832, 977, 1260, 1548, 1869, 2004, 2542, 2601, 3011, 3171, 3283 and 3312. Fourteen have maximum internal occupancy $5/2$. The $7.9114680456\%$ is the rounded gain on the original mixed spectrum. The distinct integer ray gives exactly $854258611/10830717550$ relative excess. The seven listed triples avoiding 0 and 1 have total $10/4$. For reproducibility, the original lp_probe.py line 10 reports above $1+10^{-6}$, whereas round2_rank7.py line 81 uses $1+10^{-9}$. The original also evaluates CB by a product/division formula. Running the original probe still returned 12. The exact checks certify feasible improving vertices. They supply no exact optimality certificate for each solver return. |
| 51–53 | VALID | For the displayed support, $L_{01}=L_{02}=9/4$. Independent integer substitution gives $E=92\,547\,480\,727$, $168E=15\,547\,976\,762\,136$ and the defect lower bound $26\,396\,576\,507\,904$. Xiao’s two-probe inequality charges both summands to the same $2J$ with a simultaneous lower bound. The separate geometric bounds are $\nu_+\le12\kappa$ and $v_+\le4\kappa_1$. The payment-to-required ratio for the original binary spectrum was $1.6360399$. This excludes a purity improvement at those spectra even assuming realizability. In $D=8$, subtracting the triple marginal through the omitted eighth label gives $3-1=2$ for every internal pair. The calculation gives no realizability decision for larger $D$. |
| 55–70 | VALID for the stated source audit | I opened the pinned nested archive. The final declaration quantifies over independent $m+3,n+3$ registers, two full complex linear isometric equivalences, ordered $p$ with $p_6>0$, and a supplied seven-term Schmidt decomposition. The conclusion is IsLeast. I checked the action on coefficients, the $2^{-(n_A+n_B)}$ Pauli normalization, the binary computational frame, the seven explicit planes, the normalized theorem, and the invocation of UpperPointFrozen.proved. Scaling the input preserves the extremizer while adding a common shift to the entropy. Both archived axiom logs agree on the three named axioms for the final declarations. The bundle and inner ZIP hashes match line 57. Thirteen receipts cover $[9/16,3/4]$ and record 127,384,781 leaves. This is a verification of source, manifests, and recorded totals. Independent recompilation of Lean and traversal of the C++ leaves lie outside this verdict. |

There is no PROOF*.md in this target directory. The local proof sources are Sierant’s TeX and Xiao’s archived manuscript. STATUS.md lines 11–21 describe finite searches. A universal inference from the original 2,000 sampled spectra alone would be **INVALID** at the extrapolation step. The old optimizer pads the eighth amplitude with zero, so it supplies no full-rank test. The later rank-eight argument stands on different evidence. [Sierant, Proposition 2 and Theorems 7, 8 and 17](https://arxiv.org/html/2609.13106v2) · [Xiao’s pinned manuscript](https://github.com/heming-xiao/rank-seven-stabilizer-entropy/blob/04896eee2c449fdaa7e0fa98652afdd1f47dfd18/paper/rank7_submission.tex) · [Odd-cut proof](https://github.com/heming-xiao/rank-seven-stabilizer-entropy/blob/04896eee2c449fdaa7e0fa98652afdd1f47dfd18/proof/rank7_fractional_cycle.md) · [Two-probe defect](https://github.com/heming-xiao/rank-seven-stabilizer-entropy/blob/04896eee2c449fdaa7e0fa98652afdd1f47dfd18/proof/rank7_two_probe_anticommuting.md) · [Public Lean bundle](https://github.com/heming-xiao/rank-seven-stabilizer-entropy/blob/04896eee2c449fdaa7e0fa98652afdd1f47dfd18/reproduction/rank-seven-reproduction-v5.zip)

## Rank eight, step by step

| Round lines | Verdict | Verification |
|---|---|---|
| 74–92, projector and marginals | VALID | Sierant’s computational-wedge projector has one normalized vector per parallel class. In dimension eight each class is a complementary pair of planes. A one-body substitution cannot connect distinct planes, since a triple has a unique completion. Each coordinate occurs once per pair, giving $P n_u P=P/2$ for every unit vector $u$ by sesquilinearity. Contracting $2P$ in one slot kills the complementary cross terms and counts each coordinate triple once. The contraction is the identity on $\Lambda^3$, so its diagonal remains one in every unitary wedge basis. |
| 96–112, Hodge symmetry and centering | VALID | The shuffle sign for a plane is $(-1)^{\sum_{i\in F}i-6}=+1$. The Hermitian Hodge star is antiunitary and preserves the projector’s range. The volume phase under a complex change of frame drops out of $\lvert P_{I^cJ^c}\rvert=\lvert P_{IJ}\rvert$. No single-index complement identity is needed. The row mass of $\lvert P_{IJ}\rvert^2/7$ is $P_{II}/7$. On positive rows the conditional inclusion probability is $1/2$ for each label, so $\mathbb E[Y\mid I]=0$. Hermitian symmetry gives the reverse conditional centering. |
| 114–122, corrected compression | VALID | The scalar binomial remainder has even powers of both $s$ and $v$ with positive coefficients, including for negative $x,y$. Conditional centering kills both mixed terms of degrees $1,2m-1$. Simultaneous complement kills all odd moments. The law has finite support, so the exponential series may be summed, retaining its constant term. Restoring $7\delta$ gives $Q\le c/2+7\delta/2$. At CB each nonzero matrix entry couples equal or complementary wedges, which saturates the scalar inequalities. For $N=\alpha I$, $Q=c=7\alpha^8$ and $\delta=\alpha^8$, forcing the coefficient $7/2$ when the coefficient of $c$ is $1/2$. |
| 124–138, overlap certificate | VALID | There are $\binom83=56$ triple rows, $\binom84=70$ columns and $\binom{11}4=330$ gap monomials. Functoriality gives $A^2=\Lambda^4(N^2)$. The verifier expands each block polynomial by direct multiplication, checks positive denominators, and verifies every signed dual against every block and the sorted-plane objective. The direction of the dual inequality follows from $w\ge0$, with $Bw=\mathbf1$ permitting signed row prices. All 23,100 inequalities and 330 equalities passed. |
| 140, alternative derivation | VALID | After $t_i=s_i+t_7$, the contributions of degree at most three in $s$ are fixed by the lower incidence sums $14,7,3,1$. Removing label 7 leaves four-block totals $7,4,2$ for the empty set, a singleton and a pair. Consequently the complementary triples on seven labels cover each pair with weight $7-4-4+2=1$. This supplies precisely the hypothesis of Xiao’s seven-label comparison. I fetched its pinned JSON and independently checked all 84 rational objectives and 2,940 inequalities. Zero values of $s_i$ follow by continuity. [Earlier proof](https://github.com/heming-xiao/rank-seven-stabilizer-entropy/blob/04896eee2c449fdaa7e0fa98652afdd1f47dfd18/proof/rank7_fano_proof.md) · [Earlier certificate](https://github.com/heming-xiao/rank-seven-stabilizer-entropy/blob/04896eee2c449fdaa7e0fa98652afdd1f47dfd18/certificates/rank7/rank7_fano_dual.json) |
| 74–81 and 142–148, assembly and attainment | VALID | The coefficients in dimension eight are $384$ and $144$. Compression yields $336c+1344\delta$ in addition to the invariant. At CB, $2c=\sum_F\prod_{i\in F}t_i$, the compression bound is tight, and the defect vanishes there. All three statements concern the same matrix. Cauchy–Schwarz then bounds the full two-unitary orbit and the identity frames attain the answer. Continuity can be taken separately for each fixed pair of unitaries, preserving the inequality and CB attainment when some amplitudes vanish. The supplied complex example reproduced both stated purities and the exact compression slack. |
| 150, earlier model review | VALID WITH FIXES as provenance | The folder contains the author’s description of this exchange. It supplies no independently inspectable transcript. The verdict above uses the mathematical argument and executable witnesses. |
| 152–158, larger cuts | VALID within the stated scope | In the displayed $D=16$ support, $0\oplus1\oplus8=9$ lies outside. The internal triple sum is zero and the ambient Hodge star maps degree four to degree twelve. Clifford decoding is valid pointwise for states supported in two local stabilizer codes. The nine larger-cut Pauli tests all give ratios strictly below one. An unconditional extension based only on adjoining a pure stabilizer ancilla would be **INVALID** at the reverse inequality. The enlarged orbit includes frame changes that mix ancilla and code. Huang et al. assert invariance of the minimized quantity in Eq. (8), and their stated free-operation argument does not establish that missing direction. [Huang, Chen and Yao, §§III–IV](https://arxiv.org/html/2606.24368v1#S3) |

### Independent check of the determinant inequality

There is a short way to check the disputed moment step without a power series. Write $s=(x+y)/2,\ v=(x-y)/2$. For $t\ge0$,
$$
 (x+y)\,[\sinh(tx)+\sinh(ty)]
   =2(x+y)\sinh(ts)\cosh(tv)\ \ge\ 2(x+y)\sinh(ts).
$$
The sign follows from $s\sinh(ts)\ge0$. Average with $x=X,y=Y$. The cross terms vanish by conditional centering and the two diagonal terms have equal expectations. Integrating from $t=0$ to $2$ gives
$$
 2\,[\mathbb E\cosh(X+Y)-1]\ \le\ \mathbb E\cosh(2X)-1 .
$$
Simultaneous complement converts both hyperbolic expectations to exponential expectations. This independently gives $Q\le c/2+7\delta/2$ for every positive spectrum with the stated projector law.

## Execution record and independent Pauli check

**Lines 160–172 — VALID WITH FIXES for the execution record.** I invoked all five scripts with `nice -n 10 python3 -B`. Each exited 0. macOS printed `setpriority: Operation not permitted`; a priority probe using the same invocation returned effective niceness **15**. Python was 3.12.15, SciPy 1.18.1. Both SHA-256 manifests passed on the initial snapshot. During review a round-three progress entry appeared in STATUS.md. On the final rerun only that file failed its round-two manifest entry. The reviewed report and all six hashed round-two script/data files still matched. The source checker searches selected theorem strings and verifies receipts. The declaration and axiom-log checks above came from reading the archive directly.

| Supplied script | Rerun result |
|---|---|
| round2_rank7.py | 3 mixed and 12 spread returns. Both integer witnesses reproduced. |
| round2_overlap.py | 330 dual objectives and 23,100 column inequalities passed. |
| round2_physical.py | CB purity $808521457/1366263369$, rotated purity $37806403280641/89539436150784$, rotated compression slack $13949483/196741925136$, CB slack zero. |
| round2_ambient.py | Nine strict comparisons passed across three spectra on $3\mid4$ and $4\mid4$. |
| round2_source.py | Both quoted ZIP digests reproduced. Thirteen contiguous receipts and their stated total passed. |

I wrote and ran the code below from scratch using Python integers and fractions. It imports no project code or certificate. At CB only equal bit flips $x$ on the two registers contribute. Summing the remaining Pauli signs imposes $a\oplus b\oplus c\oplus d=0$ in the fourth power. Enumerating the surviving monomials gives 8 coefficients of 1, 28 of 14, 14 of 168 and one of 1344. This verifies the entire diagonal polynomial symbolically.

The second calculation sums all 4,096 six-qubit Pauli expectations directly for two different local reflectors with complex row phases. A reflector numerator is $\|v\|^2I-2vv^\top$; its common denominator cancels on normalization. For amplitudes proportional to $(12,10,8,7,5,3,2,1)$, the direct CB value is $217997579/341545248$. The two independent frame choices gave rotated-to-CB ratios $0.1223750134$ and $0.9944087088$. Other exact comparisons cover a tied spectrum, a zero eighth amplitude, and the flat spectrum. The strict comparison is made before decimal conversion.

```python
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import prod

labels = range(8)
def key(indices):
    return tuple(sorted(indices))

# Character orthogonality in the Pauli sum at a computational diagonal.
lhs = Counter()
for x, a, b, c in product(labels, repeat=4):
    indices = (a, b, c, a ^ b ^ c)
    lhs[key(indices + tuple(j ^ x for j in indices))] += 1
rhs = Counter({(i,) * 8: 1 for i in labels})
for i, j in combinations(labels, 2):
    rhs[(i,) * 4 + (j,) * 4] = 14
for i, j, k, l in combinations(labels, 4):
    if i ^ j ^ k ^ l == 0:
        rhs[(i,i,j,j,k,k,l,l)] = 168
rhs[tuple(labels)] = 1344
assert lhs == rhs
print("CB monomials by coefficient", sorted(Counter(lhs.values()).items()))

def reflector(v):
    s = sum(x*x for x in v)
    return [[s * (a == j) - 2*v[a]*v[j] for j in labels] for a in labels]

def purity(m, left, right, e, f):
    amp = [sum(left[a][j]*m[j]*right[b][j] for j in labels)
           for a in labels for b in labels]
    phase = [(p+q) % 4 for p in e for q in f]
    mass = sum(n*n for n in amp)
    moment = 0
    for x in range(64):
        pairs = [(phase[j]-phase[j ^ x], amp[j]*amp[j ^ x]) for j in range(64)]
        for z in range(64):
            bucket = [0]*4
            for j, (p, n) in enumerate(pairs):
                bucket[p % 4] += -n if (z & j).bit_count() % 2 else n
            moment += ((bucket[0]-bucket[2])**2 + (bucket[1]-bucket[3])**2)**2
    return Fraction(moment, 64 * mass**4)

identity = [[int(a == j) for j in labels] for a in labels]
left = reflector((1,2,1,-1,1,-2,1,1))
right = reflector((1,-1,2,1,2,1,-1,2))
e, f = (0,0,1,3,2,0,1,2), (0,2,0,1,3,1,1,0)
for m in [(12,10,8,7,5,3,2,1), (8,8,7,7,6,6,4,4),
          (50,9,7,5,4,3,2,0), (1,)*8]:
    cb = Fraction(sum(c*prod(m[i] for i in t) for t,c in rhs.items()),
                  sum(a*a for a in m)**4)
    assert purity(m, identity, identity, (0,)*8, (0,)*8) == cb
    observed = purity(m, left, right, e, f)
    assert 0 < observed < cb
    print(m, cb, observed, float(observed / cb))
near_left = reflector((150,1,1,-1,2,-1,1,1))
near_right = reflector((151,-1,2,1,2,1,1,1))
m = (12,10,8,7,5,3,2,1)
reference = purity(m, identity, identity, (0,)*8, (0,)*8)
near = purity(m, near_left, near_right, e, tuple(-p for p in e))
assert 0 < near < reference
print("near-CB ratio", near/reference, float(near/reference))
```

## Prior-art check

On 26 November 2026 I searched arXiv for nonlocal stabilizer entropy or nonlocal nonstabilizerness together with rank eight, rank-eight, rank 8 and three-qubit wording. I checked GitHub repository names, descriptions and READMEs, and searched Zenodo records with an explicit AND between “nonlocal stabilizer” and the rank-eight variants. The targeted arXiv query, two GitHub repository queries and the targeted Zenodo query each returned zero. A Zenodo title search for “nonlocal stabilizer” retrieved Xiao’s v3.1 record dated 22 November, with **rank seven** in the title. The broader unjoined Zenodo terms also return unrelated records. Historical search coverage and index counts are not priority evidence. The cited OpenAlex record showed nine citations at this check. [arXiv](https://arxiv.org/abs/2609.13106v2) · [Xiao’s GitHub repository](https://github.com/heming-xiao/rank-seven-stabilizer-entropy) · [Zenodo v3.1](https://zenodo.org/records/24432657) · [OpenAlex record](https://openalex.org/W7213117659)

A substantive omission in line 15 is the public Physics-Workbench manuscript. For equal registers of dimension $d$, it proves optimality when at least $d-2$ entries of the full amplitude list coincide. In dimension eight this includes six equal positive amplitudes and two arbitrary exceptions, including exceptions below the common value. Its proof expands $\Lambda^4N$ in the two exceptional occupations and bounds $\operatorname{tr}(K^2)$ for $K=P n_u n_v P$. That expansion does not cover eight distinct amplitudes. The two-exception checker was already in the repository in a commit timestamped 00:40 UTC on 26 November. [Pinned manuscript, two-exception section](https://github.com/shunyaekam/Physics-Workbench/blob/a924c28f3fe9d7f3f7992ca778d1f16710070219/papers/schmidt-rank-seven.tex) · [Earlier commit](https://github.com/shunyaekam/Physics-Workbench/commit/79e82eb7d793)

Sierant already gives a general expression for the sorted diagonal, the two marginals, the master identity, and global optimality for dyadic-staircase spectra and ranks through six. Liu and Cui prove local minimality at the reference for integer Rényi index at least two. Jha et al. prove an arbitrary-rank lower bound from anti-flatness. Xiao explicitly stops short of full rank eight on the minimal cut. These sources leave room for the specific global $3\mid3$ comparison proved here. The independent computations confirm finite examples and the diagonal polynomial. The all-frame conclusion rests on the compression and overlap proofs. [Sierant](https://arxiv.org/html/2609.13106v2) · [Liu and Cui](https://arxiv.org/abs/2609.01993v2) · [Jha et al.](https://arxiv.org/abs/2609.28634v2) · [Xiao’s minimal-cut proof](https://github.com/heming-xiao/rank-seven-stabilizer-entropy/blob/04896eee2c449fdaa7e0fa98652afdd1f47dfd18/proof/rank7_fano_proof.md)
