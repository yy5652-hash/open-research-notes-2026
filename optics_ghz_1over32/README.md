# Optimal six-photon GHZ heralding in twelve passive optical modes

Yi Yu (New York University)

## Abstract

The Varnava–Browne–Rudolph and Bartolucci constructions achieve \(1/32\) for six-photon GHZ heralding. We prove the matching bound for the total probability of all Pauli-correctable outcomes of one twelve-mode interferometer. The proof combines a rail-support classification, exact algebraic exclusions and a summed determinant bound. [Varnava–Browne–Rudolph](https://arxiv.org/abs/quant-ph/0702044) · [Bartolucci et al.](https://arxiv.org/abs/2106.13825)

## Problem and source

Six indistinguishable single photons occupy distinct inputs of a passive \(U(12)\), with vacuum in the other six modes. Retain six signal modes for three fixed dual-rail qubits and number-resolve six herald modes. A positive record succeeds when its normalized signal is \((|x\rangle\pm|\bar x\rangle)/\sqrt2\) for a complementary pair of three-bit strings, up to global phase. The record determines the local Pauli correction. The optimization sums over all such records. [Hartnett et al., §V](https://arxiv.org/html/2508.16505v2)

## Result and proof sketch

**CERTIFIED NUMERICAL.** The exact maximum is \(1/32\). For a successful record the occupied signal block \(A\) is invertible by independence of the six target partial derivatives. Squarefreeness after pulling back the cubic target places each column of \(A^{-\mathsf T}\) in the target's singular locus, where it has at most one rail on each side of the accepted complementary pair. Repeated-detector heralds are excluded by the contraction and polynomial tests. The catalog for a fixed target-side representative has 373 rail-support types. Block and earlier component arguments cover 244. Of the remaining 129, exact pivot, four-column and six-cycle certificates exclude 124. [Support and collision reductions](THEORY.md) · [Earlier component bounds](CODEX_ROUND.md) · [Final census](CODEX_ROUND2.md)

The five remaining types have a fixed complementary partition \(I,J\) of the occupied inputs. For a successful detector triple \(t\), the coefficient \(\lambda_t\) of either target monomial satisfies \(|\lambda_t|^2=|\det A|\,|\det B[t,I]\det B[t,J]|\), where \(B\) is the occupied herald block. Cauchy–Schwarz and Cauchy–Binet sum these products over the distinct triples. With \(G=A^\dagger A\) and \(D=I-G\), the total is at most \(2\sqrt{\det G\det D_I\det D_J}\). Fischer's inequality and \(z(1-z)\le1/4\) on \([0,1]\) for the six eigenvalues of the two principal signal blocks give the bound \(1/32\). An explicit occupied isometry gives eight exact heralds, each of probability \(1/256\).

## Prior work and open scope

The attaining value predates this proof and Hartnett et al. reported numerical evidence for the matching converse. The global bound here applies to static passive dual-rail optics and the specified Pauli feed-forward. Broader optical models and end-to-end formal verification are outside its scope. The first-round proof corrections are recorded in the included review and the final proof incorporates them. [Hartnett et al.](https://arxiv.org/html/2508.16505v2) · [Earlier review and corrections](REVIEW_codex_astra_r1.md)

## Reproducing the checks

From the bundle root run `python3 -B codex_rank_filter.py --all`, `python3 -B codex_sparse_pivot.py`, `python3 -B codex_round2_verify.py`, `python3 -B codex_cycle_gale.py` and `python3 -B codex_cycle360.py`. With SymPy installed, `python3 -I -B verify_21.py` replays the two-plus-one collision exclusion and can take longer than the short verification runs. The other scripts import `codex_verify.py` for shared routines. Its standalone queue-ranking mode needs a historical exploratory screen, which is outside the proof. The witness check is part of `codex_round2_verify.py`.

## AI use

These notes were produced with AI tools: OpenAI Codex (GPT models) for drafting proofs, numerics and literature search, and Claude Code (Anthropic) for coordination, checking and editing. Each positive claim was checked by an independent second-model review and by the accompanying scripts.

## License

Text and code: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).
