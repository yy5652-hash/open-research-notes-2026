# Automorphism restrictions for three-dimensional Kochen–Specker systems on 24 rays

Yi Yu (New York University)

## Abstract

The smallest real three-dimensional Kochen–Specker system has between 24 and 31 rays by published results.  
We study the full orthogonality graph of a hypothetical system attaining 24.  
Checked SAT certificates exclude graph automorphisms of all odd prime orders.  
A reduction to the moved pairs and their fixed neighbours excludes involutions with at most six transpositions.  
Every remaining involution moves a connected induced subgraph, and its graph has at least nine triangles.  
Thus the graph automorphism group is a 2-group, possibly trivial, and the unrestricted 24-ray case remains open.

## Problem and scope

A ray is a one-dimensional subspace of $\mathbb R^3$. Let $S$ be a finite set of distinct rays. A **010-colouring** assigns bits to $S$ so that every orthogonal pair has at most one 1 and every mutually orthogonal triple has exactly one 1. A Kochen–Specker (KS) system is an $S$ admitting no such assignment. The minimum KS problem asks for $m_3=\min\{|S|:S\text{ is a KS system in }\mathbb R^3\}$. An orthogonal pair may occur without a third ray completing its basis in $S$. Kochen and Specker gave the original 117-ray construction. Li, Bright and Ganesh give the minimum-cardinality formulation used here in §§2.1–2.2. The question addressed in this note is which automorphisms could occur if $m_3=24$. [Kochen–Specker, *J. Math. Mech.* 17 (1967), 59–87](https://doi.org/10.1512/iumj.1968.17.17004) · [Li–Bright–Ganesh, IJCAI 2024, arXiv:2306.13319](https://arxiv.org/html/2306.13319v7)

The full orthogonality graph $G$ has an edge exactly when two rays are orthogonal. A graph is *embeddable* here if it has an injective map into the real rays that sends every edge to an orthogonal pair. An embedding may add orthogonalities. Thus an embeddable non-010-colourable graph gives a KS system, and a forbidden-subgraph test can use ordinary subgraph containment. This note concerns real rays and abstract automorphisms of the full graph. Realization of a graph automorphism by an orthogonal transformation is a separate question.

## Prior work and reproductions

- Conway and Kochen constructed the 31-ray system described by Peres. Arends, Ouaknine and Wampler obtained $m_3\ge18$ and established the structural constraints used below. Uijlen and Westerbaan obtained $m_3\ge22$. Li, Bright and Ganesh reached 23 and then 24, with Kirchweger, Peitl and Szeider independently obtaining 24 via SAT modulo symmetries and co-certificate learning. The local checks at orders 17, 18 and 19 reproduce exclusions already implied by these bounds. The local certified order-19 run covered 352 cubes and rejected eight geometric candidates using the two known obstructions below. This historical benchmark is outside the order-24 replay bundle. [Peres 1991](https://doi.org/10.1088/0305-4470/24/4/003) · [Peres, *Quantum Theory: Concepts and Methods*](https://doi.org/10.1007/0-306-47120-5) · [Arends–Ouaknine–Wampler](https://arxiv.org/abs/1111.3301) · [Uijlen–Westerbaan](https://doi.org/10.1007/s00354-016-0202-5) · [Li–Bright–Ganesh](https://www.ijcai.org/proceedings/2024/0210.pdf) · [Kirchweger–Peitl–Szeider](https://arxiv.org/abs/2306.10427)
- Li, Bright and Ganesh had already found the two ten-vertex non-embeddable graphs called OBS[0] and OBS[1] in the early work. The accompanying hand proofs independently rederive their non-embeddability for distinct real rays. Siddique and Mian subsequently published exact rational certificates for the geometric obstructions used in the earlier minimum-bound search and report a Lean 4 verification. The local exact Python replay reproduces the verification of 180 distinct certified graphs, with 291 source rows before deduplication. In the certificate catalogue, ID 0 is isomorphic to legacy OBS[1] and ID 1 to legacy OBS[0]. The two hand proofs do not cover catalogue IDs 6 and 65. [OBS[0] hand proof](embed/OBS0_PROOF.md) · [OBS[1] hand proof](embed/OBS1_PROOF.md) · [Sonnet review](REVIEW_sonnet.md) · [Astra review](public/REVIEW_codex_astra.md) · [MathCheck](https://github.com/BrianLi009/MathCheck) · [Siddique–Mian, arXiv:2607.26413](https://arxiv.org/abs/2607.26413)
- Uijlen and Westerbaan introduced fixed-colour and terminal-type constraints in their KS search. Their Computation 2.1 states that no embeddable graph on fewer than 17 vertices has a vertex fixed to 1, and Computation 2.2 tabulates the small terminal types. The embeddable special cases of the order-16 one-zero and order-14 two-zero statements below reproduce consequences of those computations. The linked `comp5.py` loops over orders 1–13, while our order-16 check directly covers all squarefree graphs. The eight-vertex gadget that forbids two distinguished 1s is Clifton's known gadget. The fractional chromatic bound used at order 12 is due to Cabello, Kleinmann and Portillo. [Uijlen–Westerbaan, Computations 2.1–2.2](https://westerbaan.name/~bas/math/ks-extended-abstract.pdf) · [Public driver](https://github.com/bwesterb/ks/blob/master/code/comp5.py) · [Clifton](https://doi.org/10.1119/1.17239) · [Ramanathan et al., arXiv:1807.00113](https://arxiv.org/abs/1807.00113) · [Cabello–Kleinmann–Portillo, Theorem 1](https://arxiv.org/abs/1606.01848) · [Round 2 review](public/REVIEW_of_CODEX_ROUND2.md)
- Cabello exhibited a set with 14 complete bases and reported orthogonality-graph automorphism group sizes computed by Stefan Trandafir. Li, Bright, Trandafir, Cabello and Ganesh proved uniqueness of the Schütte set through order 33 among extensions of the specified 25-ray completion of the Yu–Oh set. Trandafir and Cabello studied a different restricted generation problem. Kernaghan reports minima in finite coordinate pools. *Smart Cubing for Graph Search* gives the general bounds as 24 and 31. These lines of work provide context for the order-24 restrictions. The searches summarized in the novelty record and the reviews are limited. External priority for the specific restrictions reported here remains undetermined. [Novelty record](NOVELTY.md) · [Cabello, arXiv:2508.07335](https://arxiv.org/abs/2508.07335) · [Li et al., arXiv:2604.19947](https://arxiv.org/abs/2604.19947) · [Trandafir–Cabello, arXiv:2501.11640](https://arxiv.org/abs/2501.11640) · [Kernaghan, arXiv:2603.16988](https://arxiv.org/abs/2603.16988) · [Smart Cubing, CP 2026](https://doi.org/10.4230/LIPIcs.CP.2026.33)

## Odd prime orders

**Result.** For a real 24-ray KS system, the full orthogonality graph has no automorphism of prime order $p\ge3$. In the table, $p^k$ denotes $k$ cycles of length $p$, with fixed points filling the 24 positions. Two permutations of the same cycle type are conjugate, so one representative suffices per type.

| Prime | Types excluded | Certificate ingredients |
| --- | --- | --- |
| 23, 19, 17, 13 | One cycle for each prime | Structure alone |
| 11 | $11,11^2$ | Structure alone |
| 7 | $7,7^2,7^3$ | Structure alone |
| 5 | $5,5^2,5^3,5^4$ | Structure alone except $5^3$, which uses 225 colouring clauses |
| 3 | $3,3^2$ | Structure and normaliser constraints |
| 3 | $3^3$ | Structure, normaliser constraints and 15 exact obstruction clauses |
| 3 | $3^4,3^5,3^6$ | Structure, normaliser constraints and colouring clauses |
| 3 | $3^7,3^8$ | Structure, normaliser constraints, colouring clauses and exact obstruction clauses |

**Structural and SAT reduction.** Any proper ray subset is colourable by the published lower bound. A vertex in no triangle can always be restored with colour 0. A vertex of degree two that lies in a triangle has adjacent neighbours, so it can be restored with 1 when both neighbours have 0 and with 0 otherwise. Therefore the full graph has minimum degree three and every vertex is in a triangle. It has no four-cycle as a subgraph because two distinct rays have just one common perpendicular ray. With one edge variable per pair orbit and one conjunction variable per triple orbit, impose these structural constraints. Degree clauses count orbit multiplicities. For each proposed colouring, add the necessary disjunction that some edge has both endpoints 1 or some triangle has all endpoints 0. For each injective image of a certified non-embeddable graph, forbid the conjunction of the image edges. A KS graph satisfies all these cuts regardless of how the witnesses were selected. To justify the extra symmetry clauses, choose a lexicographically least edge vector in the orbit of the normaliser of the cyclic action. It satisfies every recorded comparison at once, and assigning prefix guards their actual equality bits extends it to the added variables. The clause checker rederives the formula and witnesses, and a separate upstream `drat-trim` check certifies UNSAT. [Prime-order review](REVIEW_sonnet.md) · [First round](public/CODEX_ROUND.md) · [Astra review](public/REVIEW_codex_astra.md) · [Prime-order generator](scripts/sym_search.py) · [Round generator](scripts/codex_sym_search.py) · [Witness replay](scripts/public_replay.py)

**Review details.** Of the 13 high-prime types, 12 are structurally UNSAT. The Sonnet report gives 14 as the denominator, but its own type list contains 13. No high-prime certificate uses a geometric obstruction. The order-17 test reported by Sonnet produced noncolourable invariant graphs before geometry, and Astra's executable appendix provides an order-24 positive control with a structural model for $3^3$. For $3^3$, each moved orbit has at most one fixed neighbour, since that neighbour sees all three vertices. Among the $2^{12}$ invariant patterns on the moved vertices, 226 pass squarefreeness and moved internal degree at least two. Adding fixed neighbours in the 15 possible incidence patterns leaves 90 layouts satisfying the moved-side structural tests. Each contained an exact obstruction, with counts 54, 27 and 9 for IDs 0, 6 and 65, respectively. This excludes the type even without non-010-colourability. The repeated $3^3$ run reproduced the same witness, CNF and DRAT bytes. The other clause checker rederived the formula after deletion of the normaliser groups. The two clause checkers share similar structural logic, while Astra's independent appendix also generates the search from the definitions. The later reviewed $3^7$ and $3^8$ certificates supersede the initial timeout report. The historical resume reused compatible colouring and obstruction witnesses and regenerated structured normaliser comparisons. Its RSS figures are sampled measurements. [Sonnet review](REVIEW_sonnet.md) · [Astra review, Checks A and B](public/REVIEW_codex_astra.md) · [Full witness checker](scripts/codex_verify_sym.py)

## Involutions moving at most twelve vertices

**Result.** Types $2^k$ for $1\le k\le6$ are excluded. For $k=1$, the moved degree is at most two. For $k=2$, degree three would require both internal pair edges and a matching between the pairs, producing a four-cycle. These two cases also have checked SAT certificates. [First round](public/CODEX_ROUND.md) · [Round 2 review](public/REVIEW_of_CODEX_ROUND2.md) · [Witness replay](scripts/public_replay.py)

**Reduction for $k=3,4,5,6$.** Between two exchanged pairs there is at most one matching, and each pair has at most one fixed neighbour, called its port. The core contains the moved vertices and their ports. Let $F$ be the induced fixed graph. Every triangle that meets the moved set belongs to the core, and all port–port edges can be enforced by $F$. A 010-colouring of $F$ glues to a core colouring if their port bits agree. If deleting one moved vertex leaves the possible port strings unchanged, the smaller graph can be coloured by minimality and such a colouring extends. The enumeration allows absent and shared ports. It checks degree and triangle coverage at the moved vertices and forbids four-cycles. In the larger cases it exhausts quotient graphs on pairs, with one sign choice per matching off a spanning forest and every subset of internal pair edges. [Round 2, cutting at the fixed rays](public/CODEX_ROUND2.md#cutting-at-the-fixed-rays) · [Interface enumeration](scripts/round2_interfaces.py)

| $k$ | What a surviving core requires of an incompatible fixed graph | How incompatibility is excluded |
| --- | --- | --- |
| 3 | Both distinguished Clifton ports must be 1 in every 010-colouring of the exterior. The core forbids `11`, independently of the optional third port. | An embeddable graph on at most 18 vertices cannot force two distinct vertices to 1. The symmetry-free count is 28 layouts, four discharged by deletion. The reduced count is three layouts, of which two survive deletion. |
| 4 | Each of the 16 survivors has a port that is 1 in every incompatible assignment. | Every squarefree graph on at most 16 vertices admits a colouring giving any specified vertex 0. The reduced census has 25 layouts and nine deletions. |
| 5 | Each of the 56 survivors has a pair of ports for which `00` extends to the core. | Every squarefree graph on at most 14 vertices admits a colouring giving any specified pair `00`. The reduced census has 221 layouts, 145 deletions and 20 exact obstruction exclusions. |
| 6 | After deletion and obstruction tests, 1,535 interfaces admit an integer separation certificate and two remain. | The separation certificates use the uniform $1/3$ marginals on $F$. The two remaining interfaces have five ports each and pass the complete squarefree census below. |

**Fixed-side certificates.** Vertices outside triangles can be restored with 0. A forced-1 terminal must therefore lie in a triangle. In the two-zero search, if a requested vertex lies outside triangles, the one-zero lemma applies to the other terminal before restoration. Enumerate the union of the triangle edges by adding triangles. Any pair of old vertices used by a new triangle must be at distance at least four or disconnected, which forbids shared edges and new four-cycles. Canonical labelling merges isomorphic skeletons. A variable for each optional extra edge describes completions, with clauses excluding new triangles and four-cycles. A skeleton colouring survives precisely when no extra edge joins two selected vertices. The terminal predicates demand, respectively, two forced 1s, one forced 1, or failure to achieve `00`. The corresponding searches have 1,246, 287 and 90 checked DRAT instances. The at-most-18 search additionally uses five checked obstruction images of catalogue ID 0 and a direct finite list induction for six disjoint triangles. In that skeleton each pair of triangles has at most one cross edge, so each pair of lists forbids at most one pair of choices. The recurrence on sorted remaining list sizes succeeds for sizes $(2,3,3,3,3,3)$ after forbidding a specified terminal. The squarefree one-zero search also excludes uncolourable graphs in its range, since an uncolourable graph would satisfy its terminal predicate vacuously. An independent native enumeration rechecked the one-zero and two-zero cases. Its historical two-forced-1 run was incomplete. [Round 2, fixed-side certificates](public/CODEX_ROUND2.md) · [DRAT replay](scripts/round2_fixed_drat.py) · [List induction](scripts/round2_lists.py) · [Native replay](scripts/round2_replay.py) · [Round 2 review](public/REVIEW_of_CODEX_ROUND2.md)

**The six-pair case.** The induced fixed graph has a faithful real representation in dimension at most three. Cabello–Kleinmann–Portillo give a fractional chromatic number at most three on at most 12 rays. Normalize the fractional colouring to a probability space and thin each vertex's set to measure $1/3$ while maintaining disjointness across edges. A random colour then gives a 010-colouring almost surely and every port has marginal $1/3$. For each separated core, every nonextending port string $x$ satisfies $3w\cdot x>\sum_iw_i$ for a checked integer vector $w$. This is incompatible with the stipulated marginals if all strings are nonextending. For the last two cores, nauty `geng -qf 12` generates 152,045 unlabelled squarefree graphs. Test every injective port assignment that could give the fixed vertices the required degree and triangle coverage. A fixed vertex can acquire a triangle through the moved side exactly when it has two adjacent moved neighbours. All 6,002,656 eligible assignments per core admit compatible colourings, including some assignments that would create additional four-cycles upon gluing. The AI review used an independently written colouring and port enumerator with the same nauty census. [Fractional-colouring theorem](https://arxiv.org/abs/1606.01848) · [Round 2](public/CODEX_ROUND2.md) · [Census replay](scripts/round2_replay.py) · [Round 2 review](public/REVIEW_of_CODEX_ROUND2.md)

## Remaining involutions and the graph automorphism group

**The moved vertices must induce a connected graph.** Form the quotient on exchanged pairs, joining two pairs if a matching joins them. Swapping any one component of a disconnected quotient would be an automorphism because fixed neighbours see both endpoints equally. Each nonempty component would require at least seven pairs, but the action has at most twelve. If the quotient is connected but its lift on moved vertices is disconnected, matching paths show that every lifted component meets every pair. There are exactly two components, exchanged by the involution. Colour the smaller system obtained by deleting one component, then copy the other component's colours back along the involution. Fixed incidences agree and no edge or triangle crosses the two components. This contradicts the KS condition. [Round 2](public/CODEX_ROUND2.md) · [Round 2 review](public/REVIEW_of_CODEX_ROUND2.md)

**Every remaining involution requires at least nine triangles.** Eight triangles would partition the 24 vertices because each vertex belongs to a triangle. An action with $a$ exchanged triple-pairs and $b$ internally swapped triples satisfies $3a+b=k$ and $2a+b\le8$. For $k=7,\ldots,12$ the counts of actions up to relabelling are $3,3,3,2,1,1$. For each, use orbit variables for the cross edges, enforce squarefreeness and minimum degree three, and insist that every one of the $3^8$ transversals contains an edge. Under the eight-triangle hypothesis an edge-free transversal gives a 010-colouring. The model may allow extra triangles, since UNSAT of the weaker model suffices. Lex comparisons use permutations preserving the triples and commuting with the involution. CaDiCaL and upstream `drat-trim` verified all 13 instances. [Round 2](public/CODEX_ROUND2.md) · [Eight-triangle replay](scripts/round2_bases.py) · [Round 2 review](public/REVIEW_of_CODEX_ROUND2.md)

**Consequence.** By Cauchy's theorem the odd-prime exclusions force $|\operatorname{Aut}(G)|=2^a$ for some $a\ge0$. If the group is nontrivial it contains an involution, and each involution moves at least 14 vertices. A graph with trivial automorphism group satisfies the exclusions vacuously. [Prime-order review](REVIEW_sonnet.md) · [Astra review](public/REVIEW_codex_astra.md) · [Round 2 review](public/REVIEW_of_CODEX_ROUND2.md)

**Partial proof-tree replay for $2^7$ and $2^8$.** Each frozen parent formula has two reviewed UNSAT branches, with prefixes `1` and `010` in the rung-variable order. They account for $1/2+1/8=5/8$ of each Boolean split space. Checking the source witnesses, parent hash and the DRAT of a branch proves the branch exclusion. When a clause prefix plus the branch units is UNSAT, the full parent plus those units is also UNSAT. This share gives no estimate of graph counts or remaining runtime. Whole-formula solver reports for these two types remain uncertified because the corresponding 9–10 GiB proof checks exceeded the memory guard. The old launcher's low-priority guarantee is withdrawn after the review showed its preflight could return success without changing process priority. [Round 2](public/CODEX_ROUND2.md) · [Cube script](scripts/round2_cubes.py) · [Pilot replay](scripts/public_replay.py) · [Round 2 review](public/REVIEW_of_CODEX_ROUND2.md)

## Open problems

Determine whether any real 24-ray KS system exists, including the case of a trivial automorphism group. The whole types $2^7$ through $2^{12}$ remain open. The exact minimum is still unknown within $24\le m_3\le31$. The geometry-dependent restrictions in this note have only been checked for real rays. There is no new complex bound or end-to-end Lean formalization here.

## Reproducing the computations

Start in the bundle root and preserve the relative paths in `PUBLIC_FILES.txt`. The replay environment used Python 3.12 with assertions enabled, NetworkX 3.7, PySAT `python-sat` 1.9.dev25, standalone CaDiCaL reporting 1.9.4, and upstream `drat-trim` at commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`. The fixed-graph census uses nauty 2.8.8 and the native check needs a C++17 `clang++`. The scripts that guard child RSS use macOS process accounting. Build or place the four native executables at the following paths. The quoted tool versions reproduce the environment used in the checks. [CaDiCaL rel-1.9.4](https://github.com/arminbiere/cadical/tree/rel-1.9.4) · [drat-trim source](https://github.com/marijnheule/drat-trim/tree/2e3b2dc0ecf938addbd779d42877b6ed69d9a985) · [nauty releases](https://pallini.di.uniroma1.it/) · [PySAT](https://pysathq.github.io/docs/html/api/solvers.html)

| Executable | Path relative to the bundle root |
| --- | --- |
| CaDiCaL | `ext/MathCheck/cadical-ks-full/build/cadical` |
| drat-trim | `bin/drat-trim-up` |
| geng | `ext/MathCheck/nauty2_8_8/geng` |
| labelg | `ext/MathCheck/nauty2_8_8/labelg` |

The pinned rational certificate data and its upstream Python checker are included under `runs/codex/kscert/`. The graph6 input for the legacy checkers is from MathCheck at `b90a63501531660b16f67c41865227757da032a6`. The witness streams in the file list are computational inputs. CNFs and DRAT traces are regenerated. `public_replay.py` checks the reconstruction and regenerates the proof with the witness set frozen. Run each type separately if time or memory is limited. The larger order-three instances can require gigabytes of scratch space. [Pinned kscert sources](https://github.com/shayaansiddique06/kscert/tree/dc7f772ca0b15fa9bdf7a2109fa9cc1d7d0990dc) · [Pinned MathCheck sources](https://github.com/BrianLi009/MathCheck/tree/b90a63501531660b16f67c41865227757da032a6)

```sh
python3.12 -m venv .replay-venv
export PY=.replay-venv/bin/python
"$PY" -m pip install "networkx==3.7" "python-sat==1.9.dev25"
"$PY" -B scripts/codex_obstructions.py

for p in 5 7 11 13 17 19 23; do
  k=1
  while [ "$((p * k))" -le 24 ]; do
    "$PY" -B scripts/public_replay.py "$p" "$k" || exit 1
    k=$((k + 1))
  done
done
for k in 1 2 3 4 5 6 7 8; do
  "$PY" -B scripts/public_replay.py 3 "$k" || exit 1
done
for k in 1 2; do
  "$PY" -B scripts/public_replay.py 2 "$k" || exit 1
done
```

Round 2 regenerates the interfaces, exact fixed-side proofs and the eight-triangle certificates. Compare the proof indices with the digests in the round report when using the same solver build. A different valid DRAT proof can give a different digest. A time or resource limit leaves the affected case unchecked in that replay. The last loop replays only the reviewed branches and should print `AUDITED PARTIAL` with coverage `5/8` for each type.

```sh
W="$PWD/public-replay-round2"
"$PY" -B scripts/round2_ports.py
for k in 3 4; do "$PY" -B scripts/round2_interfaces.py "$k" --cross-check; done
"$PY" -B scripts/round2_interfaces.py 5 --omit-port-edges --obstructions --cross-check
"$PY" -B scripts/round2_replay.py six --cross-check
for mode in two one zero-pair; do
  "$PY" -B scripts/round2_fixed_drat.py "$mode" --work "$W/fixed" --seconds 60 --budget 300 || exit 1
done
for k in 7 8 9 10 11 12; do
  "$PY" -B scripts/round2_bases.py "$k" --work "$W/bases" --seconds 15 || exit 1
done
for k in 7 8; do "$PY" -B scripts/public_replay.py 2 "$k" || exit 1; done
```

The standalone native cross-checks use `scripts/round2_replay.py one` and `scripts/round2_replay.py zero-pair`. Exact arithmetic and independent DRAT checking support the finite claims. Coverage also relies on the mathematical reductions and on nauty for graph generation and canonical labelling. The accompanying rounds are historical records. Their model reviews and this note specify the corrections and the final scope.

## AI use

This work was produced and checked with AI tools, including OpenAI Codex models gpt-6.2-astra and gpt-6.2-sol and Anthropic Claude. The accompanying referee reports are AI-generated. The work has not been reviewed by a human expert.

## References

1. S. Kochen and E. P. Specker, *The Problem of Hidden Variables in Quantum Mechanics*, J. Math. Mech. 17 (1967), 59–87. [DOI](https://doi.org/10.1512/iumj.1968.17.17004)
2. A. Peres, *Two simple proofs of the Kochen–Specker theorem*, J. Phys. A 24 (1991), 175–178, and *Quantum Theory: Concepts and Methods*. [Article](https://doi.org/10.1088/0305-4470/24/4/003) · [Book](https://doi.org/10.1007/0-306-47120-5)
3. F. Arends, J. Ouaknine and C. W. Wampler, *On Searching for Small Kochen–Specker Vector Systems*, WG 2011. [arXiv:1111.3301](https://arxiv.org/abs/1111.3301)
4. S. Uijlen and B. Westerbaan, *A Kochen–Specker System Has at Least 22 Vectors*, New Generation Computing 34 (2016), 3–23. [DOI](https://doi.org/10.1007/s00354-016-0202-5)
5. M. Kirchweger, D. Peitl and S. Szeider, *Co-Certificate Learning with SAT Modulo Symmetries*, IJCAI 2023. [arXiv:2306.10427](https://arxiv.org/abs/2306.10427)
6. Z. Li, C. Bright and V. Ganesh, *A SAT Solver + Computer Algebra Attack on the Minimum Kochen–Specker Problem*, IJCAI 2024. [arXiv:2306.13319](https://arxiv.org/abs/2306.13319) · [DOI](https://doi.org/10.24963/ijcai.2024/210)
7. S. Siddique and I. Mian, *Machine-Checked Certificates for the Geometric Half of the Minimum Kochen–Specker Bound*, 2026. [arXiv:2607.26413](https://arxiv.org/abs/2607.26413)
8. R. Clifton, *Getting contextual and nonlocal elements of reality the easy way*, Am. J. Phys. 61 (1993), 443–447. R. Ramanathan et al., *Gadget structures in proofs of the Kochen–Specker theorem*. [Clifton DOI](https://doi.org/10.1119/1.17239) · [arXiv:1807.00113](https://arxiv.org/abs/1807.00113)
9. A. Cabello, M. Kleinmann and J. R. Portillo, *Quantum state-independent contextuality requires 13 rays*, J. Phys. A 49 (2016), 38LT01. [arXiv:1606.01848](https://arxiv.org/abs/1606.01848)
10. A. Cabello, *The simplest Kochen–Specker set*, Phys. Rev. Lett. 135 (2025), 190203. [arXiv:2508.07335](https://arxiv.org/abs/2508.07335)
11. S. Trandafir and A. Cabello, *Two fundamental solutions to the rigid Kochen–Specker set problem and the solution to the minimal Kochen–Specker set problem under one assumption*, Phys. Rev. A 111 (2025), 052204. [arXiv:2501.11640](https://arxiv.org/abs/2501.11640)
12. Z. Li, C. Bright, S. Trandafir, A. Cabello and V. Ganesh, *SAT + nauty*, 2026. [arXiv:2604.19947](https://arxiv.org/abs/2604.19947)
13. M. Kernaghan, *The Algebraic Landscape of Kochen–Specker Sets in Dimension Three*, 2026. [arXiv:2603.16988](https://arxiv.org/abs/2603.16988)
14. *Smart Cubing for Graph Search: A Comparative Study*, CP 2026. [DOI](https://doi.org/10.4230/LIPIcs.CP.2026.33)
