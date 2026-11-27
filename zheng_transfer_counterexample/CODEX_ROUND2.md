# Public round record for the loss-to-amplifier counterexample

## Proof record

**Outcome: COUNTEREXAMPLE FOUND.** The verification round and subsequent independent AI review accepted the following two separations at matched transmissivity $2/3$ and gain $2$. [Full arguments](PUBLIC_NOTE.md)

| Reviewed witness | Loss rate | Amplifier converse for the same encoder |
| --- | ---: | ---: |
| Four qubit erasure codes with a shared one-photon inner encoding on 16 modes | $1/14$ qubit per mode | $Q_{\rm amp}(1/16)<1/16$ qubit per mode |
| Encoder family supplied by energy-constrained loss achievability | $1/8$ qubit per mode | $Q_{\rm amp}(1/10)<1/10$ qubit per mode |

The first witness specifies the inner isometry and invokes an existence theorem for each outer code. The second witness invokes a capacity achievability theorem. The numbers in both rows follow from strict analytic inequalities. [Rational checks](verify_rates.py)

## AI review record

The reviewer judged the counterexample valid and the universal implication in the source paper false. The review checked the following points, incorporated in the note.

- Matching is imposed by Appendix L, Eq. (L3), with different recoveries allowed. The loss dilation acts as a flagged erasure on all logical matrix entries, including the off-diagonal entries. [Problem statement](PUBLIC_NOTE.md#problem-statement) · [Loss proof](PUBLIC_NOTE.md#counterexample-with-one-photon-per-16-modes)
- All four lanes have the same erased groups. Conditional on the erasure set, fidelities multiply, and an expectation of the sum bound gives the joint error. The encoded maximally mixed message has exactly one photon per group, so the amplifier converse applies with any joint recovery. [Fixed-photon proof](PUBLIC_NOTE.md#counterexample-with-one-photon-per-16-modes)
- A known displacement can impose divergent mean energy with equivalent recovery tasks on each channel. The operational capacity converse excludes the transfer under this variant as well. [Displacement argument](PUBLIC_NOTE.md#counterexample-with-one-photon-per-16-modes)
- The capacity-only proof uses the exact pure-loss entropy interval $[1/30,1/15]$ and amplifier entropy interval $[11/10,6/5]$. [Capacity-only proof](PUBLIC_NOTE.md#capacity-only-counterexample)
- The original article explicitly leaves the sufficiency of its matrix deviation measure for reliable decoding open. The conjecture addressed here is the one for general encoders. Specific GKP achievability theorems from the article are prior work. [Attribution](PUBLIC_NOTE.md#prior-work-and-attribution)
- The reviewer independently derived the restricted-amplifier coherent information by the Fock-sector method. For an isometric outer encoder, conditional entropy continuity on the finite reference gives a coherent information of at least $\log_2 M_m-o(\log_2 M_m)-o(1)$ after decoding as fidelity tends to one. Data processing bounds this by the coherent information before decoding, which is at most $mI_c(I_{16}/16)$ by degradability and covariance, including for encoders entangled across groups. The standard degradable-channel capacity converse gives this rate bound for general encoders. The previously published Unruh-channel series was identified during publication preparation and is explicitly credited as a reproduction. [Independent calculation](PUBLIC_NOTE.md#independent-reproduction-of-the-amplifier-bound) · [Sector checks](verify_fock.py)

## Literature check

The 26 November 2026 prior-art search checked arXiv and its citing literature using the source arXiv ID, author and channel names, “same encoding,” and “QEC matrix.” It also checked Zenodo, OpenReview, public GitHub indexes and repositories, Preprints.org, hexagonmath.org, ResearchGate, and publicly reachable author pages. Anonymous GitHub-wide code search was unavailable. The search found closely related GKP performance and two-way capacity work. It did not locate an explicit earlier counterexample to the universal same-encoder implication in the accessible material.

Publication preparation rechecked the Appendix L statement, the entanglement-transmission capacity formulas and attributions, and the earlier result for the multirail amplifier. The one-photon amplifier series is Eq. (91) of Brádler, Hayden, and Panangaden, with $z=1/2$ and their sector index equal to $k+1$. [Primary references](PUBLIC_NOTE.md#references)
