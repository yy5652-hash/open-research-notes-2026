# Schmidt attainment on sparse Weyl supports and local optima in odd prime dimension

Yi Yu (New York University)

## Abstract

On a fixed singular-value orbit, a one-sided Weyl support with at most one pair-sum collision attains its largest fourth moment at a nonnegative Schmidt alignment. Every best alignment is a local maximum on the full orbit. Some Sidon alignments give suboptimal local maxima.

## Problem and source

For the \(p\times p\) coefficient matrix \(C\) of a bipartite pure state, define
\[
 F(C)=p^{-2}\sum_{v,w}|\operatorname{Tr}(C^\dagger W_v C W_w^\dagger)|^4
\]
using cyclic Weyl operators in prime dimension \(p\). The normalized moment is \(F(C)/\|C\|_F^8\). Its maximization on a fixed singular spectrum is equivalent to minimizing the second stabilizer Rényi entropy. The Schmidt-attainment hypothesis asks whether a nonnegative diagonal permutation always maximizes it. [Busoni, Gargalionis, Wallace and White, Hypothesis 1](https://arxiv.org/html/2603.09155v2#S3)

## Results and proof sketch

**PROVED.** For prime \(p\ge5\), let the row support be contained in \(S\subseteq\mathbb F_p\) in a Weyl eigenbasis with cyclic eigenphase labels, and assume the fixed spectrum has rank at most \(|S|\). If distinct unordered pairs from \(S\), including repeated elements, have at most one equal-sum collision, the maximum is attained by a nonnegative diagonal on \(S\). The same holds for column support. In particular every three-element support qualifies.

Fourier orthogonality identifies \(F\) with the unnormalized eight-vertex Gowers cube sum on \(\mathbb F_p^2\). Applying Gowers–Cauchy–Schwarz in the column coordinate bounds it by the diagonal score at the squared row norms \(q_i\). With at most one collision, no cube can have three nonzero increments. The diagonal expression is \(\sum_i q_i^4+6\sum_{i<j}q_i^2q_j^2\), plus \(12q_m^2q_a q_b\) if \(2m=a+b\), or \(24q_a q_b q_c q_d\) for a four-label collision. The best placement assigns the largest weights to the collision. The resulting function on sorted weights increases under majorization by adjacent derivative comparisons. The squared singular values majorize the squared row norms by Schur–Horn and give the attaining diagonal.

**PROVED.** Every best aligned diagonal is a local maximum on the full orbit. Strict midpoint convexity of the cube score makes the derivative along each distinct swap strictly negative. The resulting swap-gradient inequality controls the quadratic curvature of the positive semidefinite conjugation orbit. Off-diagonal contributions begin at fourth order. The polar-factor comparison extends the bound to the entire orbit, with diagonal phase ties allowed. An alignment supported on a Sidon set with at least three positive entries also has the local property, yet placing three amplitudes on an arithmetic progression adds a positive cube term. The set \(\{0,1,3\}\) provides rank-three examples at every prime \(p\ge7\).

## Prior work and open scope

Busoni et al. gave the aligned Fourier expression and reported local phenomena at composite dimension. Liu and Cui used the same swap-gradient and curvature mechanism for binary Pauli strings. The unrestricted global Schmidt-attainment problem at primes \(p\ge5\) remains open here. [Busoni et al., Appendix A](https://arxiv.org/html/2603.09155v2#A1) · [Liu and Cui, Appendix C](https://arxiv.org/html/2609.01993v2#A3)

## Reproducing the checks

Run `python3 -B codex_round9_check.py` from the bundle root with its bundled helper `codex_round8_check.py`. The exact checks cover collision formulas, fixed-rank orbit comparisons and Sidon examples. The inequalities on the whole stated families follow from the analytic proof.

## AI use

These notes were produced with AI tools: OpenAI Codex (GPT models) for drafting proofs, numerics and literature search, and Claude Code (Anthropic) for coordination, checking and editing. Each positive claim was checked by an independent second-model review and by the accompanying scripts.

## License

Text and code: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).
