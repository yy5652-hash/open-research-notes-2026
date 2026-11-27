# A counterexample to same-encoder transfer from bosonic loss to amplification

Yi Yu (New York University)

## Abstract

Zheng, He, Lee, Noh, and Jiang conjectured that a quantum encoder achieving a given rate on a pure-loss channel also achieves that rate on the corresponding quantum-limited amplifier.  
We give a counterexample at transmissivity $2/3$ and gain $2$, with the decoder free to depend on the channel.  
The encoder places exactly one photon in each group of 16 modes and uses quantum erasure coding across groups.  
It achieves $1/14$ qubit per mode on loss, while the amplifier's capacity at the encoder's input energy is strictly less than $1/16$ qubit per mode.  
A second counterexample follows directly from the known energy-constrained capacity formulas.  
The rate separations are exact inequalities. The result concerns the universal claim for general encoders in Appendix L of the published paper.

## Problem statement

In the last paragraph of Appendix L of *Performance and Achievable Rates of the Gottesman-Kitaev-Preskill Code for Pure-Loss and Amplification Channels*, Zheng et al. conjecture that “if a general code can achieve a rate of $R$ under pure loss channel, the same code can achieve the same rate under amplification channel,” subject to Eq. (L3). The matching condition is

$$
K_{\mathrm{loss}}=\frac{\eta}{1-\eta}
=\frac{G}{G-1}=K_{\mathrm{amp}}.
$$

Here $\eta=1-\gamma$ is the transmissivity of the pure-loss channel $\mathcal L_\eta$ and $G>1$ is the gain of the quantum-limited amplifier $\mathcal A_G$. Their one-mode dilations have receiver annihilation operators $\sqrt{\eta}\,a+\sqrt{1-\eta}\,e$ and $\sqrt G\,a+\sqrt{G-1}\,e^\dagger$, respectively, for input mode $a$ and an independent vacuum environment mode $e$. The uses are memoryless. The conjecture appears in *PRX Quantum* **6**, 030314 (2025), p. 29, and in arXiv:2412.06715v1, Appendix I, Eq. (213). [Journal Appendix L][zheng-pdf] · [arXiv Appendix I][zheng-arxiv]

In unassisted entanglement transmission, let $\mathcal E_n$ encode an $M_n$-dimensional logical system into $n$ bosonic modes, with $\log_2(M_n)/n\to R$. Achieving $R$ means the entanglement fidelity on a maximally entangled message and reference tends to one after decoding. The conjecture says that for each such encoder sequence that achieves $R$ on $\mathcal L_\eta^{\otimes n}$, there exists a decoder sequence for $\mathcal A_G^{\otimes n}$ with the same $\mathcal E_n$, $M_n$, and limiting fidelity. The preceding discussion in Appendix L explicitly allows channel-specific recovery. [Journal Appendix L][zheng-pdf]

## Prior work and attribution

- **Quantum erasure coding.** Bennett, DiVincenzo, and Smolin established the unassisted qubit erasure capacity $1-2p$ for erasure probability $p<1/2$. The conversion from pure loss to flagged erasure on single-photon dual-rail inputs is standard and is described by Khatri and Wilde. The derivation below reproduces this conversion for multiple rails and uses the established erasure coding theorem. [Bennett–DiVincenzo–Smolin][erasure] · [Khatri–Wilde, §4.5.2][khatri-wilde]
- **Energy-constrained bosonic capacities.** The pure-loss quantum capacity formula was established by Wilde, Hayden, and Guha (Theorem 8), and the quantum-limited amplifier formula by Qi and Wilde. Wilde and Qi give both formulas in Eqs. (331) and (333) within a framework for entanglement transmission with a block average input-energy constraint. Both proofs here apply these known capacities. [Wilde–Hayden–Guha][whg] · [Qi–Wilde][qw] · [Wilde–Qi signaling constraint][constraint] · [Wilde–Qi capacity formulas][wq]
- **Single-photon amplifier capacity.** Brádler, Hayden, and Panangaden already computed the quantum capacity of the same multirail channel as the qudit Unruh channel. Its squeezing parameter is $z=(G-1)/G$. Their Eq. (91), specialized to $z=1/2$, is the series reproduced in the independent calculation below. [Brádler–Hayden–Panangaden, Eq. (91)][bhp]
- **GKP results.** Zheng et al. establish simultaneous unconstrained capacity achievability for specific GKP lattice families at matched integer $K$. Their Lemma L1 states an equality for a Frobenius-norm measure of the quantum error-correction matrix deviation, and the authors explicitly leave sufficiency for reliable decoding open. Subramanian, Zheng, and Jiang later establish GKP achievability for pure loss across all noise strengths. These prior GKP achievability results are compatible with the counterexample for general encoders. [Zheng et al.][zheng-journal] · [Subramanian–Zheng–Jiang][szj]

