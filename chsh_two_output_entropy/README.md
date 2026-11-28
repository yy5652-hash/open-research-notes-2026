# Joint output entropy on the fixed-tensor CHSH score boundary

Yi Yu (New York University)

## Abstract

We determine the least joint conditional entropy of planar CHSH measurements attaining the maximum score of a fixed correlation tensor. The exact entropy formula separates unequal-singular-value blocks from the proposed flagged curve. An exact enclosure and a continuity estimate give an explicit exclusion region below the score maximum.

## Problem and scope

Take independent uniform binary inputs, CHSH score \(S=C_{00}+C_{01}+C_{10}-C_{11}=8\omega-4\), and \(k=S/(2\sqrt2)\). The target is the mean two-output entropy conditioned on a purifying adversary and on the inputs. In nats set \(\phi(x)=((1+x)\log(1+x)+(1-x)\log(1-x))/2\). The proposed curve \(F_0(k)\) is the tangent line from \((1/\sqrt2,0)\) followed by \(2\phi(k)-\phi(k/\sqrt2)\). Fix a planar tensor with singular values \(1\ge a\ge b>0\) and \(R=\sqrt{a^2+b^2}>1\). The cost is minimized over compatible quantum states as well as the permitted settings. [Bhavsar, Ragy and Colbeck, Lemma 1 and Conjecture 1](https://arxiv.org/html/2103.07504)

## Results and proof sketch

**PROVED.** At \(S=2R\) set \(z=ab/R\). The least cost is
\[
\phi(a)+\phi(b)-\tfrac14\{\phi(z+a-b)+2\phi(R-z)+\phi(z-a+b)\}.
\]
For \(a>b\) this is attained precisely when the setting overlaps have equal magnitude. It lies strictly above \(F_0(R/\sqrt2)\). Such a tensor at its score maximum cannot be a global single-block minimizer at the same intermediate score.

For fixed settings with signed cells \(x_{ij}=(-1)^{ij}C_{ij}\), the reduced cost is \(\phi(a)+\phi(b)-\frac14\sum_{ij}\phi(x_{ij})\). Convexity of relative entropy of dephasing permits averaging by complex conjugation and \(Y\otimes Y\) in singular frames. The two Bell parities then attain maximum spectrum entropy by independence. At the score maximum, Cauchy–Schwarz fixes the axes in terms of an orthogonal pair of Bob directions. For overlaps \(u,v\) and \(d=(a^2-b^2)/R^2\), the four normalized deviations have polynomial \((t^2-d^2)^2-4(uv)^2(t-1)^2\). The log integral for \(\phi\) shows that their entropy term is optimized by maximizing \((uv)^2\). The Gram determinant and AM–GM force equal overlap magnitudes and a rotation between the singular axis and its bisector attains them. The curve comparison uses the tangent and secant inequalities on this exact expression. On the equal-overlap orbit, rotating one Alice setting changes the entropy to first order and the score only to second order. A small change in \(b\) restores the exact score.

**CERTIFIED NUMERICAL.** If \(23/20\le R\le129/100\) and \(0\le1-S/(2R)\le10^{-6}\), the cost exceeds \(F_0(k)+1/3000\) nats. The rational rectangle bound supplies the margin at the score maximum. The entropy continuity bound controls the move away from it.

## Prior work and open scope

The fixed-state score maximum and its optimizing settings are due to Horodecki et al. and Kofman, respectively. Bhavsar, Ragy and Colbeck supply the entropy target and the candidate flagged curve. The unrestricted comparison away from the stated regions and the global minimum at the stability crossing remain open here. [Horodecki et al.](https://doi.org/10.1016/0375-9601(95)00214-N) · [Kofman](https://arxiv.org/abs/0804.4167)

## Reproducing the checks

Run `python3 -I -B check_round17.py`. It replays the fixed-tensor formulas and the 252 accepted and 15 infeasible rational rectangles used in the enclosure.

## AI use

These notes were produced with AI tools: OpenAI Codex (GPT models) for drafting proofs, numerics and literature search, and Claude Code (Anthropic) for coordination, checking and editing. Each positive claim was checked by an independent second-model review and by the accompanying scripts.

## License

Text and code: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).
