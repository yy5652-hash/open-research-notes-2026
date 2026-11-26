# Referee report on the order-24 Kochen–Specker claim

*Public copy of a historical document. See the [public note](../PUBLIC_NOTE.md) for the consolidated claims and replay instructions.*

**Theorem verdict — VALID for each of the eight cycle types.** For 24 distinct real rays in dimension three forming a Kochen–Specker (KS) system, its orthogonality graph admits none of the permutations in the table below. I replayed each retained proof and obtained all eight exclusions again with new code that reads no project CNF, DRAT, witness, or search output. No fatal step in the theorem was found. The result leaves the general bound at $24\leq m_3\leq31$.

**Report verdict — VALID WITH FIXES.** `CODEX_ROUND.md` was the only round file. Its 08:42 snapshot and the later state of the folder differ. Two subsequent certificates also exclude $3^7$ and $3^8$. I replayed both. Thus all nonidentity order-three cycle types on 24 vertices are now excluded for a real KS orthogonality graph. The separate $3^3$ restart reproduced the first proof byte for byte. The timeout, restart and resource qualifications appear below.

## Verdict per cycle type

Fixed points fill the remaining positions. L counts normaliser witnesses, C counts colouring clauses and B counts obstruction clauses. Every row passed a fresh expected-type check, a second check of the structural and C/B clauses, a plain CaDiCaL solve returning exit 20, and a DRAT replay returning `s VERIFIED`. The last column gives the result of the independent programs in the appendix.

| Type | Verdict | L | C | B | Independent result |
|---|---|---:|---:|---:|---|
| $2^1$ | VALID | 231 | 0 | 0 | Structural formula UNSAT |
| $2^2$ | VALID | 192 | 0 | 0 | Structural formula UNSAT |
| $3^1$ | VALID | 210 | 0 | 0 | Structural formula UNSAT |
| $3^2$ | VALID | 156 | 0 | 0 | Structural formula UNSAT |
| $3^3$ | VALID | 114 | 0 | 15 | Structural formula SAT. All 90 possible local layouts contain a real obstruction. |
| $3^4$ | VALID | 80 | 2,190 | 0 | UNSAT after 1,027 freshly coloured models |
| $3^5$ | VALID | 56 | 811 | 0 | UNSAT after 395 freshly coloured models |
| $3^6$ | VALID | 42 | 409 | 0 | UNSAT after 422 freshly coloured models |

## Audit of the proof

