PARTIAL RESULT
Marcus (5,2) holds at any rank when four packet quadratics are diagonal in one orthonormal basis and the fifth is arbitrary. Sharp completion ratios give explicit neighborhoods of a four-edge path and a complex rank-eight core.
The unrestricted five-pair inequality and its positive-definite equality clause remain open. An exact example rules out monotonicity of the ratio under arbitrary insertion.

## Problem and literature check · 26 November 2026

For a complex positive semidefinite Gram matrix \(A\) of ten atoms paired into five packets, put \(P_{ij}=\operatorname{per} A_{ij}\) for its two-by-two blocks. Marcus asks whether \(\operatorname{per}A\ge\operatorname{per}P\), with equality for positive definite \(A\) exactly when the off-diagonal blocks vanish. Rounds 4–5 used spectral and angle covers. This round compares polynomial coefficients and optimizes over every fifth packet for a fixed four-packet core.

I first checked the original DOI, Zhang's survey, Tubbenhauer v1 and Lavi's Conjecture 9 page. The DOI did not return the original text. Tubbenhauer proves four packets of size two and five packets of size at least three. Lavi's forest criterion concerns the graph of nonzero atom Gram blocks. On this date, searches for “Marcus block permanent conjecture five quadratic packets”, “block permanent diagonal packets monomial disjoint coordinate support” and “quadratic packet insertion permanent minors completion ratio”, including indexed searches across arXiv, Zenodo, GitHub/openai/math, Preprints.org, OpenReview, Hexagon, ResearchGate and Scholar, found no general resolution or matching statement of the sharp completion ratios below. Coverage is incomplete. The Gaussian realization, occupation factorials and matrix positivity tests are classical. Round 3 already used multiplication matrices for two free packets in dimension four. No priority claim is made. [Original DOI](https://doi.org/10.1080/00029890.1965.11970575), [Zhang §7](https://arxiv.org/abs/1608.02844), [Tubbenhauer v1](https://arxiv.org/html/2611.22058v1), [author's theorem summary](https://www.dtubbenhauer.com/blockpermanents.html), [Lavi's results](https://yair-lavi.com/mincs-list/conjecture-9/index.html).

## 1. Which coefficients can cancel?

Use complex Gaussian polynomial norms, with orthogonal monomials and \(\|z^\alpha\|^2=\alpha!\) (multi-index factorial). In degree \(k\), write each packet \(q_i=\sum_{|b|=k}a_{ib}z^b\) as the product of its atom forms. Replace \(z^b\) with an independent formal coordinate \(Y_b\) of squared norm \(b!\), obtaining a linear form \(\ell_i\). Single-packet inner products agree. Matching each unbarred Gaussian factor to a barred factor identifies the squared norms of \(\prod q_i\) and \(\prod\ell_i\) with the fine and coarse permanents, respectively.

Write \(\prod\ell_i=\sum_n h_nY^n\), \(a(n)=\sum_b n_b b\), and \(d(n)=\prod_b n_b!(b!)^{n_b}\). The exact gap is
\[
 \sum_a a!\left|\sum_{a(n)=a}h_n\right|^2-\sum_n d(n)|h_n|^2. \tag{1}
\]
The ratio \(a(n)!/d(n)\) is a positive integer. Label the \(a_j\) objects of each color \(j\), then partition them into unordered groups, with \(n_b\) groups of color content \(b\). Permutations within color slots in each group and permutations of groups of equal content give exactly the denominator. For \(k\ge2\), if two groups contain color \(j\), interchanging their selected \(j\)-objects gives a second partition. Each group retains at least one of its original objects.

**Theorem.** If in some orthonormal coordinate system the map \(n\mapsto a(n)\) is one-to-one on \(h_n\ne0\), Marcus holds for these packets, for all \(m,k\). For \(k\ge2\) and nonzero packets it is strict if an off-diagonal atom block is nonzero.

Indeed (1) becomes a sum of \((a(n)!-d(n))|h_n|^2\). A nonzero cross inner product means two packets depend on a common coordinate \(z_j\). An atom depending on \(z_j\) makes its nonzero packet depend on it, by additivity of polynomial degree in \(z_j\). Give formal variable \(Y_b\) weight one if \(b_j>0\), zero otherwise. The highest-weight part of the formal product is the product of its nonzero highest-weight parts. Thus a surviving \(h_n\) uses \(j\) in at least two groups and contributes strictly. Orthogonal packet blocks factor directly and give equality. A zero packet gives equality separately.

**One arbitrary packet.** Suppose all other packets belong to the span of degree-\(k\) coordinate monomials whose physical coordinate supports are pairwise disjoint. Then the theorem applies for every last packet, even an arbitrary homogeneous polynomial. For two choices producing the same physical exponent, their marked exponents \(b,b'\) satisfy \(b-b'=\sum_j t_j u_j\), where the \(u_j\) are the disjoint dictionary exponents and the \(t_j\) are integer differences of counts. If \(b=b'\), independence fixes all counts. Otherwise the positive part of the right side has total degree \(k\sum_{t_j>0}t_j\), at most \(k\). The negative part has the same degree. Thus \(b,b'\) must themselves equal the two entire dictionary exponents exchanged. The full formal occupations then agree. Taking the dictionary \(z_j^2\) proves the stated simultaneous-diagonal case in every dimension.

## 2. Exact optimization over the last packet

Fix four nonzero quadratic packets on the span \(V\) of their eight atoms. Write \(H=\prod_{i=1}^4q_i\), \(J=\prod_{i=1}^4\ell_i\), \(F_4=\|H\|^2\), \(C_4=\|J\|^2\). On the at most 36 raw quadratic monomials \(m_a=z_i z_j\) in \(V\), form Hermitian matrices
\[
 K_{ab}=\langle Hm_a,Hm_b\rangle,\qquad L_{ab}=\langle JY_a,JY_b\rangle .
\]
The inner product is conjugate-linear in its first argument. If \(R\le F_4/C_4\), positivity of \(K-RL\) suffices for **every fifth packet in any larger dimension**.

Split the marked quadratic by its degree 0, 1 or 2 in \(V^\perp\). These components stay orthogonal after multiplication by \(H\), and their formal coordinates stay orthogonal after multiplication by \(J\). On the positive outside degrees the coarse squared norm is \(C_4\|q\|^2\), since those formal variables are independent of \(J\). The fine squared norm is at least \(F_4\|q\|^2\). Indeed, commuting derivatives past multiplications gives
\[
 M_H^*M_H=\sum_\alpha M_{\partial^\alpha H}M_{\partial^\alpha H}^*/\alpha! .
\]
The terms with \(|\alpha|=\deg H\) sum to \(\|H\|^2 I\) by the monomial norm formula. The degree-zero outside component is governed by the pencil. For a Gram packet its projection onto \(V\) still factors into two linear forms. Hence positivity on coefficient vectors of split quadratics is necessary and sufficient for the uniform ratio \(R\le F_4/C_4\) over Gram completions. Testing on the whole quadratic space is sufficient. If it passes at \(F_4/C_4\), this ratio is sharp in unrestricted ambient dimension, attained by an orthogonal nonzero fifth packet.

A cheaper four-by-four test uses permanent minors. Let \(G_{ij}=\langle q_i,q_j\rangle\), \(Q\) have columns \(q_i\) in orthonormal packet coordinates, and \(M_{ij}=\overline{\operatorname{per}G_{\hat i,\hat j}}\). For any \(q\), the coarse squared norm is
\[
 C_5=C_4\|q\|^2+(Q^*q)^*M(Q^*q).
\]
Commuting one linear annihilator through \(J\) differentiates it into four products with one factor removed. Their Gram is \(\bar M\), and the derivative coefficients are \(\langle q,q_i\rangle\). In particular \(\operatorname{tr}(MG)=4C_4\) by expansion along each row. With \(\delta=F_4-RC_4\ge0\), a sufficient test is
\[
                     \delta G-RGMG\succeq0. \tag{2}
\]
On the packet span substitute \(q=Qv\). On its orthogonal complement the correction is zero. Positive \(\delta\) and a positive definite test give strictness for every nonzero completion. The old factor-five test follows from the trace of the positive operator \(QMQ^*\).

For a nonorthogonal complex rank-eight core, `codex_round6_deletion.py` proves (2) strictly at \(R=5/4\) by four exact leading minors. The script defines its eight triangular Gaussian-integer rows by `core_from_seed(8)`. Its core ratio is \(494317629/141615178<7/2\). An explicit rank-eight completion has squared cosine maximum \(245/1102<(12/25)^2\), purity \(5392860239/305474400<33\), frame eigenvalue at least \(9710551/5091240>5/3\), and largest four-packet deletion ratio \(2228116256/531696703<5\).

**Sharp rank-eight core.** In those same rows replace each diagonal entry 3 by 6. Now (2) fails at \(R=1\), yet the exact minimum over all nonzero Gram completions in arbitrary dimension is
\[
                        R=\frac{100101276831}{57140650906}.
\]
The four packets span eight physical coordinates and have nonorthogonal packet planes. They cannot all be diagonal quadratics in one orthonormal basis. Each diagonal rank-two quadratic would use two axes, and eight-dimensional total span would require four disjoint pairs. The pencil verifier constructs the 36 columns \(Hm_a\) by complex integer polynomial multiplication, forms \(K\) using monomial factorials, and constructs \(L\) from the minor formula with the raw-monomial metric. At \(R=F_4/C_4\) all 36 leading minors of the integer-scaled pencil are positive. Hermitian fraction-free elimination checks every division. Independent subset-permanent evaluations check both quadratic forms on a complex fifth packet. This rank-eight completion has \(s=50821298674915/3180454031664<33\), \(\max c_i^2=68/1147\), a frame eigenvalue at least \(8222243459/4093248432>5/3\), and largest deletion ratio \(35749019702/7412466055<5\).

**Obstruction.** The arbitrary-core strengthening \(F_5/C_5\ge F_4/C_4\) fails even in two dimensions. Use \(x^2,x^2,x^2,x^2-y^2\) and insert \(y^2\). Both are genuine Gram configurations. The fine/coarse pairs are \((41760,480)\) and \((97920,1152)\). The ratio falls from 87 to 85. Both cases satisfy Marcus.

## 3. Sharp path family and neighborhoods

Let \(q_i=z_i^2+t z_{i+1}^2\), \(i=0,1,2,3\), with \(t\ge0\). Arbitrary phases on the second terms can be removed by rephasing successive coordinates and the packet scalars. These quadratics split over the complex numbers. Every nonzero fifth packet in any ambient dimension containing the five displayed axes has ratio at least
\[
 R(t)=\frac{16+304t^2+976t^4+304t^6+16t^8}{16+112t^2+208t^4+112t^6+16t^8}.
\]
One additional orthogonal atom direction suffices to attain the bound for every \(t\).

Multiply the first four factors as \(h(X)\), with \(X_i=z_i^2\). In the fine and coarse norms the weights of \(X^a\) are \((2a)!\) and \(2^{|a|}a!\), giving numerator \(F_4\) and denominator \(C_4\). Each mixed marked monomial \(z_i z_j\) has its own pair of odd exponents modulo two, hence cannot interfere with any other mixed monomial or the square sector. It is orthogonal in coarse space to the entire core. Its ratio is at least \(F_4/C_4\) by the multiplication bound. Outside-axis components obey §2. For the five remaining squares, form the Gram matrices of \(hX_i\) in the two metrics. The leading minors of \(C_4K-F_4L\) have the following exact coefficients.

| Minor order | Lowest and highest powers of \(t\) | Nonzero coefficients | Least nonzero coefficient |
|---:|---:|---:|---:|
| 1 | 0, 14 | 8 | 2048 |
| 2 | 0, 30 | 16 | 4194304 |
| 3 | 0, 46 | 24 | 8589934592 |
| 4 | 0, 62 | 32 | 17592186044416 |
| 5 | 2, 78 | 39 | 36028797018963968 |

The path verifier enumerates all 16 endpoint choices and computes each determinant over integer polynomials. Every nonzero coefficient is positive and has even power. Sylvester's criterion applies for every \(t>0\), and continuity gives semidefiniteness at zero. At \(t=9/25\) the sharp ratio is \(691010549221/326701304221>2\). A rank-seven example takes the four atom pairs \(5e_i\pm3e_{i+1}\) and last atoms \(5e_4+3e_1+e_5,\ 5e_4-3e_1+e_6\), in zero-based coordinates. The first eight span five dimensions and each last atom adds one. Its normalized purity is \(7232948/354025\), largest squared cosine \(64/289\), and \(e_1\) Rayleigh quotient \(88/35\). All five deletion ratios are at most \(477855968858/174567552047<5\). Its exact ratio is \(314083525592231/84084208854479\).

**Independent perturbations.** At \(t=9/25\) each of the four core quadratics may vary by up to \(1/128\) of its own Gaussian norm in arbitrary directions. For the sharp rank-eight core the corresponding radius is \(1/160\). The fifth packet remains arbitrary, and the inequality is strict for every nonzero marked Gram packet. Expand the product of four perturbed factors. Removing an original factor from the unperturbed product costs at most its reciprocal norm by the multiplication bound of §2. Inserting a quadratic into a product of resulting degree \(d\le10\) costs at most \(\sqrt{\binom d2}<7\) times its norm. This follows by orthogonally projecting onto symmetric tensors, with Gaussian degree normalization \(\sqrt{d!}\). Coarse linear insertion costs at most \(\sqrt5<9/4\). At relative radius \(\epsilon\), the perturbed fine norm is at least \(2-(1+7\epsilon)^4\) times its original value, and the coarse norm at most \((1+9\epsilon/4)^4\) times its original value. Both certificates check exactly that the first coefficient is positive and \(R[2-(1+7\epsilon)^4]^2>(1+9\epsilon/4)^8\). The perturbations may remove the shared coordinate structure.

## 4. Refutation checks and remaining gap

Of 96 exact Gaussian-integer proposals, 24 at each triangularly certified rank 5–8, ten passed simultaneous filters \(c_i<12/25\), \(s<30\) at rank five or \(s<33\) otherwise, and a diagonal Rayleigh quotient above the applicable round-five frame cap. The minimum among those ten was \(192299263633262/11627091177809>1\). Sixteen further complex four-diagonal-core inputs with arbitrary fifth packets matched the formal expansion and independent Gram permanents exactly. A signed test with \((x+y)^2,(x-y)^2\) and three orthogonal square spectators had total interference \(-512\) in (1) and both permanents equal to 512. Thus simply deleting cross terms from (1) fails in a general coordinate system.

The general rank-five through rank-eight search is still open after the inherited rank reduction. For any violation and each of its five four-packet cores, the pencil at \(R=1\) must be negative on the projected, split fifth quadratic. A next test is to constrain these five negative directions simultaneously. The 87-to-85 example explains why using every core's deletion ratio as a universal floor would overstate this reduction.

## 5. Corrections to round five

These corrections supersede the corresponding wording in the hashed manuscript. Its independent referee verdict was VALID WITH FIXES.

- The 87/120 exact-probe count used all five \(c_i<1/2\). The stricter \(c_i<12/25\) retains the same 87 inputs in that sample. Separately the descent had 2,100 proposals, 1,664 passing \(s<30,\ \max c_i<12/25\) and maximum frame diagonal \(>129/64\), and eight **accepted moves**. Each run accepted its first eligible proposal without a seed comparison. \(1351421679794/429669398823\) is the lowest ratio among passing proposals. The unfiltered tight seed \(52861717621486/17022804655861\) is smaller and fails the diagonal test.
- For inherited low ranks, see round 1 §1 and codex_rank3_certificate.py for the rank-at-most-three cell, round 3 §3 and codex_round3_spectrum.py for \(s\ge37\), and round 4 §§1–3 and its replay list (audit, transfer, subframe, spectrum, band, angles and the graph helper) for the rank-four remainder and marked angle. Rank-five tight gives \(L=2\), rank-six \(L=5/3\), and ranks 7–10 fall below \(3/2\). These inherited conclusions use Tubbenhauer's small-packet theorems as specified in round five.
- In the graph certificates, combine cut, disjoint-pair and local triple tests under the common contradiction hypothesis \(F\le C\le U\). For a cut, the cross sum removes exactly the internal permutations at the same upper corner. It must dominate \(z_eH_e\). Disjoint-pair products likewise cannot exceed \(U\). Both bounds may therefore cap the same exchange before the local triple tests. The conditional total-exchange bound alone uses \(F\le U\). Round required masses, floors and lower exchanges down, capacities and adverse roots up, so each greedy allocation or vertex tightening relaxes the continuous constraints. Summed row loss is divided by two since both endpoints count each edge. Boxes are closed and ties are included. Small-edge strictness is for \(T>0\). For \(T=0\), a nonzero physical exchange is handled separately by Lieb.
- For the low-purity rank-five band, the analytic row bound uses the actual \(d_i=1+c_i^2\) per packet, pairing traceless \(R_i-I/5\) with the frame perturbation. The driver first takes the uniform \(d_i=5/4\) upper bound, then refines integer angle capacities. Its total raw budget is \(s/2\).
- For positive definite input under the \(5/3\) frame cap and \(c_i>1/2\), subtract \(0<t<\lambda_{\min}(A)\) times the identity from the unit-diagonal Gram. The normalized residual has marked cosine \(c_i/(1-t)>1/2\) and is certified by round 4 §1. Its frame cap may change. Round 2 §3 supplies the positive \(t^8\sum_{i<j}\|A_{ij}\|_F^2\) term. Projection rank reduction for a strict violation (round 1 §2) can also change normalized angles and spectral bounds.
- Before summation by parts, the new spectral replay requires each proposed exponent vector to consist of integers, end in zero and be nonincreasing. All 110,878 proposals in the two successful covers passed. The accepted/excluded counts were 8,685/1,664 and 36,220/10,729. All 15 round-five manuscript, script and imported-helper digests verified. The previous referee replayed the larger graph runs. This round reran the affected spectral proof.

## Local replay

Use assertions and the indicated interpreter. All new scripts use the standard library. The audit, deletion, pencil and path certificates use exact integers or rationals throughout. Floats in the inherited spectral search only propose a tilt. Each proposal's admissibility and numerical inequality are checked exactly.

~~~sh
set -o pipefail
python3
for f in audit path deletion pencil spectral
do
    timeout 15m "$py" -Bu "codex_round6_$f.py" | tail -8 || exit 1
done
rg '  (CODEX_ROUND5\.md|codex_round5_\w+\.(py|cpp)|codex_rank3_certificate\.py|codex_round2_(grams|purity|spectral)\.py|codex_round4_(angles\.py|graph\.cpp))$' SHA256SUMS_codex.txt | shasum -a 256 -c - | tail -15
rg '  (CODEX_ROUND6\.md|codex_round6_\w+\.py)$' SHA256SUMS_codex.txt | shasum -a 256 -c - | tail -6
~~~

Round 6 has local exact checks. Independent manuscript review and Lean verification are outstanding.
