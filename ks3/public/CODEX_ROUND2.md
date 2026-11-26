# Four involution types excluded at order 24

*Public copy of a historical document. See the [public note](../PUBLIC_NOTE.md) for the consolidated claims and replay instructions.*

**PARTIAL RESULT · 2026-11-26.** If a real three-dimensional KS system has 24 rays, its orthogonality graph has no automorphism of type $2^k1^{24-2k}$ for $k=3,4,5,6$. Together with the earlier exclusions for $k=1,2$, an involution must move at least 14 rays. For each remaining $k=7,\ldots,12$, exactly eight triangles are also excluded. All six whole types remain open. This does not raise the unrestricted lower bound of 24.

## Published inputs

Li, Bright and Ganesh exclude orders through 23. A hypothetical order-24 KS system is therefore vertex-minimal. Its graph has minimum degree three, every vertex lies in a triangle, and two vertices have at most one common neighbour. A 010-colouring selects an independent set hitting every triangle. The 2026 smart-cubing paper still reports the bounds 24 and 31. The searches this round included minimum KS systems, symmetries, fixed colours and 01 gadgets. No priority claim is made. [Li–Bright–Ganesh](https://arxiv.org/abs/2306.13319), [Smart Cubing for Graph Search](https://drops.dagstuhl.de/storage/00lipics/lipics-vol379-cp2026/html/LIPIcs.CP.2026.33/LIPIcs.CP.2026.33.html)

Uijlen and Westerbaan used terminal colour types and reported the absence of a forced-1 vertex below order 17. The linked public driver currently loops over orders 1 through 13. We checked the fixed-side statements below independently. The eight-ray Clifton gadget itself is established in the literature. The forbidden subgraph tests use the 180 published injective-real-ray certificates, with the exact rational checker rerun on the same edge lists. [Uijlen–Westerbaan, Computations 2.1–2.2](https://westerbaan.name/~bas/math/ks-extended-abstract.pdf), [public driver](https://github.com/bwesterb/ks/blob/master/code/comp5.py), [gadget structures](https://arxiv.org/abs/1807.00113), [Siddique–Mian](https://arxiv.org/abs/2607.26413)

## Cutting at the fixed rays

Write $F$ for the induced graph on the fixed rays. Each exchanged pair has at most one neighbour in $F$, since any such neighbour sees both endpoints. Call these neighbours ports. Between two exchanged pairs the possibilities are no edges, a straight matching or a crossed matching. Both matchings together give a four-cycle. Each pair may also have its internal edge.

The core consists of the moved vertices and the ports. For every assignment of bits to the ports, enumerate whether it extends to a 010-colouring of the core. Every triangle containing a moved vertex is in the core. Thus a colouring of $F$ glues to a core colouring exactly when the port bits agree. Port–port edges can be left to $F$ throughout. If deleting a moved vertex leaves the extension relation unchanged, any colouring after its deletion gives a colouring of the full graph. Minimality excludes that case.

We enumerate port identities by order of first appearance, permitting an absent port. For $k=3,4$, internal edges are enumerated modulo pair permutations and flips. For $k=5,6$, we enumerate the underlying simple graph on pairs up to permutation, set signs to zero on a spanning forest by flipping pair endpoints, and exhaust all signs on the remaining edges and all internal-edge subsets. Repetitions from stabilizers are harmless. Each candidate passes squarefreeness, degree and triangle tests at the moved vertices. Two implementations evaluated the projected colour relations, one with integer bit tables and the other selecting a 1 in each uncovered triangle. They agreed, including on the tested deletions. [Interface enumeration](../scripts/round2_interfaces.py)

| $k$ | Local interfaces considered | Deletion sufficient | Exact obstruction used | Remaining condition on $F$ |
|---:|---:|---:|---:|---|
| 3 | 28 | 4 | 0 | In the 24 surviving symmetry-free layouts, the core forbids both distinguished ports being 1, so an incompatible exterior must force both to 1 |
| 4 | 25 | 9 | 0 | Every surviving interface has a port that an incompatible exterior must force to 1 |
| 5 | 221 | 145 | 20 | Each surviving core extends a specified pair set to 00, so an incompatible exterior must forbid that pair from being 00 |
| 6 | 4,477 | 2,352 | 588 | 1,535 excluded by fractional colouring, two tested against every fixed graph |

Counts use the indicated enumeration, with port–port edges included for $k=3,4$ and omitted for $k=5,6$. They are not counts of unlabelled 24-vertex graphs. The $k=3$ count also has a separate, symmetry-free check of all $2^3\cdot 3^3=216$ internal patterns and 15 port assignments. The symmetry-reduced script counts three layouts, of which two survive deletion. The surviving layouts have two disjoint triples joined by one edge. The two distinguished ports complete a Clifton gadget. Exactly the assignments with both distinguished ports 1 fail to extend, independently of a possible third port. [Direct enumeration](../scripts/round2_ports.py)

## Exact fixed-side certificates for $k=3,4,5$

The fixed-side searches establish three finite statements.

1. An embeddable graph on at most 18 vertices cannot force two distinct vertices to 1 in every 010-colouring.
2. A squarefree graph on at most 16 vertices admits a colouring with any specified vertex 0.
3. A squarefree graph on at most 14 vertices admits a colouring with any two specified vertices both 0.

For (1) the graph is colourable by the published size bound. A forced-1 terminal must lie in a triangle, since setting a vertex outside triangles to 0 is always safe. For (2) the same argument applies after establishing colourability. For all squarefree graphs of these sizes, a noncolourable example would persist after deleting all vertices outside triangles, and would also satisfy the forced-1 search predicate vacuously. The enumeration for (2) rules this out; a triangle-free graph has the all-zero colouring. For (3), if a terminal is outside triangles, first apply (2) to make the other terminal 0, then set the first to 0. Otherwise keep both. Unmarked vertices outside every triangle can be deleted together and restored as 0. These reductions leave a graph whose vertices are all in triangles.

**Coverage.** Take the union of all triangle edges as the skeleton. Generate it from the empty graph by adding one distinct triangle at a time. In a squarefree graph different triangles share at most one vertex. Any two old vertices used by a new triangle must be at distance at least four before insertion, or disconnected. An old edge would belong to two triangles, a two-step path produces a four-cycle via the new third vertex, and a three-step path closes to a four-cycle. For the two-step case its middle vertex cannot be the new triangle's third vertex, since that would reuse an old edge. This generates every valid skeleton in the order of any listing of its triangles. Isomorphic copies are merged by nauty 2.8.8 `labelg`. Extra edges may create neither triangles nor four-cycles. [Skeleton generator](../scripts/round2_fixed.py)

**SAT certificate.** For each skeleton use a variable per possible extra edge. Direct triangle and four-cycle clauses forbid illegal completions. Enumerate its colourings by choosing one vertex per triangle with consistent overlap. Such a colouring survives precisely when none of the extra edges joins two selected vertices. In (1) and (2), select at least two or at least one terminal, respectively, and require every surviving colouring to give every selected terminal 1. In (3), select at most two terminals and require every surviving colouring to give at least one of them 1. This covers the search for a pair that can never be 00. A SAT model may be blocked only by the checked image of a certificate-backed nonembeddable graph. Only five such images, all of catalogue ID 0 (legacy OBS[1]), were needed in (1). The other two searches needed no obstruction clauses. [DIMACS generation and DRAT replay](../scripts/round2_fixed_drat.py)

| Predicate sought | Nonempty skeletons | Upstream DRAT verified | Direct proof | SHA-256 of sorted proof index |
|---|---:|---:|---:|---|
| Two forced 1s, order ≤18 | 1,247 | 1,246 | 1 | `f23e4e6a4c412136dff03c7f768bfa0678c5e6a3e1dda2a2bd33253c89565600` |
| One forced 1, order ≤16 | 287 | 287 | 0 | `62b98749e99c024d3392e1464327ddbf9c1d7856515359230230c35cda0d160d` |
| No simultaneous 00, order ≤14 | 90 | 90 | 0 | `6e27208060e0d2395ce6fc12ee863258490b9a65d338cd491d65b3bda40c7481` |

The geometric part of the two-terminal certificate can also be replayed from these three graph6 skeletons. Each entry lists the zero-based obstruction ID and the injective image in its catalogue vertex order. The blocking clause contains only image edges outside the skeleton.

```text
["Pw?OWgGCGS@KCEP_GEH?SGPC",[[0,[0,8,7,13,5,14,11,1,3,4]],[0,[3,15,6,1,13,2,10,0,5,12]],[0,[4,15,9,1,14,2,12,0,8,10]]]]
["Q?C?GcKCOP?X@KOBOAPo?H_F?@_",[[0,[0,9,5,15,16,3,12,4,6,14]]]]
["Q_CaAC?GG`?dAKGcAPGQC@PF{??",[[0,[17,15,9,6,13,7,12,1,2,4]]]]
```

The direct proof handles six disjoint triangles. At most one edge can join each two triangles in a squarefree graph. Selecting one vertex from each triangle is a list problem in which any two lists forbid at most one pair of choices. Forbid one specified terminal, giving list sizes $2,3,3,3,3,3$. For a list of size $d$, assign each other list to the choice that could remove one of its options. If no choice removes an option from that list, assign it arbitrarily for a conservative test. For every such assignment, it suffices that some choice leaves a recursively feasible sorted size tuple. Empty tuples succeed, tuples containing zero fail. Exact induction gives success for the stated tuple. Thus every specified vertex can be 0. The monolithic SAT attempt for this skeleton hit its limit. [List induction](../scripts/round2_lists.py)

An independent edge-branching search also exhausted (2) and (3) in 385,101 and 141,629 nodes, respectively, with zero terminal hits before any embedding filter. Its time-limited run for (1) was incomplete. The completed certificate for (1) is the mixed proof above. [Native search](../scripts/round2_force.cpp)

## The two residual interfaces for $k=6$

$F$ has 12 vertices. By Cabello–Kleinmann–Portillo, its fractional chromatic number is at most three in a faithful real three-dimensional representation. A fractional three-colouring assigns each vertex a set of measure $1/3$, disjoint across edges. Equivalently take a finite fractional colouring and thin each vertex's colour set to the required measure. A random colour selects an independent set that hits every triangle almost surely, because the three disjoint sets of a triangle have total measure one. Therefore $F$ has a distribution of 010-colourings with marginal $1/3$ at every port. [Theorem 1](https://arxiv.org/abs/1606.01848)

For each of 1,535 interfaces the code finds an integer vector $w$ with entries in $\{-1,0,1\}$ such that every nonextending port string $x$ satisfies $3w\cdot x>\sum_i w_i$. Taking expectations contradicts the marginal condition if all exterior colourings fail. The remaining two interfaces each have five ports. Generate all 152,045 unlabelled squarefree graphs on 12 vertices with `geng -qf 12`. Assign the five ports injectively in every way that can give each fixed vertex degree at least three and a triangle. All 12,005,312 surviving assignments across the two interfaces admitted a compatible exterior colouring. This last step needed no embedding tests. The graph generator is a trusted enumeration dependency. [End-to-end replay](../scripts/round2_replay.py)

## Remaining types $k=7,\ldots,12$

**Every surviving graph needs at least nine triangles.** If exactly eight cover 24 vertices, they partition the vertices. Write ($(a,b,c)$) for pointwise-fixed triangles, fixed triangles with an internal transposition, and pairs of exchanged triangles. Then $a+b+2c=8$ and $b+3c=k$. This exhausts the actions up to relabelling within and between triples. Within exchanged triangles choose labels transported by the involution.

Fix the eight triples. An invariant variable represents each orbit of possible cross edges. Require minimum degree three and forbid every four-cycle. Each of the $3^8$ transversals must contain an edge: otherwise putting 1 on its eight selected vertices colours the graph when these are all its triangles. Lex comparisons use only permutations preserving the designated triples and commuting with the involution. The lexicographically least graph in each such orbit satisfies every comparison. A prefix guard is forced on equal bits and forbids a first decrease; setting each guard to actual prefix equality supplies an extension of each lex-minimal assignment.

All 13 actions passed CaDiCaL UNSAT and upstream DRAT verification. Counts per $k=7,8,9,10,11,12$ were $3,3,3,2,1,1$. In the initial three-second run without the final symmetry and degree clauses, several actions timed out. The final bounded runs finished for every action. The SHA-256 over sorted lines of directory name, CNF digest and proof digest was `5da7e46048dc5a16a64211f5521accde77b9955ae85aaba81e84ff49314dbe58`. [Eight-triangle replay](../scripts/round2_bases.py)

**The moved vertices must also induce a connected graph.** Form the quotient on the $k$ exchanged pairs, linking two pairs when a matching joins them. If it were disconnected, applying the involution on just one component would still be an automorphism, since its external neighbours are fixed or absent. Each component would have at least seven pairs by the exclusions above, whereas there are at most twelve. If the quotient is connected and its lift on moved vertices is disconnected, each lifted component projects onto every pair by following matching edges. There are exactly two components, one vertex from each pair in each component, exchanged by the involution. Remove one component, colour the smaller embeddable graph and copy colours back by the involution. All fixed incidences agree and no edge or triangle crosses between the two components. This contradicts noncolourability.

**Full-formula proof splitting.** The previous $k=7,8$ searches completed clause verification and reported UNSAT, but their 9–10 GiB proofs hit the memory guard in drat-trim. The other old runs hit either search time or RSS limits. The new serial cuber hashes the original CNF, branches on distinct orbit variables, and tries a 55,100-clause prefix before the whole formula. UNSAT for the weaker prefix with the same units is sufficient. A node closes only after DRAT verification. Time or memory limits split the node. Both children are tracked, and completed leaves and their hashes are checkpointed. The cap is 160 MiB per output file and 2.35 GB sampled child RSS. An audit rechecks the source witness file and each leaf proof.

For each type the pilot certified bit prefixes `1` and `010` in rung-variable order. A restart increased audited prefix coverage from $1/2$ to $5/8$. This fraction measures Boolean split space; it gives no estimate of graph counts or runtime remaining. The other prefixes are open. [Cuber](../scripts/round2_cubes.py)

## Local replay and scope

See the [public note](../PUBLIC_NOTE.md#reproducing-the-computations) for portable commands. The old launcher’s low-priority guarantee was withdrawn after the [referee replay](REVIEW_of_CODEX_ROUND2.md). The attempted Astra review client failed to initialize during this round. The separate AI referee report documents the subsequent checks.
