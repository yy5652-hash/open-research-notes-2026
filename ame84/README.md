# Quadratic-phase obstructions for absolutely maximally entangled states of eight ququarts

Yi Yu (New York University)

## Abstract

Dihedral symmetry excludes absolutely maximally entangled states of eight ququarts in the flat quadratic-phase ansatz with two labeled bits per party, for arbitrary real phases. We give an explicit off-diagonal witness and reduce the real-phase existence problem for two other symmetry classes to finite congruences. Exact searches exclude cyclic and additive \(\mathbb F_8\)-translation symmetry on the eighth-phase grid.

## Problem and scope

An AME(8,4) state has density matrix \(I_{256}/256\) on every subset of four parties. Encode each party by bits \(A_p,B_p\) and use amplitudes \(2^{-8}\exp(2\pi i\sum_{i<j} t_{ij}x_i x_j)\), with weights defined modulo one. The symmetries here permute parties while preserving the bit labels. Terms within single parties are irrelevant to the balanced-cut test. [IQOQI Open Quantum Problems, Problem 35](https://oqp.iqoqi.oeaw.ac.at/?p=536)

## Results and proof sketch

**PROVED.** On a balanced cut, an off-diagonal entry indexed by bit strings \(x,x'\) on the retained side is a nonzero phase times \(2^{-16}\prod_j(1+e^{2\pi i\sum_i (x_i-x_i')t_{ij}})\), where \(j\) ranges over complement bits. All diagonals are \(1/256\). Thus for every nonzero ternary difference on each cut, at least one column form must equal \(1/2\bmod 1\). For the cut \(\{0,2,4,6\}\) take differences \(+1,-1,+1,-1\) on the \(A\) bits and zero on the \(B\) bits. For each odd party \(q\) the reflection \(p\mapsto2q-p\bmod8\) fixes its two columns and pairs opposite signs. Every column form is zero, giving an off-diagonal entry of magnitude \(1/256\).

**PROVED.** Choose one witnessing column per clause. The resulting integer system is \(Lt=\mathbf1/2\bmod1\). Smith normal form gives a solution with denominator dividing twice the last nonzero invariant factor whenever the system is consistent. That factor is at most any nonzero maximal-rank minor in absolute value. Hadamard bounds those minors by \(12^{15/2}\) for cyclic symmetry and \(8^{21/2}\) for additive translations, using the row squared-norm bounds 12 and 8. Reducing the numerator congruences modulo the power-of-two part of their denominator preserves the half-denominator right-hand side. Scaling to the fixed grid gives sufficiency of \(2^{27}\) and \(2^{32}\), respectively, for deciding existence in the two real-phase classes.

**CERTIFIED NUMERICAL.** Exact bit-vector searches returned UNSAT for both classes on the \(1/8\) grid. The review distinguishes these solver results from the much larger grids in the finite reduction.

## Prior work and open scope

Ball, Moreno and Simoens already exclude the binary-phase stabilizer layer. Wójcik et al. exclude the canonical ququart graph-state subclass. Higher-grid cases and the general AME(8,4) existence question remain open here. [Ball–Moreno–Simoens](https://arxiv.org/abs/2401.06618) · [Wójcik et al.](https://arxiv.org/html/2603.18193v3)

## Reproducing the checks

Use Python with NumPy, SymPy and Z3. From the bundle root run `python3 -B dih_lemma_check.py` and `python3 -B wg_sym.py 8 3 cyc 900`, then repeat the second command with `f8add` in place of `cyc`. The last argument is the solver timeout in seconds. Successful eighth-phase replays report `"result": "unsat"`. The ansatz and cut enumeration are in `wgraph.py`.

## AI use

These notes were produced with AI tools: OpenAI Codex (GPT models) for drafting proofs, numerics and literature search, and Claude Code (Anthropic) for coordination, checking and editing. Each positive claim was checked by an independent second-model review and by the accompanying scripts.

## License

Text and code: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).
