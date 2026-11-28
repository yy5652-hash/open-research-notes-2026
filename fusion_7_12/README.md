# An exact five-mode fusion bound with one ancillary photon

Yi Yu (New York University)

## Abstract

A static passive five-mode interferometer with one ancillary photon achieves generalized Bell fusion with probability at most \(7/12\), matching the known construction. An exact integer certificate closes the high-support case. We give the orientation relaxation used to tighten that certificate.

## Problem and source

Two dual-rail qubits are each maximally entangled with an untouched reference. The two signal photons and one ancillary photon enter a passive \(U(5)\) and all five outputs are number-resolved. If \(K_y\) is the unnormalized two-reference coefficient matrix for outcome \(y\), obtained from transition permanents, positive success means \(K_yK_y^\dagger=(\|K_y\|_F^2/2)I\). The probability sums these records and allows record-dependent local bases. [Schmidt and van Loock, §III.1](https://arxiv.org/html/2410.20261v1#S3.SS1)

## Results and proof sketch

**CERTIFIED NUMERICAL.** The exact maximum is \(7/12\). Write \(x_i\) for ordered ancilla intensities and \(\delta_i\) for the imbalance of the two signal-rail weights at output \(i\). Analytic bounds cover at most three positive \(x_i\), high support with reciprocal successful doubles, and \(\sum_i|\delta_i|>1\). For high support with no reciprocal doubles, eliminate the off-diagonal rail inner products in the Bell equations for \(iij\). This gives necessary feasibility tests and upper mass bounds on boxes in the variables \((x_i,\delta_i)\). The exact spatial subdivision handles all remaining boxes. Box boundaries with zero tail go to the low-support theorem. The original proof gives the analytic and integer reductions. [Low support](CODEX_ROUND2.md) · [Reciprocal-pair identity](CODEX_ROUND7.md) · [Reciprocal bound](CODEX_ROUND8.md) · [Optical certificate](CODEX_ROUND9.md)

**PROVED.** On a nonreciprocal box let \(W_{ij}\) bound the scaled mass of \(iij\), \(C_i\) cap all mass from \(i\), and \(k_i\) bound the number of positive outgoing directions. Orient each unordered pair once. For a fixed orientation \(O\), let \(S_i(O)\) sum the largest \(k_i\) outgoing weights, padding with zeros. The relaxed optimum is \(\max_O\sum_i\min(C_i,S_i(O))\). Every feasible mass matrix extends to an orientation. Conversely the largest allowed entries in each row can be scaled uniformly down to its cap, attaining the row optimum simultaneously. The optical certificate uses \(k_i=2\) on boxes excluding zero rail imbalance at \(i\) and \(k_i=4\) otherwise. Exact replay closes the support-four root in 2,280,491 spatial nodes and the enclosing support-five root in 6,585,761 nodes. [Two-target bound](CODEX_ROUND23.md) · [Orientation replay](replay_codex_round25.py)

## Prior work and open scope

Bartolucci et al. supply the \(7/12\) attaining interferometer. With no outdegree restriction the relaxation is graph maximum budgeted allocation, as studied by Kalaitzis et al. Extra vacuum modes, adaptive optical circuits and end-to-end formal verification are outside the result. [Bartolucci et al., §VII.3](https://arxiv.org/html/2106.13825#S7.SS3) · [Kalaitzis et al., §§1 and 6](https://arxiv.org/html/1403.7519#S6)

## Reproducing the checks

From the bundle root, run `python3 -I -B replay_codex_round25.py` with a C++17 compiler supporting undefined-behavior sanitization. The driver builds the exact checker in a temporary directory and replays both roots.

## AI use

These notes were produced with AI tools: OpenAI Codex (GPT models) for drafting proofs, numerics and literature search, and Claude Code (Anthropic) for coordination, checking and editing. Each positive claim was checked by an independent second-model review and by the accompanying scripts.

## License

Text and code: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).
