#!/usr/bin/env python3
"""
Independent replay checker for schema_version=1 case-tree certificates
(certs_*.json). This is the trusted side of Layer 4: it imports NO search
code, uses NO sympy, and performs ONLY exact Fraction arithmetic on an
explicit multivariate-polynomial normal form — the same computation the Lean
checker `Cert.check` performs. See SCHEMA.md for the JSON grammar and
ARCHITECTURE.md §4–5 for semantics and the justifying lemma inventory.

Soundness reading of a PASS (per certificate, over any formally real field,
instantiated at ℝ):
  Suppose G (or its induced subgraph `restrict_to`, lemma 13) had an
  embedding: an injective map to rays of ℝ³ with adjacent vertices
  orthogonal.  WLOG (lemmas 1/1′, 2) the anchor is (e₁,e₂[,e₃]) and every
  scheduled vertex's vector equals the replayed polynomial vector at some
  real parameter point (lemmas 3, 4, 5); at that point every pool
  polynomial (edge polys + adjoined branch generators) vanishes and every
  obligation polynomial is nonzero (lemmas 4, 5).  Each verified tree node
  preserves this: elim steps substitute x := -b/a from a vanishing pool poly
  a·x+b; FACTOR children are exhaustive (lemma 7); the SOS child is
  exhaustive (lemma 6); each leaf yields a contradiction (CONST: nonzero
  rational must vanish; OBLIG: nonzero obligation is the zero polynomial;
  COLLIDE: two distinct vertices' rays coincide; IDEAL/ONE: lemma 14).
  Hence no embedding exists.

Usage: python3 tests/run_certs.py [certs_10.json certs_11.json ...]
       (defaults to certs_10.json certs_11.json certs_12.json in repo root)
"""
import json, sys, os, time
from fractions import Fraction
from itertools import combinations

# ---------- exact multivariate polynomials over Q ----------
# Poly = dict: monomial -> Fraction;  monomial = tuple of (varIdx, exp),
# sorted by varIdx, exp >= 1. The zero polynomial is {}.

def pzero():
    return {}

def pconst(c):
    c = Fraction(c)
    return {(): c} if c else {}

def pvar(i):
    return {((i, 1),): Fraction(1)}

def padd(p, q):
    out = dict(p)
    for m, c in q.items():
        c2 = out.get(m, Fraction(0)) + c
        if c2:
            out[m] = c2
        elif m in out:
            del out[m]
    return out

def pscale(p, c):
    c = Fraction(c)
    if not c:
        return {}
    return {m: cc * c for m, cc in p.items()}

def psub(p, q):
    return padd(p, pscale(q, -1))

def mono_mul(m1, m2):
    d = dict(m1)
    for v, e in m2:
        d[v] = d.get(v, 0) + e
    return tuple(sorted((v, e) for v, e in d.items() if e))

def pmul(p, q):
    out = {}
    for m1, c1 in p.items():
        for m2, c2 in q.items():
            m = mono_mul(m1, m2)
            c = out.get(m, Fraction(0)) + c1 * c2
            if c:
                out[m] = c
            elif m in out:
                del out[m]
    return out

def ppow(p, k):
    out = pconst(1)
    for _ in range(k):
        out = pmul(out, p)
    return out

def psubst(p, vi, r):
    """substitute variable vi := polynomial r in p"""
    out = {}
    powers = {0: pconst(1)}
    for m, c in p.items():
        k = 0
        rest = []
        for v, e in m:
            if v == vi:
                k = e
            else:
                rest.append((v, e))
        if k not in powers:
            powers[k] = ppow(r, k)
        term = pmul({tuple(rest): c}, powers[k])
        out = padd(out, term)
    return out

def pfree(p):
    return {v for m in p for v, _ in m}

def const_val(p):
    """Fraction if p is constant (incl. 0), else None"""
    if not p:
        return Fraction(0)
    if len(p) == 1 and () in p:
        return p[()]
    return None

def linear_in(p, vi):
    """If p = a*x_vi + b with a a nonzero rational and b free of x_vi,
    return (a, b); else None."""
    a = Fraction(0)
    b = {}
    for m, c in p.items():
        k = 0
        rest = []
        for v, e in m:
            if v == vi:
                k = e
            else:
                rest.append((v, e))
        if k == 0:
            b[tuple(rest)] = c
        elif k == 1:
            if rest:            # coefficient of x is not constant
                return None
            a += c
        else:
            return None
    if not a:
        return None
    return a, b

# ---------- JSON deserialization ----------

