# NOVELTY check: two-qubit relative entropy of entanglement, algebraicity of the closest separable state

## Method and coverage (run 2026-11-26, about 02:20-03:10 UTC)

Venues searched and how:
- Zenodo REST API (https://zenodo.org/api/records?q=...; sorts: bestmatch and mostrecent), about 35 queries across the three results.
- GitHub: openai/math (full README, history.md, CONTENTS.md of 2026-11-26 with all 373 listed families grepped, directory listing of preprints/ with 761 entries, Lean ComparatorChallenges file names, plus the TeX sources of the one related manuscript); GitHub code search (gh api search/code), repo search, issue search; the open-problem catalogues Naixu-Guo/quantum-open-problems and MColbrook/AIM (CATALOG.md, 844 open targets).
- OpenReview API (api2.openreview.net/notes/search): 4 queries, only unrelated ML hits.
- hexagonmath.org: front page and search page fetched (search for "Gaussian channel" returned 0 works; front page lists no quantum information work).
- Preprints.org, ResearchGate, Google Scholar: direct fetching blocked (HTTP 403 / 302 captcha redirect). Only reached through a web-search engine with domain filters (preprints.org, researchgate.net, openreview.net, hexagonmath.org, zenodo.org, github.com, scholar.google.com), which returned only old arXiv-era items. Coverage of these three is therefore weaker than for Zenodo and GitHub.
- Authors personal pages: not searched individually (no candidate author identified); general web search used instead.
- openai/math caveat: the README says the catalogue changes (730 manuscripts, 375 families at fetch time; history.md last entry 2026-11-24). A later push is possible; recheck before posting.

## Queries used (Zenodo unless stated)
relative entropy of entanglement two qubits closest separable state; closest separable state algebraic transcendental two-qubit; relative entropy of entanglement closed formula two-qubit; relative entropy of entanglement Bell-diagonal Chen; relative entropy of entanglement two-qubit states Lambert W; closest separable state two qubits Hermite-Lindemann; relative entropy of entanglement rank-3 two-qubit; entanglement measure two-qubit closest separable state analytic; relative entropy of entanglement algebraic independence; REE two qubits separable state nearest relative entropy closed form; plus mostrecent sort. GitHub code search: "relative entropy of entanglement" "closest separable" algebraic; "relative entropy of entanglement" "Bell-diagonal" "Chen"; repo search "relative entropy of entanglement"; issue search in Naixu-Guo/quantum-open-problems and MColbrook/AIM; openai/math full grep for: relative entropy of entanglement, closest separable, separable state, Bell-diagonal, two-qubit, Hermite-Lindemann (0 matches). OpenReview: relative entropy of entanglement. Web search with and without site filters.

## Hits
- https://github.com/Naixu-Guo/quantum-open-problems/blob/main/ledger/problems/op-e2149f4ced34d1a8/problem.r2.md : the catalogue entry "Relative entropy of entanglement for two qubits" (op_e2149f4ced34d1a8), status Unsolved, created 2026-09-04, revised 2026-09. Records the closed-formula problem as open.
- https://github.com/Naixu-Guo/quantum-open-problems/issues/104 (2026-09-24): "[Withdrawn] Partial result: Local response of two-qubit relative entropy of entanglement". A partial result on the same problem, withdrawn by its author the same day ("not a complete resolution"). Content not available (website note removed). Topic is local response (derivative), not algebraicity of the CSS. RELATED BUT DIFFERENT; worth knowing the author may return with a full version.
- https://github.com/Naixu-Guo/quantum-open-problems (ledger op-a381e2ccd80cec9c): additivity of E_R, unrelated.
- https://zenodo.org/records/23904464 (2026-11-03): refutes a closest-fully-separable-state shape conjecture for three qubits in Hilbert-Schmidt distance. Different quantity and measure. RELATED BUT DIFFERENT.
- https://zenodo.org/records/24399843 (2026-11-20): "Entanglement cost of every two-qubit state" (entanglement of formation / Wootters). Different quantity. RELATED BUT DIFFERENT.
- https://zenodo.org/records/24390056 (2026-11-20): filter-normal-form bounds for separable states. Unrelated.
- openai/math: no manuscript on relative entropy of entanglement, separable states, or transcendence of closest states (checked all 373 family titles and blurbs in CONTENTS.md). MUB, EPnI and Fourier-certificate manuscripts are unrelated to this result.
- arXiv-era background only (already in your refs/): Ishizaka quant-ph/0301107, Miranowicz-Ishizaka 0805.3134, Friedland-Gour 1007.4544 (CSS unique for full-rank entangled input), Park 1005.4777, Kim et al. 2010 (analytic difficulties). None states an algebraicity criterion.
- No hit on preprints.org, OpenReview, hexagonmath.org (0 works for Gaussian channel; no quantum-information work on front page), ResearchGate (limited access), personal pages.

## Verdict
NOTHING FOUND for the algebraicity criterion, rank-3 classification or Hermite-Lindemann transcendence. RELATED BUT DIFFERENT: the withdrawn GitHub partial result (issue #104, 2026-09-24) on the same problem, and Zenodo two-qubit entanglement-cost and separable-state-shape papers. Recheck the Naixu-Guo catalogue and issue #104 before posting.

## Recheck 2026-11-26 (pre-archive)

Run 2026-11-26, about 02:30-03:20 UTC, same day as the first sweep; scope is what appeared since it.

Venues and results (shared by all three results):
- openai/math: fetched README.md, history.md, CONTENTS.md (373 families listed) and the commit and PR lists through the GitHub API. Newest commit is 2026-11-25T00:18:47Z (PR #6, "November 24 manuscripts"); no commit or PR after it, so nothing was added since the first sweep. history.md newest entry is 2026-11-24 (family 379, tensor geometry, 7 manuscripts: not related). Entries added since 2026-11-20 are only that Nov 23 (VP != VNP) and Nov 24 batch. Grep of CONTENTS.md for Wehrl, Husimi, Lieb-Solovej, relative entropy, quantum channel, Gaussian channel, hypercontractiv, SU(3), SU(4), SO(n), G_2, Spin(7), separable-state terms: no relevant hit (only the already known family 273 entropy photon-number inequality and unrelated separable-C*-algebra entries).
- Zenodo REST API (created from 2026-11-15, sorts mostrecent and bestmatch): 20 boolean-phrase queries plus 18 loose multi-term queries (each run in both sorts) filtered by keyword on title and description.
- arXiv: API queries (https, submittedDate 2026-11-20 to 2026-11-27) for 20 phrasings; the API then rate-limited (HTTP 429) the bulk category scan, so quant-ph (514 entries), math-ph (253) and math.FA (122) were instead scanned through the /list/<cat>/pastweek pages (about 2026-11-19 to 2026-11-26), titles filtered by keyword and candidates read.
- Naixu-Guo/quantum-open-problems: issue #104, issue search for each key term, all issues updated since 2026-11-15 (#155-#160), code search, commit list.

Queries specific to this result: Zenodo: "relative entropy of entanglement"; "closest separable state"; "separable state" AND "two-qubit" AND (algebraic OR transcendental); "relative entropy of entanglement" AND qubit; "nearest separable state" AND entropy; "quantum relative entropy" AND "separable" AND "closed form"; "Hermite-Lindemann" AND entanglement; loose: relative entropy of entanglement two qubits; closest separable state two-qubit algebraic; entanglement measure relative entropy separable state closed form; Hermite-Lindemann transcendental entanglement; relative entropy of entanglement Bell-diagonal Chen; quantum open problems resolved relative entropy of entanglement. arXiv API: all:"relative entropy of entanglement"; all:"closest separable"; all:"nearest separable state"; all:"two-qubit" AND all:"relative entropy" AND all:separable; all:entanglement AND all:"Hermite-Lindemann". Naixu-Guo: issue #104 and its comments; issue searches "relative entropy of entanglement", "separable", "REE", "Hermite", "algebraic" (created since 2026-11-01); commits on ledger/problems/op-e2149f4ced34d1a8.

Hits:
- https://github.com/Naixu-Guo/quantum-open-problems/issues/104: still closed, last updated 2026-09-24, 0 comments, title "[Withdrawn]"; no new post. Record op_e2149f4ced34d1a8 has only problem.r1/r2 (no change since 2026-09); repo head commit is 2026-11-06. No new issue (#155-#160, 2026-11-16 to 11-24) concerns the relative entropy of entanglement; #132 is entanglement of purification (op_ac5fa4581b04f4c2), #155 geometric Renyi superchannel divergence; both unrelated.
- arXiv 2611.29650 (2026-11-22), "Improved two-way capacity upper bounds for amplitude-damping channels": uses the relative entropy of entanglement as a bound tool for channels; not the two-qubit closest-separable-state question. RELATED BUT DIFFERENT.
- arXiv pastweek lists: 2611.24473 (bound entanglement as a trigonometric moment problem), 2611.28700 (PPT edge states for cyclic-sign covariant qutrit maps), 2611.27769 (quantum conditional relative entropy), 2611.27660 (genuine multipartite entanglement monotones): read by title, none concerns the two-qubit REE or its closest separable state.
- Zenodo 2026-11-25 https://zenodo.org/records/24540619 (two-qutrit entanglement invisible to real witnesses), https://zenodo.org/records/24390056 (2026-11-20 filter-normal-form bounds), https://zenodo.org/records/24399843 (2026-11-20 entanglement cost of two-qubit states, all already seen): different quantities.
- openai/math: no change since 2026-11-25; nothing on relative entropy of entanglement or separable states of qubits.

Verdict: CLEAR for the algebraicity criterion and the full-rank and rank-3 classifications. Issue #104 (withdrawn partial result on local response) is unchanged; its author has not posted a full version as of this check.
