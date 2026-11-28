# Codex round — exact optima for single-mode heralding in five modes

**FULL PROOF DRAFT · 2026-11-26 · Directions (c) and (b), with a corollary for (a)**

## Statement and literature

Fldzhyan, Saygin and Kulik define the family
\(\lvert\Phi(\alpha)\rangle=\cos\alpha\lvert1010\rangle+\sin\alpha\lvert0101\rangle\)
in Eq. (1) of arXiv:2204.08788v2. In `II and Fig. 1(a), four single photons
enter a five-mode interferometer and two photons in its only ancillary
output herald the target. Section V.2.1, Fig. 7 and Eq. (11) give an
achievable probability \(1/[6(1+\sin^2\alpha)]\) for their programmable
circuit. The paper compares this circuit with numerical universal
interferometer optimization. Skryabin et al. subsequently used this
design to generate programmable states experimentally. [Original
proposal](https://arxiv.org/html/2204.08788v2), [experimental
implementation](https://arxiv.org/abs/2410.15697).

**Setting.** One static passive \(U\in U(5)\) acts on the input
\(\lvert11110\rangle\) of four indistinguishable photons. The two
dual-rail qubits occupy output mode pairs \((1,2)\), \((3,4)\).
Ideal photon-number-resolving measurement of mode 5 must give exactly
two photons. A successful circuit leaves the specified pure target,
up to global phase, on the entire four-mode signal after that herald.
In particular all leakage amplitudes vanish without any signal
postselection. Write \(s=\sin^2\alpha\in[0,1/2]\) for the smaller squared
Schmidt coefficient. Independent passive unitaries on the two
dual-rail pairs implement the local changes of Schmidt basis, so the
problem depends only on \(s\).

**Theorem.** For \(0<s\le 1/2\) the possible positive success probabilities
are exactly
\[
P_{\rm high}(s)=\frac{1}{6(1+s)},\qquad
P_{\rm low}(s)=\frac{1}{6(2-s)}.
\]
They coincide at \(s=1/2\), where the probability is \(1/9\). For every
successful entangled circuit the squared moduli of the occupied entries
of the herald row, up to permutation, are \((1/6,1/6,1/6,t)\), with
\[
t_{\rm high}=\frac{1-s}{2(1+s)},\qquad
t_{\rm low}=\frac{s}{2(2-s)}.
\]
In particular the published circuit curve is the global optimum
throughout the entangled interval. The exact product-state optimum at
\(s=0\) is \(1/2\). The entangled-side limit of the optimum is \(1/6\).

## 1. Reduction to a real symmetric spectrum

Write the first four columns of \(U\) as \(V=[W;u^{\mathsf T}]\) after
gauging the occupied input column phases so that the herald vector
\(u\) is nonnegative real. This gauge changes the input transformation
only by a global phase. Set \(r_i=u_i^2\), \(n=\sum_i r_i\), and
\(G=W^\dagger W=I-uu^{\mathsf T}\), so \(n\le1\).
For the signal creation variables \(x=(x_1,\ldots,x_4)^{\mathsf T}\),
projecting \(\prod_i (u_i y+(W^{\mathsf T}x)_i)\) onto the normalized
two-photon herald in \(y\) gives the conditional polynomial
\[
\frac{\sqrt2}{2}\,x^{\mathsf T}WSW^{\mathsf T}x,\qquad
S_{kk}=0,\quad S_{kl}=u_i u_j
\quad(\{i,j\}=\{1,2,3,4\}\setminus\{k,l\}).
\]
The \(\sqrt2\) comes from \(y^2\lvert0\rangle=\sqrt2\lvert2\rangle\).
For the Schmidt-form target at probability \(P>0\), the coefficient
matrix \(WSW^{\mathsf T}\) has two off-diagonal \(2\times2\) blocks
on pairs \((1,3)\) and \((2,4)\), with respective magnitudes
\(a=\sqrt{P/2}\cos\alpha\) and \(b=\sqrt{P/2}\sin\alpha\).
Its singular values are \(a,a,b,b\).

Suppose \(s>0\). Full rank of the target forces \(W\) and \(S\) to be
invertible, so \(n<1\). If some \(u_i=0\), then all entries of \(S\)
outside row and column \(i\) vanish, and \(\operatorname{rank}S\le2\).
Thus \(u_i>0\) for each \(i\). Set \(D=G^{1/2}\) and \(T=DSD\).
The polar decomposition \(W=ZD\), with \(Z\) unitary, gives
\(WSW^{\mathsf T}=ZT Z^{\mathsf T}\). Unitary congruence preserves
singular values, and \(T\) is real symmetric, so the magnitudes of its
eigenvalues are \(a,a,b,b\).

Write \(p_0=\prod_i u_i>0\), \(\Lambda=\operatorname{diag}(u_i)\),
\(q_i=1/r_i\), and let \(\mathbf1\) be the all-ones vector. Since
\(S=p_0\Lambda^{-1}(\mathbf1\mathbf1^{\mathsf T}-I)\Lambda^{-1}\),
the inertia of \(S\) and of \(T\) is one positive and three negative
eigenvalues by real congruence. Also \(D^{-1}TD=SG\) and
\[
\frac{\Lambda S G \Lambda^{-1}}{p_0}
=(\mathbf1\mathbf1^{\mathsf T}-I)
  \bigl(\operatorname{diag}(q)-\mathbf1\mathbf1^{\mathsf T}\bigr)
=-\operatorname{diag}(q)+\mathbf1(q-3\mathbf1)^{\mathsf T}.
\tag{1}
\]
In particular \(\operatorname{tr}T=-12p_0\) and
\(\det T=\det(S)\det(G)=-3p_0^2(1-n)\).
Here \(\mathbf1\mathbf1^{\mathsf T}-I\) has determinant \(-3\),
\(\det\Lambda=p_0\), and \(G\) has eigenvalues \(1,1,1,1-n\).

## 2. The repeated negative eigenvalue fixes the herald row

The inertia and paired singular values imply the signed spectrum
\((-\mu,-\mu,-\nu,+\nu)\), where \(\{\mu,\nu\}=\{a,b\}\) as a multiset.
This includes the Bell case \(\mu=\nu\). The trace gives \(\mu=6p_0\).
The eigenspace of \(T\) at \(-6p_0\) has dimension at least two.
By (1), this is also the dimension of the eigenspace of the matrix on
the right of (1) at \(-6\). Any vector \(z\) in that space obeys
\[
(q_i-6)z_i=\sum_j(q_j-3)z_j\qquad\text{for each }i.
\]
If all \(q_i\ne6\), the shared scalar on the right determines every
coordinate, giving dimension at most one. If \(m\) of the \(q_i\) are
6, their equations force that scalar to zero. The remaining
coordinates vanish and the \(m\) free coordinates have sum zero since
\(6-3=3\). The dimension is \(m-1\). Hence at least three of the
\(q_i\) equal 6. In the Bell case the dimension is three and all four
equal 6.

Let \(r_1=r_2=r_3=1/6,\ r_4=t\), with \(0<t<1/2\) from positivity
and \(n<1\). Then \(\mu^2=36p_0^2=t/6\). Using
\(-\mu^2\nu^2=\det T\) gives \(\nu^2=(1-2t)/24\). Therefore
\[
P=2(\mu^2+\nu^2)=\frac{1+2t}{12},\qquad
s=\frac{\min\{4t,1-2t\}}{1+2t}.
\]
Solving the expression for \(s\) on \(t\le1/6\) and \(t\ge1/6\)
gives the two stated values of \(t\) and \(P\). Since \(1+s\le2-s\),
the high branch yields the upper bound. This deduction uses every
complex \(U\) after its input phases have been gauged.

## 3. Explicit attainment for both branches

Use the four real row vectors
\[
e=(1,1,1,0)/\sqrt3,\quad f=(0,0,0,1),\quad
v=(1,-1,0,0)/\sqrt2,\quad w=(1,1,-2,0)/\sqrt6.
\]
For \(0<t<1/2\), let \(h=\sqrt t,\ g=\sqrt{1-2t}\). Choose the
five rows of \(V\) in physical mode order as
\[
e/\sqrt2-hf,\quad (v+iw)/\sqrt2,\quad gf,\quad
(-v+iw)/\sqrt2,\quad e/\sqrt2+hf.
\]
The first and fifth rows together contribute the projector onto
\(e\) plus \(2h^2\) times the projector onto \(f\) to
\(V^\dagger V\). The third row contributes \(g^2\) times the projector
onto \(f\). The other two rows contribute the projectors onto \(v,w\).
Thus \(V^\dagger V=I\). The fifth input column completing \(U\)
can be \((g/\sqrt2,0,\sqrt2h,0,-g/\sqrt2)^{\mathsf T}\).

On the input subspace spanned by \(e,f\), the matrix \(S\) in this
basis is
\(\left(\begin{smallmatrix}2\mu&1/(2\sqrt3)\\1/(2\sqrt3)&0\end{smallmatrix}\right)\),
with \(\mu=h/\sqrt6\). The other two basis vectors span an
orthogonal invariant subspace on which \(S=-\mu I_2\).
In the signal basis, rows 1 and 3 act on the first block as
\(\left(\begin{smallmatrix}1/\sqrt2&-h\\0&g\end{smallmatrix}\right)\),
giving zero diagonal and off-diagonal \(g/\sqrt{24}\) under
congruence. Rows 2 and 4 give zero diagonal and off-diagonal
\(\mu\) on the second block. The conditional state is therefore
\[
\frac{g}{\sqrt{12}}\lvert1010\rangle+\frac{h}{\sqrt3}\lvert0101\rangle .
\]
Choose the corresponding \(t\) above, and exchange the two rails in
both qubits if the second amplitude is larger. This realizes both
branches and the Bell endpoint. The separate permanent calculation
in `7 checks all ten amplitudes symbolically.