def de_rat(j):
    num, den = j
    if not (isinstance(num, int) and isinstance(den, int) and den > 0):
        raise CheckFail(f"bad rational {j}")
    return Fraction(num, den)

def de_poly(j, nvars):
    p = {}
    for mono in j:
        num, den, ve = mono
        c = de_rat([num, den])
        for v, e in ve:
            if not (0 <= v < nvars and e >= 1):
                raise CheckFail(f"bad monomial var/exp {ve}")
        m = tuple(sorted((v, e) for v, e in ve))
        if len(m) != len({v for v, _ in m}):
            raise CheckFail("duplicate variable in monomial")
        p = padd(p, {m: c})
    return p

class CheckFail(Exception):
    pass

def need(cond, msg):
    if not cond:
        raise CheckFail(msg)

# ---------- graph / source-file parsing (the colex edge-variable spec) ----------

def edge_var_map(n):
    m, c = {}, 0
    for j in range(1, n + 1):
        for i in range(1, j):
            c += 1
            m[c] = (i, j)
    return m

def parse_sat_line(line, n):
    toks = line.split()
    need(toks[0] == 'a' and toks[-1] == '0', "malformed sat line")
    m = edge_var_map(n)
    edges = set()
    for t in toks[1:-1]:
        v = int(t)
        if v > 0:
            edges.add(m[v])
    return edges

# ---------- vector replay ----------

def vcross(a, b):
    return [psub(pmul(a[1], b[2]), pmul(a[2], b[1])),
            psub(pmul(a[2], b[0]), pmul(a[0], b[2])),
            psub(pmul(a[0], b[1]), pmul(a[1], b[0]))]

def vdot(a, b):
    return padd(padd(pmul(a[0], b[0]), pmul(a[1], b[1])), pmul(a[2], b[2]))

E3 = [[pconst(1), pzero(), pzero()],
      [pzero(), pconst(1), pzero()],
      [pzero(), pzero(), pconst(1)]]

def replay_schedule(cert, edges, verts):
    """Verify anchor + schedule against the induced graph; build vectors,
    obligations and the full edge-polynomial pool."""
    adj = {v: set() for v in verts}
    for (i, j) in edges:
        adj[i].add(j); adj[j].add(i)
    anchor = cert['anchor']
    avs = anchor['verts']
    kind = anchor['kind']
    need(kind in ('triangle', 'edge'), f"unknown anchor kind {kind}")
    need(len(avs) == (3 if kind == 'triangle' else 2), "anchor arity")
    need(len(set(avs)) == len(avs), "anchor vertices not distinct")
    need(all(v in adj for v in avs), "anchor vertex outside graph")
    for x, y in combinations(avs, 2):
        need(y in adj[x], "anchor vertices not mutually adjacent")
    vec = {}
    anchor_of_e = {}
    for i, v in enumerate(avs):
        vec[v] = E3[i]
        anchor_of_e[i] = v
    obl = []           # (name, why, poly); why in {('inj',u,w) u!=w, ('ray',v)}
    varnames = []
    nvars = len(cert['vars'])
    for step in cert['schedule']:
        tag = step[0]
        if tag == 'cross':
            _, v, u, w = step
            need(v in adj and v not in vec, f"cross: bad target {v}")
            need(u in vec and w in vec and u != w, f"cross: bad sources {u},{w}")
            need(u in adj[v] and w in adj[v], f"cross: {u},{w} not neighbours of {v}")
            cp = vcross(vec[u], vec[w])
            vec[v] = cp
            obl.append((f'cross[{u},{w}]', ('inj', u, w), vdot(cp, cp)))
        elif tag == 'plane':
            _, v, u, axis = step
            need(v in adj and v not in vec, f"plane: bad target {v}")
            need(u in vec, f"plane: source {u} unassigned")
            need(u in adj[v], f"plane: {u} not neighbour of {v}")
            need(isinstance(axis, int) and 0 <= axis < len(avs),
                 f"plane: axis {axis} has no anchor vertex")
            need(anchor_of_e[axis] != u, "plane: parent is the axis anchor vertex")
            p = vcross(vec[u], E3[axis])
            q = vcross(vec[u], p)
            si = len(varnames); ti = si + 1
            need(ti < nvars, "more parameters than declared vars")
            need(cert['vars'][si] == f's{v}' and cert['vars'][ti] == f't{v}',
                 "vars list does not match schedule")
            varnames += [f's{v}', f't{v}']
            s, t = pvar(si), pvar(ti)
            vec[v] = [padd(pmul(s, p[k]), pmul(t, q[k])) for k in range(3)]
            obl.append((f'basis[{u},e{axis+1}]', ('inj', u, anchor_of_e[axis]),
                        vdot(p, p)))
            obl.append((f'param[{v}]', ('ray', v), padd(pmul(s, s), pmul(t, t))))
        else:
            raise CheckFail(f"unknown schedule step {tag}")
    need(len(varnames) == nvars, "declared vars not all introduced")
    need(set(vec) == set(verts), "schedule does not assign exactly the vertex set")
    for (_, why, _) in obl:
        if why[0] == 'inj':
            need(why[1] != why[2], "inj obligation with identical vertices")
    edgepolys = {e: vdot(vec[e[0]], vec[e[1]]) for e in sorted(edges)}
    return vec, obl, edgepolys

