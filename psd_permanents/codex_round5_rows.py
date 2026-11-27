"""Enumerate five row vertices, grouped by the choice of the first row."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product


EDGES=list(combinations(range(5),2))
MATCH=[(a,b) for a,b in combinations(range(10),2) if not set(EDGES[a])&set(EDGES[b])]


def signatures():
    options = [[s for n in range(3) for s in combinations([j for j in range(5) if j!=i], n)]
               for i in range(5)]
    first = [(), (1,), (1,2)]
    counts = Counter()
    for rows in product(first,*options[1:]):
        degrees = [len(s) for s in rows]
        moves = [0]*6
        def visit(i, used, degree):
            if i == 5:
                moves[degree] += 1
                return
            if not used&(1<<i):
                visit(i+1,used|(1<<i),degree)
            for j in rows[i]:
                if not used&(1<<j):
                    visit(i+1,used|(1<<j),degree+1)
        visit(0,0,0)
        d = sum(degrees)
        single=[int(j in rows[i])+int(i in rows[j]) for i,j in EDGES]
        both=[int(x==2) for x in single]
        m11=m12=m22=0
        for e,f in MATCH:
            m11+=single[e]*single[f]
            m12+=single[e]*both[f]+both[e]*single[f]
            m22+=both[e]*both[f]
        counts[tuple(moves[2:])+(d,d*d-sum(n*n for n in degrees),m11,m12,m22)] += 1
    return counts


def check(data, cosine, radius, small):
    # Neighbour budgets, low-coherence case, pair cut and trace coefficients.
    t = cosine/(1+cosine**2)
    h = Q(1,2)-t
    v = radius/2
    coefficient = 1+2*small+Q(9,2)*small**2+Q(22,5)*small**3
    low = Q(1,5) + 4*h/(5*small) - coefficient
    pair = 4*h*v - 2*(1+v)*(radius-v)**2 - (radius-v)**4
    slope = (1-2*t)*(Q(1,3)-radius/15-Q(2,5)*t)-Q(2,3)*t*t/small
    rowpair = (1-2*t)**2/60
    worst = None
    for sig in data:
        t2,t3,t4,t5,d,ordered,m11,m12,m22=sig
        if not d:continue
        extra=Q(4,5)*t2*v**2+t3*v**3+t4*v**4+t5*v**5
        pair_gain=((2*h*v)**2*m11+2*h*v**3*m12+v**4*m22)/15
        gap=(slope*d*v+rowpair*ordered*v*v+pair_gain-extra)/(d*v)
        if worst is None or gap<worst:worst=gap
    return low,pair,worst


if __name__=='__main__':
    table=signatures()
    assert sum(table.values())==3*11**4
    for c,r in [(Q(0),Q(33,32)),(Q(1,20),Q(7,8)),(Q(1,10),Q(2,3))]:
        margins=check(table,c,r,Q(1,5))
        assert min(margins)>0
        print('cosine, normalized row cap, three exact margins',c,r,margins)