Wen et al. compare GKP and number-phase codes under loss and dephasing. Pirandola and Falco et al. study energy-constrained capacities with two-way assistance. The documented search of the relevant literature found no earlier explicit counterexample to the Appendix L statement. The contributions claimed here are the applications of established coding and capacity results to that statement, including a witness with an explicit inner encoding. [Wen et al.][wen] · [Pirandola][pirandola] · [Falco et al.][falco] · [Round record](CODEX_ROUND2.md#literature-check)

## Counterexample with one photon per 16 modes

Set $\eta=2/3$, $G=2$, so $K=2$. For each group of $d=16$ modes, encode the logical basis $\{|j\rangle\}_{j=1}^d$ by the isometry $V|j\rangle=|1_j\rangle$, with a single photon in mode $j$. The vacuum-environment loss dilation maps this state to

$$
\sqrt{2/3}\,|1_j\rangle_B|0\rangle_E
+\sqrt{1/3}\,|0\rangle_B|1_j\rangle_E .
$$

Tracing over the environment gives, for every matrix unit including $i\ne j$,

$$
\mathcal L_{2/3}^{\otimes d}(V|i\rangle\langle j|V^\dagger)
=\tfrac23|1_i\rangle\langle1_j|+\tfrac13\delta_{ij}|0\rangle\langle0|.
$$

The receiver can read the vacuum flag without disturbing a surviving symbol. The induced channel is the quantum erasure channel with erasure probability $1/3$.

Identify the logical symbol with four qubits. Over $m$ groups use four separate unassisted qubit erasure codes, each at rate $2/7<1/3$ qubit per group. All four share the same random set $S$ of erased groups. For the tensor product of the four maximally entangled message-reference inputs and the four conditional recoveries, the entanglement fidelity given $S$ is $\prod_{i=1}^4 F_i(S)$. Taking the expectation of $1-\prod_i F_i(S)\leq \sum_i(1-F_i(S))$ shows that the joint error tends to zero. The resulting rate is $4(2/7)/16=1/14$ qubit per mode. The rate supremum of this erasure coding construction is $1/12$. For every input state, including the encoded maximally mixed message, the $16m$ channel inputs have exactly $m$ photons. [Erasure coding theorem][erasure]

Write $g(x)=(x+1)\log_2(x+1)-x\log_2 x$, with $g(0)=0$. The amplifier converse permits any joint decoder and uses the block average energy of the state obtained by encoding the maximally mixed message. The same encoder satisfies $N_S=1/16$ photon per mode on amplification. For $G=2$, Eq. (333) therefore bounds the rate by

$$
Q_{\mathrm{amp}}(1/16)=g(9/8)-g(17/16)<1/16<1/14<1/12.
$$

Indeed, $g'(x)=\log_2(1+1/x)<1$ throughout $[17/16,9/8]$, an interval of length $1/16$. This proves that the loss encoder sequence cannot transmit reliably at its rate on the matched amplifier, even with an arbitrary channel-specific recovery. The erasure coding theorem supplies the outer encoder sequence at the specified rate. [Wilde–Qi, §III.2][constraint] · [Wilde–Qi, Eq. (333)][wq] · [Reviewed round](CODEX_ROUND2.md#proof-record) · [Exact rate checks](verify_rates.py)

**Encoder sequences with diverging mean energy.** The same separation persists under a requirement of divergent input energy per mode. Apply a known multimode Weyl displacement $D(\boldsymbol\alpha_n)$ to every encoded state, choosing $\|\boldsymbol\alpha_n\|^2/n\to\infty$. The original states have fixed total photon number and hence zero first moments, so the mean photon number increases by $\|\boldsymbol\alpha_n\|^2$. The dilations give output displacements $D(\sqrt{\eta}\,\boldsymbol\alpha_n)$ and $D(\sqrt G\,\boldsymbol\alpha_n)$. Undoing the known displacement preserves loss fidelity. Conversely, applying the known output displacement before any proposed amplifier decoder for the displaced code would give a decoder for the undisplaced code, which the converse excludes at rate $1/14$. [Wilde–Qi, displacement covariance][covariance] · [AI review record](CODEX_ROUND2.md#ai-review-record)

## Capacity-only counterexample

Keep the same matched channels and set $N_S=1/10$. The established formulas yield

$$
Q_{\mathrm{loss}}(1/10)=g(1/15)-g(1/30)\ge 2/15,\qquad
Q_{\mathrm{amp}}(1/10)=g(6/5)-g(11/10)<1/10 .
$$

On the loss integral, $g'(x)\ge\log_2(16)=4$ throughout $[1/30,1/15]$. On the amplifier integral, $g'(x)<1$ throughout $[11/10,6/5]$. Since $1/10<1/8<2/15$, the loss coding theorem supplies encoders of rate $1/8$ obeying the block average energy bound. Every such encoder retains its input energy when used on the amplifier, whose converse excludes that rate. This argument gives an existence proof using the capacity theorem. [Wilde–Qi, Eqs. (331) and (333)][wq] · [Reviewed round](CODEX_ROUND2.md#proof-record) · [Exact rate checks](verify_rates.py)

## Independent reproduction of the amplifier bound

The gain-two amplifier on the $d$-mode single-photon subspace has a vacuum dilation

$$
|1_j\rangle\longmapsto
\sum_{\mathbf u\geq 0}\sqrt{u_j+1}\,2^{-(d+1+|\mathbf u|)/2}
|\mathbf u+\mathbf e_j\rangle_B|\mathbf u\rangle_E,
$$

where $\mathbf u$ is an occupation vector and $\mathbf e_j$ increments mode $j$. The product amplifier is degradable, and restricting its input to the image of $V$ preserves the degrading map. Independent mode phases and permutations act covariantly, and averaging over them sends any logical input to $I_d/d$. By concavity of coherent information, this input maximizes it. For multiple groups, the coherent information is at most the sum of the marginal coherent informations because local degrading maps cannot increase the total correlation from the receiver systems to the environment systems. The coherent-information converse thus bounds the rate of any outer code by the one-group value. [Brádler–Hayden–Panangaden, §§3–4][bhp] · [Wilde–Qi, §§VI–VII][degradable]

At $I_d/d$, the two outputs are uniform in each photon-number sector. For environment occupation $\mathbf u$ of total $k$, summing $u_j+1$ over $j$ gives $k+d$. For receiver occupation of total $k+1$, summing over the admissible incident mode gives $k+1$. Thus environment sector $k$ and receiver sector $k+1$ have the same weight $w_k=2^{-(k+d+1)}\binom{k+d}{d}$. Their dimensions are $\binom{k+d-1}{d-1}$ and $\binom{k+d}{d-1}$, respectively. The sector-weight entropy cancels, leaving the known coherent-information series and the following exact bound:

$$
I_c=\sum_{k\ge0}w_k\log_2\frac{k+d}{k+1}
\ \leq\ \log_2\left(1+\frac{d-1}{d}(1-2^{-d})\right)<1
\qquad (d=16).
$$

For the Jensen step, $\sum_{k\ge0}w_k x^k=(2-x)^{-d-1}$, and integrating from zero to one gives $\sum_k w_k/(k+1)=(1-2^{-d})/d$. The resulting bound is below $1/16$ qubit per mode after dividing by 16. The sum is approximately $0.931950514198$ qubit per group. At cutoff $k=128$, the omitted probability is below $2\times10^{-23}$, and its contribution is at most four times that bound. The strict separation follows from the analytic inequality. [Brádler–Hayden–Panangaden, Eq. (91)][bhp] · [AI review record](CODEX_ROUND2.md#ai-review-record) · [Sector and tail checks](verify_fock.py)

## Open problems

- Which structural conditions on an encoder family guarantee reliable transfer at matched $K$, beyond the established GKP achievability cases?
- What quantitative bounds on the error-correction matrix deviation, together with explicit spectral or effective-dimension control, suffice for vanishing decoding error for growing bosonic code families?

## Reproduction

Run from the directory containing this note with Python 3.12. Both scripts use only the standard library and require no data files.

~~~sh
python3 -B verify_rates.py
python3 -B verify_fock.py
~~~

The first script checks the matching condition, entropy arguments, and strict rate inequalities using rational arithmetic. The second checks the Fock-sector weights, the rational Jensen bound, and the geometric tail bound, then prints an approximate series value. The proofs use the cited coding theorems.

## AI use

This work was produced and checked with AI tools (OpenAI Codex models gpt-6.2-astra and gpt-6.2-sol, and Anthropic Claude). It has not been reviewed by a human expert.

## References

- G. Zheng, W. He, G. Lee, K. Noh, and L. Jiang, “Performance and Achievable Rates of the Gottesman-Kitaev-Preskill Code for Pure-Loss and Amplification Channels,” *PRX Quantum* **6**, 030314 (2025). [Journal][zheng-journal] · [arXiv:2412.06715v1][zheng-arxiv]
- C. H. Bennett, D. P. DiVincenzo, and J. A. Smolin, “Capacities of Quantum Erasure Channels,” *Phys. Rev. Lett.* **78**, 3217–3220 (1997). [Journal][erasure]
- S. Khatri and M. M. Wilde, *Principles of Quantum Communication Theory*, §4.5.2. [Author manuscript][khatri-wilde]
- M. M. Wilde, P. Hayden, and S. Guha, “Quantum trade-off coding for bosonic communication,” *Phys. Rev. A* **86**, 062306 (2012). [Journal][whg]
- H. Qi and M. M. Wilde, “Capacities of quantum amplifier channels,” *Phys. Rev. A* **95**, 012339 (2017). [Journal][qw]
- M. M. Wilde and H. Qi, “Energy-Constrained Private and Quantum Capacities of Quantum Channels,” *IEEE Trans. Inf. Theory* **64**, 7802–7827 (2018). [Journal](https://doi.org/10.1109/TIT.2018.2854766) · [arXiv:1609.01997][wq]
- K. Brádler, P. Hayden, and P. Panangaden, “Quantum Communication in Rindler Spacetime,” *Commun. Math. Phys.* **312**, 361–398 (2012). [Journal](https://doi.org/10.1007/s00220-012-1476-1) · [arXiv:1007.0997][bhp]
- M. Subramanian, G. Zheng, and L. Jiang, “Achievable Rates for Concatenated Square Gottesman-Kitaev-Preskill Codes,” *PRX Quantum* **6**, 040342 (2025). [Journal][szj]
- K.-X. Wen, D.-L. Hu, S. Li, and Z.-L. Xiang, “Estimating the performance boundary of Gottesman-Kitaev-Preskill codes and number-phase codes” (2026). [arXiv:2602.24102][wen]
- S. Pirandola, “Energy-constrained two-way capacities of pure-loss and quantum-limited amplifier channels” (2026). [arXiv:2610.06832v3][pirandola]
- A. Falco, F. A. Mele, L. Lami, and V. Giovannetti, “Energy-constrained two-way capacities of the pure-loss channel” (2026). [arXiv:2610.12365][falco]

[zheng-journal]: https://doi.org/10.1103/gh1c-xyn1
[zheng-pdf]: https://knowledge.uchicago.edu/record/16232/files/gh1c-xyn1.pdf#page=29
[zheng-arxiv]: https://arxiv.org/html/2412.06715v1#A9
[erasure]: https://doi.org/10.1103/PhysRevLett.78.3217
[khatri-wilde]: https://sumeetkhatri.com/wp-content/uploads/2023/01/pqct-khatri-wilde.pdf
[whg]: https://doi.org/10.1103/PhysRevA.86.062306
[qw]: https://doi.org/10.1103/PhysRevA.95.012339
[constraint]: https://arxiv.org/html/1609.01997#S3.SS2
[wq]: https://arxiv.org/html/1609.01997#S10.SS1
[covariance]: https://arxiv.org/html/1609.01997#S10
[degradable]: https://arxiv.org/html/1609.01997#S6
[bhp]: https://arxiv.org/pdf/1007.0997
[szj]: https://doi.org/10.1103/56vj-z7h1
[wen]: https://arxiv.org/abs/2602.24102
[pirandola]: https://arxiv.org/abs/2610.06832v3
[falco]: https://arxiv.org/abs/2610.12365
