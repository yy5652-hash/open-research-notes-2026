# Exact decoding and verification of the seven-qubit Yen–Hsu code

Yi Yu (New York University)

## Abstract

Rigby, Olivier and Jarvis established the seven-qubit codeword-stabilized maximum of 24. We decode Yen and Hsu’s Figure 3, verify the illustrated code exactly, and check that its specific graph has maximum 24. The figure therefore gives a valid \(((7,24,2))\) construction, while the text’s stated attainment of its upper bound would require 26. [Rigby–Olivier–Jarvis, §III-A](https://arxiv.org/abs/1907.04537)

## Problem and source

The ambient question asks for a dimension-25 distance-two code on seven qubits. We address a narrower question about the \(n=7\) example in Yen and Hsu. Their general upper-bound expression evaluates to \(\lfloor32(1-1/6)\rfloor=26\). Their text asserts attainment for the listed lengths, including seven, and describes the drawings as showing some codewords. [Yen and Hsu, pp. 2–3 and Fig. 3](https://arxiv.org/abs/0901.1353v1) · [Rains](https://arxiv.org/abs/quant-ph/9704043)

## Result and proof sketch

**CERTIFIED NUMERICAL.** All 24 drawings have the same graph, a cycle \(0-1-2-3-4-5-0\) with vertex 6 adjacent to 1 and 4. Decoding the fill markers gives 24 distinct words. The exact Knill–Laflamme check passes all 21 weight-one Pauli tests. The SAT instance for 24 words on the graph is satisfiable and the one for 25 is unsatisfiable.

With the leftmost bit assigned to vertex 0, the decoded words are

~~~text
0000000 1100000 0000110 1100110 0001010 0101011
1001011 1101010 0001100 0101101 1001101 1101100
0110000 1010000 0110011 1010011 0110101 1010101
0110110 1010110 0011001 1111001 0011111 1111111
~~~

For vertex \(i\), the graph maps the three weight-one Pauli errors to the binary differences \(e_i,\Gamma_i,e_i+\Gamma_i\), where \(\Gamma_i\) is its neighbor indicator. None vanishes on this graph. The checker forbids choosing two words with any such difference and constrains the chosen set's cardinality. Translating every word by a selected word preserves differences and puts zero in the code. The separate Gaussian-integer calculation applies each Pauli directly to the graph-basis vectors and tests for a scalar matrix in the code basis. The upper bound on the illustrated graph comes from the SAT check and holds even if some drawings were omitted.

## Prior work and open scope

The all-graph exclusion of 25 and 26 is Rigby, Olivier and Jarvis’s published result. The contribution here is the figure-level reconstruction and graph-specific check. The general seven-qubit \(((7,25,2))\) existence question remains outside this certificate.

## Reproducing the checks

Download the version-one PDF as `yenhsu_0901.1353.pdf`. Its SHA-256 is `d1cb1547619ad3459bd2f6c8fb8be8d71548a7ed45c47a6de0ca4305ff023e6c`. With PyMuPDF and Python-SAT providing CaDiCaL 1.5.3, run `python3 -I -B scripts/yen_hsu_check.py yenhsu_0901.1353.pdf` from the bundle root. [Version-one PDF](https://arxiv.org/pdf/0901.1353v1)

## AI use

These notes were produced with AI tools: OpenAI Codex (GPT models) for drafting proofs, numerics and literature search, and Claude Code (Anthropic) for coordination, checking and editing. Each positive claim was checked by an independent second-model review and by the accompanying scripts.

## License

Text and code: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).