## 4. Product-state endpoint

Unitary rail rotations reduce any pure product target to
\(\lvert1010\rangle\). An upper bound for producing this target is the
probability \(\Pr(N=2)\) of the herald alone, where \(N\) is the output
photon number in the detected mode. For \(e_k(r)\) the \(k\)-th
elementary symmetric polynomial of the four \(r_i\), one has
\(\mathbb E\binom{N}{k}=k!\,e_k(r)\). Indeed, the \(k\)-th power of
the detector annihilation operator acting on the input has \(k!\)
terms of equal coefficient for each subset of \(k\) distinct
occupied inputs, and different subsets leave orthogonal states.
Squaring the norm and dividing by \(k!\) gives the binomial moment.
For \(N\in\{0,1,2,3,4\}\) the indicator of \(N=2\) is
\(\binom{N}{2}-3\binom{N}{3}+6\binom{N}{4}\). Hence
\[
\Pr(N=2)=2e_2(r)-18e_3(r)+144e_4(r).
\tag{2}
\]

At fixed sum \(n\in[0,1]\), the symmetric multi-affine polynomial
(2) attains its maximum on the compact simplex. Among maximizers
take one with as few positive coordinates as possible. With two
positive coordinates \(x,y\) and the others fixed, (2) takes the
form \(A+B(x+y)+Cxy\). If \(C\le0\), replacing \(x,y\) by
\((x+y,0)\) improves the value or violates minimality of the
support. If \(C>0\), replacing an unequal pair by
\(((x+y)/2,(x+y)/2)\) improves it. Thus all positive coordinates of
the chosen maximizer are equal. The \(n=0\) case gives zero.

