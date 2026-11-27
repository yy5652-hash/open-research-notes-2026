"""Spectrum and raw-row certificates for packets with d_i <= 5/4."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations_with_replacement,product
from codex_round3_rows import MESH,interp
from codex_round2_spectral import sqrt_upper
from codex_rank3_certificate import log_bounds
from codex_round3_spectrum import LOGB,TILTS,mean_log_upper,purity,split,witness
D=Q(5,4)
ROOT=tuple(tuple(Q(int(i<j),j) for i in range(4)) for j in range(1,5))


@lru_cache(None)
def rows(s,level):
    total=s*MESH/(2*D)
    bound=level*MESH**5
    cap=min(5*MESH,-(-((Q(5,2)+sqrt_upper((D/2-Q(1,4))*(s-25)))*MESH/D)//1))
    stack=[]
    for profile in combinations_with_replacement(range(5),5):
        lo=tuple(k*MESH for k in profile)
        if sum(lo)<=total and lo[-1]<=cap:
            stack.append((lo,tuple(min((k+1)*MESH,cap) for k in profile)))
    leaves=0
    while stack:
        lo,hi=stack.pop()
        if sum(lo)>total:continue
        if interp(hi)<=bound:
            leaves+=1
            continue
        low=Q(0); high=None
        for v in product(*(set((l,h)) for l,h in zip(lo,hi))):
            dy=interp(tuple(sorted(v)))-bound
            dx=sum(v)-total
            if dx>0:low=max(low,dy/dx)
            elif dx<0:high=dy/dx if high is None else min(high,dy/dx)
            elif dy>0:break
            if high is not None and low>high:break
        else:
            leaves+=1
            continue
        j=max(range(5),key=lambda k:hi[k]-lo[k])
        if hi[j]-lo[j]<=1:return 0
        mid=(hi[j]+lo[j])//2
        stack.append((lo,tuple(min(z,mid) if i<=j else z for i,z in enumerate(hi))))
        stack.append((tuple(max(z,mid) if i>=j else z for i,z in enumerate(lo)),hi))
    return leaves


@lru_cache(None)
def plane(vs):
    center=tuple(sum(c)/4 for c in zip(*vs))
    r,k,ns=witness(center)
    assert ns[-1]==0 and all(i>=j for i,j in zip(ns,ns[1:]))
    c,slope=TILTS[r,k]
    base=c-14*mean_log_upper(r,k,ns)
    return min(base+slope*sum(x[:r])+LOGB*sum((1+10*y)*n for y,n in zip(x,ns)) for x in vs)


def spectrum(s0,s1,level):
    target=log_bounds(D**5*level)[1]
    stack=[(ROOT,0)]; count=0
    while stack:
        vs,k=stack.pop()
        if 100*max(map(purity,vs))<s0:continue
        if plane(vs)>target:
            count+=1
            continue
        vmin=sum(max(Q(0),min(col)-Q(1,4),Q(1,4)-max(col))**2 for col in zip(*vs))
        if 25+100*vmin>s1:continue
        if k==39:return 0
        stack.extend((v,k+1) for v in split(vs))
    return count


def run():
    # Bisection here is only to choose a rational upper level. Both sides
    # of every accepted comparison are certified independently.
    stats=[0,0,0]
    for n in range(216,232):
        s0=Q(n,8); s1=Q(n+1,8)
        lo,hi=60,180
        while hi-lo>1:
            mid=(lo+hi)//2
            if rows(s1,Q(mid,20)):hi=mid
            else:lo=mid
        level=Q(hi,20)
        a,b=rows(s1,level),spectrum(s0,s1,level)
        assert a and b,(s0,s1,level)
        stats[0]+=1;stats[1]+=a;stats[2]+=b
    print('raw-row spectral band [27,29], bins/row leaves/positive tetrahedra',*stats)


if __name__=='__main__':
    run()
