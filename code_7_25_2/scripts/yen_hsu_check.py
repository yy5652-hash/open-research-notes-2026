"""Exact check of the n=7 construction in Yen & Hsu, arXiv:0901.1353v1, Fig. 3 (PDF page 8).
1. Decodes the 24 drawn codewords and the graph directly from the PDF vector drawings
   (filled circle = bit 1; vertex order 0=top-left,1=top-middle,2=top-right,3=bottom-right,
   4=bottom-middle,5=bottom-left,6=centre).
2. Checks the CWS distance-2 condition classically and the Knill-Laflamme conditions exactly
   (Gaussian integers) for the 24-word code.
3. Computes the maximum CWS code size on this graph exactly by SAT (size 25 UNSAT, 24 SAT),
   and checks the paper's stated target floor(2^(n-2)(1-1/(n-1))) = 26.
Usage: python -I yen_hsu_check.py <path-to-0901.1353v1.pdf>"""
import sys, itertools
import pymupdf
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
n=7; d=1<<n
pdf=pymupdf.open(sys.argv[1]); page=pdf[7]
circ=[]; segs=set()
for x in page.get_drawings():
    r=x['rect']
    if r.y1>300: continue
    if x['type']=='fs' and 5<r.width<6:
        circ.append(((r.x0+r.x1)/2,(r.y0+r.y1)/2,x['fill'][0]<0.5))
    if x['type']=='s':
        for it in x['items']:
            if it[0]=='l': segs.add(((it[1].x,it[1].y),(it[2].x,it[2].y)))
assert len(circ)==168, len(circ)
def cl(vals,gap):
    vals=sorted(vals); out=[[vals[0]]]
    for v in vals[1:]: (out[-1].append(v) if v-out[-1][-1]<gap else out.append([v]))
    return out
colx=cl([c[0] for c in circ],12); rowy=cl([c[1] for c in circ],12)
assert len(colx)==18 and len(rowy)==4
def cell(c):
    i=[k for k,a in enumerate(colx) if min(a)-1<=c[0]<=max(a)+1][0]
    j=[k for k,a in enumerate(rowy) if min(a)-1<=c[1]<=max(a)+1][0]
    return j, i//3, i%3, c[1]-min(rowy[j])   # row, col, x-slot, y-offset
def vertex(xs,dy):
    if xs==0: return 0 if dy<8 else 5
    if xs==2: return 2 if dy<8 else 3
    return 1 if dy<2 else (6 if dy<16 else 4)
words={}
for c in circ:
    r,co,xs,dy=cell(c); v=vertex(xs,dy)
    words.setdefault((r,co),{})[v]=int(c[2])
assert len(words)==24 and all(sorted(w)==list(range(7)) for w in words.values())
code=[sum(w[v]<<v for v in range(7)) for _,w in sorted(words.items())]
# graph: recover edges in EVERY one of the 24 drawings and require them identical
cellpts={}
for c in circ:
    r,co,xs,dy=cell(c); cellpts.setdefault((r,co),{})[vertex(xs,dy)]=(c[0],c[1])
def edges_of(pts):
    def near(p):
        v=min(pts,key=lambda k:(pts[k][0]-p[0])**2+(pts[k][1]-p[1])**2)
        return v if (pts[v][0]-p[0])**2+(pts[v][1]-p[1])**2<20 else None
    E=set()
    for a,b in segs:
        u,v=near(a),near(b)
        if u is not None and v is not None and u!=v: E.add(tuple(sorted((u,v))))
    return sorted(E)
alle=[edges_of(p) for _,p in sorted(cellpts.items())]
assert all(e==alle[0] for e in alle), 'drawings differ'
edges=alle[0]
print('edge sets identical in all 24 drawings:',True)
print('graph edges (Fig. 3):',edges)
print('codewords (bit v = vertex v):',[format(c,'07b')[::-1] for c in code])
print('distinct words:',len(set(code)))
Gam=[sum(1<<b for a,b2 in [(0,0)] for b in []) for _ in range(n)]
adj={i:set() for i in range(n)}
for a,b in edges: adj[a].add(b); adj[b].add(a)
Gam=[sum(1<<j for j in adj[i]) for i in range(n)]
D=set()
for i in range(n): D|={1<<i, Gam[i], Gam[i]^(1<<i)}
assert 0 not in D
bad=[(a,b) for a,b in itertools.combinations(code,2) if a^b in D]
print('CWS classical condition violations:',len(bad))
# exact Knill-Laflamme
G=[(-1)**sum(((x>>i)&1)*((x>>j)&1) for i,j in edges) for x in range(d)]
W=[[G[x]*(-1)**bin(x&c).count('1') for x in range(d)] for c in code]
def apply(P,i,v):
    out=[None]*d
    for x in range(d):
        b=(x>>i)&1
        if P=='X': out[x^(1<<i)]=(v[x],0)
        elif P=='Z': out[x]=((-1)**b*v[x],0)
        else: out[x^(1<<i)]=(0,(1 if b==0 else -1)*v[x])
    return out
ok=True
for i in range(n):
    for P in 'XYZ':
        diag=set()
        for b,wb in enumerate(W):
            Ew=apply(P,i,wb)
            for a,wa in enumerate(W):
                ip=(sum(s*t[0] for s,t in zip(wa,Ew)),sum(s*t[1] for s,t in zip(wa,Ew)))
                if a==b: diag.add(ip)
                elif ip!=(0,0): ok=False
        ok&=len(diag)==1
print('exact Knill-Laflamme for the 24-word code:',ok)
def has(t):
    var={c:c+1 for c in range(d)}; cls=[[var[0]]]
    for c in range(d):
        for e in D:
            if c<c^e: cls.append([-var[c],-var[c^e]])
    card=CardEnc.atleast(lits=list(var.values()),bound=t,top_id=d,encoding=EncType.seqcounter)
    s=Cadical153(bootstrap_with=cls+card.clauses); r=s.solve(); s.delete(); return r
print('max CWS size on this graph: size 24 SAT =',has(24),'; size 25 SAT =',has(25))
print("paper's target floor(2^(n-2)(1-1/(n-1))) =",int(2**(n-2)*(1-1/(n-1))))