| Lines in `CODEX_ROUND.md` | Verdict | Reason |
|---|---|---|
| 5–11, 15–22 | VALID for the theorem and the round's scope | Li–Bright–Ganesh exclude systems through 23. A 24-ray KS system would therefore be minimum. The four older types occur in `runs/sym/RESULTS.tsv`. The four additions in this round are $3^3$ through $3^6$. A graph with trivial automorphism group satisfies every symmetry exclusion vacuously. The unrestricted order-24 problem remains open. |
| 24–36 | VALID for the certificate attribution and the limited novelty statement | The pinned repository contains the same four certificate files and the same Python checker, confirmed by Git blob hashes. All 180 rational case trees replayed. The distinction between the 180 graphs and the 291 database rows matters. The source and priority checks are given below. |
| 40–46 | VALID | Two distinct real rays have only one common perpendicular ray, so a 4-cycle is impossible even when it has chords. By minimum size, deleting any vertex leaves a colourable system. A vertex in no triangle can be restored with 0. If a vertex of degree at most two lies in a triangle, its two neighbours are adjacent, and it can be restored with 1 exactly when both neighbours have 0. This proves both minimum degree and triangle coverage for the original orthogonality graph. Relabelling conjugates any automorphism of the stated type to the prescribed permutation. |
| 43–46, implementation | VALID | A pair-orbit bit describes exactly the invariant edge choices. The retained CNF has the three implications from a triangle to its edges and the converse. It forbids all three 4-cycles on each four-set. At a vertex, let $w_e$ count incident neighbours represented by edge bit $e$. For each set of bits of total weight at most two, a clause demands a true bit outside it. Those sets have size at most two. This gives degree at least three even when several neighbours share a bit. |
| 48–53 | VALID | For each binary assignment, a KS graph must contain a 1–1 edge or an all-zero triangle. The resulting disjunction is necessary however the assignment was found. For B, the checker validates the injection, range and every image edge using the graph actually certified. A host embedding would restrict to an embedding of the forbidden subgraph. Extra orthogonalities are allowed under `STATEMENT.md` lines 16–23. |
| 55–71 | VALID | Conjugating the generator to a unit power preserves its cyclic subgroup and permutes its pair orbits. The least edge vector among all normaliser images satisfies every recorded comparison simultaneously, including adaptively chosen ones. Using the inverse action gives the same set of images. At an equal prefix the order clause forbids the first disagreement $(1,0)$. Equal bits force the next flag, also at fixed positions. Assigning the actual prefix-equality flags satisfies all auxiliary clauses of a lex-minimal graph. Every C and B clause holds on every genuine solution, including that representative. DRAT then excludes the resulting formula. |
| 73–80 | VALID, including the stronger statement about colourable graphs | The search first tries the moved vertices and their fixed neighbours. The certificate uses exactly 9 images of ID 0, 3 of ID 6, and 3 of ID 65. Their zero-based source positions are respectively (order 10, row 0), (11, 4), and (12, 158). None of the 15 clauses uses a colouring. The independent 90-layout calculation below proves the same stronger result. |
| 82–101 | VALID for the files, counts and checks | All eight listed directories contain the six named files. The figures in the table are fresh counts. For the legacy checker I removed the L clause groups and their auxiliaries in memory, kept the remaining clauses in order, and supplied the certificate-backed graph table. This is a check of the formula **after deleting** those groups. Existentially eliminating the prefix variables from the full formula would retain the lex restrictions. |
| 101–105 | VALID WITH FIXES | The full checker calls `verify_sym2.main()`. Its structural logic and the legacy checker's are closely related, so their agreement alone gives limited protection against a shared encoding error. I reran all three negative controls in memory. Wrong cycle type, a permutation exchanging a fixed with a moved vertex, and a repeated obstruction image were each rejected. Both $3^3$ directories passed, but their witnesses, CNFs and DRATs are respectively byte-identical. “Second checked proof” means a second execution. Counting it as independent proof evidence would be invalid at the byte comparison. |
| 112–118, 156–162 | VALID for the reported software and replay procedure | The installed versions are python-sat 1.9.dev25 and NetworkX 3.7. Search imports `Cadical195`. The stand-alone proof solver identifies itself as 1.9.4. The drat-trim source checkout is at `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`. All 156 manifest entries matched. The manifest omits some imported verifier modules and the checker executable, so it identifies a set of artifacts rather than the entire execution environment. I used `--expect-type` on each replay to bind the checked computation to its table row. |
| 122–131 | VALID as a report on the short probes | The initial table has 13 timeouts, including the first try at $3^3$. The later same-round certificate leaves 12 pending at that cutoff. The obstruction-first $3^7$ probe saved 1,030 B rows versus 785 in the initial slice. Neither short probe reported a survivor or supplied a proof. Replaying the $2^3$ core test gave 24 unresolved layouts and 4 discharged by vertex deletion. Those counts do not settle the full type. |
| 133–151 | VALID WITH FIXES | The driver allows two workers and runs stages sequentially per worker. It checks a child's sampled RSS about every 50 ms, with a kill threshold of 2,350,000,000 bytes. Sampling leaves inter-sample peaks unknown. The maximum logged sample of **176,979,968 bytes** is correct for the original light runs. The load check uses the one-minute average at batch launch. Resume picks the witness file with the newest modification time, accepts complete newline-terminated C rows and compatible B rows, deduplicates their clauses and regenerates the structured L witnesses. A literal promise to replay *every* prior L row fails at `codex_sym_search.py` lines 85–95, in particular for previously sampled random lex witnesses. This affects search reuse only. |
| 10, 122–125, 138–154, read as current status | INVALID for the present-tense claim that $3^7,3^8$ are open or the long batch has yet to start | The fatal step is carrying the five-second timeout forward past the completed 08:54 and 08:59 proof checks. The later directories and fresh replays are listed below. Splitting involutions by moved cores is a proposed route. A complete covering proof for the ten remaining involution types is still absent. |