| Positive entries | Value with equal positive entries | Maximum on \(0\le n\le1\) |
|---|---:|---:|
| 1 | \(0\) | \(0\) |
| 2 | \(n^2/2\) | \(1/2\) |
| 3 | \(2n^2(1-n)/3\) | \(8/81\) |
| 4 | \(3n^2/4-9n^3/8+9n^4/16\) | \(3/16\) |

For support 3 the maximum occurs at \(n=2/3\) by differentiation.
For support 4 the derivative is
\(n[36(n-3/4)^2+15/4]/16\), so the maximum occurs at \(n=1\).
This bounds any product-state success by \(1/2\). For attainment,
route occupied inputs 1 and 2 directly to outputs 1 and 3. Mix the
other two inputs on a balanced beam splitter with outputs 2 and 5.
The two photons leave that splitter bunched, with probability \(1/2\)
in output 5. That event leaves \(\lvert1010\rangle\) in the signal.

## 5. Fixed-output Pauli feed-forward corollary

With four fixed signal output modes and five modes total, exactly
two detected photons leave one possible herald vector, \((2)\) on
the remaining mode. A Pauli correction chosen for that outcome is
a fixed local unitary on the signal and can be absorbed into \(U\).
Relabeling which single mode is detected also leaves the bound
unchanged. Thus the Bell optimum is \(1/9\) when all two-photon
patterns of this static measurement and Pauli corrections after it
are allowed. This corollary concerns one \(U(5)\) followed by terminal
PNR and then correction. Intermediate detection with further optical
interactions, additional detector modes or distinct temporal
measurement modes require a separate bound.

