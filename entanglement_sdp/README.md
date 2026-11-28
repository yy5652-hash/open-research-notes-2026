# The sharp exponent for midpoint entanglement of ordered qubit channels

Yi Yu (New York University)

## Abstract

For an ordered qubit-channel pair with serial Choi negativity \(s>0\), the optimal physical midpoint gain is at least \(s^{3/2}/48\). A full-rank family shows that the exponent \(3/2\) is optimal both for the physical gain and for the parallel PPT relaxation. We also give the normalization of the linear comparison and an identity-channel counterexample in trace-one units.

## Problem and source

For channels \(A,B\) put \(J_C=(\operatorname{id}\otimes C)(|\phi\rangle\langle\phi|)\) with normalized Bell ket \(\phi\), and \(s=-\lambda_{\min}(J_{BA}^{T_{\rm out}})\). Write \(\nu\) for the maximum negative of the least partial-transpose eigenvalue of a physical output of \(A\otimes B\). Let \(r\) be the minimum of \(\operatorname{Tr}(XJ_{A\otimes B}^{T_{B'}})\) over trace-one \(X\) that are PPT across input versus output. A pure input and test yield four times the corresponding product-projector objective, so \(-4r\ge\nu\). The trace-one comparison \(r\le-s/2\) fails for the identity pair, which has \(s=1/2\) and \(r=-1/8\). [Original work, Eqs. (19)–(22)](https://arxiv.org/html/2506.06089#S2)

## Results and proof sketch

**PROVED.** Every ordered pair with \(s>0\) obeys \(-4r\ge\nu\ge s^{3/2}/48\). In a positive qubit Sinkhorn form, a spin-flip and Kraus transpose transfer a serial Rayleigh gain \(\sigma\) to midpoint gain at least \(\sigma h/2\), where \(h=\det A(S)/\det S\) at a trace-two Sinkhorn source \(S\). With \(g=\nu/s\), this bounds the maximum leakage \(x\) into the low output eigenspace by \(x\le h\le2g\). Block positivity bounds the small-output part of the least serial eigenvector. A rank-one input effect orthogonal to its large component resets into the low output direction and costs at most \(25x/2\) in the serial Rayleigh quotient. Adding the reset with weight \(\eta\) and normalizing trace preservation raises the determinant ratio to at least \(\eta(1-x)/(1+\eta)^2\). The separable reset contributes a nonnegative partial-transpose score and can be removed in transferring a negative test back to the original pair. Choosing \(\eta\) to cost at most half the original serial gain gives \(g(s+25g)\ge(31/864)s\) in the small-leakage case. If \(g<\sqrt{s}/48\), that case applies and contradicts \(s\le1/2\). Approximation by a strictly positive channel and continuity extend the bound.

**PROVED.** The exponent is sharp. An exact full-rank family has \(s=\epsilon/4\), \(\epsilon=t^2/10^8\), and \(\nu\le-4r<9t\epsilon=720000s^{3/2}\) for \(0<t\le1/1000\). Its middle filters cancel in the serial channel. An affine perturbation shifts a serial PPT-boundary eigenvalue to \(-\epsilon/4\), while an exact PPT dual estimate bounds the parallel gain. No smaller exponent admits a uniform positive coefficient.

## Prior work and open scope

The qualitative serial-to-midpoint transfer and ordinary depolarizing regularization appear in Márquez González’s feasibility result. The sharp coefficients at \(s^{3/2}\) and the original random-trial pairing and implementation remain unresolved. [Feasibility result](https://arxiv.org/html/2609.18803#S3) · [Qubit Sinkhorn filtering](https://arxiv.org/html/1708.08208v2#S2)

## Reproducing the checks

Run `python3 -I -B codex_round16_exact.py` for the rational reset and determinant checks and `python3 -I -B codex_round12_exact.py` with SymPy for the ray margins and exact endpoint dual.

## AI use

These notes were produced with AI tools: OpenAI Codex (GPT models) for drafting proofs, numerics and literature search, and Claude Code (Anthropic) for coordination, checking and editing. Each positive claim was checked by an independent second-model review and by the accompanying scripts.

## License

Text and code: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).
