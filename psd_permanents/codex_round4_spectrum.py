"""Affine spherical witnesses for the low-angle graph bound on 25 <= s <= 37."""
from fractions import Fraction as Q
from codex_rank3_certificate import log_bounds, envelope, ROOTS
from codex_round3_spectrum import LOGB,TILTS,mean_log_upper,purity,split,witness
from codex_round2_spectral import BASE,CUBIC,LINEAR,sqrt_upper

LOG0 = log_bounds(Q(113,10))[1]


def gain(v):
    return 16*v+25*v*v


D=Q(5,4)
P0=Q(29,100)
ROOT=envelope(5*2*P0/D)
OUTER0=5*log_bounds(D*ROOT)[1]
OUTER_SLOPE=5*(ROOTS[3]-ROOTS[2])*10/(D*ROOT)

def cover(upper_band=False):
    vertices=tuple(tuple(Q(int(i<j),j) for i in range(4)) for j in range(1,5))
    counts=[0,0,0]
    stack=[(vertices,0)]
    while stack:
        vs,k=stack.pop()
        vmax=max(purity(x) for x in vs)-Q(1,4)
        # Every point in this tetrahedron has components bounded by the vertex extrema.
        vmin=sum(max(Q(0),min(col)-Q(1,4),Q(1,4)-max(col))**2 for col in zip(*vs))
        if vmin>Q(12,100) or (upper_band and vmax<P0-Q(1,4)):
            counts[0]+=1
            continue
        if not upper_band and BASE>Q(113,10) and LINEAR-CUBIC*sqrt_upper(vmax)>=16+25*vmax:
            counts[1]+=1
            continue
        center=tuple(sum(c)/4 for c in zip(*vs))
        r,h,ns=witness(center)
        assert ns[-1]==0 and all(i>=j for i,j in zip(ns,ns[1:]))
        const,slope=TILTS[r,h]
        intercept=const-14*mean_log_upper(r,h,ns)
        if all(intercept+slope*sum(x[:r])+LOGB*sum((1+10*y)*n for y,n in zip(x,ns))
               > (OUTER0+OUTER_SLOPE*(purity(x)-P0) if upper_band else LOG0+gain(purity(x)-Q(1,4))) for x in vs):
            counts[2]+=1
            continue
        assert k<45,(vs,k)
        stack.extend((v,k+1) for v in split(vs))
    print('spectral leaves outside/old radial/affine',*counts)


if __name__=='__main__':
    cover(True)
    cover()
