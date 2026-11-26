# Prior-art check (web search only, 2026-11-26; shallow, not exhaustive)
Searched arXiv/IJCAI/web for: symmetric or automorphism-restricted KS sets in dimension 3, LBG IJCAI 2024 and follow-ups, any settlement of order 24.
Found:
- Li, Bright, Ganesh, IJCAI 2024 (arXiv 2306.13319): m3 >= 24 (no 23-vector system), 40.3 TiB certificate; mentions symmetry breaking only as isomorph-free generation, no automorphism-group result found. Kirchweger-Peitl-Szeider (SMS, IJCAI 2023) independent: no <=23.
- Cabello 2025 (arXiv 2508.07335) "The simplest KS set": a symmetric 33-vector set, automorphism sizes computed; not a lower-bound or order-24 result.
- Li, Bright, Trandafir, Cabello, Ganesh 2026 (arXiv 2604.19947, "SAT + NAUTY ..."): searches small KS sets containing the Yu-Oh 13-ray set; states lower bound 24 and upper bound 31 (Conway-Kochen) still stand, so order 24 not settled.
- Kernaghan 2026 (arXiv 2603.16988): states 31 smallest known; 24..31 open.
- arXiv 2607.26413 "Machine-Checked Certificates for the Geometric Half of the Minimum KS Bound" appeared in results (listing odd, unverified): possibly relevant to the embeddability obstructions; check before citing.
- No GitHub/Zenodo repo with symmetric-restricted order-24 results found.
Verdict: the specific claim (no prime-order p>=5 automorphism for a 24-vertex KS graph, so |Aut| = 2^a 3^b) appears NEW as far as searched; not found in LBG or follow-ups. The OBS hand proofs: the two graphs come from LBG's own list of minimal non-embeddable graphs, so their non-embeddability is already known (computer-checked there); the hand proofs are an independent re-derivation, novel only as hand proofs. Caution: absence of evidence from a snippet-level search, not a full-text read; the 2607.26413 and 2604.19947 papers should be skimmed for automorphism statements.
