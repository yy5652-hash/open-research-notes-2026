# Referee report (Sonnet 5.5), 2026-11-26

## (1) OBS[0], OBS[1] hand proofs: VALID
- Decoded graph6 of `I?qa``eeO` and `ICOedPKL?`: edge lists equal those in the proofs (16 and 15 edges).
- OBS0: re-derived every step. (*) x.y = cos t cos p + c sin t sin p; partner map -1/(c t); chain t5..t4 = -1/(c^4 t0) vs -1/t0 gives c^4=1; degenerate branches t0 in {0, inf} and c=0 each end in a collinear pair. P != Q follows from a,b non-collinear. Correct.
- OBS1: re-derived (i)-(iii) and all case splits (sin a=0, cos a=0, c04=0, tan chain giving c04 c42 c02 = 1). c_ij = u_i.u_j since both lie in n-perp. Correct. Needs only v0,v2,v4 pairwise non-collinear.
- Own numeric check (random-restart L-BFGS, 120 starts, penalty for |sin angle|<eps): min residual 1.3e-3 / 2.5e-2 (OBS0, eps .05/.2), 9e-6 / 2.4e-3 (OBS1). Rises with eps, consistent with only degenerate (collinear) limits; supporting evidence, not a proof. No exact Groebner run done (hand proofs checked instead).
- Caveat: nothing wrong, but the proofs are for pairwise NON-collinear vectors; the sym_search use matches that (graph on distinct projective points).

## (2) Symmetric search: VALID WITH FIXES (wording only)
Logic audit:
- Conditions: squarefree (C4 subgraph forbidden: a,c in b^perp ∩ d^perp is a line, so a || c), min degree >= 3 and every vertex in a triangle (removing a vertex of degree <= 2 / not in a triangle keeps non-010-colourability, so a minimum system has none), non-010-colourable. These are the LBG/Arends conditions. Note graph must be the FULL orthogonality graph; the argument above applies to it.
- Cycle types: an element of prime order p in S_24 is a product of k disjoint p-cycles, k <= floor(24/p); all of one type are conjugate, and the conditions are isomorphism invariant. Types listed (23;19;17;13;11,11^2;7,7^2,7^3;5..5^4) are exactly all p>=5. Complete.
- Clauses: T-definition, C4, degree (neighbour set within weight<=2 var set), triangle clauses are correct. Colour clause (edges inside ones OR triangles inside zeros) and obstruction clause (not all h-images of edges) are sound for ANY f / injective h, so the random centraliser images do not affect soundness. verify_sym.py is a separately written re-derivation (own numbering, own enumeration of C4, degree sets, triangle def; multiset equality of structural clauses; per-witness equality). It does not re-check that the cycle type list is complete or that conditions are the right ones (outside its scope).
- Spot check (nice -n 10, from copies in the scratchpad; the .cnf files had been deleted by run_sym_batch.sh, so I regenerated them by sym_search resume from .wit): types 5,5,5 (225 colour clauses) and 11,11: verify_sym VERIFY_OK, cadical UNSAT, upstream drat-trim "s VERIFIED". Matches RESULTS.tsv counts (clauses 37243 / 34776).
- DRAT is run on the cnf written by sym_search (re-derived by verify_sym) in certify_sym.sh; the cnf is deleted afterwards, so a reader must regenerate it (store cnf hash is recorded; fine, but note the DRAT is also deleted: reproducibility relies on rerunning).
Fixes:
1. State that 12 of 14 types are UNSAT from structural clauses alone (iter 1, no colouring needed); only 5^3 uses colouring and no type uses OBS. Hence the result is essentially "squarefree + min degree 3 + triangles + automorphism of prime order >=5 is impossible on 24 vertices", and the OBS/non-embeddability part is not even used for p>=5. Good to say, avoids over-claiming the use of the obstructions.
2. Add a positive control (a type that returns SAT / survivors) to show the encoding is not vacuous (the n=17 test is such a control, mention it).
3. The final-line caveat: the claim is about automorphisms of the orthogonality graph, see (3).

## (3) Implication: VALID WITH FIXES
- m3 = 24 means a 24-vector KS system exists (m3>=24 by LBG). Its full orthogonality graph is non-010-colourable, squarefree, mindeg>=3, triangle-covered (minimality + the argument above). Any prime p>=5 dividing |Aut(graph)| gives (Cauchy) an element of order p, of one of the types excluded. So |Aut(G)| = 2^a 3^b. Correct for the GRAPH automorphism group.
- Vector-system symmetries (orthogonal maps permuting the rays) inject into Aut(G) modulo ±1 (rays pairwise non-parallel; a spanning set), so the geometric group has order dividing 2^a 3^b up to the factor 2 from -I: fine. Wording "a minimum KS system would have automorphism group of order 2^a 3^b" must say orthogonality-graph automorphism group (the converse inclusion fails: graph automorphisms need not be realised by orthogonal maps).
- Also needs the system to be minimum in vertex count: yes by definition.

## Verdicts
(1) VALID. (2) VALID WITH FIXES (wording above). Novelty see NOVELTY.md.
