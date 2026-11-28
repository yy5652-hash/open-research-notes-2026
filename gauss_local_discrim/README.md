# An independent derivation of the optimal score in a squeezed-state discrimination circuit

Yi Yu (New York University)

## Abstract

The public proof in GitHub issue #28681, posted on November 10, 2026, already establishes the fixed-angle upper bound, its attainment and angle optimization. We give an independently developed derivation for the same symmetric beamsplitter and homodyne circuit, including the infinite-dimensional product-unitary bound and an explicit attaining feedback. [Earlier proof, steps 1–5](https://github.com/the-omega-institute/trureturing/issues/28681)

## Problem and source

The two equally likely inputs are \(\sqrt{1-\lambda^2}\sum_{n\ge0}(\sigma\lambda)^n|n,n\rangle\) with sign \(\sigma=\pm1\) and \(0<\lambda<1\). Each party mixes its mode with vacuum on a beamsplitter of common transmissivity \(T\), then measures the tapped position. The two parties share the record, use maximum-likelihood guessing and apply record-dependent product unitaries. The score weights squared fidelity with the true input state on correctly guessed branches. [So et al., §§III.2–III.3 and Appendix B](https://arxiv.org/html/2609.01373v1)

## Result and proof sketch

**PROVED.** Write \(r=\operatorname{atanh}\lambda\), \(c=\cosh(2r)\), \(s=\sinh(2r)\), \(q=1-T\), \(v=T+qc\), \(w=qs\) and \(d=\sqrt{v^2-w^2}\). The correct-guess probability is \(P=\frac12+\arcsin(w/v)/\pi\). The maximum score at this angle is \(2P\sin(\pi P)/(1+\sin(\pi P))\). The optimal angle reaches the unique root of \(\sin(\pi P)(1+\sin(\pi P))+\pi P\cos(\pi P)=0\) in \((1/2,1)\) when feasible, and otherwise attains the greatest feasible \(P\).

For sign \(\sigma\) the measured covariance is \((vI+\sigma wX)/2\), where \(X\) exchanges the two positions. The sign of the product of the measurements determines the likelihood and Gaussian wedge integration gives \(P\). The retained precision is \((q+Tc)I-\sigma TsX\). Its conditional center depends on the record. Centering using the guessed sign and scaling positions by \(\sqrt d\) puts each correctly guessed branch into a standard squeezed state with \(r'=\operatorname{atanh}(Ts/(q+Tc+d))\). Finite Schmidt truncation gives an overlap bound for any product unitary, even on infinite-dimensional local spaces. The explicit centering and dilation attain the squared overlap \(\operatorname{sech}^2(r-r')=2d/(v+d)\). The angle optimization follows from monotonicity of \(w/v\) in \(q\) and the strictly decreasing derivative numerator on \((1/2,1)\). At \(T=1\) a fixed tie guess gives score \(1/2\). At \(T=0\) the retained vacuum has fidelity \(1-\lambda^2\).

## Prior work and open scope

So et al. derived the symmetric achievable curve. The earlier public proof settles optimality for this circuit, including arbitrary product-unitary feedback. Other measurement architectures are outside the result. [Earlier proof](https://github.com/the-omega-institute/trureturing/issues/28681) · [Vidal, Jonathan and Nielsen, Schmidt overlap](https://arxiv.org/abs/quant-ph/9910099)

## Reproducing the checks

Run `python3 -I -B check_round1.py` for the 24 signed conditional covariance checks and 384 exact fidelity comparisons. These finite cases check the Gaussian algebra used by the proof.

## AI use

These notes were produced with AI tools: OpenAI Codex (GPT models) for drafting proofs, numerics and literature search, and Claude Code (Anthropic) for coordination, checking and editing. Each positive claim was checked by an independent second-model review and by the accompanying scripts.

## License

Text and code: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).
