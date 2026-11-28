# Large-dimension design error for graph-sampled quantum circuits

Yi Yu (New York University)

## Abstract

Fletcher previously gave the initialized six-site counterexample to complete-graph optimality at fixed local dimension. We study the large-dimension limit instead. For locally initialized circuits we obtain the full limiting CP-order error and eventual complete-graph optimality. For circuits without initialization the leading gate count is governed by the edge-avoidance probabilities of vertex subsets. [Fletcher’s versioned proof](https://github.com/afletc-a11y/graph-sampled-quantum-circuit-counterexample/blob/40ecbc7b9a2be132c04a4035cae06f490b73046d/proof.md)

## Problem and source

On an \(n\)-vertex graph \(G\), sample edges uniformly with replacement and apply independent two-site Haar gates to local dimension \(q\). Write \(T_{G,s}\) for the \(t\)-moment channel after \(s\) gates, \(L\) for the product of single-site Haar twirls, and \(H\) for global Haar. The relative error \(E(M)\) is the least \(\epsilon\) with \((1-\epsilon)H\preceq_{\rm CP}M\preceq_{\rm CP}(1+\epsilon)H\). The initialized moment is \(T_{G,s}L\). [Belkin, Allen and Clark, §3.5, Conjecture 3](https://arxiv.org/html/2510.23726v2#S3.SS5)

## Results and proof sketch

**PROVED.** For fixed connected \(G\), \(n\ge3\), \(t\ge2\), and \(s\ge1\), set \(p_G(w)=|\{ij\in E(G):w_i=w_j\}|/|E(G)|\) for words \(w\in S_t^n\). Then
\[
\lim_{q\to\infty}E(T_{G,s}L)=\frac1{t!}\sum_{w\ {\rm nonconstant}}p_G(w)^s .
\]
In permutation-word coordinates the Gram matrix tends to the identity. An edge twirl retains words agreeing on that edge and the global twirl selects constant words. In the rescaled Choi representation the limiting operator norm is bounded by the sum of the nonnegative word coefficients, and the common Bell vector attains this bound. Averaging by vertex relabeling and using Jensen gives strict limiting error improvement on the complete graph for \(s\ge2\) against connected noncomplete graphs. At fixed \(n,t,\epsilon\) with \(0<\epsilon<1\), finitely many strict comparisons give eventual initialized gate-count optimality. Thresholding the limiting curve gives \((1/2+o(1))n\log n\) on complete graphs. Exact threshold ties can change the finite-\(q\) hitting time.

**PROVED.** For fixed connected \(G\), \(n\ge3\), \(t\ge1\) and \(0<\epsilon<1\), write \(a_U=|E(G[V\setminus U])|/|E(G)|\). Without initialization the gate count is
\[
2t\max_{\varnothing\ne U\subsetneq V,\ a_U>0}\frac{|U|}{-\log a_U}\,\log q+O_{G,t,\epsilon}(1).
\]
Histories avoiding \(U\) have weight \(a_U^s\) and retain an identity Choi factor there, giving the lower bound. Independent Haar invariance on the covered sites bounds the matching Choi contribution from above by a constant times \(a_U^s q^{2t|U|}\). Summing over the nonempty uncovered sets and adding the initialized error gives the upper bound.

## Prior work and open scope

Harrow and Mehraban studied the same complete-graph sampling scale. Dalzell, Hunter-Jones and Brandão obtained the sharp leading constant for anticoncentration. The fixed-\(q\) growing-\(n\) CP upper bound for \(t\ge3\) and general finite raw extremality for \(t\ge2\) remain open here. [Harrow–Mehraban](https://doi.org/10.1007/s00220-023-04675-z) · [Dalzell–Hunter-Jones–Brandão](https://arxiv.org/abs/2011.12277)

## Reproducing the checks

Run `python3 -I -B codex_round3_exact_check.py` for the small-system CP errors, avoidance rates and rational coverage identities.

## AI use

These notes were produced with AI tools: OpenAI Codex (GPT models) for drafting proofs, numerics and literature search, and Claude Code (Anthropic) for coordination, checking and editing. Each positive claim was checked by an independent second-model review and by the accompanying scripts.

## License

Text and code: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).