### Geometric checks against the earlier proof files

**VALID.** The earlier hand proofs are `embed/OBS0_PROOF.md` and `embed/OBS1_PROOF.md`. I decoded their graph6 records and obtained exactly the listed 16 and 15 edges. For OBS[0], when the plane parameter $c=0$, each alternative for edge 0–5 forces a pair of coincident rays. When $c\ne0$, the chain of perpendicularities gives $c^4=1$ for a finite nonzero initial slope, contradicting $|c|<1$. Slopes zero and infinity each force an explicit coincidence. For OBS[1], the three cross-plane edges give equations (i)–(iii) with the displayed signs. A zero sine or cosine forces coincidence. In the remaining branch the equations force $c_{04}c_{42}c_{02}=1$, impossible since the three absolute values are strictly below one. The separate $c_{04}=0$ branch is inconsistent before division.

The two indexing systems are easy to confuse. By exact graph isomorphism, the round's **ID 0 is hand-proof OBS[1]** (15 edges), and round ID 1 is OBS[0] (16). IDs 6 and 65 require their own geometric evidence. The certificate checker replays the anchor, constructions, branch identities and leaves against the explicit edge list used in SAT. Its injectivity obligations use distinct rays and its positivity steps use real arithmetic. I also ran the upstream `run_certs.py` with the **original source indices** intact. Orders 10, 11, 12 and 13 accounted for 2/2, 16/16, 266/266, and 7/7 source rows, respectively. The first three source lists came from the local MathCheck checkout and the order-13 list was read into memory from the pinned upstream revision. Lean is an upstream verification claim. The local replays here used the exact Python checker. [Published certificate construction](https://arxiv.org/abs/2607.26413) · [Pinned certificate sources](https://github.com/shayaansiddique06/kscert/tree/dc7f772ca0b15fa9bdf7a2109fa9cc1d7d0990dc)

### Later certificates and limits

| Later type | Directory | L / C / B | Fresh verification |
|---|---|---:|---|
| $3^7$ | [08:54 run](../runs/codex/p3k7-20261126-085440/instance.wit) | 38 / 2,830 / 1,306 | Expected type and all witnesses passed, DRAT VERIFIED |
| $3^8$ | [08:54 run, proof checked at 08:59](../runs/codex/p3k8-20261126-085440/instance.wit) | 44 / 44,732 / 20,293 | Expected type and all witnesses passed, DRAT VERIFIED |

These two additional exclusions are **VALID** on the retained evidence. The new programs below independently reproduce the eight cases in the original round. At review time on 2026-11-26, the workspace had no completed certificate for $2^3,\ldots,2^{12}$. The searches for $2^3$ and $2^4$ had subsequent work files. The earlier $p\ge5$ result in `STATUS.md` is a separate round.

I invoked the Python checks as `nice -n 10 python3.12 -B` with assertions enabled, and also prefixed DRAT replay with `nice -n 10`. Darwin reported `setpriority: Operation not permitted` and executed the commands at inherited niceness **+15**, measured both with and without the wrapper. The reported verification results are from the processes that actually ran. During the source provenance check, Git refreshed its internal `ext/drat-trim-upstream/.git/index` metadata. A read-only comparison against HEAD found no staged changes.

## Novelty

