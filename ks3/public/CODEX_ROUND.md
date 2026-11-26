# Order-24 prime-order automorphisms

*Public copy of a historical document. See the [public note](../PUBLIC_NOTE.md) for the consolidated claims and replay instructions.*

**PARTIAL RESULT** · 2026-11-26

For a 24-ray real Kochen–Specker system in dimension three, the orthogonality
graph cannot have a permutation of cycle type $3^k1^{24-3k}$ for
$1\le k\le6$, or $2^k1^{24-2k}$ for $1\le k\le2$, as an automorphism.
The newly certified cases in this workspace are $3^3,3^4,3^5,3^6$.
The four previously certified types were rerun with dominance witnesses and
retained DRAT. The open cases in this round are $3^7,3^8,2^3,\ldots,2^{12}$.
There is no order-24 counterexample or full classification from this round.

## Literature check

The established bound is $24\le m_3\le31$, with $m_3$ the minimum size
of a three-dimensional KS vector system. The 2024 exclusion through order 23
relies on squarefreeness, minimum degree three, triangle coverage, and
non-010-colourability. The 2026 SAT + nauty paper addresses extensions of
specific ray sets. The 2026 cubing paper still gives the lower bound as 24.
[Li–Bright–Ganesh](https://arxiv.org/html/2306.13319v7),
[Li et al.](https://arxiv.org/html/2604.19947v1),
[Smart Cubing for Graph Search](https://drops.dagstuhl.de/storage/00lipics/lipics-vol379-cp2026/html/LIPIcs.CP.2026.33/LIPIcs.CP.2026.33.html)

Siddique–Mian give rational case-tree certificates for 180 real
non-embeddability graphs. This round replays the published Python checker on
all 180 and binds each check directly to the edge set used in SAT. The local
replay uses exact fractions. The project also reports Lean certificates. The
vendored source is pinned to commit dc7f772.
[kscert commit](https://github.com/shayaansiddique06/kscert/tree/dc7f772ca0b15fa9bdf7a2109fa9cc1d7d0990dc),
[Siddique–Mian](https://arxiv.org/html/2607.26413v1)

On 2026-11-26, the literature queries combined Kochen–Specker, order 24,
minimum three-dimensional ray count, automorphism, prime order, and
squarefree, including searches scoped to research archives and code
repositories. The sources consulted did not establish these specific order-24
types. This round records certificate coverage and makes no priority claim.

## Mathematical reduction and symmetry witnesses

A 24-ray KS system would be minimum by the published lower bound. Its graph
has no 4-cycle, has minimum degree at least three, and has every vertex in a
triangle. Every two permutations of the same cycle type are conjugate.
For each type fix one permutation $\sigma$ and use one edge variable per
orbit of unordered pairs under $\langle\sigma\rangle$. A triangle-orbit
variable is defined as the conjunction of the three edge variables. The
degree clauses count the multiplicity of each incident edge variable.

Each `C` witness is a 0/1 assignment. Its clause requires an edge with both
endpoints 1 or a triangle with all endpoints 0, which every non-010-colourable
graph satisfies for every witness assignment. Each `B` witness is an
injection of the vertices of an exactly certified non-embeddable graph. Its
clause forbids the simultaneous presence of all image edges. This is valid
for non-induced containment and applies to real rays.

For every recorded `L` witness $\pi$, the checker verifies
$\pi\sigma\pi^{-1}=\sigma^a$ with $a$ a unit modulo the order of
$\sigma$. Such a permutation induces a permutation $P$ of pair orbits
and preserves the graph properties, including 010-colourability and
embeddability. Within an orbit of the normaliser acting on labelled graphs,
choose a graph with lexicographically least edge vector $x$. It satisfies
$x\le_{\mathrm{lex}}(x_{P(1)},\ldots,x_{P(m)})$ for every recorded
$\pi$ simultaneously. Thus the choice of normaliser elements can depend
on the search without excluding any entire class.

The encoding uses fresh prefix variables. At step $i$, while the
preceding prefix is equal, the order clause forbids $x_i=1, x_{P(i)}=0$.
Clauses force the next prefix variable on equal bits, including at positions
fixed by $P$. Any vector satisfying the lex comparison extends to the
auxiliaries by assigning the actual prefix equality flags. These are
dominance clauses justified by the orbit argument. DRAT certifies the
augmented CNF, and independent witness checking justifies its added clauses.

Type $3^3$ was accelerated by inspecting the subgraph on the moved vertices
and their fixed neighbours before asking for a colouring. This merely
chooses which `B` witnesses to try first. In its checked CNF the used
obstruction IDs 0, 6, and 65 are the certificates with source indices 0
in order 10, 4 in order 11, and 158 in order 12, respectively. Fifteen image
clauses suffice, with no `C` clauses. Consequently the case $3^3$ is
excluded even for 010-colourable real orthogonality graphs that meet the
degree and triangle conditions.

## Retained certificates

Directory names below are relative to `runs/codex/`. Each contains
`instance.wit`, `instance.cnf`, `instance.drat`, `verify.txt`,
`solve.txt`, and `dratcheck.txt`. The last file records `s VERIFIED`.

| Type | Directory | L witnesses | C clauses | B clauses |
| --- | --- | ---: | ---: | ---: |
| $2^1$ | [p2k1-20261126-083501](../runs/codex/p2k1-20261126-083501/instance.wit) | 231 | 0 | 0 |
| $2^2$ | [p2k2-20261126-083503](../runs/codex/p2k2-20261126-083503/instance.wit) | 192 | 0 | 0 |
| $3^1$ | [p3k1-20261126-083501](../runs/codex/p3k1-20261126-083501/instance.wit) | 210 | 0 | 0 |
| $3^2$ | [p3k2-20261126-083503](../runs/codex/p3k2-20261126-083503/instance.wit) | 156 | 0 | 0 |
| $3^3$ | [p3k3-20261126-083653](../runs/codex/p3k3-20261126-083653/instance.wit) | 114 | 0 | 15 |
| $3^4$ | [p3k4-20261126-083509](../runs/codex/p3k4-20261126-083509/instance.wit) | 80 | 2190 | 0 |
| $3^5$ | [p3k5-20261126-083528](../runs/codex/p3k5-20261126-083528/instance.wit) | 56 | 811 | 0 |
| $3^6$ | [p3k6-20261126-083524](../runs/codex/p3k6-20261126-083524/instance.wit) | 42 | 409 | 0 |

The structural and non-dominance projection of each CNF additionally
passed the original `verify_sym.py`, with the certificate-backed obstruction
table where applicable. The full CNFs passed `codex_verify_sym.py` using the separately
written `verify_sym2.py` to re-derive dominance clauses as well. A wrong
cycle type, a permutation outside the normaliser, and a noninjective
obstruction map were rejected in the checker controls. The resume path
produced a second checked proof for $3^3$.
[Original checker](../scripts/verify_sym.py),
[Full checker](../scripts/codex_verify_sym.py),
Legacy cross-check (historical record),
Checker controls (historical record),
Resume test (historical record)

Search used PySAT 1.9.dev25 with CaDiCaL 1.9.5 and NetworkX 3.7.
Certification used the plain DIMACS invocation of the local CaDiCaL 1.9.4
binary and upstream drat-trim at commit
`2e3b2dc0ecf938addbd779d42877b6ed69d9a985`.
[PySAT API](https://pysathq.github.io/docs/html/api/solvers.html),
[NetworkX API](https://networkx.org/documentation/stable/reference/classes/graph.html),
[drat-trim source](https://github.com/marijnheule/drat-trim/tree/2e3b2dc0ecf938addbd779d42877b6ed69d9a985)

## Pending types and restart

The 12 pending types hit the five-second search limit. These runs are
unresolved. An additional obstruction-first probe of $3^7,3^8$ also hit the
limit. It found more obstruction instances early for $3^7$, but it did not
produce UNSAT. No survivor was reported by these probes. For $2^3$, an
exploratory moved-core enumeration found 24 layouts that the vertex-deletion
test did not discharge. This was a restricted check on the moved cores and
provides no exclusion of that full cycle type.
Initial results (historical record),
Obstruction-first probe (historical record),
Moved-core probe (historical record)

The historical batch used sampled RSS and reused compatible colouring and obstruction witnesses. The resume regenerated structured normaliser witnesses, so it did not replay every prior normaliser row. See the [Astra review](REVIEW_codex_astra.md). The later checked runs resolved both remaining order-three types. For current replay commands see the [public note](../PUBLIC_NOTE.md#reproducing-the-computations).