# ---------- tree replay ----------

def fetch(st, ref):
    if ref[0] == 'edge':
        e = (ref[1], ref[2])
        need(e in st['edge'], f"no pool entry for edge {e}")
        return st['edge'][e]
    if ref[0] == 'extra':
        k = ref[1]
        need(isinstance(k, int) and 0 <= k < len(st['extra']), f"bad extra index {k}")
        return st['extra'][k]
    raise CheckFail(f"bad pool ref {ref}")

def subst_state(st, vi, r):
    return {'edge': {e: psubst(p, vi, r) for e, p in st['edge'].items()},
            'extra': [psubst(p, vi, r) for p in st['extra']],
            'obl': [(nm, why, psubst(p, vi, r)) for nm, why, p in st['obl']],
            'vec': {v: [psubst(c, vi, r) for c in m] for v, m in st['vec'].items()}}

def child_state(st, gens):
    return {'edge': st['edge'], 'extra': st['extra'] + list(gens),
            'obl': st['obl'], 'vec': st['vec']}

def check_node(node, st, nvars):
    for vi, ref in node['elim']:
        need(isinstance(vi, int) and 0 <= vi < nvars, f"bad elim var {vi}")
        g = fetch(st, ref)
        lin = linear_in(g, vi)
        need(lin is not None, f"elim source at {ref} not linear in var {vi} "
                              "with rational leading coefficient")
        a, b = lin
        r = pscale(b, Fraction(-1) / a)
        st = subst_state(st, vi, r)
    kind = node['kind']
    if kind == 'const':
        c = const_val(fetch(st, node['on']))
        need(c is not None and c != 0, "CONST leaf: pool poly not a nonzero constant")
    elif kind == 'oblig':
        k = node['idx']
        need(isinstance(k, int) and 0 <= k < len(st['obl']), "bad obligation index")
        need(st['obl'][k][2] == {}, "OBLIG leaf: obligation not identically zero")
    elif kind == 'collide':
        i, j = node['i'], node['j']
        need(i != j and i in st['vec'] and j in st['vec'], "COLLIDE: bad pair")
        cp = vcross(st['vec'][i], st['vec'][j])
        need(all(c == {} for c in cp), "COLLIDE leaf: cross product not identically zero")
    elif kind in ('ideal', 'one'):
        if kind == 'ideal' and 'pair' in node:
            i, j = node['pair']
            need(i != j and i in st['vec'] and j in st['vec'],
                 "IDEAL pair target: bad vertex pair")
            cp = vcross(st['vec'][i], st['vec'][j])
            target = vdot(cp, cp)
        elif kind == 'ideal':
            k = node['idx']
            need(isinstance(k, int) and 0 <= k < len(st['obl']), "bad obligation index")
            target = st['obl'][k][2]
        else:
            target = pconst(1)
        acc = pzero()
        for ref, qj in node['cofactors']:
            q = de_poly(qj, nvars)
            acc = padd(acc, pmul(q, fetch(st, ref)))
        need(acc == target, f"{kind.upper()} leaf: cofactor identity fails")
    elif kind == 'positiv':
        need(node['pairs'], "POSITIV leaf: no pair factors")
        lhs = pconst(1)
        for i, j in node['pairs']:
            need(i != j and i in st['vec'] and j in st['vec'],
                 "POSITIV leaf: bad vertex pair")
            cp = vcross(st['vec'][i], st['vec'][j])
            lhs = pmul(lhs, vdot(cp, cp))
        for cj, hj in node['sos']:
            c = de_rat(cj)
            need(c > 0, "POSITIV leaf: non-positive SOS coefficient")
            h = de_poly(hj, nvars)
            lhs = padd(lhs, pscale(pmul(h, h), c))
        rhs = pzero()
        for ref, qj in node['cofactors']:
            q = de_poly(qj, nvars)
            rhs = padd(rhs, pmul(q, fetch(st, ref)))
        need(lhs == rhs, "POSITIV leaf: identity fails")
    elif kind == 'factor':
        g = fetch(st, node['on'])
        unit = de_rat(node['unit'])
        need(unit != 0, "FACTOR: zero unit")
        prod = pconst(unit)
        fpolys = []
        for fj, mult in node['factors']:
            need(isinstance(mult, int) and mult >= 1, "FACTOR: bad multiplicity")
            f = de_poly(fj, nvars)
            need(f != {}, "FACTOR: zero factor")
            fpolys.append(f)
            prod = pmul(prod, ppow(f, mult))
        need(prod == g, "FACTOR split: product does not equal pool polynomial")
        need(len(node['children']) == len(fpolys), "FACTOR: children/factors mismatch")
        for f, ch in zip(fpolys, node['children']):
            check_node(ch, child_state(st, [f]), nvars)
    elif kind == 'sos':
        g = fetch(st, node['on'])
        unit = de_rat(node['unit'])
        need(unit != 0, "SOS: zero unit")
        acc = pzero()
        gens = []
        for cj, mj in node['terms']:
            c = de_rat(cj)
            need(c > 0, "SOS: non-positive coefficient")
            m = de_poly(mj, nvars)
            gens.append(m)
            acc = padd(acc, pscale(pmul(m, m), c))
        need(gens, "SOS: empty decomposition")
        need(acc == pscale(g, unit), "SOS split: decomposition does not equal unit*poly")
        check_node(node['child'], child_state(st, gens), nvars)
    else:
        raise CheckFail(f"unknown node kind {kind}")

