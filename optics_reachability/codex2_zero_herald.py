"""Exhaustive orthogonal opposite-vertex certificates for the zero-herald sheet."""
import itertools
import os
from pathlib import Path
import subprocess

from flint import acb, acb_mat, arb, ctx
from codex2_tangent_boxes import weierstrass, dot, lin, det, ONE

ctx.prec=192
HERE=Path(__file__).resolve().parent

def setup():
    cols,roots=weierstrass()
    out=[]
    for i,e in enumerate(roots):
        r,s=[x-e for j,x in enumerate(roots) if i!=j]
        v,y,w=cols
        C=[v,y,[w0+e*v0 for w0,v0 in zip(w,v)]]
        out.append((-(r+s),r*s,C))
    return out


def system(param,vec):
    a,b,C=param
    D=[[t.conjugate() for t in c] for c in C]
    aa,bb=a.conjugate(),b.conjugate()
    x,y,z,w=vec
    P,Q=lin(C,[x,y,1]),lin(C,[b*x,-b*y,x*x])
    S,T=lin(D,[z,w,1]),lin(D,[bb*z,-bb*w,z*z])
    Qx,Qy=lin(C,[b,0,2*x]),lin(C,[0,-b,0])
    Tz,Tw=lin(D,[bb,0,2*z]),lin(D,[0,-bb,0])
    f=acb_mat([[y*y-x*(x*x+a*x+b)],[w*w-z*(z*z+aa*z+bb)],[dot(P,T)],[dot(Q,S)]])
    J=acb_mat([[-3*x*x-2*a*x-b,2*y,0,0],[0,0,-3*z*z-2*aa*z-bb,2*w],
               [dot(C[0],T),dot(C[1],T),dot(P,Tz),dot(P,Tw)],
               [dot(Qx,S),dot(Qy,S),dot(Q,D[0]),dot(Q,D[1])]])
    return f,J


def isolate(param,v):
    if min(abs(v[0]),abs(v[2]))<1e-7:
        return
    v=acb_mat([[acb(x)] for x in v])
    for _ in range(6):
        f,J=system(param,list(v))
        v=(v-J.solve(f)).mid()
    r=arb(0,'1e-20'); eps=acb(r,r)
    box=[t+eps for t in v]
    f,J=system(param,list(v))
    inv=J.inv().mid()
    _,bxJ=system(param,box)
    I=acb_mat([[int(i==j) for i in range(4)] for j in range(4)])
    R=I-inv*bxJ
    assert max(sum(abs(R[i,j]) for j in range(4)) for i in range(4))<1
    assert all(eps.contains_interior(e) for e in -inv*f+R*acb_mat([[eps] for _ in range(4)]))
    assert all(not box[i].contains(0) for i in (0,2))
    return box


def routed_exceptions(param,choices):
    """If opposite vertices are perpendicular, the first routed equation factors."""
    from flint import acb_poly
    from codex2_tangent_boxes import cross, herm, polar, sqrt_pair, tri
    count=0
    gaps=[]
    C=param[2]
    b=param[1]
    for x,y,_,_ in choices:
        P,Q=lin(C,[x,y,ONE]),lin(C,[b*x,-b*y,x*x])
        def scale(row):
            return [v/max(row,key=lambda w:float(abs(w).mid())) for v in row]
        D,A,B=map(scale,(cross(P,Q),polar(P,P),polar(Q,Q)))
        r,u,w=cross(A,B),cross(B,D),cross(D,A)
        assert not dot(D,r).contains(0)
        md,ma,mb=6*tri(r,u,w),3*tri(u,u,w),3*tri(u,w,w)
        ca,cb=3*tri(w,r,r),3*tri(u,r,r)
        assert all(not k.contains(0) for k in (ma,mb,ca,cb))
        d,g,h=herm(D,D),herm(A,D),herm(D,B)
        assert not g.contains(0) and not h.contains(0)
        # (d+g p)(d+h conj(v))=0 since the 2-by-2 cross-Gram has rank one.
        p0=-d/g
        vs=acb_poly([mb,2*ca*p0-md,cb]).roots()+[(-d/h).conjugate()]
        for v in vs:
            vp=mb/(cb*v)
            pp=(md-cb*(v+vp))/(2*ca)
            H=sqrt_pair(pp*pp-ma/ca)
            J=(v-vp)/2
            assert all(not k.contains(0) for k in (v,H,J))
            rows=[[d0+(pp+sgn*H)*a0 for d0,a0 in zip(D,A)] for sgn in (1,-1)]
            rows.append([d0+v*b0 for d0,b0 in zip(D,B)])
            coeff=[-cb/(2*H),cb/(2*H),-ca/(2*J)]
            m=[[u/k for u in l] for l,k in zip(rows,coeff)]
            a0,a1,a2=(herm(m[i],m[j]) for i,j in ((0,1),(0,2),(1,2)))
            gap=max(abs(a0-a1).lower(),abs(a0-a2).lower(),abs(a0.imag).lower(),a0.real.lower())
            assert gap>0
            gaps.append(float(gap))
            count+=1
    return count,min(gaps,default=None)


