PARTIAL RESULT
Marcus (5,2) holds when the nonzero inner products between atoms in different packets form a bipartite graph. A separate certificate gives strict inequality on a rank-seven family for every real parameter, including fully dense examples.
The unrestricted five-pair inequality and its positive-definite equality clause remain open. A strict violation requires an odd cycle of cross-packet atom correlations and failure of all ten cut tests below.

## 1. Statement, method and literature

Let \(A\) be the complex Hermitian PSD Gram of ten vectors in five specified pairs, and \(P_{ij}=\operatorname{per}A_{ij}\) for each two-by-two block. Marcus asks if \(\operatorname{per}A\ge\operatorname{per}P\), with equality for positive definite \(A\) precisely when all off-diagonal blocks vanish. A zero atom makes both permanents zero. Scaling each nonzero atom to unit norm divides both sides by the same factor.

Rounds 5 and 6 used frame bounds and completion by a fifth packet. Here we change method to cutting the atoms into two sets and retaining nonnegative exchange terms. The graph in the theorem colors **individual atoms**, ignoring the five within-pair edges. Its five-vertex graph of nonzero physical blocks can be complete. Section 4 also gives a cut that works when all 45 off-diagonal atom entries are nonzero.

On 26 November 2026 I checked Zhang §7, Tubbenhauer v1 and the author's theorem page, Lavi's Conjecture 9 page, and the public companion repository. The 1965 DOI did not serve the full original article. Tubbenhauer covers up to four packets and five packets of sizes at least three. Lavi's forest condition uses the graph of physical blocks. Searches for “Marcus block permanent five quadratic packets”, “bipartite block graph orthogonal packet families”, “two orthonormal systems cross Gram subpermanents” and “one exchange cut Gram minors” included arXiv and indexed results for Zenodo, GitHub (including openai/math), Preprints.org, OpenReview, Hexagon, ResearchGate and Scholar. I found no full (5,2) resolution or matching statement of the atom-coloring theorem, the smaller-side criterion below or the all-parameter certificate. This was a bounded search. Local round 2 already used two orthonormal layers to refute a coefficientwise strengthening. Wick expansion, symmetric tensor flattenings, Lieb's inequality and squared subpermanents are established tools. [1965 DOI](https://doi.org/10.1080/00029890.1965.11970575) · [Zhang](https://arxiv.org/abs/1608.02844) · [Tubbenhauer v1](https://arxiv.org/html/2611.22058v1) · [author's theorem summary](https://dtubbenhauer.com/blockpermanents.html) · [companion](https://github.com/dtubbenhauer/permanents) · [Lavi](https://yair-lavi.com/mincs-list/conjecture-9/index.html) · [Lieb](https://doi.org/10.1512/iumj.1967.16.16008).

## 2. Orthogonal packet planes within each side of a cut

Allow arbitrary packet size \(k\ge2\). Identify each packet with the product \(q_i\) of its atom linear forms in the Gaussian polynomial norm \(\|z^\alpha\|^2=\alpha!\). Normalize each nonzero packet to norm one. Wick pairing identifies the normalized fine permanent \(F\) with \(\|\prod q_i\|^2\) and the normalized coarse permanent \(C\) with the permanent of \((\langle q_i,q_j\rangle)\). Both original permanents have been divided by the product of the original squared packet norms.

Suppose there are two classes of packets and distinct packet planes on the same side are orthogonal. Atoms within a packet may have arbitrary inner products. Let \(p\ge1\) be the smaller side size, \(D_{ij}=\langle q_i,q_j\rangle\) across the cut and \(T=\sum_{ij}|D_{ij}|^2\). Then
\[
 F\ge1+(2^k-1)T,\qquad C\le1+\frac{2^p-1}{p}T. \tag{1}
\]
Consequently quadratic packets with at most three packets on the smaller side satisfy Marcus for **any** number of packets on the other side. For cubics the smaller side may have up to five. With an empty side both normalized values are one.

For homogeneous \(H=\sum h_\gamma z^\gamma/\sqrt{\gamma!}\) of degree \(d\), define
\[
 B_r(H)_{\alpha\eta}=h_{\alpha+\eta}\sqrt{\frac{(\alpha+\eta)!}{\alpha!\eta!}},
 \quad |\alpha|=r,\quad|\eta|=d-r,\qquad E_r(H)=B_r(H)B_r(H)^* .
\]
The binomial formula gives \(\operatorname{tr}E_r(H)=\binom dr\|H\|^2\). For homogeneous \(H,K\),
\[
 \|HK\|^2=\sum_{r=0}^{\min(\deg H,\deg K)}\operatorname{tr}(E_r(H)E_r(K)). \tag{2}
\]
Indeed \(M_H^*M_H=\sum_\eta M_{\partial^\eta H}M_{\partial^\eta H}^*/\eta!\) by the Leibniz rule and \(M_{z_i}^*=\partial_i\). Column \(\eta\) of \(B_r(H)\) contains the normalized coefficients of \(\partial^\eta H/\sqrt{\eta!}\). Applying its adjoint multiplier to \(K\) contracts that column against \(B_r(K)\). Summing squared norms gives (2), with every summand nonnegative.

Take \(H,K\) to be the side products, each of norm one. For \(1\le r\le k\), \(E_r(H)\succeq\sum_{i\text{ on left}}E_r(q_i)\). In coordinates adapted to the orthogonal packet planes, removing \(r\) degrees entirely from \(q_i\) leaves all other packets at full degree. Different removal patterns have different remaining multidegrees and disjoint column sets in \(B_r(H)\). The columns from removal entirely within \(q_i\) contribute exactly its embedded \(E_r(q_i)\), because the other packets have norm one. All other patterns contribute PSD terms. The argument also applies on the right.

Write \(b=\binom kr\). By the binomial formula, \(\operatorname{tr}(B_r(q_i)^*B_r(q_j))=b\langle q_i,q_j\rangle\). The flattening of a split packet has rank at most \(b\): in the bidegree \((r,k-r)\) part of \(q_i(x+y)\), choosing the \(r\) labeled atoms going to \(x\) gives one rank-one term for each of \(b\) choices. Its matrix in the normalized monomial bases is \(B_r(q_i)\). Therefore
\[
 \operatorname{tr}(E_r(q_i)E_r(q_j))=\|B_r(q_i)^*B_r(q_j)\|_F^2
 \ge b|\langle q_i,q_j\rangle|^2
\]
by \(|\operatorname{tr}X|^2\le\operatorname{rank}(X)\|X\|_F^2\). Monotonicity of the trace pairing on PSD matrices, followed by summation over \(1\le r\le k\), gives the fine bound. Its coefficient is sharp already for two identical packets \(z_1\cdots z_k\), where \(F=2^k\) and \(T=1\).

The coarse Gram has identity diagonal blocks and cross block \(D\), a contraction between orthonormal packet lists. Thus \(C=1+\sum_{s=1}^p\sum_{|I|=|J|=s}|\operatorname{per}D[I,J]|^2\). For fixed \(I\), summing over distinct column subsets compresses the squared norm of \((D^*)^{\otimes s}\) applied to the normalized symmetrization \(v_I\) of the distinct indices in \(I\). The full squared norm is \(\langle v_I,(DD^*)^{\otimes s}v_I\rangle\). In an eigenbasis of \(0\preceq DD^*\preceq I\), a product of \(s\) eigenvalues is at most their average. The norm is therefore at most \(s^{-1}\sum_{i\in I}(DD^*)_{ii}\). Summation over \(I\) gives \(\binom ps T/p\) at level \(s\), proving (1). If \(T=0\) but a cross-atom inner product is nonzero, the \(r=1\) term in (2) is strictly positive. The support of \(E_1(q_i)\) is the span of its atoms: a directional derivative vanishes identically exactly when every linear factor is constant in that direction, by additivity of degree in that coordinate.

## 3. A two-coloring of the ten atoms

Color the vertices red or blue so atoms in different packets of the same color are orthogonal. A monochromatic packet and a mixed packet have zero coarse inner product, since every matching of their two atom lists contains a same-color pair. If both packet types occur, the coarse permanent factors over the two types. Lieb bounds the fine permanent below by the product of the fine permanents on the two types. Each contains at most four packets, so Tubbenhauer's four-or-fewer theorem completes this case. If every packet is monochromatic, (1) applies with \(p\le2\). It remains to prove the all-mixed case.

Write the atoms as two orthonormal lists with \(V_{ij}=\langle u_i,v_j\rangle\). The cross matrix is a contraction. Put \(c_i=|V_{ii}|\), \(d_i=c_i^2\), \(g_i=1+d_i\), \(F=\operatorname{per}A/\prod g_i\), \(C=\operatorname{per}P/\prod g_i\). If any \(c_i\ge12/25\), the arbitrary-rank marked-packet theorem (round 5, paragraph “Marked angle”, extending round 4 §1 and using the four-packet theorem) proves the inequality. Its 14 additional angle intervals are an inherited dependency. For the remainder \(d_i\le144/625<3/13\).

Let \(w_{ij}=|V_{ij}V_{ji}|/\sqrt{g_i g_j}\) off the diagonal, and \(w_{ii}=0\). Then \(C\le U=\operatorname{per}(I+w)\), since the normalized coarse entries have these moduli. Each row of \(w\) sums to at most one by Cauchy–Schwarz on the corresponding row and column of \(V\). We use two lower bounds.

1. On any \(n\)-packet subset \(S\), the **unnormalized** fine permanent is \(\sum_{I,J\subset S,\,|I|=|J|}|\operatorname{per}V[I,J]|^2\). The identity diagonal blocks force the opposite crossing subsets in the two directions. Keeping orders zero and one gives a lower bound \(1+\sum_{i\in S}d_i+2\sum_{i<j\in S}w_{ij}\), since \(|V_{ij}|^2+|V_{ji}|^2\ge2w_{ij}\). Divided by \(\prod_{i\in S}g_i\), this expression decreases in each \(d_i\) for fixed weight sum. Thus a normalized lower bound is
   \[
    L(S)=\max\left(1,\frac{1+3n/13+2\sum_{i<j\in S}w_{ij}}{(16/13)^n}\right).
   \]
   The constant one follows from Lieb.
2. For a pair \(ij\), the order-two term is \(|V_{ii}V_{jj}+V_{ij}V_{ji}|^2\). The two off-diagonal order-one terms sum to at least \(2|V_{ij}V_{ji}|\). After expansion, even the adverse phase gives a normalized lower bound \(1+w_{ij}^2+2h_{ij}w_{ij}\), where \(h_{ij}=(1-c_ic_j)/\sqrt{g_i g_j}\ge481/769>5/8\). Write \(L_e=1+w_e^2+5w_e/4\).

Lieb allows multiplication on disjoint groups. Hence \(F\) bounds each of \(L([5])\), \(L_e L([5]\setminus e)\), and \(L_e L_f\) for disjoint edges. If \(\mu=\max w_e\le1/6\), averaging the last lower bound over the 15 two-edge matchings gives \(F\ge1+\sum_e w_e/4\). Of the coarse permutations, 10, 20, 45 and 44 move respectively 2, 3, 4 and 5 vertices. Each degree-\(j\) monomial is at most \(\mu^{j-2}\) times the average squared weight of its \(j\) occurrences, by averaging the two-factor AM–GM bound. Symmetry distributes these occurrences equally over the ten edges. Hence
\[
 U-1\le(1+2\mu+9\mu^2/2+22\mu^3/5)\sum_e w_e^2
 \le(1597/6480)\sum_e w_e .
\]
This proves strictness when some weight is positive. If all vanish, \(C=1\) and Lieb suffices.

For \(\mu\ge1/6\), codex_round7_layers.cpp verifies the remaining continuous region by closed rational boxes. Relabel so 01 is largest, 02 is largest among the six edges from 01 to the remaining vertices (swap its endpoints if needed), and 03 is at least 04. Endpoints are integers in units of \(1/192\). At each endpoint of an edge, subtract the other incident lower weights from one to tighten its upper bound. The ordering inequalities only remove infeasible points. Evaluate the identity and the 119 nonidentity permutations at the upper corner. Use lower corners for the three kinds of fine bounds. Round the upper up and the lowers down to units \(10^{-6}\). Bisect the widest interval into two closed intervals sharing the midpoint. An unresolved unit-width leaf causes failure. The exact run visited 880,981 boxes, with 440,351 proved leaves and 140 empty leaves. All numerical leaf comparisons were strict. Integer arithmetic with the undefined-behavior sanitizer enabled completed the cover.

For positive definite \(A\), equality has precisely the conjectured form throughout this theorem. Choose \(0<t<\lambda_{\min}(A)\); \(B=A-tI\) retains the graph and satisfies the inequality just proved. In the gap at \(B+tI\), each nonconstant coefficient is a sum over retained atom sets. For each such set the coarse contribution is the product of its singleton diagonals times the coarse permanent on its full packets: expanding a modified packet diagonal selects both, one or neither atom. Lieb and the four-or-fewer theorem bound this contribution by its fine principal permanent. At degree \(t^8\), retaining two atoms from different packets leaves the surplus \(|B_{ab}|^2\). Hence any physical cross block gives strictness. Block-diagonal inputs factor exactly. This is the round 2 diagonal-shift argument applied to a graph condition preserved under subtraction.

## 4. A cut without orthogonality and a fully dense family

For any cut into two packets and the other three, write the physical Gram in cut order as \(\left(\begin{smallmatrix}B&X\\X^*&D\end{smallmatrix}\right)\). With unnormalized permanents set
\[
 L=\operatorname{per}B\,\operatorname{per}D+
 \sum_{i,k\in{\rm left};\,j,h\in{\rm right}}
 X_{ij}\overline{X_{kh}}\,
 \operatorname{per}B[\widehat i,\widehat k]\,
 \operatorname{per}D[\widehat h,\widehat j]. \tag{3}
\]
Then \(\operatorname{per}A\ge L\). The two terms count zero and one crossing in each direction. These are the \(r=0,1\) terms of (2). To see the correspondence, scale both cross blocks by \(s\in[0,1]\) by replacing the right-hand vectors \(v\) with \(sv\oplus\sqrt{1-s^2}v\) in a fresh copy, embedding the left vectors in the old coordinates. In (2) the overlap of degree-\(r\) states on opposite sides scales by \(s^r\), so its squared contribution scales by \(s^{2r}\). The direct permutation coefficient of \(s^2\) is exactly (3)'s sum. All higher even coefficients are nonnegative. A strict violation must have \(L<\operatorname{per}P\) on all ten cuts. Existence of a passing cut for arbitrary input remains unproved.

For an all-parameter example, let \(H=5I-2J\) of order five, with \(J\) all ones. Permute the columns of \(H\operatorname{diag}(6,6i,-6,3,2i)H\) into zero-based order \(1,4,0,2,3\) to obtain \(V_0\). Start from the unnormalized layer Gram \(A_0=\left(\begin{smallmatrix}150I&V_0\\V_0^*&150I\end{smallmatrix}\right)\), pairing \(i\) with \(i+5\). Since \(H/5\) is orthogonal, \(V_0/150\) has singular values \(1,1,1,1/2,1/3\). Thus \(A_0\) is PSD of rank seven. Its unit-diagonal squared-entry sum is \(301/18\), its top normalized eigenvalue is two, its largest squared packet cosine is \(772/5625\), and its largest four-packet deletion ratio is \(514871325654489/168704380301411<5\). Direct physical permanents and the squared-subpermanent formula give the same ratio \(183013604243979390/36807194189472797\).

Set \(S(t)=I+tJ,\ M(t)=S(t)\oplus S(t),\ A(t)=M(t)A_0M(t)^*\). **The fine permanent strictly exceeds the coarse permanent for every real \(t\).** The rank is seven by congruence except possibly at \(-1/5\); at that value exact positive Schur pivots give rank seven as well. Take packets 0 and 1 on the left of (3). The polynomial \(Q(t)=L(A(t))-\operatorname{per}P(A(t))\) has degree at most 20 because every term uses ten quadratic entries. Its 21 integer values at \(0,\ldots,20\) determine it. All 21 monomial coefficients are positive, with constant \(31892665715878636440576\) and leading coefficient \(369135327992527745819091796875000\). For \(t\le-1\) all 21 coefficients of \(Q(-1-x)\) are positive. On \(-1\le t\le0\), substituting \(s=-t\) and bisecting the Bernstein polynomial at \(1/2\) gives two lists of 21 strictly positive rational coefficients. These charts cover the real line.

At \(t=1/64\) all 45 off-diagonal atom entries are nonzero. The exact lower (3) exceeds **four times** the coarse permanent. The normalized squared-entry sum is \(5395103749/321919938\), between \(50/3\) and 33, the largest squared packet cosine is \(53883824953/402399922500<(12/25)^2\), and every deletion ratio is below \(16/5\). The top eigenvalue exceeds \(5/3\), since it is at least the squared-entry sum divided by ten. Thus the point escapes these earlier bulk tests. The shear script independently recovers the first exchange by interpolating the full physical permanent after scaling the cut. It checks four rational parameter values against direct minor calculations.

A single same-color edge can invalidate the orthonormal-layer estimate. Take unit diagonals and real entries \(\langle u_0,u_1\rangle=-1/4,\ \langle u_0,v_2\rangle=\langle u_1,v_2\rangle=1/2\), with other off-diagonals zero. The active three-by-three block has leading minors \(1,15/16,5/16\). Its fine permanent is \(23/16<3/2=1+\sum|V_{ij}|^2\); the coarse permanent is one. This refutes the extension of that particular bound. Marcus holds on the example.

## 5. Round-six referee corrections and verification

- The simultaneous-diagonal theorem, both completion ratios and both perturbation radii stand. For the diagonal-6 core the strict-pivot check alone did not decide semidefiniteness of the cheap test in round 6 equation (2). At \(R=1\) the first coordinate vector in the **packet basis** gives \(F_4\|q_1\|^2-C_5(q_1)=-2845510056685440\). The new audit reproduces this negative direction by direct Gram permanents. The full 36-dimensional pencil still passes at the sharp ratio.
- For the five projected negative directions, invoke Tubbenhauer's four-quadratic-packet theorem on each core to obtain \(F_4\ge C_4\). Positive outside-degree components then contribute nonnegatively at \(R=1\). The projected fifth quadratic must be split, nonzero and negative in the pencil. Rank reduction uses monotonicity of the **gap** under diagonal-block PSD additions. The \(87\) to \(85\) example rules out monotonicity of the ratio.
- For strictness, give a formal mode weight one exactly when it uses the chosen physical coordinate. Highest-weight parts multiply without vanishing, and physical degrees in that coordinate add. The disjoint-dictionary argument uses that both signs in a nonzero difference of counts carry degree at most \(k\), hence exchange two entire modes. Degree one always gives equality; zero packets make both permanents zero.
- In the completion proof \(M_z^*=\partial_z\) on polynomials and the highest derivative order contributes \(F_4 I\). With conjugate-first inner products the removed-product Gram is \(\overline M\), the annihilator coefficients are \(\overline{Q^*q}\), and the contraction is \((Q^*q)^*M(Q^*q)\). The raw monomial metric is two on squares and one on mixed modes. Outside degrees have separate formal variables. Path phases can be removed successively; the square-sector pencil extends to \(t=0\) by continuity. The perturbation proof compares norms before squaring, with positive lower multiplier. The ten historical probes passed only the listed filters. The sharp *uniform completion* and its neighborhood were the path contributions; the old path seed and one deletion value were already known.
- The independent round-six referee replayed all five scripts, all 21 cited hashes and the indicated round-five checks. macOS rejected the requested priority change in that replay and the scripts ran at inherited priority. Round seven runs directly at inherited priority. Round six has an independent manuscript review with fixes. Lean verification of these new arguments is outstanding.

The initial 16 exact real contraction probes gave minimum ratio \(122809049946/78643353031\). Extending that seed to 16 additional complex inputs gave minimum \(129965904333869/103080090778074\) across all 32. The audit compares the full ten-atom permanent with an independently coded sum over literal subpermutations. It checks both inequalities (1) on quadratic cuts of sizes \(2+3,3+3,3+4\), and cubic and quartic examples. Of 48 further Gaussian-integer proposals, 12 at each triangularly certified rank 5–8, 16 passed the sole filter \(\max c_i<12/25\). Some cut passed (3) on all 16. The minimum of the best-cut lower divided by coarse was \(6298501163849/467869821758\). These finite probes do not establish the universal cut hypothesis.

Local replay from this directory uses assertions and one process at a time.

~~~sh
set -o pipefail
python3
timeout 180 "$py" -Bu codex_round7_audit.py | tail -8
timeout 120 "$py" -Bu codex_round7_shear.py | tail -7
TMPDIR="$PWD" clang++ -std=c++17 -O2 -Wall -Wextra -fsanitize=undefined -fno-sanitize-recover=all codex_round7_layers.cpp -o .round7_layers
timeout 120 ./.round7_layers | tail -1
rm .round7_layers
rg '  (CODEX_ROUND7\.md|codex_round7_(audit\.py|layers\.cpp|shear\.py))$' SHA256SUMS_codex.txt | shasum -a 256 -c - | tail -4
~~~

The unrestricted residual still includes ranks five through eight. A next test is to minimize the maximum of the ten normalized cut bounds (3) on dense, low-angle Grams in those ranks, then evaluate the first omitted \(r=2\) exchange on any exact failure. No external manuscript review, upload or publication occurred in this round.
