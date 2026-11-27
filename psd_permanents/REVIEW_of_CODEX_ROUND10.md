# Independent referee report on CODEX_ROUND10

**Verdict.** The all-latitude pentagon bound and the rank-one two-moment criterion are **VALID**. I found no fatal step in either argument. The order-five complex Chollet input has the stated scope and I reconstructed the needed part of its proof below. The reported examples are valid. The manuscript needs minor fixes in its description of the pentagon precedent, occupation decomposition, and replay. The unrestricted five-quadratic-packet problem and its positive-definite equality clause remain open in the sources checked.

## Claim-by-claim audit

| Round 10 lines | Verdict | Referee check |
| --- | --- | --- |
| 1–9 | **VALID** | The fine permanent is the Fischer norm squared of the product of all ten forms. The Gram of the five quadratic products is the $5\times5$ block-permanent matrix. This agrees with `STATEMENT.md` §1 and `PROOF.md` lines 13–15 and 40–44. Each permanent acquires the same factor under rescaling any atom, and a zero atom makes both vanish. Round 8 uses separators. Round 9's common-component proof assumes nonnegative residual entries and its signed counterexample defeats coefficientwise comparison. |
| 11–17 | **VALID** | On $z_i=x_i\otimes y_i$, the flip term is $\langle x_i,y_j\rangle\langle y_i,x_j\rangle$, the second quadratic matching. Compressing and applying $K\preceq S\otimes T$ to linear combinations of the $z_i$ gives the claimed Gram order. The unit symmetrization of $e_1\otimes\cdots\otimes e_5$ has expectation exactly $\operatorname{per}A$ on $A^{\otimes5}$. Expanding $(A+D)^{\otimes5}$ gives positive tensor terms even if $A,D$ do not commute. Permutation Cauchy–Schwarz contributes one self-Chollet factor per layer, and bounding only the $Y_T$ factor gives (1). |
| 19–24 | **VALID** | Exchange $z,w$, divide each marked form by $\sqrt u\,\zeta^i$, and send $i\mapsto-i$. The scaling reduces $u>1$ to $1/u$ and the repeated $w$ case to the repeated $z$ case. The odd-order root product gives $z^5+u^{5/2}w^5$. In the mixed two-dimensional tensor block, congruence by $\operatorname{diag}(d,2h)^{-1/2}$ gives a rank-one form with eigenvalue $1/d+1/(2h)$. Both metrics give that eigenvalue 1 and satisfy $hd\ge2$. The flip compresses to zero on $U\otimes U^\perp$. One may pad the atom space with a direction at a collinear endpoint. |
| 25–29 | **VALID WITH FIXES** | Independent cyclotomic multiplication gives the five stated monomials. Their factorial weights give precisely $B(v)$, including the $240v^5$ term. The nontrivial permutations of the cycle are its five single-edge swaps, five two-edge matchings and two oriented full cycles. The ratio at $v=1$ is $5480/240^2=137/1440$. Specify that Zeng–Liu–Ratnavelu prove sharpness for **real** rank-at-most-two correlation matrices. At $v=1$, rephase $x_i/\sqrt 2$ by $e^{-\pi\mathrm i i/5}$ to obtain a real Gram with entries $\cos(\pi(j-i)/5)$. This explains the overlap and its scope. |
| 31–48 | **VALID WITH FIXES** | Define $q$ as the homogeneous degree in $U$, obtained by splitting each partner into its $U$ and $U^\perp$ components. A term of that degree uses $q$ in-plane components. After fixing an outside monomial, multiplying the normalized binary basis gives diagonal entries $(5+j)!/j!+u^5(5+q-j)!/(q-j)!$. The two images indexed by $j=0,5$ at $q=5$ share $z^5w^5$, giving the stated cross entry. All other columns are orthogonal. The tilt metric weights are $2^jd^{q-j}$. The cell bound subtracts $120b^2$ only in the two coupled rows, and $u^{5/2}\le b^2$ on $0\le u\le b\le1$. The coefficients of $B$ are nonnegative in $v$, so its upper endpoint controls the cell. The displayed minima make every shifted matrix positive definite. Both closed halves cover $u=1/2$. In fact the same minima prove $F\ge(71/50)C$, since each exceeds $(71/50)^2$. |
| 50 | **VALID** | A four-vector simplex sub-Gram is $5I_4-\mathbf1\mathbf1^*$, with smallest eigenvalue 1. After deletion the four marked forms still span the plane and the four partner projections span its four-dimensional complement. Across distinct atoms, the marked, partner and mixed Gram entries have the forms $4+\zeta^r$, $-15+\zeta^r$, and $2+\zeta^r$, respectively, so all are nonzero. The mixed Gram has rank two because both projected lists span the plane. My exact calculation reproduced $F=254312702241600$ and $C=5196682607480$. |
| 52–64 | **VALID** | For rank-one projection, $U\ominus a$ is orthogonal to $V$, and $V\ominus b$ is orthogonal to $U$. Their orthogonal degrees distinguish the ordered occupation pairs, even when $t=1$. Selecting and matching $k$ exchanges in each direction gives $p!q!\binom pk\binom qk$ terms of weight $t^k$. This gives the expectation at line 62. The projected flip is bounded by $I\otimes P_U$. The compression of $P_U$ to $V$ is $tbb^*$, so ordinary Chollet on $X\circ Y_T$ gives the stated tilted upper bound. For rank zero the original Gram splits into the two layers and the quadratic Gram is $X\circ Y$. |
| 66–70 | **VALID** | Vandermonde and the binomial factorial moments give the stated averaging of $\binom{p+J}{J}$. Degenerate binomial laws at $t=1$ test each positive $j$, and the $j=0$ test is an identity. The two moment assumptions imply the three intermediate inequalities by taking expectations of the displayed affine bounds. My independent vertex enumeration gives exact minima $1,2,469/113,972/113,1930/113,32$ for $j=0,\ldots,5$. The supporting line between occupations 2 and 3 has slope 35 and reaches 32 at mean $81/35$. The form $a^2c^2(\alpha a+\beta c)$ realizes any mixture of 2 and 3 by choosing squared coefficient moduli in the desired ratio. Taking all partners along $a$ tests the fifth comparison at $t=1$. This proves sharpness for the comparison stated in line 70. |
| 72–76 | **VALID** | The four coordinate polynomials span the cubics, so evaluation at any four distinct points is invertible. The two layer spaces are independent because their only nonzero principal cosine is $1/2$. Exact Ryser evaluation confirmed the dense example and the reported $F/C=75512175461669352073090214227776680/7748678374085001909341493078072203$. I computed $m_k$ independently as the coefficients of $\operatorname{per}(X+sD)/\operatorname{per}X$, with $D$ the first-coordinate Gram. Each $m_k$ for $k>0$ lies strictly between 0 and 1. Thus both ordinary upper bounds exceed $F$. The stated square is that of the self-Chollet factor $\sqrt{B_X(I)}/\operatorname{per}X$. Comparing positive quantities after squaring confirms the refined bound gives $F>3C$. |
| 78 | **VALID** | With the shared unit sum direction, the two layer spaces intersect in one line and the full rank is nine. The cross-layer Gram is $\mathbf1\mathbf1^*/5$, so $G=I+\mathbf1\mathbf1^*/25$. Writing $a_k=k!\binom5k$, each fine term is $a_k^2/25^k$, versus $a_k/25^k$ for the coarse term. The term at $k=1$ is already strictly larger. The tilt exceeds the fine value because $m_0=m_1=1$ and $0<m_k<1$ for $k\ge2$. This is a counterexample to sufficiency of the two orientations of the refined bound at rank nine. The proposed rank-5–8 test is a research question. |
| 80–83 | **VALID** | Round 1 lines 105–113 already establish block-diagonal increment sufficiency and the rank-eight ceiling. Round 2 §3 gives the degree-eight coefficient and the conditional equality reduction. Round 8 repeats it. Round 9 §2 adds the simultaneous coefficients, the necessity argument via a cross-packet transposition, and the no-rank-drop criterion for every packet deletion. Packet size one has identically zero gap. The lower end of the window uses the local Round 4 theorem with the four-packet theorem as input. Exact replay of the Round 6 test at $R=1$ gave four positive leading minors on each of five deletions of each old example. Round 9 interpolation reproduced the six gap coefficients in the stated order. |
| 84–89 | **VALID WITH FIXES** | I could reproduce the search conclusions with the limits below. The 11 evaluations of the degree-at-most-ten polynomial are sufficient. The checker's 48 rank-one probes are signed **real** inputs, and the 24 other probes are real as stated. Neither sample validates an unrestricted claim. The in-session challenge is a reported provenance item. For referee replay use `nice -n 10` and keep assertions enabled. The sandbox denied the priority change, so the Python processes ran at inherited niceness. |