# ---------- certificate check ----------

def check_cert(cert, n, source_edge_sets):
    edges_full = {tuple(e) for e in cert['edges']}
    need(all(len(e) == 2 and 1 <= e[0] < e[1] <= n for e in edges_full),
         "malformed edge list")
    need(cert['n'] == n, "order mismatch")
    for idx in cert['indices']:
        need(0 <= idx < len(source_edge_sets), f"bad source index {idx}")
        need(source_edge_sets[idx] == edges_full,
             f"certificate edges do not match source line {idx}")
    verts = cert.get('restrict_to', list(range(1, n + 1)))
    need(sorted(set(verts)) == list(verts) and all(1 <= v <= n for v in verts),
         "malformed restrict_to")
    vs = set(verts)
    edges = {e for e in edges_full if e[0] in vs and e[1] in vs}
    vec, obl, edgepolys = replay_schedule(cert, edges, verts)
    st = {'edge': edgepolys, 'extra': [], 'obl': obl, 'vec': vec}
    check_node(cert['tree'], st, len(cert['vars']))

def main():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    files = sys.argv[1:] or [f for f in (os.path.join(root, f'certs_{n}.json') for n in (10, 11, 12, 13)) if os.path.exists(f)]
    total_ok, failures = 0, []
    for fn in files:
        with open(fn) as f:
            data = json.load(f)
        if data.get('schema_version') != 1:
            print(f"{fn}: unsupported schema_version {data.get('schema_version')}")
            sys.exit(2)
        n = data['n']
        src = os.path.join(root, data['source'])
        lines = [l.strip() for l in open(src) if l.strip()]
        source_edge_sets = [parse_sat_line(l, n) for l in lines]
        covered = []
        t0 = time.time()
        ok = 0
        for g, cert in enumerate(data['graphs']):
            try:
                check_cert(cert, n, source_edge_sets)
                ok += len(cert['indices'])
                covered += cert['indices']
            except CheckFail as ex:
                failures.append((fn, g, cert.get('indices'), str(ex)))
        dup = len(covered) != len(set(covered))
        missing = sorted(set(range(len(lines))) - set(covered))
        status = 'OK' if (ok == len(lines) and not dup and not missing) else 'FAIL'
        print(f"{os.path.basename(fn)}: {ok}/{len(lines)} graphs verified "
              f"({len(data['graphs'])} certificates, {time.time()-t0:.1f}s) "
              f"{'' if not missing else 'MISSING ' + str(missing)}"
              f"{'DUPLICATE COVERAGE ' if dup else ''}[{status}]")
        total_ok += ok
        if missing or dup:
            failures.append((fn, None, missing, 'coverage gap'))
    for fn, g, idxs, msg in failures:
        print(f"  FAIL {os.path.basename(fn)} cert#{g} lines={idxs}: {msg}")
    sys.exit(1 if failures else 0)

if __name__ == '__main__':
    main()