def hc_seeds(params):
    env=os.environ.copy()
    env.update(JULIAUP_DEPOT_PATH=str(HERE/'jl/juliaup_depot'),JULIA_DEPOT_PATH=str(HERE/'jl/julia_depot'),
               OPENBLAS_NUM_THREADS='1')
    args=[str(HERE/'jl/juliaup/bin/julia'),'-t1','--heap-size-hint=1400M',
          '--project='+str(HERE/'jl/hcenv'),str(HERE/'codex2_vertex_pairs.jl')]
    vals=[t for a,b,C in params for t in (a,b,*itertools.chain.from_iterable(zip(*C)))]
    inputs=''.join(f'{float(t.real.mid())} {float(t.imag.mid())}\n' for t in vals)
    output=subprocess.run(args,input=inputs,capture_output=True,text=True,env=env,timeout=450)
    if output.returncode:
        raise RuntimeError(output.stderr)
    seeds=[[] for _ in params]
    for row in output.stdout.splitlines():
        if row.startswith('COUNT'):
            print(row)
        if row.startswith('ROOT'):
            f=row.split()
            v=[complex(float(a),float(b)) for a,b in zip(f[2::2],f[3::2])]
            seeds[int(f[1])].append(v)
    return seeds

def orbit(param,v):
    b=complex(param[1].mid())
    x,y,z,w=v
    shift=[b/x,-b*y/x**2,b.conjugate()/z,-b.conjugate()*w/z**2]
    def swap(pt):
        return [pt[i].conjugate() for i in (2,3,0,1)]
    return [v,shift,swap(v),swap(shift)]


def main():
    import sys
    params=setup()
    if '--from-report' in sys.argv:
        data=(HERE/'CODEX_ROUND2.md').read_text().split('<!-- vertex orbit seeds -->')[1].split('~~~')[1]
        seeds=[[] for _ in params]
        for row in data.strip().splitlines():
            fs=row.split()
            ti=int(fs[0])
            v=[complex(float(x),float(y)) for x,y in zip(fs[1::2],fs[2::2])]
            seeds[ti].extend(orbit(params[ti],v))
    else:
        seeds=hc_seeds(params)
    for i,(param,opts) in enumerate(zip(params,seeds)):
        boxes=[]
        for v in opts:
            out=isolate(param,v)
            if out is not None and not any(all(a.overlaps(b) for a,b in zip(out,earlier)) for earlier in boxes):
                boxes.append(out)
        assert len(boxes)==18, (i,len(boxes))
        if '--print-seeds' in sys.argv:
            todo=[[complex(t.mid()) for t in box] for box in boxes]
            while todo:
                v=todo[0]
                print('SEED',i,' '.join(f'{p:.11g}' for c in v for p in (c.real,c.imag)))
                transforms=orbit(param,v)
                todo=[w for w in todo if not any(max(abs(x-y) for x,y in zip(w,t))<1e-7 for t in transforms)]
        choices=[v for v in boxes if v[0].conjugate().overlaps(v[2]) and v[1].conjugate().overlaps(v[3])]
        points=[lin(param[2],[v[0],v[1],ONE]) for v in choices]
        minors=[abs(det(triple)) for triple in itertools.combinations(points,3)]
        assert all(v>0 for v in minors)
        print('type',i,'distinct certified',len(boxes),'possible physical vertices',len(points),
              'triple determinants tested',len(minors),'lower bound',min((float(v.lower()) for v in minors),default=None))
        print('routed orthogonal-pair candidates excluded and smallest residual lower bound',routed_exceptions(param,choices))


if __name__=='__main__':
    main()