## Order-five input

Li–Zhao–Luo v1 Theorem 1.1 includes complex Hermitian PSD matrices of order five, including singular matrices. Lavi v1 Theorems 2.1 and 4.1 give a separate route with exact computer certificates. I checked the Lavi theorem statements and implication, and reconstructed the needed Li–Zhao–Luo scalar border induction. If the border atom is nonzero, normalize it to a unit $e$ and write the other atoms as $u_i+\lambda_i e$ with $u_i\perp e$. Replace them by $u_i+\sqrt{s}\lambda_i e$ and call the unbordered Gram $R_s$. Occupation of $e$ gives $\operatorname{per}R_s=\sum_k\alpha_k s^k$ with $\alpha_k\ge0$. Multiplication by $e$ gives the original bordered permanent $\sum_k(k+1)\alpha_k$. For the self-conjugate Gram, split each atom tensored with its conjugate into its orthogonal sectors with zero, one, and two $e$ factors. The squared norm of the unbordered product is $\sum_{r,l}\gamma_{rl}s^{r+2l}$ with nonnegative coefficients. Appending $e\otimes\bar e$ gives the bordered value $\sum_{r,l}(l+1)\gamma_{rl}$ at $s=1$. At $s=\sqrt 2$, $s^k\le k+1$ for $k\le4$ and $s^{r+2l}\ge l+1$. Thus the unbordered order-$(n-1)$ self-Chollet inequality at $R_s$ is between the required lower and upper comparisons. The scalar base case is equality, and a zero border atom gives both sides zero. Cauchy–Schwarz then yields the two-matrix form. This verifies the dependency used here. [Li–Zhao–Luo v1, Proposition 4.1, Theorem 4.3 and Lemma 5.1](https://www.preprints.org/manuscript/202608.2196/v1) · [Lavi v1](https://hexagonmath.org/pdf/2611.00429v1)

## Replay and independent checks

I ran `nice -n 10 python3 -B SCRIPT` for `codex_round10_check.py`, `codex_round9_check.py`, `codex_round8_border.py`, `codex_round8_mixed.py`, `codex_round8_separators.py` and `codex_round6_pencil.py`. All exited zero with assertions enabled. The priority adjustment failed with `nice: setpriority: Operation not permitted`. An independent invocation measured inherited niceness 15. Round 10 reproduced both rational minima, the rank-six and rank-eight values, the rank-nine bound checks, and the count of 29 passing the moment test in either orientation out of 48 signed probes.

The following independent exact check uses a 256-cell dyadic grid, derives the self norm by multiplying in the fifth-root ring, and checks the coupled block by a determinant. No project code is imported. It checked 5,376 positive diagonal bounds and 256 positive coupled determinant bounds. The smallest normalized diagonal bound was $6597159285272001/4294967296000000$ at $(i,q,j)=(127,1,0)$. The smallest determinant bound was $11202579341838691165025359/4294967296000000000000$ at $i=128$. For the coupled block the rational calculation bounds the product of its diagonals from below and its off-diagonal square from above after congruence by the inverse square root of the tilt metric.

```python
from collections import defaultdict
from fractions import Fraction as Q
from math import factorial, isqrt, prod

terms = {(0, 0, 0, 0): 1}
for i in range(5):
    next_terms = defaultdict(int)
    for (a, b, c, r), coefficient in terms.items():
        next_terms[a + 1, b, c, r] += coefficient
        next_terms[a, b + 1, c, (r + i) % 5] += coefficient
        next_terms[a, b, c + 1, (r - i) % 5] += coefficient
    terms = next_terms

features = {}
for a, b, c in {key[:3] for key in terms}:
    counts = [terms.get((a, b, c, r), 0) for r in range(5)]
    assert len(set(counts[1:])) == 1
    features[a, b, c] = counts[0] - counts[1]

def norm(v):
    return sum(n**2 * prod(map(factorial, (a, b, c))) * (1 + v*v)**a * v**(b+c)
               for (a, b, c), n in features.items())

diagonals, determinants = [], []
for i in range(256):
    left, right = Q(i, 256), Q(i + 1, 256)
    h, d = (2, Q(4, 3)) if i < 128 else (1, Q(2))
    scale = 10**6
    scaled = 2 * norm(h * right) * scale**2
    cap = Q(isqrt(scaled.numerator // scaled.denominator) + 1, scale)
    for q in range(6):
        diagonal = []
        for j in range(q + 1):
            k = q - j
            entry = Q(factorial(j + 5), factorial(j))
            entry += left**5 * Q(factorial(k + 5), factorial(k))
            diagonal.append(entry / (2**j * d**k) - cap)
        diagonals.extend((value, i, q, j) for j, value in enumerate(diagonal))
        if q == 5:
            bound = diagonal[0] * diagonal[-1] - 120**2 * right**5 / (2*d)**5
            determinants.append((bound, i))
assert min(diagonals)[0] > 0 and min(determinants)[0] > 0
print(len(diagonals), len(determinants), min(diagonals), min(determinants))
```

I also used Ryser's inclusion–exclusion for both example permanents, with a separate polynomial row expansion for the rank-eight factorial moments. For the rank-six example I used primitive fifth roots modulo nine primes and Chinese remaindering. Galois automorphisms relabel the packets and hence both permanents are rational algebraic integers. The combined modulus $512458962885351242071$ exceeds the bounds $10!\,330^5$ and $5!\,339^5$ from the Gram diagonals. For the two-moment test I enumerated all 18 vertices of the probability simplex cut by the two moment constraints. Each vertex has at most three occupied coordinates, so all possible vertices follow by solving the mass equation and the appropriate subset of active moment equations.

## Novelty

- **Pentagon.** Zeng–Liu–Ratnavelu already identify the equatorial configuration and (137/1440) in their real rank-two self-Chollet theorem. `PROOF.md` already bounds the full rank-at-most-two atom case by a larger constant. The potentially new statement concerns the entire complex latitude family with arbitrary partners, including partners outside the marked plane. The rank-six example establishes applicability beyond full atom rank two. The example illustrates the structural hypotheses and deletion property. [Zeng–Liu–Ratnavelu, Theorem 1](https://www.preprints.org/manuscript/202608.1346)
- **Rank-one coupling.** Li–Zhao–Luo already use occupation profiles and the permutation Cauchy–Schwarz transfer. Round 9 already supplies a common-component comparison under its residual sign constraint. The possible new contribution is the two-moment sufficiency criterion for arbitrary complex residual phases and the sharp uniform mean threshold for that comparison. [Li–Zhao–Luo v1](https://www.preprints.org/manuscript/202608.2196/v1)
- **Search scope.** I checked the arXiv theorem and five-quadratic-packet discussion, the author's GitHub companion, and indexed arXiv, GitHub and Zenodo queries combining “Marcus block permanent”, “pentagon”, “quintic”, “rank-one coupling” and “Chollet”. I retrieved the two Zenodo manuscripts via their record APIs. Panorias treats a four-cycle and Yi–Gill–Bu prove the three-packet quadratic case, crediting Lavi for rank compression. Tubbenhauer v1 covers four quadratic packets and discusses a negative individual marked closure in the five-quadratic case. The negative closure is compatible with the Marcus inequality. The bounded search yielded no matching all-latitude arbitrary-partner bound or two-moment coupling criterion. Priority remains unverified. [Tubbenhauer v1](https://arxiv.org/html/2611.22058v1) · [GitHub companion](https://github.com/dtubbenhauer/permanents) · [Panorias](https://doi.org/10.5281/zenodo.24270946) · [Yi–Gill–Bu](https://doi.org/10.5281/zenodo.24520498)
