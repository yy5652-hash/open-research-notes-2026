"""Exact simplex cover for restoring a deleted ray to an arbitrary smaller simulator."""
from itertools import combinations,combinations_with_replacement
from collections import Counter
import argparse
import codex_round6_lift as lift
import codex_round3_four as four
from codex_round7_conic import Cone
from codex_round3_four import Q,midpoint,dot

def cover(r,t,cut,side,max_four=None,two_sharp=None):
    lift.R=r
    lift.T=four.T=t
    counts=Counter()
    seen=set()
    bad=set()
    cone=Cone()
    def verify(control):
        key=tuple(sorted(control))
        if key in seen:return True
        if key in bad:return False
        if cone.certify(lift.target(key)):
            seen.add(key)
            return True
        bad.add(key)
        return False
    def visit(vertices,depth):
        counts['nodes']+=1
        if counts['nodes']%500==0:
            print('progress',dict(counts),'distinct',len(seen),'depth',depth,flush=True)
        lo=sum(min(v[i] for v in vertices)**2 for i in range(3))
        hi=max(dot(v,v) for v in vertices)
        assert hi<1
        if two_sharp is not None and 4*min(v[1] for v in vertices)**2>(1-two_sharp)*(1+hi)**2:
            counts['outside']+=1
            return
        if max_four is not None:
            # z_4 is the largest null coordinate and z_3 the smallest.
            if lo+2*min(v[0] for v in vertices)>1 or 4*max(v[2] for v in vertices)**2<(1-max_four)*(1+lo)**2:
                counts['outside']+=1
                return
        if max_four is None and 4*lo>cut*(1+lo)**2:
            counts['outside']+=1
            return
        w=4*hi/(1+hi)**2
        s=2*(1-w)/(2+w)
        if s>0 and t<=r*s and (1-t/s)*(1-w+(1-r)*w/3)>=1-r:
            counts['analytic']+=1
            return
        if all(verify(pts) for pts in combinations_with_replacement(vertices,4)):
            counts['control']+=1
            return
        assert depth<32,(vertices,depth,counts)
        edge=max(combinations(range(4),2),key=lambda ij:sum((a-b)**2 for a,b in zip(vertices[ij[0]],vertices[ij[1]])))
        m=midpoint(*(vertices[j] for j in edge))
        counts['split']+=1
        for j in edge:
            child=list(vertices)
            child[j]=m
            visit(child,depth+1)
    if max_four is None:
        assert 0<cut<1 and 4*side**2>cut*(1+side**2)**2 and side<1
    else:
        assert r==1 and side==Q(1,2)
    visit([tuple(side*int(i<j) for i in range(3)) for j in range(4)],0)
    assert counts['nodes']==2*counts['split']+1
    assert counts['analytic']+counts['outside']+counts['control']==counts['split']+1
    print('EXACT lift',r,t,cut,dict(counts),'distinct controls',len(seen),'SDP calls',cone.solved,flush=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('fractions',nargs=4,help='base visibility, target visibility, deleted trace bound, chart side')
    parser.add_argument('--max-four',type=str)
    parser.add_argument('--two-sharp',type=str)
    args=parser.parse_args()
    cover(*(Q(x) for x in args.fractions),max_four=Q(args.max_four) if args.max_four else None,two_sharp=Q(args.two_sharp) if args.two_sharp else None)
