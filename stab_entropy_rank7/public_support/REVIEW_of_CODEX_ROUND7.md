# Independent referee report on CODEX_ROUND7

**Overall verdict — VALID WITH FIXES.** The sharp rank-two estimate and the restricted sorted-CB bounds survive. The 35/35 strict certificate and the \(1/250\) Alice neighborhood hold for the specified spectrum and distinct unsigned conditional code spaces, uniformly over Bob. The required fixes concern the dimension statement in line 28 and the hypotheses in the theorem statements. I found no fatal step within the qubit setting and the stated code geometry.

## Line-by-line audit

Line numbers below refer to [CODEX_ROUND7.md](CODEX_ROUND7.md). [STATEMENT.md](../PUBLIC_NOTE.md#problem-statement) and Sierant v2 specify an optimization over the full local-unitary orbit. This round establishes a frame-restricted result on that orbit. The corresponding [STATUS.md](../PUBLIC_NOTE.md#open-problems) summary (94–102) agrees. This folder has no file matching `PROOF*.md`. The earlier proof files used here are the cited Round 3 §§4, 6, Round 5 Eq. (2), and Round 6 §§1–4 and its referee report. Sierant's Theorem 2 applies to all cuts at rank at most six, so it supplies each conditional rank-at-most-four optimum. Homogeneity extends it to the raw weights used here. [Sierant v2](https://arxiv.org/html/2609.13106v2)

| Lines | Claim and verdict |
| --- | --- |
| 1–7 | **VALID.** The strict claim is conditional on a physical Alice flag and distinct unsigned four-dimensional stabilizer-code check spaces. At \(3\vert3\) there are zero residual checks, so the distinct-space hypothesis is empty there. The separate local minimal-cut result is recorded at STATUS line 47. |
| 9–14 | **VALID.** With the full \(1/(2D)\) normalization, the two pairs of flag Paulis give respectively \(A+B+6C\) and \(6C+2\Re E_4\). If \(r_S,s_S\) are the two diagonal Pauli expectations, the transition square at \(R\) is \(D^{-1}\sum_S(-1)^{[R,S]}r_Ss_S\). Parseval gives the two expressions for \(C\), and the triangle inequality gives \(\lvert E_4\rvert\le C\). Round 5 Eq. (2) supplies this identity and Round 6 line 35 uses it to obtain its Eq. (2). |
| 16–24 | **VALID.** The middle polar factor of \(VQ^{\mathsf T}U^\dagger\) is \((\sqrt G Q\sqrt H)^{\mathsf T}\), including for rank-deficient factors, and the outer partial isometries preserve its nonzero singular values. The two scalar bounds are \((\sum s_i)^2\le k\sum s_i^2\) and \((\sum s_i^2)^2\le k\sum s_i^4\). For Hermitian \(G,J\), the trace difference in line 24 equals half the squared commutator norm. Pauli twirling then gives Eq. (2) with the stated dimension factor. |
| 26–32 | **VALID WITH FIXES.** In line 28, write “every qubit dimension \(d_B=2^n\ge2\).” The literal “every dimension of at least two” extends beyond the definition of \(g\) and the Pauli projector. On qubits \(R\mapsto R^{\otimes4}\) is a representation of the phase quotient. Its group average is an orthogonal projection. In the SVD argument \(T(M)=XY^\dagger\), and \(d_B\lVert\Pi X\rVert_{\rm HS}^2=g(WSW^\dagger)\); the right factor has the same identity with \(Z\). This proves the reduction for complex \(M\). |
| 34–40 | **VALID.** Orthogonality gives \(d_B^{-1}\sum_R xy=0\) and both normalized second sums equal one. The first edge bracket is increasing on \([-1,1]\), the other has vertex at \(-2/r\); the endpoint and vertex values in line 40 are correct. For a point at radial parameter \(t\le1\) the inequality follows from the edge bound and \(t^4\le t^2\). The diagonal example has exactly half of the zero-shift terms with \(a+b\) and half with \(a-b\). Eq. (3) is sharp. |
| 42–52 | **VALID WITH FIXES.** State the flag hypothesis explicitly as a split of occupied Schmidt vectors into its two eigenspaces, so the branch Schmidt lists have the original union. With fewer than four occupied terms on a branch, the affine plane is the *containing code support*. The actual support projection is its subprojection and can only reduce the compression rank. After removing the \(p\) symplectic pairs, the isotropic union has dimension \(2(m-p)-j\le m+2-p\), giving \(\ell\le2\) and the single-Clifford form. Incompatible fixed factors contribute \(1/2\) to \(C\), common-axis factors contribute 1 even with opposite signs, and all contribute 1 to their individual purities. A translation intersects the two planes in zero points or \(2^{2-\ell}\) points. This gives Eq. (4). |
| 54–58 | **VALID.** The threshold makes \(2^{4-2\ell-p}\le1\). In the scalar comparator the images of the two flag halves have a common direction. For disjoint directions both halves are constant, giving 14 affine flag words per cross pair and mixed weight \(\mu_i^4\mu_j^4\). Binary sorting from Round 3 §6 applies in the auxiliary space, and zero padding preserves the sorted cube sum. The rank-one generalization needs the same union-of-Schmidt-lists hypothesis and known all-cut branch optima. |
| 60–72 | **VALID.** Modulo the common line, the independent directions give four distinct line-pair shifts, each lifted twice. For each shift the normalized phase sum gives the two restricted characters equally. The nonzero singular values of the transfer are those of \(\sqrt{G_i}W\sqrt{H_j}\) for the line Pauli \(W\), also when there are off-line entries in \(G,H\). This follows by factoring through the two line inclusions and polar-decomposing the adjacent rectangular factors. Its squared singular values have sum \(\operatorname{tr}(G_iWH_jW^\dagger)\) and product \(\det G_i\det H_j\). Averaging the squared sum over Pauli conjugations gives line 69, and two shifts give \(S_GS_H\) plus the determinant coefficient \(4+8=12\). |
| 74–76 | **VALID.** Block diagonality makes the union of line eigenvalues the branch spectrum, with zero entries included. Every permutation of four plane sites is affine. For each pair of lines the two shifts give the two matchings, yielding the asserted scalar mixed term. The real scalar array has \(E_4=C\). Dropping the factor \(2^{-p}\le1\) gives the larger scalar comparator, and binary sorting gives the CB upper bound. |
| 77–81 | **VALID.** Pinching bounds \(S\), and the rank-two Ky Fan trace limits give \(S+2D\le K\) since the two traces have fixed total. The \(2\times2\) eigenvalue inequality gives \(2D\le S\). Maximizing a nonnegative-coefficient objective for the other branch uses the upper boundary \(d=\min(x,K-x)/2\). On the first segment it is weakly increasing and on the second it is linear. Thus the two indicated candidates suffice, possibly coinciding. |
| 83–93 | **VALID.** Direct Pauli sums reproduce the raw and normalized targets, 14 earlier strict passes, and the 35/35 passes in each of the three rows. The \(\ell=1\) maximum is \(1039960216\). The \(p\ge1\) test has positive slack before squaring. The 21 additional passes apply to the stated distinct-code geometries. The same-unsigned case includes an exact padded sorted-CB state attaining \(T/N\); dropping the distinct-space hypothesis in the strict claim would fail there. |
| 95 | **VALID.** Round 3 §4 provides the mixed cube inequality and the Euclidean bound, and Round 6 §1 gives the triangle inequality. For a unit logical bipartite vector, \(\lVert((V_A-V_{A,0})\otimes V_B)\psi_{\mathrm{logical}}\rVert_2\le\lVert V_A-V_{A,0}\rVert_{\rm op}\). The strict center margin and the exact \(943/1000\) comparison prove the claimed radius uniformly over Bob. |
| 97–99 | **VALID.** The decoded plane directions intersect in the low-bit line. The rational phases have modulus one and the dense Alice perturbation has norm \(2/\sqrt{1000001}<1/500\). The verifier checks full support, unique peaks and the Pauli expectations of both leading columns. A commuting Pauli must preserve the simple leading eigenspace; its shift then fixes the unique peak and its character is constant by full support. The same-unsigned transfer, unrestricted larger-cut frames and the general off-block common-line case remain open in this round. |
| 101–109 | **VALID WITH FIXES.** The Round 6 corrections agree with its referee report, including the obstruction \(31/36>3/4\) for the optimized branch ceiling and the scope of its finite rigidity enumeration. For priority use the scoped novelty note below. The 14 earlier exclusions and the earlier neighborhood method are already in Round 6. |
| 111–113 | **VALID.** The fixtures and scan reproduce. The 70 scalar comparisons are two layouts for each partition. The random scan is exploratory; the analytic argument and exact finite comparisons supply the certificate. The Astra failure is recorded as the author's report. |

## Replay and independent check

I invoked `nice -n 10 python3 -B scripts/roundN_exact.py` for \(N=4,5,6,7\). Each exited 0. The sandbox rejected the requested `setpriority` adjustment and a process probe reported inherited niceness 15. The Round 7 `--scan` replay reproduced \(0.066319\) and \(0.028995\) for the highest \(P/P_{\rm CB}\) at \(4\vert3\) and \(4\vert4\), respectively.

The independent code below imports no project code. It enumerates signed Pauli diagonals directly, computes the 35 comparisons and 70 comparator purities, and tests Eq. (3) on 180 cases with independently generated rational complex frames, including rank one, equal singular values and diagonal saturation. The Gaussian-integer coordinates and sums fit exactly in binary64 for these inputs (frame scale 1105 and largest test coefficient 29); the fourth powers and certificate comparisons use integers and fractions. The independent maximum in the disjoint-plane row is \(864788184\). The largest \(p\ge1\) upper bound is approximately \(970575545.8982\); its margin test uses exact squared slack.

~~~python
from fractions import Fraction as F
from itertools import combinations, product
from random import Random

def moment(matrix):
    n = len(matrix)
    assert sum(abs(int(z.real)) + abs(int(z.imag))
               for row in matrix for z in row) < 2**52
    assert all(z.real == int(z.real) and z.imag == int(z.imag)
               for row in matrix for z in row)
    total = 0
    for shift, sign in product(range(n), repeat=2):
        z = sum((-1 if (sign & i).bit_count() % 2 else 1)
                * matrix[i][i ^ shift] for i in range(n))
        total += (int(z.real)**2 + int(z.imag)**2)**2
    return F(total, n)

def diagonal(entries):
    return [[complex(x if i == j else 0) for j in range(len(entries))]
            for i, x in enumerate(entries)]

def scalar(values, labels, size):
    f = dict(zip(labels, values))
    return moment([[complex(f.get(i, 0)*f.get(j, 0)) for j in range(size)]
                   for i in range(size)])

def cap_points(weights):
    a, b, c, d = sorted((w*w for w in weights), reverse=True)
    s, k = a*a+b*b+c*c+d*d, (a+b)**2+(c+d)**2
    return [(x, min(x, k-x)/2) for x in (F(s), min(F(s), F(k, 2)))]

weights = tuple(range(1, 9))
target = scalar(weights[::-1], range(8), 8)
divisor = sum(w*w for w in weights)**4
assert target == 1091996928 and target/divisor == F(473957, 751689)
mid = divisor*F(939, 1000)**8
assert mid < divisor*(F(939, 1000)+F(1, 250))**8 < target

old = count = 0
worst0 = worst1 = worst2 = 0
for first in combinations(weights[:-1], 3):
    a = tuple(sorted(first + (8,), reverse=True))
    b = tuple(w for w in reversed(weights) if w not in a)
    base = scalar(a, range(4), 4) + scalar(b, range(4), 4)
    pair = sum(w**4 for w in a)*sum(w**4 for w in b)
    line = max(x*y+12*d*e for (x,d),(y,e) in
               product(cap_points(a), cap_points(b)))
    both = scalar(a, range(4), 4)*scalar(b, range(4), 4)
    assert mid > base and (mid-base)**2 > 49*both
    assert base+14*pair < mid and base+14*line < mid
    old += target > base and (target-base)**2 > 196*both
    da = a[0]**2*a[1]**2+a[2]**2*a[3]**2
    db = b[0]**2*b[1]**2+b[2]**2*b[3]**2
    assert scalar(a+b, (0,1,2,3,8,9,12,13), 16) == base+14*(pair+12*da*db) <= target
    assert scalar(a+b, (0,1,2,3,16,20,24,28), 32) == base+14*pair <= target
    worst0 = max(worst0, float(base+7*both**F(1,2)))
    worst1 = max(worst1, base+14*line)
    worst2 = max(worst2, base+14*pair)
    count += 1
assert (count, old, worst1) == (35, 14, 1039960216)
print("exact partitions, previous passes, largest common-line ceiling:", count, old, worst1)
print("largest p>=1 ceiling (approx.) and disjoint ceiling:", worst0, worst2)

def frame(n, rng):
    v = [[complex(i == j) for j in range(2)] for i in range(n)]
    scale = 1
    for a,b,c in ((3,4,5),(5,12,13),(8,15,17)):
        i,j = rng.sample(range(n), 2)
        z = b*rng.choice((1,-1,1j,-1j))
        old = v
        v = [[c*u for u in row] for row in old]
        v[i] = [a*x+z*y for x,y in zip(old[i],old[j])]
        v[j] = [-z.conjugate()*x+a*y for x,y in zip(old[i],old[j])]
        scale *= c
    assert all(sum(row[i].conjugate()*row[j] for row in v)
               == scale**2*(i==j) for i,j in product(range(2), repeat=2))
    return v, scale

rng = Random(89198)
for n in (2,4,8):
    for _ in range(12):
        left, l = frame(n, rng)
        right, r = frame(n, rng)
        for a,b in ((1,0),(1,1),(2,1),(5,2),(29,1)):
            matrix = [[a*x[0]*y[0].conjugate()+b*x[1]*y[1].conjugate()
                       for y in right] for x in left]
            cap = a**4+6*a*a*b*b+b**4
            assert moment(matrix) <= (l*r)**4*cap
            assert moment(diagonal([a,b]+[0]*(n-2))) == cap
print("180 exact complex rank-at-most-two cases and diagonal equality")
~~~

## Novelty note

- **arXiv.** Sierant v2 supplies the rank theorem and prior fourth-copy Cauchy–Schwarz framework. Liu–Cui prove local optimality of the ordered Schmidt state. Wu §VIII gives exact results for the first two tensor powers (rank at most four) and bounds for higher powers. The fourth-copy Clifford machinery and symplectic description of Cliffords also predate this round. [Sierant](https://arxiv.org/html/2609.13106v2) · [Liu–Cui](https://arxiv.org/abs/2609.01993) · [Wu](https://arxiv.org/html/2611.21490#S8) · [Gross–Nezami–Walter](https://arxiv.org/abs/1712.08628) · [Dehaene–De Moor](https://arxiv.org/abs/quant-ph/0304125)
- **Zenodo and GitHub.** The Zenodo record and DataCite metadata identify Xiao's v3.1 rank-seven deposit; the GitHub README claims an all-cut rank-seven theorem and offers reproduction material. I checked the scope of the claim and metadata. The pinned Physics-Workbench manuscript's separate theorem requires equal full register sizes and at most two exceptional entries in the full Schmidt list. That hypothesis excludes the eight distinct positive entries used here. [Zenodo record](https://zenodo.org/records/24432657) · [Xiao repository](https://github.com/heming-xiao/rank-seven-stabilizer-entropy) · [Physics-Workbench, lines 95–116](https://github.com/shunyaekam/Physics-Workbench/blob/f1ec9297efbae47119b3b391d5943404ac773712/papers/schmidt-rank-seven.tex#L95-L116)
- **Assessment.** The candidate contributions are the sharp fixed-singular-value rank-two matrix inequality, the determinant-sensitive common-line estimate, and their use to certify all 35 partitions with distinct unsigned codes and a uniform neighborhood. The brief search found no matching statement. Within this folder, the Pauli–cube identity, binary rearrangement, flag expansion and norm-neighborhood argument already appear in Rounds 3, 5 and 6. Priority beyond the checked sources is unverified.
