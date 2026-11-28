# A 73-T informationally complete measurement on 37 qubits

Yi Yu (New York University)

## Abstract

A fixed Clifford+\(T\) measurement on 37 signal qubits with 73 stabilizer ancillas is informationally complete using 73 \(T\) gates. This refutes the conjectured necessity of \(2n\) gates. We also give reviewed restrictions on a possible 15-gate measurement on eight qubits.

## Problem and source

A fixed circuit takes an arbitrary \(n\)-qubit input and stabilizer ancillas, then performs a computational-basis readout. Informational completeness means that the outcome probabilities determine every signal Pauli expectation. Lo Monaco et al. construct a measurement with \(2n\) \(T\) gates and conjecture this number is necessary. [Lo Monaco et al., §V, Conjecture 2](https://arxiv.org/html/2510.00157v2#S5)

## Results and proof sketch

**PROVED.** With \(t=73\), let \(B=\{I,X,Y\}^{t}\) in the phase-free Pauli space \(\mathbb F_2^{2t}\). For an isotropic subspace \(H\) of rank \(j\), let \(Q=H^\perp/H\), \(d=2^{t-j}\), and call a class missing if it has no representative in \(B\). Adjoining a nonzero class \(h\) merges the pairs \(\{x,x+h\}\) in \(h^\perp\). Over all choices of \(h\), the new missing counts sum to the number of distinct unordered commuting pairs in the old missing set. The symplectic-character matrix has square \(d^2I\). Its spectral bound therefore gives some extension with at most \(\lfloor m(m+d-2)/(4(d^2-1))\rfloor\) missing classes if the old count is \(m\). Starting at \(4^{73}-3^{73}\), 36 exact iterations give zero. Selecting the first permitted extension at each step specifies a rank-36 \(H\) by a finite rule.

Identify the 37-qubit signal Pauli space symplectically with \(Q\). Lift this identification to the commuting pairs of signal and ancilla Paulis, a maximal commuting space. A fixed Clifford brings a generating basis to the computational readout. Prepare each ancilla in \(T|+\rangle\). For every signal Pauli a lift in \(B\) has known nonzero ancilla expectation, so a signed parity of the same outcome record yields its signal expectation.

**PARTIAL.** An eight-qubit solution with 15 \(T\) gates has at most two disjoint weight-three stabilizer supports in the reviewed quotient model. If two exist, their residual joint restriction rank is at most three. At equality each ordinary site has rank at most one on the common kernel. In the three-site repetition branch no three rank-two dual coordinate planes form a direct sum. The proof uses a nine-site covering lemma on a five-bit shift space. A center covers every shift if it matches the shifted value in some coordinate. The finite certificate exhausts the exceptions for eight sites, checks the attainable parity and radical-plane syndromes, and uses reserved blocks to complete the required global syndrome. [Fiber and quotient proof](CODEX_ROUND14.md)

## Prior work and open scope

The \(2n\)-gate upper bound is due to Lo Monaco et al. Classical covering and remoteness provide related methods. The first violating size remains in \([8,37]\), and the eight-qubit optimum remains 15 or 16. The finite selection rule proves existence at 37 qubits. Its 36 generator rows remain unevaluated. [Source construction](https://arxiv.org/html/2510.00157v2#S5) · [Cameron and Gadouleau on remoteness](https://arxiv.org/abs/1110.2028)

## Reproducing the checks

Run `python3 -I -B round1_certificate.py` for the integer bounds. For the eight-qubit restriction, compile `round14_fibers.cpp` with `clang++ -std=c++17 -O3 round14_fibers.cpp -o round14_fibers`. Then run `./round14_fibers --profiles | python3 -I -B round14_replay.py` with pipeline failure checking enabled. The arithmetic replay checks 212 eight-site profiles and 16,960 radical-plane tests.

## AI use

These notes were produced with AI tools: OpenAI Codex (GPT models) for drafting proofs, numerics and literature search, and Claude Code (Anthropic) for coordination, checking and editing. Each positive claim was checked by an independent second-model review and by the accompanying scripts.

## License

Text and code: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).
