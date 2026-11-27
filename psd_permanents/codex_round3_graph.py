"""Interval cover for normalized between-packet moduli with bounded row sums."""
from fractions import Fraction as Q
from itertools import combinations, permutations
from math import prod

EDGES=list(combinations(range(5),2))
ROW=[[i for i,e in enumerate(EDGES) if j in e] for j in range(5)]
MATCH=[(i,j) for i,j in combinations(range(10),2) if not set(EDGES[i])&set(EDGES[j])]
TERMS={}
for s in permutations(range(5)):
    term=tuple(sorted(EDGES.index(tuple(sorted((i,j)))) for i,j in enumerate(s) if i!=j))
    if len(term)>2:
        TERMS[term]=1+TERMS.get(term,0)
TRIANGLES=[(t,k) for t,k in TERMS.items() if len(t)==3]
FOUR=[(t,k) for t,k in TERMS.items() if len(t)==4]
SPLIT5=[(t,k) for t,k in TERMS.items() if len(t)==5 and len(set(t))==4]
# W_01 is maximal. Interchange 0,1 and relabel 2,3,4 to put the largest
# cross edge at 02, followed by 03 and 04 in decreasing order.
ORDER=[(0,j) for j in range(1,10)]+[(1,j) for j in (2,4,5,6)]+[(2,3)]


def graph_cover(radius, base, absolute):
    # Use an upward integer cap for the allowed row sum.
    d=3*256
    cap=-((-radius*d)//1)
    rank_target=(base-1)*4*d**5
    absolute_target=(absolute-1)*d**5
    rank_cut=-((-rank_target)//1)
    abs_cut=-((-absolute_target)//1)
    rank_mu_cut=-((-(base-1)*40*d**5)//1)
    abs_mu_cut=-((-(absolute-1)*20*d**5)//1)
    stack=[([0]*10,[min(d,cap)]*10)]
    rank=matching=0
    while stack:
        lo,hi=stack.pop()
        for i,j in reversed(ORDER):
            lo[i]=max(lo[i],lo[j])
        for i,j in ORDER:
            hi[j]=min(hi[j],hi[i])
        for row in ROW:
            available=cap-sum(lo[j] for j in row)
            for j in row:
                hi[j]=min(hi[j],available+lo[j])
        if any(a>b for a,b in zip(lo,hi)):
            continue
        # Independent row caps for sum_e w_e^2; greedily fill largest capacities.
        twice=0
        for row in ROW:
            rest=cap
            for m in sorted((hi[j] for j in row),reverse=True):
                q=min(rest,m)
                twice+=q*q
                rest-=q
        mu=hi[0]
        cycle=20*mu*d**2+45*mu**2*d+44*mu**3
        if twice*(15*d**3+2*cycle)<rank_mu_cut or twice*(10*d**3+cycle)<abs_mu_cut:
            rank+=1
            continue
        s=[x*x for x in hi]
        extra=sum(k*prod(hi[j] for j in term)*d**(5-len(term)) for term,k in TERMS.items())
        moved=sum(s)*d**3+extra
        if 3*sum(s)*d**3+4*extra<rank_cut or moved<abs_cut:
            rank+=1
            continue
        if any(moved-(s[i]+s[j])*d**3-s[i]*s[j]*d
               <2*(lo[i]**2+lo[j]**2)*d**3+8*lo[i]**2*lo[j]**2*d for i,j in MATCH):
            matching+=1
            continue
        # A closed three-step walk must avoid the reversed first edge.
        # tr(W^3) <= sum_ij w_ij^2 (row_sum_i-w_ij) by 2ab <= a^2+b^2.
        # For 4- and 5-cycles use tr(W^k) <= 2*T2*radius^(k-2).
        # All ceilings below are conservative in units d^5.
        tri = sum(k*prod(hi[j] for j in term) for term,k in TRIANGLES)
        four = sum(k*prod(hi[j] for j in term) for term,k in FOUR)
        five = extra-tri*d*d-four*d
        tri_cap=max(0,(cap*twice-2*sum(x**3 for x in lo)+2)//3)
        pairpair=sum(s[i]*s[j] for i,j in MATCH)
        four_cap=(cap*cap*twice+3)//4+pairpair
        # A 4-cycle is bounded by half the sum of its opposite-edge squares.
        four_cap=min(four_cap,3*pairpair)
        tri5=sum(k*prod(hi[j] for j in term) for term,k in SPLIT5)
        five_cap=(cap**3*twice+4)//5+tri5
        remainder=(min(tri,tri_cap)*d*d+min(four,four_cap)*d+min(five,five_cap))
        total_sq=min(sum(s),(twice+1)//2)
        if 3*total_sq*d**3+4*remainder<rank_cut or total_sq*d**3+remainder<abs_cut:
            rank+=1
            continue
        if any(total_sq*d**3+remainder
               <3*(lo[i]**2+lo[j]**2)*d**3+9*lo[i]**2*lo[j]**2*d for i,j in MATCH):
            matching+=1
            continue
        j=max(range(10),key=lambda k:hi[k]-lo[k])
        assert hi[j]-lo[j]>=2,(lo,hi)
        m=(lo[j]+hi[j])//2
        a=hi[:];a[j]=m
        b=lo[:];b[j]=m
        stack.extend(((lo[:],a),(b,hi[:])))
    return rank, matching


def matching_base(s):
    return min((1+s/10)**2,1+s/4)


def run():
    # For any independent set in the disjoint-edge graph, count the vertices
    # neither selected nor adjacent to a selected edge.
    for mask in range(1<<10):
        selected={i for i in range(10) if mask & (1<<i)}
        if any(i in selected and j in selected for i,j in MATCH):
            continue
        n=sum(j not in selected and all(set(EDGES[i]) & set(EDGES[j]) for i in selected)
              for j in range(10))
        assert len(selected)<=4 and 5*len(selected)+2*n<=20
    total=[0,0]
    def one(radius,base,absolute):
        r,m=graph_cover(radius,base,absolute)
        total[0]+=r
        total[1]+=m
        return (r,m)
    print('row sum 2/3:',one(Q(2,3),matching_base(Q(5,2)),Q(0)),flush=True)
    from codex_round2_spectral import BASE
    assert BASE > Q(113,10)
    for u in range(100,153):
        l=Q(u,100); h=Q(u+1+1,100)
        radius=Q(509,200)/l-1
        s=Q(25,2)-10*(Q(1,2)+2*(h-1)/h**2)
        counts=one(radius,matching_base(s),Q(113,10)/h**5)
        print('angle bin',u,*counts,flush=True)
    print('total rank/absolute leaves, matching leaves',*total)


if __name__=='__main__':
    run()
