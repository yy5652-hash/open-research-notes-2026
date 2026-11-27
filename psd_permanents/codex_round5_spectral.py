"""Closed boxes for leading eigenvalues. Floats select a witness; only rationals accept."""
from fractions import Fraction as Q
from functools import lru_cache
from math import factorial, log
from codex_rank3_certificate import envelope, log_bounds
from codex_round2_purity import harmonic

BASE = Q(17,16)
LOGB = log_bounds(BASE)[0]
D = 1+Q(12,25)**2


@lru_cache(maxsize=None)
def tilt(d,r,k):
    scale=Q(factorial(d+9)*factorial(r+k-1),factorial(d+k-1)*factorial(r-1))
    return (log_bounds(scale)[0]-(10-k)*harmonic(d+k-1)-k*harmonic(r+k-1),
            10*(harmonic(r+k-1)-harmonic(r-1)))


@lru_cache(maxsize=None)
def choices(d):
    return [(r,k,*map(float,tilt(d,r,k))) for r in (1,2,3,4) for k in range(11)]


@lru_cache(maxsize=None)
def affine(d,r,k,powers):
    vals=[BASE**n for n in powers]
    radial=(sum(vals)+Q(k,r)*sum(vals[:r]))/(d+k)
    const,slope=tilt(d,r,k)
    return const+sum(powers)*LOGB-(10+d)*log_bounds(radial)[1],slope


def proposal(d,values):
    best=None
    for r,k,const,coef in choices(d):
        groups=[]
        for j,v in enumerate(values):
            groups.append((1+10*v,1+(k/r if j<r else 0),1))
            while len(groups)>1 and groups[-1][0]*groups[-2][1]>groups[-2][0]*groups[-1][1]:
                w,l,c=groups.pop();p,q,s=groups.pop();groups.append((p+w,q+l,c+s))
        levels=[log(w/l) for w,l,c in groups for _ in range(c)]
        ns=tuple(round((v-levels[-1])/log(float(BASE))) for v in levels)
        ts=[float(BASE)**n for n in ns]
        score=(const+coef*sum(values[:r])+log(float(BASE))*sum((1+10*x)*n for x,n in zip(values,ns))
               -(10+d)*log((sum(ts)+(k/r)*sum(ts[:r]))/(d+k)))
        if best is None or score>best[0]:best=score,r,k,ns
    return best[1:]


@lru_cache(maxsize=None)
def outer(p):
    return 5*log_bounds(D*envelope(min(Q(5),10*p/D)))[1]


def cover(d,cut,tracked=3,limit=42):
    stack=[([Q(0)]*tracked,[min(Q(37,50),Q(1,j+1)) for j in range(tracked)],0)]
    accepted=excluded=0
    while stack:
        lo,hi,level=stack.pop()
        for j in range(tracked):
            if j:hi[j]=min(hi[j],hi[j-1])
            rem=Q(1)-sum(lo[:j])
            if rem>0:
                lo[j]=max(lo[j],(Q(1)-sum(hi[:j]))/(d-j),(cut-sum(b*b for b in hi[:j]))/rem)
        for j in range(tracked-2,-1,-1):lo[j]=max(lo[j],lo[j+1])
        if any(a>b for a,b in zip(lo,hi)) or sum(lo)>1:continue
        caps=hi+[hi[-1]]*(d-tracked)
        if sum(caps)<1:continue
        rest=1;p=Q(0)
        for b in caps:
            take=min(rest,b);rest-=take;p+=take*take
        if p<cut:
            excluded+=1
            continue
        top=[Q(0)]
        for j in range(1,d+1):
            top.append(max(sum(lo[:i])+(j-i)*(Q(1)-sum(lo[:i]))/(d-i)
                           for i in range(min(j,tracked)+1)))
        mids=[(float(a)+float(b))/2 for a,b in zip(lo,hi)]
        denom=max(1,sum(mids))
        values=[x/denom for x in mids]+[max(0,1-sum(mids))/(d-tracked)]*(d-tracked)
        r,k,ns=proposal(d,values)
        constant,slope=affine(d,r,k,ns)
        lower=constant+slope*top[r]+10*LOGB*sum((a-b)*top[i+1] for i,(a,b) in enumerate(zip(ns,ns[1:])))
        assert isinstance(lower,Q) and isinstance(p,Q)
        if lower>outer(p):
            accepted+=1
            continue
        if level==limit:
            print('unresolved',d,cut,[round(float(x),5) for x in lo],flush=True)
            return False
        j=max(range(tracked),key=lambda i:hi[i]-lo[i])
        mid=(lo[j]+hi[j])/2
        h=hi.copy();l=lo.copy();h[j]=l[j]=mid
        stack.extend([(lo,h,level+1),(l,hi,level+1)])
    print('dimension',d,'purity cutoff',cut,'positive/excluded',accepted,excluded,flush=True)
    return True


if __name__=='__main__':
    assert cover(10,Q(33,100),4)
    assert cover(5,Q(3,10),4)
