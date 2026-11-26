"""Finite support-function cover for a qubit POVM with a qutrit flag.

Only integer inequalities close cells. CVXPY provides proposals for edge vectors.
Uniform dyadic coordinates allow exact tensor Bernstein controls.
"""
import argparse
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from fractions import Fraction
from math import gcd
import warnings

T = Fraction(7984, 10000)
S = 3*T/(2+T)
G = (1-T)/(2+T)
LIMIT = 1-2*S*S
D = 1 << 19
EDGES = tuple(combinations(range(4), 2))
BOX = ((D//2, 37*D//64), (0,D), (-D,0), (-D,D), (-D,D))


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def reduce_ray(ray):
    g = gcd(*ray)
    return tuple(x//g for x in ray)


@lru_cache(maxsize=32768)
def patch(kind, lo, hi, bot, top):
    def controls(a,b):
        return ((2*a,2*a*a),(a+b,2*a*b),(2*b,2*b*b)) if a!=b else ((2*a,2*a*a),)
    out=[]
    for (x,xx),(z,zz) in product(controls(lo,hi),controls(bot,top)):
        den=2*D*D+xx+zz
        y=2*D*D-xx-zz
        if kind in (0,1):
            ray=((1 if kind==0 else -1)*2*D*x,0,y,den)
        else:
            ray=(2*D*x,(1 if kind==2 else -1)*y,2*D*z,den)
        out.append(reduce_ray(ray))
    return tuple(out)


def patches(box):
    return [patch(i,*box[0],0,0) for i in (0,1)]+[
        patch(i,*box[j],*box[j+1]) for i,j in ((2,1),(3,3))]


def hemisphere(groups):
    import numpy as np
    a=np.array([[v[0]/v[3],v[1]/v[3],v[2]/v[3]]
                for v in (p[len(p)//2] for p in groups)])
    axes=[a.sum(axis=0)]
    for i,j,k in combinations(range(4),3):
        axes.append(np.cross(a[i]-a[k],a[j]-a[k]))
    for vec in axes:
        axis=tuple(int(round(x*10000)) for x in vec)
        vals=[dot(v[:3],axis) for patch_ in groups for v in patch_]
        if min(vals)>0 or max(vals)<0:
            return tuple((-u if max(vals)<0 else u) for u in axis)
    return None


def exclude(box,groups):
    for k in (1,3):
        if sum((0 if a<=0<=b else min(a*a,b*b)) for a,b in box[k:k+2])>D*D:
            return 'disk'
    a,b=groups[2:]
    if all(v[2]*w[3]>w[2]*v[3] for v in a for w in b):
        return 'order'
    # cos of the longest pair is decreasing in k on this chart.
    k=box[0][1]
    lnum=(D*D-k*k)**2-(2*D*k)**2
    lden=(D*D+k*k)**2
    for i,j in EDGES[1:]:
        if all(dot(v[:3],w[:3])*lden<lnum*v[3]*w[3] for v in groups[i] for w in groups[j]):
            return 'longest'
    axis=hemisphere(groups)
    if axis is not None:
        return ('hemisphere',axis)
    return None


def solver():
    import numpy as np
    import cvxpy as cp
    mass=cp.Variable(6)
    z=cp.Variable((12,3))
    gap=cp.Variable()
    constraints=[cp.sum(mass)==1, cp.sum(z,axis=0)==0]
    for e in range(6):
        for j in (2*e,2*e+1):
            constraints.append(cp.norm(z[j])+gap<=mass[e])
        constraints.append(cp.norm(z[2*e]+z[2*e+1])+gap<=2*float(G)*mass[e])
    params=[]
    for i in range(4):
        par=cp.Parameter((3 if i<2 else 9,3))
        ids=[(e,2*e+pair.index(i)) for e,pair in enumerate(EDGES) if i in pair]
        constraints.append(par@sum(z[j] for _,j in ids)>=float(S)*sum(mass[e] for e,_ in ids)+gap)
        params.append(par)
    prob=cp.Problem(cp.Maximize(gap),constraints)
    def propose(groups):
        for p,group in zip(params,groups):
            p.value=np.array([[x/d,y/d,z/d] for x,y,z,d in group])
        with warnings.catch_warnings():
            warnings.simplefilter('ignore',UserWarning)
            try:
                prob.solve(solver='CLARABEL')
            except cp.error.SolverError:
                return None
        if gap.value is None or gap.value<1e-8:
            return None
        scale=1<<38
        m=[int(round(x*scale)) for x in mass.value]
        zz=[[int(round(x*scale)) for x in row] for row in z.value]
        zz[-1]=[-sum(row[k] for row in zz[:-1]) for k in range(3)]
        if min(m)<=0:
            return None
        for e,x in enumerate(m):
            l,r=zz[2*e:2*e+2]
            total=[a+b for a,b in zip(l,r)]
            if max(dot(l,l),dot(r,r))>x*x or dot(total,total)*G.denominator**2>(2*x*G.numerator)**2:
                return None
        assert all(sum(row[k] for row in zz)==0 for k in range(3))
        conditional=[]
        for i in range(4):
            ids=[(e,2*e+pair.index(i)) for e,pair in enumerate(EDGES) if i in pair]
            conditional.append(tuple(sum(zz[j][k] for _,j in ids) for k in range(3))+
                               (sum(m[e] for e,_ in ids),))
        return (conditional,m,zz) if covers(conditional,groups) else None
    return propose


def covers(cert,groups):
    return all(dot(v[:3],z[:3])*S.denominator>=S.numerator*v[3]*z[3]
               for z,patch_ in zip(cert,groups) for v in patch_)


def run(maxnodes,save=False):
    k=Fraction(BOX[0][1],D)
    assert 2*k/(1+k*k)>S and (2*Fraction(1,2)/(1+Fraction(1,2)**2))**2<Fraction(2,3)
    propose=solver()
    cache=[]
    records=[]
    kernels=[]
    counts=Counter()
    stack=[(BOX,0)]
    volume=Fraction()
    visited=0
    while stack:
        box,depth=stack.pop()
        visited+=1
        if visited>maxnodes:
            raise RuntimeError(('node limit',visited,counts,box))
        groups=patches(box)
        positive=all(v[3]>0 for group in groups for v in group)
        reason=exclude(box,groups) if positive else None
        if positive and not reason:
            for idx in range(len(cache)-1,max(-1,len(cache)-33),-1):
                if covers(cache[idx],groups):
                    reason=('cached',idx)
                    break
        if positive and not reason and depth>=10:
            proposal=propose(groups)
            if proposal:
                conditional,m,z=proposal
                reason=('edge',len(cache))
                cache.append(conditional)
                kernels.append((m,z))
        if reason:
            records.append(reason)
            counts[reason[0] if isinstance(reason,tuple) else reason]+=1
            volume+=Fraction(1,1<<depth)
        else:
            records.append('split')
            idx=max(range(5),key=lambda j:box[j][1]-box[j][0])
            lo,hi=box[idx]
            mid=(lo+hi)//2
            assert mid>lo and 2*mid==lo+hi,(box,counts)
            for cell in ((lo,mid),(mid,hi)):
                stack.append((box[:idx]+(cell,)+box[idx+1:],depth+1))
        if visited%5000==0:
            print('nodes',visited,'accounted',float(volume),'counts',dict(counts),flush=True)
    assert volume==1
    if save:
        import base64,json,zlib,textwrap
        from pathlib import Path
        packed=base64.b85encode(zlib.compress(json.dumps([records,kernels],separators=(',',':')).encode(),9)).decode()
        path=Path(__file__).with_name('codex_round6_flag_data.py')
        with path.open('x') as out:
            out.write('"""Compressed integer branch witnesses and preorder for the round-6 flag proof."""\nDATA = (\n')
            for line in textwrap.wrap(packed,100,break_on_hyphens=False):
                out.write('    '+repr(line)+'\n')
            out.write(')\n')
    print('EXACT flag contact cover',T,'nodes',visited,'leaves',dict(counts),'volume',volume)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--maxnodes',type=int,default=1000000)
    parser.add_argument('--save',action='store_true')
    args=parser.parse_args()
    run(args.maxnodes,args.save)
