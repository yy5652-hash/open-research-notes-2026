# Rank seven under audit and rank eight on the three-qubit–three-qubit cut

**26 November 2026 · PARTIAL RESULT**

The 7.911468% gain is an exact obstruction to the old rank-seven LP relaxation. Its vertex violates a physical pair-occupancy bound. Across both default searches we recovered 15 positive cases. Fourteen violate that bound. In the fifteenth, the prior claim's Pauli-defect estimate more than offsets the exterior gain. The public Lean theorem has the correct local-unitary orbit and computational representative. This audit confirms those points without independently rebuilding the full proof.

For rank eight, the ordered computational representative attains the minimum for **every spectrum and every pair of complex local unitaries when both sides have three qubits**. The proof below uses a determinant correction to Sierant's compression bound and an integer-verifiable certificate for the exterior overlap. Larger ambient cuts remain open in this work. No priority or external review is claimed.

## 1. What was already known

For Schmidt amplitudes $\mu_0\ge\cdots\ge\mu_{r-1}>0$ with $\sum\mu_i^2=1$, write $t_i=\mu_i^2$. The conjecture minimizes $M_2=-\log_2 P_2$ on the local-unitary orbit, where $P_2=2^{-(n_A+n_B)}\sum_{P,Q}|\langle P\otimes Q\rangle|^4$. The proposed minimizer assigns $\mu_i$ to $|i\rangle_A|i\rangle_B$ in binary order. Sierant proves all cuts for rank at most six and for dyadic-staircase spectra. His master identity is rank-independent. His exterior compression estimate has a rank-seven hypothesis. [Original paper, Corollary 1, Proposition 2 and Theorems 7–8](https://arxiv.org/html/2609.13106v2)

Xiao's v3.1 record covers rank seven on arbitrary cuts. Its earlier three-qubit-per-side proof uses a fractional Steiner triple system and explicitly leaves full rank eight untreated. The full-rank argument in §3 uses the same three-body marginal. It replaces the failed compression step. The overlap comparison can also be obtained from the earlier seven-label comparison by a spectral shift, as shown below. [Rank-seven proof on the minimal cut](https://github.com/heming-xiao/rank-seven-stabilizer-entropy/blob/04896eee2c449fdaa7e0fa98652afdd1f47dfd18/proof/rank7_fano_proof.md) · [Zenodo v3.1](https://zenodo.org/records/24432657)

**Rank-eight novelty check.** Before the rank-eight calculation we searched for “rank-eight / rank eight / rank-8” with “nonlocal stabilizer entropy”, “Schmidt”, “computational basis” and “Sierant”. Follow-ups included “three qubits per”, “six-qubit”, “real orthogonal”, and “Hodge”. The searches included arXiv, GitHub (also the OpenAI math repository), Zenodo, Preprints.org, OpenReview, Hexagon, ResearchGate and the original author's publications page. Direct GitHub repository and Zenodo record searches returned zero for their respective rank-eight queries. OpenAlex listed nine works citing Sierant through this date. Jha et al.'s arbitrary-rank inequality bounds the entropy by anti-flatness. Huang et al.'s ambient-dimension claim is considered separately in §4. The direct Scholar response did not yield a verifiable results list. No matching proof was located. Index coverage and terminology limit that finding. [Jha et al., abstract and Appendix E](https://arxiv.org/abs/2609.28634) · [Huang, Chen and Yao, §§III–IV](https://arxiv.org/html/2606.24368v1) · [OpenAlex citation record](https://openalex.org/W7213117659)

## 2. Rank-seven referee findings

### Reduction and the physical constraints

On a balanced cut of local dimension $D$, set $M=\operatorname{diag}(\mu)$ with zero padding. The two-frame reduction uses $H=M^{\otimes4}$ and positive Pauli-projector conjugates $A,B$. Cyclicity writes $\operatorname{tr}(HAHB)$ as the Hilbert–Schmidt inner product of $H^{1/2}AH^{1/2}$ and $H^{1/2}BH^{1/2}$. Cauchy–Schwarz bounds the two-frame purity by the geometric mean of two genuine paired-frame purities. The transpose on the second side amounts to conjugating a unitary, which still ranges over the whole group. On unequal cuts, padding the smaller side embeds every original pair into a larger balanced orbit and preserves purity. The sorted reference remains attainable in the original orbit. This use of a bound in the **larger** space has the correct direction.

Let $N=VMV^\dagger$, $P=\Pi_F$, $\eta=4/D$, $Q=\|P(\Lambda^4N)P\|_{HS}^2$ and $c=\operatorname{tr}(P\Lambda^4(N^2))$. Write $w_I=\langle u_I,P u_I\rangle/\eta$ in the eigenframe of $N$, $w_I^*=1$ on the sorted XOR-zero blocks and zero elsewhere, and $E=\sum_I(w_I-w_I^*)\prod_{i\in I} t_i$. Then $c-c_{\rm CB}=\eta E$. With $D_F=(\eta c-Q)/\eta^2$, Sierant's rank-seven estimate gives $D_F\ge0$ with equality at CB. Substitution into the master identity gives exactly

$$G(V)-G(I)=168E-\mathcal D(N)-96D_F.$$

The coefficients follow from $(6D^2\eta+18D)\eta=168$ and $6D^2\eta^2=96$. In particular a positive exterior gain by itself is compatible with the theorem. The archive's proof even supplies an LP counterexample after strengthening the original rows by the pair cap below. [Xiao, reduction and defect equation](https://github.com/heming-xiao/rank-seven-stabilizer-entropy/blob/04896eee2c449fdaa7e0fa98652afdd1f47dfd18/paper/rank7_submission.tex) · [Fractional-cycle supplement](https://github.com/heming-xiao/rank-seven-stabilizer-entropy/blob/04896eee2c449fdaa7e0fa98652afdd1f47dfd18/proof/rank7_fractional_cycle.md)

**Why the pair cap is physical.** Fix two eigenvectors $u_i,u_j$ and take the other five as $S$. Complete the basis of the orthogonal complement of the fixed pair, including all ambient directions. With $b_{ab}=\|P(u_i\wedge u_j\wedge u_a\wedge u_b)\|^2/\eta$, every row has degree one by Sierant's three-body marginal. Xiao's odd-cut leakage estimate gives $\sum_{a\in S,b\notin S} b_{ab}\ge1/3$. Thus
$$L_{ij}:=\sum_{I\supset\{i,j\}}w_I\le(5-1/3)/2=7/3.$$
The crucial complement is the full physical complement. The supplement constructs skew-unitary two-forms $\omega$ of norm squared $D/2$, with their squared wedges forming a tight frame for $P$. If $a=\langle u_i\wedge u_j,\omega\rangle\ne0$, the doubly contracted four-form has matrix $a$ times the Schur complement of the fixed pair's skew block. The inverse of this Schur complement is a principal compression of a unitary inverse, hence has norm at most one. Its scaled matrix has minimum singular value at least $|a|$. The odd-dimensional skew block on $S$ has a kernel, so at least $|a|^2$ of squared norm crosses the cut. The case $a=0$ contributes a zero lower bound. Summing with the tight-frame normalization gives the stated $1/3$. [Tight-frame construction and coefficients](https://github.com/heming-xiao/rank-seven-stabilizer-entropy/blob/04896eee2c449fdaa7e0fa98652afdd1f47dfd18/proof/rank7_fractional_cycle.md)

### Replaying the actual vertices

The exact arithmetic uses $y_T=w_{\{0,\ldots,6\}\setminus T}$. Candidate discovery repeats the old seed, objective, row order and solver. For every reported candidate the checker reconstructs the rational vector, checks all 98 rows and nonnegativity, proves vertexhood by full active rank on its support modulo 101, and checks positive excess at the exact binary-rational spectrum returned by the generator. The counts below concern the returned vertices, not a census of the LP polytope. The original tolerance can miss optima at very small objective scales. [Replay and exact checks](../scripts/round2_rank7.py)

| Seed-0 search | Spectra | Positive returns | $\max L_{ij}=5/2$ | $\max L_{ij}=9/4$ |
|---|---:|---:|---:|---:|
| Mixed spectrum families, original fano_lp | 2,000 | 3 | 3 | 0 |
| Spread spectra, original lp_probe | 4,000 | 12 | 11 | 1 |

The largest reported gain, mixed-family trial 1014 (zero-based), is **7.9114680456%**. A short exact representative uses the same vertex and probability ray $(8675,1446,173,140,126,125,100)$. Normalize by the sum if desired. The nonzero entries of $4y$ are

| Value | Complement triples |
|---:|---|
| 1 | 024, 026, 035, 036, 045, 125, 126, 134, 136, 145, 246, 256, 346, 356 |
| 2 | 234, 235, 456 |

Its exact excess divided by the CB exterior objective is $854258611/10830717550$. The seven positive triples avoiding 0 and 1 have total weight $10/4$. Hence $L_{01}=5/2$, exceeding the cap by $1/6$ at every ambient dimension. The first three printed examples of lp_probe (832, 977, 1260) have the same obstruction.

**The surviving linear vertex matters.** At spread trial 2542 the maximum pair occupancy is $9/4$. The physical cap alone leaves this vector. Set $4y=1$ on 134, 135, 136, 234, 235, 236 and $4y=2$ on 145, 246, 356, 456. Then $L_{01}=L_{02}=9/4$. For the nearby integer probability ray $(33317,1319,743,135,133,109,100)$ we get $E=92547480727>0$. Put $h=t_0-t_1$, $k=t_1-t_2$, $q=t_2-t_3$, $g=hq$, $R=k^2(k^2+(h^2+q^2)/2)$, $\nu=L_{01}+L_{02}-4=1/2$, $v=L_{01}-2=1/4$. The supplement's single anticommuting defect gives $\mathcal D\ge 2J\ge g^2\kappa+R\kappa_1$, with $\kappa\ge\nu/12$ and $\kappa_1\ge v/4$. Inserting the integer data gives the following strict comparison:
$$g^2\nu/12+Rv/4=26396576507904 > 15547976762136=168E.$$
The same exact rational comparison passes for the original trial spectrum. Thus even physical realizability would leave strictly negative paired purity gain at that spectrum. In $D=8$ specifically every rank-seven pair occupancy equals $3-1=2$ by the complete eight-label marginals, so this diagonal is impossible there as well. Its realizability in larger dimensions is undecided here. [Anticommuting defect](https://github.com/heming-xiao/rank-seven-stabilizer-entropy/blob/04896eee2c449fdaa7e0fa98652afdd1f47dfd18/proof/rank7_two_probe_anticommuting.md) · [Simultaneous bounds on the two probes](https://github.com/heming-xiao/rank-seven-stabilizer-entropy/blob/04896eee2c449fdaa7e0fa98652afdd1f47dfd18/proof/rank7_leading_split_joint_payment.md)

### What the Lean source actually states

The local copy contains the manuscript and manifests. We read the actual nested Lean archive from GitHub commit `04896eee2c449fdaa7e0fa98652afdd1f47dfd18`. The outer archive's SHA-256 is `a87ff4760d23e00effb4dcb89cfee30e3ace87c6e2a246dd2a47ca876da6928b`, and the nested Lean ZIP's is `37a013d66a93550bbe469e88f94553d35b186365acaa0e1ac930b6bb6cc4ab9f`. The archived manuscript matches the local copy byte for byte. [Public v5 bundle](https://github.com/heming-xiao/rank-seven-stabilizer-entropy/blob/04896eee2c449fdaa7e0fa98652afdd1f47dfd18/reproduction/rank-seven-reproduction-v5.zip)

| Formal object inside lean-v5.zip | Scope checked in its definition |
|---|---|
| `Rank7FullLocalUnitaryOrbit.lean:29`, `localUnitaryRepresentative` | $m,n:\mathbb N$ independently give $m+3,n+3$ qubits. A decreasing seven-entry real probability array with positive last entry permits ties. Two orthonormal complex frames and a seven-term Schmidt decomposition are supplied. `IsLeast` states attainment and a lower bound over two independent surjective complex linear isometries of the full spaces. |
| `Rank7RealSchmidtOrbit.lean`, `Space`, `action`, `action_coeff`, `attainedOnOrbit` | The scalars are complex. The action sends each coefficient index through its own unitary. The coefficient formula is $\sum_i\sqrt{t_i}U_{ai}V_{bi}$. Orthonormal frames extend to whole-space unitaries. |
| `Rank7PhysicalPairedReduction.lean:41`, `purity` | Uses $2^{-(n_A+n_B)}$, the two Pauli-word sums, and the square of the squared complex norm of each product expectation. Entropy is $-\log(P_2)/\log 2$. |
| `Rank7RectangularPairedReduction.lean:187`, `computationalFrame`; `Rank7SchmidtProbabilityFormula.lean`, `planes`, `reference` | The frame selects binary labels 0 through 6, with leading zero padding. The formula uses exactly the seven XOR-zero quadruples. |
| `Rank7CertifiedSchmidtOrbit.lean:13`, `normalizedLocalUnitaryMinimum` | Unit mass is equivalent to probability sum one for the supplied Schmidt data. The main representative theorem is homogeneous and also admits unnormalized data. |
| `Rank7FullSpectrumCertified.lean:18` | The formerly conditional upper-cover step is discharged with `UpperPointFrozen.proved`. The public final signature has no interval-certificate hypothesis. |

Giving the Schmidt decomposition as input covers every physical rank-seven pure state by finite-dimensional Schmidt decomposition. A theorem beginning with an abstract matrix-rank predicate would need the conversion to this input. There is no restriction to real vectors, equal cuts, paired local rotations or a merely unattained infimum.

The two archived axiom logs agree and report only `propext`, `Classical.choice`, `Quot.sound` for the two final declarations. Independently summing the 13 upper-band receipts gives 127,384,781 accepted leaves. The hashed receipts tile $[9/16,3/4]$ with shared endpoints. This checks provenance and accounting. The full Lean build and the individual C++ leaves were not rerun here. **Referee conclusion:** the targeted reduction, the formal statement and the returned LP objections are consistent. This is a source-level confirmation with the above audit scope. [Source and receipt checker](../scripts/round2_source.py) · [Archived axiom report](https://github.com/heming-xiao/rank-seven-stabilizer-entropy/blob/04896eee2c449fdaa7e0fa98652afdd1f47dfd18/certificates/rank7/Rank7TheoremAudit.log)

## 3. Rank eight on $3\mid3$: a proof for all complex frames

**Theorem.** For a pure state on two three-qubit registers with arbitrary ordered positive Schmidt amplitudes, the maximum stabilizer purity on its full local-unitary orbit is
$$
P_{2,{\rm CB}} =
7\Big(\sum_i\mu_i^4\Big)^2-6\sum_i\mu_i^8
+168\!\sum_{F\,\mathrm{plane}}\prod_{i\in F}\mu_i^2
+1344\prod_{i=0}^7\mu_i .
$$
The sum ranges over the 14 affine planes in $\mathbb F_2^3$ on the labels $0,\ldots,7$. Applying $-\log_2$ gives the required minimum entropy. The equality extends continuously to zero amplitudes on this cut.

### The projector and its two marginals

Use the standard oriented basis of $\mathbb C^8$, and let $e_F$ denote its increasing four-wedge. Each two-dimensional direction has just two cosets $F,F^c$. The exterior stabilizer projector $P$ has the seven orthonormal columns $\psi_L=(e_F+e_{F^c})/\sqrt2$, one per direction. For any unitary eigenbasis $u_0,\ldots,u_7$, use its increasing wedge basis, and let $n_i$ be the occupation projection onto wedges containing $u_i$. Two facts with different roles are
$$
P n_i P=P/2,\qquad
w_I=2\langle u_I,P u_I\rangle\ge0,\quad
\sum_{I\supset T}w_I=1\quad(|T|=3).                       \tag{1}
$$

For the first identity, a one-particle substitution changes at most one position of a coordinate block. Distinct affine planes cannot share three labels, since a triple uniquely completes to its XOR plane. Off-diagonal one-particle matrix units therefore have zero compression. Each diagonal occupation has compression $P/2$ because exactly one plane of every complementary pair contains the specified label. Expand the occupation of an arbitrary unit vector in those matrix units. For the second identity, the one-index partial contraction of $2P$ on the three-wedge space is the identity: the cross terms between complementary wedges vanish upon contraction, and each coordinate triple occurs once. Evaluating this identity on $u_T$ gives the claimed sum in every orthonormal basis. These are also the two sides of Sierant's unitary annihilation tensor identity. [Sierant, exterior-projector construction and Theorem 17](https://arxiv.org/html/2609.13106v2)

### A sharp correction to compression

Put $A=\Lambda^4 N$, $\delta=\det N>0$, and $a_I=\prod_{i\in I}\mu_i$. In the eigenframe of $N$, $A$ is diagonal with entries $a_I$. We claim
$$
 Q=\operatorname{tr}(PAPA)
 \ \le\ \tfrac12\operatorname{tr}(PA^2)+\tfrac72\delta.    \tag{2}
$$
The uncorrected rank-seven estimate would omit the last term. Even $N$ proportional to the identity requires it.

Let $K$ be the **antilinear** Hodge star defined by the standard Hermitian metric and volume form. In any unitary wedge basis it sends $u_I$ to $u_{I^c}$ times a sign and a unit-modulus volume phase. This follows by expressing the defining complementary-wedge pairing in that orthonormal basis. In the coordinate basis the shuffle of $F,F^c$ is even for every affine plane: for $F=\{f_0<\cdots<f_3\}$ its parity is $\sum f_j-6$ modulo two, which vanishes since the XOR of its labels is zero. Consequently $K$ fixes each $\psi_L$ and preserves $P$. In an arbitrary complex frame, $|P_{I^cJ^c}|=|P_{IJ}|$. Only the simultaneous complement is used.

Define a joint law and its logarithmic variables by
$$
\Pr(I,J)=|P_{IJ}|^2/7,\qquad X=\log(a_I/\sqrt\delta),\quad
Y=\log(a_J/\sqrt\delta).
$$
The total mass is $\operatorname{tr}P^2/7=1$, and the marginal is $P_{II}/7$. The law is exchangeable. On rows of positive mass (1) gives
$$\Pr(i\in J\mid I)=(P n_i P)_{II}/P_{II}=1/2.$$
It follows that $\mathbb E[Y\mid I]=0$ by adding the eight logarithms with their inclusion probabilities. Exchangeability gives $\mathbb E[X\mid J]=0$. Complement symmetry gives $(X,Y)\overset{d}=(-X,-Y)$ since $a_Ia_{I^c}=\delta$.

For real $x,y$ and integer $m\ge1$,
$$
(x+y)^{2m}\le 2^{2m-2}(x+y)(x^{2m-1}+y^{2m-1}).
$$
Indeed, put $s=(x+y)/2$, $v=(x-y)/2$. The leading $2^{2m}s^{2m}$ on the right equals the left side. The remaining terms are $2^{2m}\binom{2m-1}{2j}s^{2m-2j}v^{2j}$ for $1\le j\le m-1$, all nonnegative. Conditional centering kills the mixed terms after averaging. Thus
$$\mathbb E(X+Y)^{2m}\le 2^{2m-1}\mathbb E X^{2m}.$$
All odd moments of $X+Y$ and of $X$ vanish. Summing the exponential series including its constant term gives
$$\mathbb E e^{X+Y}\le (1+\mathbb E e^{2X})/2.$$
The two expectations are respectively $Q/(7\delta)$ and $\operatorname{tr}(PA^2)/(7\delta)$, proving (2). At the computational diagonal every nonzero $P_{IJ}$ has $J=I$ or $I^c$. Then $y=x$ or $y=-x$, giving equality at every order. This proof allows genuinely complex bases.

### Exact exterior-overlap certificate

By functoriality $A^2=\Lambda^4(N^2)$. With $B_{TI}=\mathbf 1_{T\subset I}$, the required comparison becomes
$$
 2\operatorname{tr}(PA^2)=\sum_I w_I\prod_{i\in I} t_i
 \le\sum_{F\,\mathrm{plane}}\prod_{i\in F}t_i,\qquad Bw=\mathbf1,\quad w\ge0.    \tag{3}
$$
The 56 equalities arise from (1). The sorted plane indicator is feasible by unique triple completion. We prove (3) throughout this relaxation.

Write $b_i=t_i-t_{i+1}\ge0$ for $0\le i<7$ and $b_7=t_7$. For each multiset $h$ of four gap indices, let $c_h(I)$ be the coefficient of $\prod_{j\in h}b_j$ in $\prod_{i\in I}(\sum_{j\ge i} b_j)$. There are 330 multisets and 70 blocks. For every $h$ the accompanying data give a positive integer $d_h$ and signed integers $z_{h,T}$ such that
$$
 \sum_{T\subset I,\ |T|=3} z_{h,T}\ \ge\ d_h c_h(I)\quad(\forall I),
 \qquad \sum_T z_{h,T}=d_h\sum_{F\,\mathrm{plane}}c_h(F).       \tag{4}
$$
Multiplication by $w_I\ge0$, summation and $Bw=\mathbf1$ prove each coefficient comparison. Nonnegative gap monomials then give (3). The frozen certificate includes one row for each multiset in lexicographic order. Omitted dual entries are zero. The independent verifier expands the 70 quartics directly and checks all **23,100 integer inequalities and 330 objective equalities**. SciPy located the dual candidates; the verification uses only Python's standard library. [Frozen signed duals](../scripts/round2_duals.py) · [Independent integer verifier](../scripts/round2_overlap.py)

There is a second derivation of (3) using Xiao's earlier minimal-cut exterior result. Write $t_i=s_i+t_7$ with $s_7=0$. In expanding a four-block product, the terms of degree at most three in $s$ have the same aggregate coefficient for every $w$ satisfying (1): the incidence sums for subsets of sizes 0, 1, 2, 3 are respectively 14, 7, 3, 1, by double counting. The top-degree term is the seven-label overlap at $s_7=0$. The full eight-label $w$ restricts to the seven-label fractional Steiner system in the earlier proof, hence CB maximizes that term. Zeros among the other $s_i$ follow by continuity. This explains the inherited part of the overlap comparison. [Seven-label certificate and restriction](https://github.com/heming-xiao/rank-seven-stabilizer-entropy/blob/04896eee2c449fdaa7e0fa98652afdd1f47dfd18/proof/rank7_fano_proof.md)

### Assembly and independent checks

Let $c=\operatorname{tr}(PA^2)$. Sierant's Proposition 2 in dimension eight gives $G(V)=\mathcal I+384Q+144c-\mathcal D$ with $\mathcal D\ge0$ and $\mathcal D(M)=0$. Combining (2) and (3) yields
$$G(V)\le \mathcal I+336c+1344\delta\le\mathcal I+336c_{\rm CB}+1344\delta=G(I).$$
Here $c_{\rm CB}=\tfrac12\sum_F\prod_{i\in F}t_i$. Both bounds and the zero defect hold at the same sorted diagonal. The paired-frame Cauchy–Schwarz reduction in §2 now gives the theorem for two independent complex local unitaries. Attainment follows by taking both computational frames.

As a direct test, use amplitudes proportional to $(11,9,7,6,5,4,2,1)$. Take $V=H\operatorname{diag}(i^{e_j})H/8$, with $H$ the unnormalized eight-label Walsh matrix and $e=(0,1,2,0,3,0,1,2)$. Gaussian-integer minors verify the triple marginals, the two conditional half-occupancies and simultaneous-complement symmetry, including non-real entries in the compressed projector. A separate sum of all 4,096 Pauli-pair traces gives normalized purity $37806403280641/89539436150784$, against $808521457/1366263369$ at CB. The normalized slack in (2) is $13949483/196741925136$ for this frame and zero at CB. These test values are independent arithmetic checks. [Direct physical verifier](../scripts/round2_physical.py)

An independent GPT-6.2 Astra mathematical review agreed with the moment bound conditional on basis-independent occupation. It specifically requested a check of off-diagonal one-body substitutions and the full three-body contraction, explicit coefficient witnesses, and simultaneous attainment in the master identity. Those items are supplied in (1), (4) and the assembly above. The review did not certify the software or the entire research result. The rank-eight argument has not been formalized in Lean.

## 4. Where the larger-cut argument stops

Embedding eight Schmidt modes into $D>8$ need not preserve the eight-label equality $Bw=\mathbf1$. For an explicit physical example choose the coordinate labels $\{0,1,2,3,4,5,6,8\}$ in $D=16$. The triple $\{0,1,8\}$ has unique plane completion 9 outside the support. Its internal row sum is zero. The ambient Hodge dual of a four-wedge also has degree 12 in that dimension. An abstract Hodge star on the eight-dimensional support would need a separate invariance proof. These failures concern the method and do not establish an entropy violation.

Huang, Chen and Yao's equation (8) would transfer the $3\mid3$ result to arbitrary cuts. Their text derives that equality from free ancillary stabilizer operations. Pointwise invariance under adjoining $|0\rangle$ gives only one direction after minimization: the enlarged orbit includes unitaries that mix code and ancillary modes. A reverse bound for this minimized quantity is needed to use their claim. We leave it as a conditional implication. For a **particular** state whose two Schmidt supports are local stabilizer codes of dimension eight, local Clifford decoding does reduce its purity pointwise to a $3\mid3$ comparison. [Huang et al., equations (7)–(9)](https://arxiv.org/html/2606.24368v1#S3)

A small larger-cut check used three amplitude spectra and exact Walsh/phase isometries. For each spectrum the script evaluated a $3\mid4$ orbit point, an independent-frame $4\mid4$ point and a paired $4\mid4$ point by the Pauli definition and integer Walsh transforms. All nine purities were strictly below CB. These are finite tests. A next target is the $D=16$ case with one unused qubit, tracking the exterior weight completing each triple outside the eight-dimensional support together with the Pauli defect. [Exact ambient tests and all nine ratios](../scripts/round2_ambient.py)

## Reproduction

Run from the target folder with the project interpreter. The offline rank-eight certificate needs no solver or network. The source audit uses a read-only GET of the pinned public archive. All computations were short local runs. SciPy 1.18.1 / HiGHS is used for the legacy LP search and optional certificate regeneration. [SciPy versioned optimization documentation](https://github.com/scipy/scipy/blob/v1.18.1/doc/source/tutorial/optimize.rst)

```sh
P=python3
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 "$P" -B scripts/round2_rank7.py
"$P" -B scripts/round2_overlap.py
"$P" -B scripts/round2_physical.py
"$P" -B scripts/round2_ambient.py
"$P" -B scripts/round2_source.py
# The publication replay and optional source prerequisites are in PUBLIC_NOTE.md.
```

> Publication summary and referee corrections are in [PUBLIC_NOTE.md](../PUBLIC_NOTE.md).
