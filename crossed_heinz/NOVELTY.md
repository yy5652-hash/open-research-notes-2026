# Novelty check (2026-11-26)
Queries contain only mathematical terms (no personal data).

| Where | Query | Hits relevant to the target |
|---|---|---|
| arXiv API (earlier worker) | "crossed Heinz", "question of Bourin", Bourin AND Heinz | nothing newer than 2611.22363v2 (18 Nov 2026) |
| Web (extended) | Bourin crossed Heinz A^tB^{1-t}+B^tA^{1-t} UI norm 2026 | 2611.22363, 2610.04567, 2602.00358 (Zhang), 2404.09250 (Liu–He–Zhao), 1403.7472 (BELV) |
| Web | Liu He Zhao Bourin [0,1/4] | 2404.09250v1 (claims outer intervals; proof gap, see ROUND2.md §4); published Acta Math. Sci. Ser. B 46 (2026) 62–68 per Zhang, who says his paper "covers" it |
| Zenodo API | crossed Heinz / Bourin Heinz inequality / Bourin question Heinz | none relevant |
| GitHub code/repos | "crossed Heinz", "crossed-Heinz", Bourin inequality | only ajt60gaibb/OpenProblemsInNLA MI-02 (status PARTIAL, audit 2026-09-10) |
| GitHub openai/math | Heinz, Bourin | no crossed-Heinz preprint (only Loewner–Heinz mentions) |
| Web (preprints.org / OpenReview / hexagonmath / ResearchGate terms) | Bourin question ... Ky Fan small t | only arXiv items above; no direct hits on those sites |
| Not reachable / not done | Google Scholar, ResearchGate and hexagonmath.org direct search, authors' personal pages | — |

Assessment
- PROOF.md result (pointwise small-t, fixed pair): no prior statement found; elementary; priority unverified.
- ROUND2 items: the LHZ gap ("arbitrariness of m") — not found stated anywhere, but Zhang's constant
  2^{max(2|t-1/2|-1/2,0)} equals what the LHZ argument actually yields, so experts likely know; treat as
  "probably known to specialists". Clipping-lemma and R_p counterexamples refute Astra's own suggestions; no novelty claim.