## 6. Five photons in five modes

Paesani et al.'s qudit Bell circuit uses \(2d+1\) modes, with one
single photon per input and a herald of \(2d-1\) photons in one
output mode. Their Fig. 1(b) and Eq. (S19) give an achievable
probability \(d(2d-1)!/(2d+1)^{2d-1}\). At \(d=2\) this is
\(12/125\) for the five-mode Fourier interferometer. The output
mode pairing can be relabeled to the same \(\lvert\Phi(\pi/4)\rangle\)
as above. [Paesani et al., Fig. 1(b) and Eq. (S19)](https://arxiv.org/pdf/2105.02748).

**Theorem.** For input \(\lvert11111\rangle\) and a terminal herald
of exactly three photons in output mode 5, the possible positive exact
Bell success probabilities under a static passive \(U(5)\) are
\(12/125\) and \(9/125\). They require, respectively, herald row
weights \((1/5,1/5,1/5,1/5,1/5)\) and
\((1/10,1/10,1/10,1/10,3/5)\) up to permutation.

**Reduction.** Gauge the phases of all five columns as before.
Now \(U=[W;u^{\mathsf T}]\) with \(W\) of size \(4\times5\) and
\(\sum_i r_i=1\). The same expansion, with three herald creation
operators, gives \(\sqrt{6}\,x^{\mathsf T}WSW^{\mathsf T}x/2\).
Here \(S\) has size \(5\times5\) and
\(S_{ij}=\prod_{k\ne i,j}u_k\) for \(i\ne j\), with diagonal zero.
An exact Bell state gives \(WSW^{\mathsf T}\) four equal positive
singular values \(\sigma\), with \(P=12\sigma^2\). If any \(u_i=0\),
\(S\) is supported on row and column \(i\), giving rank at most two.
Hence \(u_i>0\). Set
\(p_0=\prod_{i=1}^5 u_i\), \(\Lambda=\operatorname{diag}(u_i)\), and
\(\Pi=I-uu^{\mathsf T}\). As before,
\(S=p_0\Lambda^{-1}(\mathbf1\mathbf1^{\mathsf T}-I)\Lambda^{-1}\).

Let \(R\) have real orthonormal rows spanning \(u^\perp\), so
\(R^{\mathsf T}R=\Pi\). Unitarity gives \(W^\dagger W=\Pi\) and
\(WW^\dagger=I_4\), so \(W=ZR\) with the unitary \(Z=WR^{\mathsf T}\).
The real symmetric compression \(T=RSR^{\mathsf T}\) therefore has
eigenvalue magnitudes \(\sigma\). The quadratic form of \(S\) has
only one positive direction in its inertia. Its restriction to
\(u^\perp\) has at most one positive eigenvalue, since a positive
definite subspace of dimension two for the restriction would also
be one for \(S\). Its trace is
\[
\operatorname{tr}T=\operatorname{tr}(\Pi S)
=-u^{\mathsf T}Su=-20p_0 .
\]
The last equality follows from
\(\Lambda^{-1}u=\mathbf1\). Thus the four-negative case has
\(\sigma=5p_0\), and the one-positive case has \(\sigma=10p_0\).

**Multiplicity.** A compression eigenvector in \(u^\perp\)
satisfies \(\Pi Sx=\lambda x\). Write \(x=\Lambda y\) so
\(\sum_i r_i y_i=0\), and put \(\ell=\sum_i y_i\). The identity
\[
\Lambda\Pi S\Lambda =
p_0\big[(\mathbf1-4r)\mathbf1^{\mathsf T}-I\big]
\]
follows by multiplying \((I-r\mathbf1^{\mathsf T})\)
by \((\mathbf1\mathbf1^{\mathsf T}-I)\). The eigenvalue equation
at \(\lambda=-a p_0\) is
\[
(1-a r_i)y_i=(1-4r_i)\ell \qquad \text{for each }i .
\]
For \(a=5\) or \(10\), if the left coefficients are all nonzero
then the eigenspace has dimension at most one. If \(m\) of the
coefficients vanish, the corresponding \(r_i=1/a\) have
\(1-4r_i\ne0\), forcing \(\ell=0\). The other coordinates vanish
and the remaining coordinates have sum zero, which also enforces
\(\sum_i r_i y_i=0\). The dimension is \(m-1\).
For the four-negative case \(m=5\), so \(r_i=1/5\) for all \(i\).
Then \(12\sigma^2=12\cdot25(1/5)^5=12/125\).
For the one-positive case \(m=4\), so four weights are \(1/10\)
and the fifth is \(3/5\). This gives
\(12\sigma^2=12\cdot100(1/10)^4(3/5)=9/125\).

**Attainment.** Both rows have the form
\((\sqrt{r_*},\sqrt{r_*},\sqrt{r_*},\sqrt{r_*},\sqrt{t_*})\).
Let \(e=(1,1,1,1,0)/2\), \(f=(0,0,0,0,1)\), and define
\[
v=(1,-1,0,0,0)/\sqrt2,\quad w=(0,0,1,-1,0)/\sqrt2,\quad
z=(1,1,-1,-1,0)/2,\quad d_0=\sqrt{t_*}e-2\sqrt{r_*}f .
\]
These four vectors \(v,w,z,d_0\) form a real orthonormal basis of
\(u^\perp\). The first three have compression eigenvalue
\(-p_0/r_*=-\sigma\), since each is supported in the first four
coordinates and sums to zero. By symmetry of the compression
\(d_0\) is another eigenvector. The trace gives its eigenvalue
\(-\sigma\) in the uniform case and \(+\sigma\) in the other case.
For signal rows 2 and 4 take \((v+iw)/\sqrt2\) and
\((-v+iw)/\sqrt2\), respectively. For rows 1 and 3 take
\((d_0+iz)/\sqrt2,(-d_0+iz)/\sqrt2\) in the uniform case or
\((d_0+z)/\sqrt2,(d_0-z)/\sqrt2\) in the other case. The fifth row
is \(u^{\mathsf T}\). The row changes in each pair are unitary.
In both cases they transform the corresponding signed diagonal
block into the off-diagonal block with entries \(+\sigma\).
This yields the same two positive Bell amplitudes \(\sqrt{6}\sigma\)
with no leakage. The exact Fock-space check below verifies both
unitaries independently.

## 7. Verification and scope of the literature search

- Numerical challenge before the exact check used the existing
  `r2_reduced.py` with 36 starts each at \(1,8,20,32,44,45\) degrees,
  seed 1027. The reported high branch was matched at \(8,20,32,44\)
  degrees to within \(4\times10^{-15}\) in probability. At \(1^\circ\)
  the run reached the low branch (\(0.08334602637\)); at \(45^\circ\)
  the optimizer only returned a near-zero candidate in this batch.
  A short numerical stress test on 500 generic herald rows matched
  the rank-one spectrum, trace and determinant to
  \(1.3\times10^{-15}\) absolute error. A random scan of 5,000
  rows in (2) stayed below \(1/2\), and the balanced row met it.
  These floating-point checks are diagnostics. The numerical run
  requested `nice -n 10`, which returned a setpriority permission
  warning while the single-threaded search completed.
- For five photons, a separate numerical challenge built the
  compression using a QR basis for \(u^\perp\). Across 500 generic
  herald rows the trace and eigenvector identities agreed to
  \(4\times10^{-14}\) absolute residual. The singular-value gap
  search used 64 random starts with a relative residual threshold
  \(10^{-7}\). Of those, 15 returned candidates near \(12/125\) and
  41 near \(9/125\), with probability deviations below \(6\times10^{-10}\).
  These calculations only test the reduction and look for
  counterexamples. The exact classification comes from `6.
- `codex_exact_check.py` verifies (1), the trace and determinants,
  and the factored characteristic polynomial of the normalized
  rank-one matrix for \(q=(6,6,6,q_4)\). It independently sums the
  permanent terms for each herald-and-signal occupation,
  including repeated output rows and their factorial normalization.
  It verifies the entangled isometry and all ten amplitudes
  symbolically in \(h,g\), checks both probability formulas, and
  verifies the product bound's one-variable polynomials and exact
  product isometry. It checks the symbolic five-photon compression
  and all ten conditional Fock amplitudes for both five-photon
  unitaries. Run
  python3 -B codex_exact_check.py`.
  SymPy 1.14.0 was already installed. Context7 was quota-limited,
  so the version-tagged official matrix implementation was used
  for API reference. [SymPy 1.14.0 source](https://github.com/sympy/sympy/blob/sympy-1.14.0/sympy/matrices/matrixbase.py).
- Review status. This is a complete algebraic draft with executable
  exact checks of the identities and constructions. The inequality
  and eigenspace argument are written above for manual review. Lean
  formalization and external model review are pending. The Astra
  wrapper invokes a hosted model and was skipped under the no-upload
  instruction.

### Literature search log · 2026-11-26

The [original Bell circuit](https://arxiv.org/abs/2105.06306) and
[Gubarev `5.2](https://arxiv.org/pdf/2108.09336) cover the Bell
endpoint. Gubarev gives numerical evidence for the apparent five-mode
optimum and reports a six-mode \((1,1)\) circuit exceeding \(2/27\)
by about 5%. The [Forbes et al. review](https://arxiv.org/html/2502.00982)
describes the pure-target comparison as simulated and also records the
five-photon/five-mode Fourier circuit. The 2026 preprint
[Limits of heralded photonic Bell-state generation in the presence of loss](https://arxiv.org/html/2608.01549)
analyzes specified lossy circuit architectures and uses \(1/9\) for the
ideal five-mode Bell architecture. These sources give supporting
constructions or numerical evidence for overlapping cases. The
programmable curve in arXiv:2204.08788v2 includes the value \(1/6\)
of that design at the product endpoint.

Representative queries, with public research terms only:

- arXiv and citing-work keywords: `"2204.08788" "heralding" upper bound analytic proof 2024 2025 2026 arXiv`,
  `heralded Bell state generation four photons six modes 2/27 3/16 optimal all detection patterns feed forward linear optics 2025 2026 proof`.
  The original proposal, experiment, Gubarev and the loss preprint
  were the closest matches.
- Zenodo: `site:zenodo.org heralded Bell linear optics four photons five modes two qubit 1/9 optimality proof`,
  `site:zenodo.org "programmable heralded" OR "heralded Bell" "linear optical" success probability optimality`.
  The indexed results yielded no matching public proof.
- GitHub: `site:github.com "2204.08788" OR "2105.06306" heralding five modes optimality site:github.com/openai/math OR site:github.com`,
  `github.com/openai/math heralded linear optics bell state optimal probability 1/9`.
  The OpenAI Math overview and unrelated Bell-check code were returned,
  with no matching proof.
- Other indexes and author listings: `"five-mode" "two-qubit" "heralding" "optimality" site:preprints.org OR site:openreview.net OR site:hexagonmath.org OR site:researchgate.net OR site:scholar.google.com OR site:quantum.msu.ru`,
  `"2204.08788" Fldzhyan Saygin heralded generation author publications quantum optics`.
  ResearchGate and author-index results led to existing papers and
  reviews. This was a public indexed search with targeted source
  reading, and coverage of those indexes and the citation graph
  was incomplete. No matching global proof or two-branch
  classification was located in the inspected sources.
- For the five-photon bound: `arxiv Paesani heralded high-dimensional photonic quantum entanglement 5 photons 5 modes Bell 12/125 global optimal proof 2024 2025 2026`,
  `"12/125" "Bell" five photon optimal upper bound linear optical heralding proof site:arxiv.org OR site:zenodo.org OR site:github.com`,
  and the same probability and state keywords with filters for
  Preprints.org, OpenReview, Hexagon, ResearchGate, Google Scholar
  and OpenAI Math. The sources located for this case report the
  Fourier construction and its probability. No matching global
  bound or two-branch classification was located.

**Next direction.** Treat four photons in six modes with two
detector rows. The split herald \((1,1)\) replaces a single
product by a symmetrized product of the two entries of those
rows in the complementary input pair. A bound for that case
should keep track of simultaneous feasibility with the two
bunched heralds \((2,0)\) and \((0,2)\) if Pauli correction is
available.
