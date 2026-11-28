# The sharp Holz joint entropy at the GHZ endpoint

Yi Yu (New York University)

## Abstract

The sharp Holz two-output conditional entropy has a two-term square-root expansion at the GHZ endpoint. We give a pure three-qubit family with the same Taylor series in the square root of the score deficit, and compute its strictly positive, exponentially small entropy gap. The sharp curve is smooth and nonanalytic in that variable at the endpoint.

## Problem and source

Write \(\beta=\langle A_1B_+C_+-A_0B_--A_0C_--B_-C_-\rangle\), using half-sum and half-difference observables for \(B\) and \(C\). Let \(f(\beta)\) be the sharp \(H(A_0B_0\mid E)\) at exact score \(\beta\), in nats, in the normal tensor-product model. Grasselli et al. proposed the sharp curve and gave the maximal-score value. We use the reviewed CHSH, affine and Gibbs reduction of the replacement curve near its upper endpoint. [Grasselli et al., §3.2 and Appendices A and D](https://arxiv.org/html/2209.12828#S3.SS2)

## Result and proof sketch

**PROVED.** Set \(M=3/2\), \(\delta=M-\beta\), \(t_0=\tfrac12\ln3\), \(C=\tfrac78t_0^2\), and \(f_\star=\ln2+h_{\rm nat}(3/4)\), where \(h_{\rm nat}\) is binary entropy in nats. As \(\delta\downarrow0\),
\[
 f(M-\delta)=f_\star-2\sqrt{C\delta}
    -\left(\tfrac73-\tfrac{11}{7}t_0\right)\delta+O(\delta^{3/2}).
\]
The pure-state family has a same-score gap
\[
 f_{\rm p}(M-\delta)-f(M-\delta)
 =e^{-7/6}3^{-6/7}\exp[-\sqrt C/(2\sqrt\delta)](1+O(\sqrt\delta)).
\]

At support slope \(s\), isolate the top level of the four-level Gibbs exponent. In the optimizing parity sector, the rescaled top gap tends to \(1/2\) as \(1/s\to0\), and the other gaps tend to \(2\) and \(3/2\). The limiting score has a unique maximum at the two angular sine coordinates \(1/2,1/2\). The entropy reference then tends to \(t_0\). The angular Hessian and reference derivative are invertible, so the full and top-level-only optimizers are smooth and analytic, respectively, in \(1/s\), with matching jets. The top-level state is pure and stationary in the recording reference. Its outcome marginals are uniform by symmetry, so its Legendre transform is its achieved joint entropy. The first excited level gives a support gap \(3^{-5/4}e^{-s/2}(1+O(1/s))\). Evaluating the two support objectives at each other's optimizers bounds the gap. Applying the same comparison at the two slopes giving the same score gives the stated prefactor. The positive flat gap in \(\sqrt\delta\) implies nonanalyticity.

## Prior work and open scope

Earlier rounds of this work compared pure curves and identified the first-excited contribution. The endpoint result adds the coefficient of \(\delta\), the explicit same-score prefactor and the all-orders regularity conclusion. One-output Holz entropy concerns a different recording. The result is for the specified tensor-product model. Extension beyond it and end-to-end formal verification remain open here. [Original Holz analysis](https://quantum-journal.org/papers/q-2023-04-13-980/) · [Brown, Fawzi and Fawzi](https://arxiv.org/html/2106.13692)

## Reproducing the checks

Run `python3 -I -B verify_holz_endpoint_round13.py` to check the rational coefficients and the high-precision gap probes. The script checks a specified first-order parameter path. The global optimizer identification follows from the reviewed proof. [Endpoint derivation](CODEX_ROUND13.md) · [Sharp curve and support analysis](CODEX_ROUND12.md)

## AI use

These notes were produced with AI tools: OpenAI Codex (GPT models) for drafting proofs, numerics and literature search, and Claude Code (Anthropic) for coordination, checking and editing. Each positive claim was checked by an independent second-model review and by the accompanying scripts.

## License

Text and code: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).
