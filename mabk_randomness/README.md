# An independent disk proof of the even-party uniform-output MABK threshold

Yi Yu (New York University)

## Abstract

Kazeshima’s public proof already established the all-even-party MABK threshold using the same shifted disk certificate. We give an independently developed scalar interval argument within that proof framework, using a reflection comparison near the contact point and a uniform estimate on the rest of the circle. [Earlier proof at its pinned revision](https://github.com/Kazeshima/solved-problems/blob/018cff10658bdaa9ed82b8f93a25b759d248454c/problems/mabk-uniform-randomness/proof/Proof.md) · [Earlier companion issue](https://github.com/LewisWooltorton/expanding-BI/issues/1)

## Problem and source

For even \(N\ge2\), write \(A_{\boldsymbol x}=\bigotimes_j A^{(j)}_{x_j}\) for products of the two binary observables per site and \(c_k=2^{(1-N)/2}\cos((N-1)\pi/4-k\pi/2)\). The score is the expectation of \(M_N=\sum_{\boldsymbol x}c_{|\boldsymbol x|}A_{\boldsymbol x}\). The local bound is one. The constraint is uniform output on input \(\boldsymbol0\). [Wooltorton, Brown and Colbeck, Conjecture 1](https://arxiv.org/html/2308.07030v3#Thmconjecture1)

## Result and proof sketch

**PROVED.** The maximum is
\[
 2^{(N-1)/2}(\cos^{N+1}a+(-1)^{N/2+1}\sin^{N+1}a),
 \qquad a=\pi/[4(N+1)].
\]
Uniformity gives \(\langle A_{\boldsymbol0}\rangle=0\). Dilate the local observables to reflections with a common embedding per site. The commuting unitaries \(A^{(j)}_0 A^{(j)}_1\) reduce the bound to the norm of the symmetric multiaffine score polynomial with a real constant shift. Grace–Walsh–Szegő reduces the torus supremum to its one-variable diagonal \(P_N(z)\). At \(N=2\) the maximum disk bound follows directly from \(|P_2(z)-1/4|^2=27/16-(\operatorname{Re}z+1/2)^2/2\).

For \(N\ge4\), put \(L=N+1\), \(b=2/L\), and \(\epsilon=(-1)^{N/2+1}\). Up to sign and conjugation the normalized diagonal on the semicircle is \(F(u)=e^{i(\pi/4+Nu)}(\cos^N u+i\epsilon\sin^N u)\), \(|u|\le\pi/4\). Use real center \(s=\operatorname{Re}F(a)\). Reflection bounds the negative side on \([-b,b]\) by the positive side. Differentiating \(|F(u)-s|^2\) there gives the sign of \(s\sin(\pi/4+Lu)-(\cos^N u\sin u-\epsilon\sin^N u\cos u)\). The elementary sine and cosine bounds give a nonnegative sign up to \(a\) and nonpositive thereafter. Outside that interval the radial estimate gives \(L(1-|F(u)|)\ge152/125\), while \(L(1-\operatorname{Im}F(a)+s)\le142/125\). Thus the disc of radius \(\operatorname{Im}F(a)\) contains the curve. The source's phased GHZ state with local equatorial settings attains its contact value and has uniform outcomes at all-zero input.

## Prior work and open scope

The source supplies the attaining GHZ strategy, and the pinned public proof and Lean files establish the earlier all-even-\(N\) result. The upper-score entropy trade-off in Conjecture 2 is a separate open question in this note. [Source strategy](https://arxiv.org/html/2308.07030v3#S4.SS2.SSS2) · [Earlier Lean theorem](https://github.com/Kazeshima/solved-problems/blob/018cff10658bdaa9ed82b8f93a25b759d248454c/problems/mabk-uniform-randomness/MABKCore.lean#L76)

## Reproducing the checks

Run `python3 -I -B check_codex_round1.py`. It gives an exact four-party factorization and supplementary numerical checks. The uniform threshold follows from the analytic disk bound.

## AI use

These notes were produced with AI tools: OpenAI Codex (GPT models) for drafting proofs, numerics and literature search, and Claude Code (Anthropic) for coordination, checking and editing. Each positive claim was checked by an independent second-model review and by the accompanying scripts.

## License

Text and code: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).
