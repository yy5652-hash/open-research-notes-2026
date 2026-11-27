"""Exact tests of the triple contraction, global bound, and high-rank examples."""
from fractions import Fraction as Q
from itertools import combinations, permutations
from math import lcm, prod
from random import Random

from codex_round2_grams import MOD, IM, gram, coarse, permanent, values, largest_deletion_ratio
from codex_round5_cap import sqrt_bounds

EDGES = list(combinations(range(5),2))


def adjoint_product(rows, dual):
    return [[sum(a*b for a,b in zip(u,v))%MOD for v in dual] for u in rows]


def mult(a,b):
    return [[sum(a[i][k]*b[k][j] for k in range(len(b)))%MOD
             for j in range(len(b[0]))] for i in range(len(a))]


def trace_product(a,b):
    return sum(a[i][j]*b[j][i] for i in range(len(a)) for j in range(len(a)))%MOD


def quadratics(v):
    size=len(v[0])
    out=[]
    for u,w in zip(v[::2],v[1::2]):
        def matrix(sign):
            x=[a+sign*IM*b for a,b in u]
            y=[a+sign*IM*b for a,b in w]
            return [[(x[i]*y[j]+y[i]*x[j])%MOD for j in range(size)] for i in range(size)]
        out.append(adjoint_product(matrix(1),matrix(-1)))
    return out


def inspect(v):
    a=gram(v);p=coarse(a);diags=[p[i][i] for i in range(5)]
    fine,outer=values(a)
    z={};w2={};w={};ctrl={}
    mats=quadratics(v)
    tr=[sum(row[i] for i,row in enumerate(h))%MOD for h in mats]
    assert tr==[2*x for x in diags] and 4*max(tr)**3<MOD
    for i,j in EDGES:
        z[i,j]=4*Q(trace_product(mats[i],mats[j]),tr[i]*tr[j])
        w2[i,j]=Q(p[i][j]*p[j][i]%MOD,diags[i]*diags[j])
        w[i,j]=sqrt_bounds(w2[i,j])[1]
        ids=[2*i,2*i+1,2*j,2*j+1]
        fine2=Q(permanent([[a[t][s] for s in ids] for t in ids]),diags[i]*diags[j])
        assert fine2==1+z[i,j]+w2[i,j]
        ctrl[i,j]=mult(mats[i],mats[j])
        assert z[i,j]>=2*w2[i,j]
    summed=Q(0)
    for i,j,k in combinations(range(5),3):
        ids=[2*t+s for t in (i,j,k) for s in (0,1)]
        fine3=Q(permanent([[a[t][s] for s in ids] for t in ids]),diags[i]*diags[j]*diags[k])
        u=(trace_product(ctrl[i,j],mats[k])+trace_product(ctrl[i,k],mats[j]))%MOD
        if u>MOD//2:u-=MOD
        re=Q(u,2*tr[i]*tr[j]*tr[k])
        summed+=6*re
        for e,g,h in [((i,j),(i,k),(j,k)),((i,k),(i,j),(j,k)),((j,k),(i,j),(i,k))]:
            assert fine3>=1+w2[e]+z[e]+(1-w[e])*(z[g]+z[h])+16*re
    # Recompute the frame invariants from the full sum of the five densities.
    dim=len(v[0]); den=lcm(*tr)
    assert 2*(5*den)**3<MOD
    total=[[sum((den//t)*m[i][j] for m,t in zip(mats,tr))%MOD
            for j in range(dim)] for i in range(dim)]
    powers=[mult(m,m) for m in mats]
    g2=sum(Q(trace_product(m,m),d*d) for m,d in zip(mats,tr))
    mixed=sum(Q(trace_product(total,m2),den*d*d) for m2,d in zip(powers,tr))
    second=Q(trace_product(total,total),den**2)
    third=Q(trace_product(mult(total,total),total),den**3)
    t=Q(5,dim);variance=second-5*t
    centered3=third-3*t*second+15*t*t-dim*t**3
    bm=second-mixed-t*(5-g2)
    assert sum(z.values())==2*(5*t-g2+variance)
    assert summed==5*t*t-5+3*(1-t)*g2+3*(t-1)*variance+centered3+3*bm
    adj=max(sum(w[f] for f in EDGES if len(set(f)&set(e))==1) for e in EDGES)
    Z=sum(z.values());T=sum(w2.values())
    gain=sum((z[e]+w2[e])*(z[f]+w2[f]) for e,f in combinations(EDGES,2)
             if not set(e)&set(f))/15
    F=Q(fine,prod(diags))
    assert F>=1+T/5+(Q(2,5)-adj/30)*Z+Q(4,15)*summed+gain
    assert F>=1+T/5+(Q(2,5)-adj/30)*Z-Z*sqrt_bounds(Z/200)[1]+gain
    return Q(fine,outer)


def cyclic(link):
    return [[(5*(j==i)+s*3*(j==u),0) for j in range(5)]
            for i,u in enumerate(link) for s in (1,-1)]


def polynomial_norm(vectors):
    # Independent Gaussian-integer convolution. Coefficients in the benchmark are real.
    from math import factorial
    n=len(vectors[0])
    polys={(0,)*n:1}
    for row in vectors:
        nxt={}
        for old,k in polys.items():
            for j,(x,y) in enumerate(row):
                assert not y
                if x:
                    key=list(old);key[j]+=1;key=tuple(key)
                    nxt[key]=nxt.get(key,0)+k*x
        polys=nxt
    return sum(v*v*prod(factorial(a) for a in key) for key,v in polys.items())


def run():
    rng=Random(26502);total=0
    for r in range(5,11):
        valid=[]
        for _ in range(20):
            v=[[(8*(i==j)+rng.randrange(-1,2),rng.randrange(-1,2)) for j in range(r)] for i in range(r)]
            for i in range(r):
                for j in range(i):v[i][j]=(0,0)
            v += [[(rng.randrange(-2,3),rng.randrange(-2,3)) for _ in range(r)] for _ in range(10-r)]
            a=gram(v)
            if any(4*(a[i][i+1]*a[i+1][i]%MOD)>=a[i][i]*a[i+1][i+1] for i in range(0,10,2)):continue
            ratio=inspect(v);assert ratio>=1
            valid.append(ratio)
        total+=len(valid)
        print('rank, filtered count, minimum exact ratio',r,len(valid),min(valid))
    assert total==87
    for link in ([1,2,3,4,0],[1,2,3,4,1]):
        v=cyclic(link);a=gram(v);p=coarse(a)
        ratio=inspect(v)
        # Independent signed direct permanent of the real five-by-five coarse matrix.
        realp=[[x if x<MOD//2 else x-MOD for x in row] for row in p]
        outer=sum(prod(realp[i][j] for i,j in enumerate(s)) for s in permutations(range(5)))
        assert ratio==Q(polynomial_norm(v),outer)
        print('cyclic link',link,'ratio',ratio,'max four-packet deletion',largest_deletion_ratio(a))
    # A rank-six obstruction to inferring the entire case from flat spectra alone.
    v=cyclic([1,2,3,4,1])
    v=[row+[(int(i==0),0)] for i,row in enumerate(v)]
    print('rank-six perturbation ratio',inspect(v))


if __name__=='__main__':
    run()