**Four exclusions are new to the workspace's documented coverage. External priority is undetermined.** A brief arXiv search for order-24, three-dimensional KS systems, automorphisms and cycle types found the lower bound through 23, the later search constrained to a particular 25-ray core, and the geometric certificate library. The 2026 smart-cubing comparison still quotes 24 and 31 as the bounds. None of these results gives the four cycle-type exclusions. [Li–Bright–Ganesh](https://arxiv.org/html/2306.13319v7) · [Li et al., SAT + nauty](https://arxiv.org/html/2604.19947v1) · [Smart Cubing for Graph Search](https://drops.dagstuhl.de/storage/00lipics/lipics-vol379-cp2026/html/LIPIcs.CP.2026.33/LIPIcs.CP.2026.33.html)

On Zenodo, the query `"Kochen-Specker" AND "24" AND "automorphism"` returned zero records. A title search found the earlier 22-vertex lower-bound artifact. I also queried the specific DOI in `STATUS.md` lines 88–89. Its public metadata confirms a restricted record created at 03:35:29 UTC on 26 November, before this round. The public title and file hashes do not identify any cycle-type theorem. Consequently its timestamp alone cannot determine priority for these four cases. [Earlier code and data](https://doi.org/10.5281/zenodo.11718) · [Restricted record metadata](https://zenodo.org/api/records/24548508)

On GitHub, I checked MathCheck, the pinned kscert release, the authors' KS-HPC implementation, and a public extremal-KS search using finite ray pools. These establish substantial prior work on SAT symmetry breaking, exact non-embeddability and restricted searches. I found no public earlier statement of the four unrestricted-real-coordinate, order-24 cycle-type exclusions in the material examined. [MathCheck](https://github.com/BrianLi009/MathCheck) · [kscert](https://github.com/shayaansiddique06/kscert) · [KS-HPC](https://github.com/BrianLi009/KS-HPC) · [Extremal KS laboratory](https://github.com/0thernes/kochen-specker-extremal-lab)

## Independent exact checks and executable source

**Check A, structural and colouring claims.** I generated the pair and triple orbits directly from the cycle lengths. Degree uses deletion of every pair of labelled neighbours, and squarefreeness uses the common-neighbour criterion. Only the implications from a selected triangle to its edges are needed, since every true triangle may be selected. I independently built lex comparisons on suffixes and used MiniSat 2.2 for the graph search. For each returned model, a Python backtracker selects an independent set meeting every actual triangle. Its first colouring generates a fresh valid cut and several permuted cuts. For any genuine KS graph all those cuts hold, and the actual triangle assignment satisfies the weaker triangle encoding. Thus UNSAT still proves the claim. As a positive control, the same formula returns a structural model for $3^3$ before any colouring cut. The source reads no project files. The binding is python-sat 1.9.dev25. Context7 reported a quota limit, so I checked the solver interface against its official documentation. [PySAT solver API](https://pysathq.github.io/docs/html/api/solvers.html)

**Check B, the colour-independent $3^3$ claim.** A fixed neighbour of one member of a moved 3-cycle is adjacent to all three. Two distinct fixed neighbours give a 4-cycle, so each orbit has at most one fixed neighbour. Name those neighbours in order of first occurrence and allow different orbits to share one. This gives 15 incidence patterns. Dropping edges between fixed vertices preserves every moved vertex's degree and triangles, because a moved vertex has at most one fixed neighbour. Of $2^{12}=4096$ invariant edge choices on the nine moved vertices, 226 pass squarefreeness and moved internal degree at least two. After the fixed neighbours are added and the moved vertices are checked, precisely 90 layouts remain. Exact subgraph injection finds only ID 0 in 54, only ID 6 in 27, and only ID 65 in 9, among those three tested obstructions. This proves the stronger claim without assuming any colouring property, enumerating edges elsewhere, or relying on the SAT dominance clauses. The sole project inputs are the three published obstruction edge lists.

Both programs were run from standard input. To reproduce an appendix block from the `ks3` directory, pass its contents to `python3.12 -B -`.

<details>
<summary>Check A — independent MiniSat encoding and exact colouring backtracker</summary>

```python
from itertools import combinations
from pysat.solvers import Minisat22
from time import monotonic

def check(p, k):
    vertices = range(24)
    moved = p*k
    def advance(v, shift):
        return v if v >= moved else p*(v//p) + (v+shift)%p
    def representative(group):
        return min(tuple(sorted(advance(v, s) for v in group)) for s in range(p))
    pairs = list(combinations(vertices, 2))
    triples = list(combinations(vertices, 3))
    classes = {}
    variable = {}
    for group in pairs + triples:
        key = representative(group)
        variable[group] = classes.setdefault(key, len(classes)+1)
    def edge(a, b):
        return variable[tuple(sorted((a,b)))]
    def tri(a, b, c):
        return variable[tuple(sorted((a,b,c)))]
    clauses = set()
    def put(lits):
        clauses.add(tuple(sorted(set(lits))))
    # Each chosen triple must be a triangle. All actual triangles may be chosen.
    for a,b,c in triples:
        for x,y in ((a,b),(b,c),(a,c)):
            put((-tri(a,b,c),edge(x,y)))
    for v in vertices:
        others = [w for w in vertices if w != v]
        put(tri(v,a,b) for a,b in combinations(others,2))
        for a,b in combinations(others,2):
            put(edge(v,w) for w in others if w != a and w != b)
    for a,b in pairs:
        for c,d in combinations((w for w in vertices if w not in (a,b)),2):
            put(-edge(x,y) for x in (a,b) for y in (c,d))
    initial = sorted(clauses)
    next_id = len(classes)
    representatives = [g for g in pairs if representative(g)==g]
    permutations = []
    def exchange(A,B):
        perm = list(vertices)
        for a,b in zip(A,B):
            perm[a],perm[b] = b,a
        permutations.append(perm)
    for a,b in combinations(range(moved,24),2):
        exchange([a],[b])
    for i,j in combinations(range(k),2):
        exchange(range(p*i,p*i+p),range(p*j,p*j+p))
    for i in range(k):
        permutations.append([advance(v,1) if v//p==i else v for v in vertices])
    if p==3:
        permutations.append([advance(v,v%p) if v<moved else v for v in vertices])
    # A true flag requires the suffix starting here to be lexicographically ordered.
    for perm in permutations:
        diffs = [(edge(a,b),edge(perm[a],perm[b])) for a,b in representatives
                 if edge(a,b)!=edge(perm[a],perm[b])]
        suffix = None
        for x,y in reversed(diffs):
            next_id += 1
            q = next_id
            initial.append([-q,-x,y])
            if suffix is not None:
                initial.extend(([-q,-x,suffix],[-q,y,suffix]))
            suffix = q
        if suffix is not None:
            initial.append([suffix])
    def colour(adj, bases, chosen=0, blocked=0):
        pending = [t & ~blocked for t in bases if not t & chosen]
        if not pending:
            return chosen
        options = min(pending, key=int.bit_count)
        while options:
            bit = options & -options
            options ^= bit
            found = colour(adj,bases,chosen|bit,blocked|adj[bit.bit_length()-1])
            if found is not None:
                return found
        return None
    models = 0
    with Minisat22(bootstrap_with=initial) as solver:
        while solver.solve():
            true = set(x for x in solver.get_model() if x>0)
            adj = [0]*24
            for a,b in pairs:
                if edge(a,b) in true:
                    adj[a] |= 1<<b
                    adj[b] |= 1<<a
            bases = [sum(1<<v for v in g) for g in triples
                     if all((adj[a]>>b)&1 for a,b in combinations(g,2))]
            assert all(x.bit_count()>=3 for x in adj)
            assert all((adj[a]&adj[b]).bit_count()<=1 for a,b in pairs)
            assert all(any(t & (1<<v) for t in bases) for v in vertices)
            if (p,k)==(3,3):
                return "structural SAT"
            chosen = colour(adj,bases)
            if chosen is None:
                return "uncolourable model"
            assert all((chosen>>a & chosen>>b & 1)==0 for a,b in pairs if adj[a]>>b & 1)
            assert all(t & chosen for t in bases)
            # Every assignment must violate an edge or a basis in a KS graph.
            for perm in [list(vertices)] + permutations[-k-1:]:
                ones = {perm[v] for v in vertices if (chosen>>v)&1}
                zeros = set(vertices)-ones
                cut = {edge(a,b) for a,b in combinations(ones,2)}
                cut.update(tri(*t) for t in combinations(zeros,3))
                solver.add_clause(sorted(cut))
            models += 1
    return f"UNSAT after {models} colourable models"

for prime, count in ((2,1),(2,2),(3,1),(3,2),(3,3),(3,4),(3,5),(3,6)):
    start = monotonic()
    print(prime,count,check(prime,count),round(monotonic()-start,2),flush=True)
```

</details>

<details>
<summary>Check B — exhaustive moved-vertex layouts and exact obstruction injections</summary>

```python
from itertools import combinations, product
from collections import Counter
import json
from pathlib import Path

def matrix(n, edges):
    g = [0]*n
    for a,b in edges:
        g[a] |= 1<<b
        g[b] |= 1<<a
    return g

def embeds(pattern, host):
    order = sorted(range(len(pattern)), key=lambda u: -pattern[u].bit_count())
    def visit(i, unused, image):
        if i == len(order):
            return True
        u = order[i]
        candidates = unused
        for w,v in image.items():
            if pattern[u] & (1<<w):
                candidates &= host[v]
        while candidates:
            bit = candidates & -candidates
            candidates ^= bit
            v = bit.bit_length()-1
            if host[v].bit_count() >= pattern[u].bit_count():
                if visit(i+1,unused^bit,{**image,u:v}):
                    return True
        return False
    return visit(0,(1<<len(host))-1,{})

patterns = []
for n,source in [(10,0),(11,4),(12,158)]:
    certs = json.loads(Path(f'runs/codex/kscert/certs_{n}.json').read_text())
    item, = [g for g in certs['graphs'] if source in g['indices']]
    patterns.append(matrix(n,((a-1,b-1) for a,b in item['edges'])))
def shift(x):
    return x//3*3+(x+1)%3
all_pairs = set(combinations(range(9),2))
orbits = []
while all_pairs:
    a,b = min(all_pairs)
    orbit = set()
    for _ in range(3):
        orbit.add(tuple(sorted((a,b))))
        a,b = shift(a),shift(b)
    all_pairs -= orbit
    orbits.append(orbit)
def squarefree(adj):
    return all((x&y).bit_count()<=1 for x,y in combinations(adj,2))
def canonical(ports):
    used = []
    for v in ports:
        if v != -1 and v not in used:
            used.append(v)
    return used == list(range(len(used)))
ports_list = [port for port in product(range(-1,3),repeat=3) if canonical(port)]
counts = Counter()
for mask in range(1<<len(orbits)):
    edges = [e for i,o in enumerate(orbits) if mask>>i & 1 for e in o]
    inside = matrix(9,edges)
    if not squarefree(inside) or min(x.bit_count() for x in inside)<2:
        continue
    counts['moved'] += 1
    for ports in ports_list:
        extra = [(v,9+ports[v//3]) for v in range(9) if ports[v//3]>=0]
        host = matrix(10+max(ports),edges+extra)
        if not squarefree(host) or min(x.bit_count() for x in host[:9])<3:
            continue
        if any(not any((x>>u)&1 and x&host[u] for u in range(len(host))) for x in host[:9]):
            continue
        sizes = [i for i,g in enumerate(patterns) if embeds(g,host)]
        counts[tuple(sizes)] += 1
print("pair orbits",len(orbits),"port patterns",len(ports_list),counts)
```

</details>
