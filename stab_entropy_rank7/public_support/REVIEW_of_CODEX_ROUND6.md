# Independent referee report on CODEX_ROUND6

**Overall verdict — VALID WITH FIXES.** The restricted CB bound, opposite-frame rigidity and rank-eight exclusions survive. The substantive fix is attribution. Round 3 already proves the one-sided result with the same rearrangement argument. Round 6 extends its presentation to joint readout and retains the actual branch purities. I found no fatal step in the mathematical claims.

I used the purity and sorted-CB conventions in [STATEMENT.md](../PUBLIC_NOTE.md#problem-statement), the scope recorded in [STATUS.md](../PUBLIC_NOTE.md#open-problems), and the earlier derivations cited below. This folder contains no file matching `PROOF*.md`.

## Line-by-line verdicts

| Round 6 lines | Claim and verdict |
|---|---|
| 1–5 | **VALID WITH FIXES.** The summary is correct for the stated frame classes. Credit the one-sided special case and its proof to Round 3 §6. The rank-eight result concerns neighborhoods of specific one-sided frames, uniformly over the opposite frame. It leaves the unrestricted two-frame problem open. [Round 3 §6](CODEX_ROUND3.md#6-arbitrary-spectra-under-two-conditions-on-the-local-frames) |
| 7–12 | **VALID.** In the Pauli sum use \(X^a Z^b\) inside a modulus and expand the square of the squared Walsh modulus. The character sum enforces \(x_0+x_1+x_2+x_3=0\) and cancels \(D^{-1}\). Parametrize the four sites by a parallelogram and its translate by \(a\). Either convention for which vertex is conjugated gives the same total. Cubes meeting zero padding contribute zero, and a cube on the diagonal support projects bijectively to a label cube. The identity already appears in Round 3 §4. [Round 3 §4](CODEX_ROUND3.md#4-excluding-leakage-uniformly-near-the-flat-spectrum) |
| 14–18 | **VALID.** Take independent generators of the commuting checks and decode each party locally. For any measured cube the eight residual entries form a mixed cube sum over four free spectator variables. Gowers–Cauchy–Schwarz in counting measure bounds its real part by the corresponding product of \(a_z\). Parseval gives \(\sum_R\langle v\vert R\vert v\rangle^2=D\Vert v\Vert _2^4\), so the operator-norm bound gives \(P(v)\le\Vert v\Vert _2^8\). Expanding all eight slots of \(Q(v+w)\) and applying the same mixed bound proves the triangle inequality. The identity-Pauli contribution gives definiteness. |
| 20 | **VALID.** The lifts are all \(2^4\) affine bit words. In the expansion each subset of sites survives with coefficient 16 or vanishes. Replacing each signed half-difference by its absolute value preserves or increases each surviving product because the means are nonnegative. This includes repeated sites and zero entries. The pairwise changes all decrease the potential when a strict inversion is swapped, so finite termination yields sorted order. This proof is already in Round 3 §6. |
| 22 | **VALID WITH FIXES.** Orthogonal joint outcomes put exactly one occupied Schmidt term in each occupied branch, so \(b_z\) lists the Schmidt amplitudes with zeros. Round 3 §6 already proves the one-sided case. The two-sided case follows by grouping all the decoded measured bits into one classical label register and applying that proof to its cube sum. The displayed fixture has a strict scrambled-label ceiling. Varying the frames within the allowed class includes CB itself. |
| 26–35 | **VALID.** For each measured cube, its real part is at most the product of the amplitude weights. The constant cubes contribute exactly the \(1-p_i\) deficits. For a pair, restrict the amplitude array to the two occupied labels and translate and linearly decode the measured line to one bit. Subtract the two constant terms from Round 5 Eq. (2) to get \(12c_{ij}+2\Re e_{ij}\) with the stated amplitude factors. Independently, \(D^{-1}\sum_R\lvert\langle v_i\vert R\vert v_j\rangle\rvert^4=c_{ij}\) by symplectic Walsh Parseval on the product of the two diagonal Pauli profiles. Thus \(\lvert e_{ij}\rvert\le c_{ij}\le\sqrt{p_i p_j}\le1\). The count of 14 is \(2^4-2\). [Round 5 Eq. (2)](CODEX_ROUND5.md#1-a-sharp-inverse-theorem-for-high-pauli-purity) |
| 37–39 | **VALID.** The amplitudes are positive on the occupied prefix, so equality forces every listed deficit to vanish. A unit vector with \(p_i=1\) has exactly \(D\) squared expectations equal to one. The corresponding signed Paulis fix the vector, commute and are closed under multiplication, giving a maximal stabilizer. For such vectors \(c_{ij}=1\) forces identical unsigned groups. Their distinct simultaneous eigenvectors are basis states after a common Clifford. The constant-cube condition alone suffices at rank one. |
| 40 | **VALID.** A supported spectator cube is unique, and its contribution is zero unless \(f\circ g\) is affine. Since each weighted real contribution is at most its CB counterpart, equality requires each positive-weight cube to attain its bound. Directions \(e_j,x-e_j,0\) at zero enforce the four-label parity equation whenever the bit is present. Clearing bits stays in the prefix. Induction gives \(f(x)=f(0)+Lx\). Since the prefix occupies strictly more than half of the minimal input space, each nonzero direction is a difference of two occupied labels, so \(L\) has no kernel. Extend its independent columns to an output basis and implement the affine injection with padded zeros and Clifford gates. |
| 41 | **VALID.** Three equal directions give \(4(\theta_x-\theta_0)=0\bmod 2\pi\). Repeating one of two directions gives twice the mixed second difference modulo four, forcing even pair coefficients. Three distinct coordinate directions give zero third difference at every base point in the subcube below any occupied \(x\). Taking further differences removes all higher coefficients in Boolean inclusion–exclusion. \(S\) and \(CZ\) gates implement the resulting phase function. A padded Clifford preserves CB purity, proving sufficiency. |
| 45 | **VALID.** The reduced state of an unnormalized conditional vector is \(E_z\rho_A E_z\). Its eigenvalues on the range are the squared branch Schmidt amplitudes even without commutation. A monotone substitution into \(Q(a)\) gives the asserted bound for every Bob encoding. Sierant's Theorem 2 covers ranks up to six, so it applies to the branch with at most two residual Alice qubits. Homogeneity gives the unnormalized version. [Sierant, Theorem 2](https://arxiv.org/html/2609.13106v2) |
| 47 | **VALID.** In a branch proportional to \(\nu\), the bound on the eighth root of purity is \(w_z Q(\nu)^{1/8}\). The product array \(w\otimes\nu\) has cube sum \(Q(w)Q(\nu)\) and, by the union hypothesis and zero padding, its sorted entries are the CB amplitudes. The commutation example works because the compressed densities are blocks of \(\rho_A\). |
| 49–54 | **VALID.** The two-entry cube sum has mixed monomial \(14(A^{1/8}B^{1/8})^4\). Direct Pauli enumeration gives \(T=1091996928\) and \(N=204^4\). Every comparison has \(T>A+B\), so the sign of the squared difference is decisive. I obtained 14 strict exclusions and 21 strictly inconclusive ceilings, with no ties. For the displayed partition \(A=298861776\), \(B=6336720\) and the squared slack is \(247866307527573504\). |
| 56 | **VALID.** The branch ceiling divided by \(N\) is strictly below \((37/40)^8\). Under an Alice operator-norm perturbation \(\epsilon\), the difference of the two unit states is at most \(\epsilon\) for the same arbitrary Bob isometry. Thus the eighth-root bound is below \(37/40+1/80=15/16\), and the eighth power is below \(473957/751689\). The same argument with the exact root margin supplies a positive radius for every strict split. |
| 58 | **VALID.** The high bit separates the two groups of occupied labels. The perturbation has eigenvalues \(z,1,\ldots,1\) and norm difference \(2u/\sqrt{1+u^2}<1/80\). Every perturbed column has full support and a unique peak. A Pauli eigenvector with a unique peak forces zero shift, and full support then forces a scalar Pauli. Since the leading Schmidt eigenvalue is simple, a Pauli commuting with \(\rho_A\) would have to stabilize that column up to phase. |
| 60 | **VALID WITH FIXES.** The 21 failures pertain to the specified four-versus-four ceilings. They alone cannot rule out a different readout, and the relaxation also uses \(C\le\sqrt{AB}\) for the mixed branch term. To substantiate the more general obstruction for Alice-only branch bounds, take a one-qubit \(\rho_A\) with Bloch vector \((1,1,1)/\sqrt6\) and purify it on Bob. A one-bit readout whose outcome imbalance squared is \(t\) has branch-optimum ceiling \(1-t(1-t)\). Each nontrivial Alice Pauli has \(t=1/6\), giving \(31/36\), while the Schmidt-CB target uses \(t=\Vert \boldsymbol r\Vert ^2=1/2\) and is \(3/4\). |
| 64 | **VALID.** The two-sided Round 5 iteration uses the same first-side family with the actual opposite encoding fixed. The code checks closure in 38 of 64 fixtures, restricts the exhaustive two-qubit fidelity comparison to the threshold cases, and evaluates the rank-eight CB baseline on the logical three-qubit register. The script asserts the polar envelope below one and the earlier referee verifies the sharper \(901/1000\). [Round 5 verifier](../scripts/round5_exact.py) · [Round 5 review](REVIEW_of_CODEX_ROUND5.md) |
| 65–66 | **VALID WITH FIXES.** See the novelty note below. The literature search has limited coverage, and the one-sided result and rearrangement need the earlier local attribution. |
| 67 | **VALID WITH FIXES.** Both verifiers replayed successfully. The fixture and enumeration descriptions match the code. The prefix enumeration tests injective labels and pinned fourth-root phase tables after the stabilizer reduction, on three-bit output labels for lengths 5–8. It supplies finite checks of the proof steps. The Astra initialization failure is reported by the original author. No Lean verification was used in this review. [Round 6 verifier](../scripts/round6_exact.py) |

## Exact replay and independent check

I ran `scripts/round6_exact.py` and `scripts/round5_exact.py` with `nice -n 10 python3` and bytecode writes disabled. Both exited zero. macOS returned `nice: setpriority: Operation not permitted`. The processes ran at inherited niceness 15, confirmed by measuring the interpreter with and without the prefix. Round 6 reproduced the 14/35 split count, the two readout fixtures, the dense \(4|4\) fixture and the prefix counts of 1,344 affine injections and 128, 256, 512, 512 phase tables.

The independent implementation below uses direct signed Pauli correlations with exact Gaussian integers and rational arithmetic. It imports no project code and uses neither an affine-cube enumerator nor a Walsh transform. For checking the rank-eight rearrangement, XOR translation can move the entry 8 to label zero while preserving the fourth Pauli moment. The \(7!\) remaining permutations therefore cover all cases up to translation. Exactly 168 hit the sorted value with 8 fixed. The joint-readout fixture uses independent \(2\times2\) unitary rotations inside each party's recorded sector. Its normalized purity is \(8003340821504819801/18424753904380078125\), below the label ceiling \(469253/751689\), which is below CB. The rank-five \(3|4\) Clifford fixture attains CB. Changing an affine label or making the quadratic phase coefficient odd gives a strict gap with zero Eq. (2) lower bound, verifying that higher-image cubes matter. A nonstabilizer column gives a strict positive Eq. (2) lower bound. The coherent fixture verifies exactly that every nonidentity Pauli expectation of the leading Alice column has modulus strictly below one and gives a physical purity below \((15/16)^8\) for a different Bob frame.

```python
from fractions import Fraction as F
from functools import cache
from itertools import combinations, permutations

@cache
def signs(d):
    return [[1 - 2 * ((b & x).bit_count() % 2) for x in range(d)]
            for b in range(d)]

def profile(v):
    d = len(v)
    result = []
    for a in range(d):
        pairs = [(r*t+s*u, r*u-s*t)
                 for x, (r, s) in enumerate(v) for t, u in [v[x ^ a]]]
        for row in signs(d):
            re = sum(k*r for k, (r, _) in zip(row, pairs))
            im = sum(k*i for k, (_, i) in zip(row, pairs))
            result.append(re*re + im*im)
    return result

def purity(v):
    return F(sum(p*p for p in profile(v)), len(v))

def logical(weights):
    return purity([(w, 0) for w in weights])

u = tuple(range(8, 0, -1))
target, norm = logical(u), sum(w*w for w in u)**4
scores = [logical((8,) + tail) for tail in permutations(u[1:])]
assert max(scores) == target == 1091996928
print("7! permutations with 8 at zero, equalities:", scores.count(target))

passed = 0
for tail in combinations(u[1:], 3):
    group = (8,) + tail
    a = logical(group)
    b = logical(tuple(w for w in u if w not in group))
    slack = (target-a-b)**2 - 196*a*b
    assert target > a+b and slack
    passed += slack > 0
    if group == (8, 7, 6, 1):
        print("A, B, squared slack:", a, b, slack)
        margin = norm * F(37, 40)**8 - a - b
        assert margin > 0 and margin**2 > 196*a*b
assert passed == 14 and F(15, 16)**8 < target/norm == F(473957, 751689)
print("strict splits:", passed, "CB:", target/norm)

# Joint label (a,b) is distinct. Alice exposes one bit, Bob two.
joint = [(0, 0)] * 64
label_order = (0, 3, 5, 6, 7, 1, 2, 4)
powers_i = [(1, 0), (0, 1), (-1, 0), (0, -1)]
for w, z in zip(u, label_order):
    a, b = divmod(z, 4)
    for j in (0, 1):
        for k in (0, 1):
            x = 4*a + (b ^ (3*j))
            y = 2*b + (a ^ k)
            factor = w*(4 if j else 3)*(12 if k else 5)
            re, im = powers_i[(j+(1+2*(b % 2))*k) % 4]
            joint[8*x+y] = (factor*re, factor*im)
label_ceiling = logical(tuple(u[label_order.index(i)] for i in range(8)))
joint_p = purity(joint)/(65**8)
assert joint_p < label_ceiling < target
print("joint actual, label ceiling, CB:", joint_p/norm, label_ceiling/norm, target/norm)

# Physical 3|4 cut, rank five. Three independent changes to an equality case.
weights = (9, 6, 5, 3, 1)
cb = logical(weights + (0, 0, 0))
for case in ("Clifford", "affine defect", "phase defect", "nonstabilizer"):
    state = [(0, 0)] * 128
    columns = []
    for x, w in enumerate(weights):
        j, k, l = [(x >> bit) & 1 for bit in range(3)]
        site = 9 ^ (3*j) ^ (5*k) ^ (8*l)
        phase = j + 3*k + 2*l + 2*j*k
        if x == 3:
            site ^= 4*(case == "affine defect")
            phase += case == "phase defect"
        re, im = powers_i[phase % 4]
        v = [(0, 0)] * 16
        v[site] = (5*re, 5*im)
        if x == 0 and case == "nonstabilizer":
            v[site], v[site ^ 2] = (3, 0), (0, 4)
        state[16*x:16*(x+1)] = [(w*a, w*b) for a, b in v]
        columns.append(profile(v))
    actual = purity(state)/5**8
    scale = 16*5**8
    loss = sum(w**8*(1-F(sum(t*t for t in p), scale))
               for w, p in zip(weights, columns))
    loss += 14*sum(weights[i]**4*weights[j]**4
                   *(1-F(sum(x*y for x, y in zip(columns[i], columns[j])), scale))
                   for i, j in combinations(range(len(weights)), 2))
    assert cb-actual >= loss and (actual == cb) == (case == "Clifford")
    print(case, "CB minus actual:", cb-actual, "lower bound:", loss)

# Test the explicit coherent Alice frame with a different complex Bob frame.
den = 16*40001
sites = (0, 1, 2, 8, 9, 12, 13, 3)
dense = [(0, 0)] * 256
lead = []
for i, (w, site) in enumerate(zip(u, sites)):
    for x in range(16):
        re, im = den*(x == site)-2, 400
        y = (3*i) % 8
        dense[16*x+y] = (5*w*re, 5*w*im)
        dense[16*x+y+8] = (-12*w*im, 12*w*re)
        if i == 0:
            lead.append((re, im))
assert sum(r*r+i*i for r, i in lead) == den**2
assert all(p < den**4 for p in profile(lead)[1:])
coherent = purity(dense)/((13*den)**8*norm)
assert coherent < F(15,16)**8
print("coherent physical purity:", coherent)
```

## Novelty note

- **Earlier local work.** Round 3 §4 already gives the Pauli–cube identity, mixed bound and \(P^{1/8}\le\|\cdot\|_2\). Round 3 §6 gives the one-sided all-rank result, including higher-dimensional check eigenspaces and exactly the same direction-sorting proof. Its referee explicitly validated those lines. The joint-readout step is a direct extension of that argument after grouping the decoded bits. Round 5 Eq. (2) supplies the two-sector identity and mixed-term bound. The new uses in this folder are the all-pairs loss, the occupied-prefix rigidity proof and the particular strict rank-eight partition and neighborhood certificates. [Round 3](CODEX_ROUND3.md#6-arbitrary-spectra-under-two-conditions-on-the-local-frames) · [Round 3 review](REVIEW_of_CODEX_ROUND3.md) · [Round 5](CODEX_ROUND5.md)
- **arXiv.** Sierant's Theorems 1 and 2 prove dyadic-staircase and rank-at-most-six optimality over both frames. Liu–Cui prove local minimality at the ordered Schmidt reference. Quantum Gowers norms, binary compression for additive representation functions, and quadratic phase descriptions of Clifford operators all predate this round. At dyadic rank the rigidity can also be reduced to the stabilizer Choi-state case by flattening the positive weights, since every cube separately saturates. The occupied non-dyadic prefix is the distinct extension I did not find in the checked papers. The older conditional fidelity threshold and dyadic overlap results are consistent with the round's attribution. [Sierant](https://arxiv.org/html/2609.13106v2) · [Liu–Cui](https://arxiv.org/html/2609.01993v2) · [Quantum Gowers norms](https://arxiv.org/html/2408.06289v2) · [Huczynska–Rakhmonov–Yip §4.4](https://arxiv.org/html/2609.07855v1#S4.SS4) · [Dehaene–De Moor](https://arxiv.org/abs/quant-ph/0304125) · [Grewal et al. §6](https://arxiv.org/html/2304.13915#S6) · [Haug et al.](https://arxiv.org/abs/2305.19152) · [Sierant on fidelity](https://arxiv.org/abs/2608.28563) · [Viscardi–Leone–Hamma](https://arxiv.org/abs/2609.04119)
- **Zenodo and GitHub.** DataCite confirms that Xiao's Zenodo record 24432657 is the v3.1 deposit in the 24410528 series. The GitHub project advertises a revised rank-seven proof and reproduction package. The independently posted Physics-Workbench manuscript proves a two-exception result on equal registers and requires the full amplitude list to have at most two exceptions, so it does not cover the eight distinct amplitudes here. I found no match for the numerical partition exclusions or their coherent neighborhoods in this brief search. Separate local work already covers the unrestricted minimal \(3|3\) cut according to STATUS.md. Priority beyond the checked sources remains unverified. [Zenodo DOI metadata](https://api.datacite.org/dois/10.5281/zenodo.24432657) · [Xiao's GitHub repository](https://github.com/heming-xiao/rank-seven-stabilizer-entropy) · [Pinned Physics-Workbench manuscript](https://raw.githubusercontent.com/shunyaekam/Physics-Workbench/f1ec9297efbae47119b3b391d5943404ac773712/papers/schmidt-rank-seven.tex) · [Local status](../PUBLIC_NOTE.md#open-problems)
