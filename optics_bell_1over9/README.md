# Exact Bell and Schmidt-state heralding probabilities in five optical modes

Yi Yu (New York University)

## Abstract

Fldzhyan, Saygin and Kulik supplied the four-photon Bell value \(1/9\) and the attainable Schmidt curve. We classify every positive exact success probability in the corresponding static five-mode model. With five occupied inputs and a three-photon herald we also exhaust the exact Bell probabilities, including the previously known Fourier value \(12/125\). [Four-photon circuit](https://arxiv.org/abs/2105.06306) · [Programmable circuit](https://arxiv.org/html/2204.08788v2) · [Five-photon Fourier circuit](https://arxiv.org/pdf/2105.02748)

## Problem and scope

Retain four signal modes in two fixed dual-rail pairs and number-resolve the fifth mode. Use indistinguishable photons, a static passive \(U(5)\), and exact conditional output \(\sqrt{1-s}|00\rangle+\sqrt s|11\rangle\) up to global phase and rail bases, with \(0\le s\le1/2\). Four occupied inputs have one vacuum input and require two detected photons. Five occupied inputs require three detected photons, and we consider their Bell target. No signal leakage is allowed.

## Results and proof sketch

**PROVED.** With four photons and \(0<s\le1/2\), the possible positive exact probabilities are \(1/[6(1+s)]\) and \(1/[6(2-s)]\), both attained. At \(s=1/2\) they merge at \(1/9\) and all four occupied herald intensities are \(1/6\). At \(s=0\) the maximum is \(1/2\).

Gauge the occupied herald amplitudes \(u_i\) to be nonnegative. Expanding the creation polynomial gives the heralded quadratic form \(WSW^{\mathsf T}\), where \(W\) is the signal block and \(S_{ij}=\prod_{k\ne i,j}u_k\) off the diagonal, with zero diagonal. For positive entanglement the form has full rank, forcing all \(u_i>0\). Write \(W=ZD\) with \(Z\) unitary and \(D=(I-uu^{\mathsf T})^{1/2}\). The real symmetric \(DSD\) has one positive and three negative eigenvalues. The two Takagi values of the target must each occur twice. In particular a negative eigenvalue is repeated. The eigenvector equations give multiplicity one away from repeated herald weights and force three of those weights to be \(1/6\) in the repeated case. Matching the remaining two eigenvalues to the Schmidt ratio fixes the fourth weight and yields the two branches. Unit-modulus phases in the congruence turn the necessary spectrum into the target, and the exact checker verifies the witnesses. The product case follows by bounding two-herald probability by half the expected herald photon number, with attainment by a balanced splitter. [Classification proof](CODEX_ROUND.md) · [Bell endpoint proof](PROOF.md)

**PROVED.** With five photons, exact Bell success is possible at \(12/125\) and \(9/125\) only. The corresponding herald intensities are \((1/5,1/5,1/5,1/5,1/5)\) and \((1/10,1/10,1/10,1/10,3/5)\), up to permutation. Compress \(S\) to \(u^\perp\). Its four eigenvalues have common magnitude and at most one is positive. With \(p_0=\prod_i u_i\), the trace is \(-20p_0\), so the common magnitude is \(5p_0\) or \(10p_0\). A negative eigenvalue \(-ap_0\) of multiplicity at least three requires that all but at most one herald weight equal \(1/a\). The trace and normalization force the two intensity types. Exact row constructions attain both.

## Prior work and open scope

Fldzhyan, Saygin and Kulik gave the Bell witness, the upper curve, the product endpoint and its discontinuity. Both four-photon attainments follow from their adjustable circuit after extending its population identities and swapping rails. Paesani et al. gave the five-photon Fourier case. The contribution here is exhaustion over static \(U(5)\). Extra modes and other resource models are outside the proof. [Fldzhyan–Saygin–Kulik, Fig. 7 and §§V.1–V.2.1](https://arxiv.org/html/2204.08788v2#S5) · [Paesani et al., Eq. (S19)](https://arxiv.org/pdf/2105.02748)

## Reproducing the checks

With SymPy installed, run `python3 -I -B proof_check.py` and `python3 -I -B codex_exact_check.py`. The first writes `U_optimal_exact.txt` and checks the Bell amplitudes. Run it in a copy of the bundle to preserve the included witness.

## AI use

These notes were produced with AI tools: OpenAI Codex (GPT models) for drafting proofs, numerics and literature search, and Claude Code (Anthropic) for coordination, checking and editing. Each positive claim was checked by an independent second-model review and by the accompanying scripts.

## License

Text and code: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).
