"""Interval exclusion of entire slope spheres over boxes of opposite vertices."""
from collections import Counter
from itertools import combinations
from time import monotonic

from flint import acb, arb, ctx
from codex2_tangent_boxes import cross, dot, herm, lin, polar, sqrt_pair, tri
from codex2_zero_herald import setup

ctx.prec = 320


def line(row):
    k=max(row,key=lambda z:float(z.abs_lower()))
    assert not k.contains(0)
    return [v/k for v in row]


def coefficients(param,x,sheet,normalize=line):
    a,b,C = param
    y=sheet*sqrt_pair(x*(x*x+a*x+b))
    P,Q=lin(C,[x,y,1]),lin(C,[b*x,-b*y,x*x])
    return pair_coefficients(P,Q,polar,tri,normalize)[0]


def taylor_coefficients(param,center,width):
    """Enclose each numerator as a Taylor polynomial before any divisions."""
    from codex2_tangent_cover import Element, X, make_model
    from codex2_tangent_boxes import T
    a,b,C=param
    g=X*(X*X+a*X+b)
    Element.g=g
    x,y=Element(X),Element(0,1)
    P=[x*v+y*w+k for v,w,k in zip(*C)]
    Q=[x*b*v-y*b*w+x*x*k for v,w,k in zip(*C)]
    def pol(u,v):
        return [sum((u[i]*v[j]*plane[i][j] for i in range(3) for j in range(3)),Element(0)) for plane in T]
    def tr(u,v,w):
        return sum((l*r for l,r in zip(u,pol(v,w))),Element(0))
    Y=sqrt_pair(g(center))
    raw=[cross(P,Q),pol(P,P),pol(Q,Q)]
    # Freeze these nonzero scalings; no division by an x-dependent pivot.
    for row in raw:
        vals=[z.a(center)+Y*z.b(center) for z in row]
        c=max(vals,key=lambda u:float(u.abs_lower())).mid()
        row[:]=[z*(1/c) for z in row]
    D,A,B=raw
    r,u,v=cross(A,B),cross(B,D),cross(D,A)
    funcs=D+A+B+[6*tr(r,u,v),3*tr(u,u,v),3*tr(u,v,v),3*tr(v,r,r),3*tr(u,r,r)]
    model=make_model([(z.a,z.b) for z in funcs],g,center,width)
    assert model is not None
    half=arb(0,arb(1)/2)
    z=acb(half,half)
    for sheet in model:
        vals=[p(z)+e for p,e in sheet]
        D,A,B=(vals[i:i+3] for i in (0,3,6))
        md,ma,mb,ca,cb=vals[9:]
        assert not dot(D,cross(A,B)).contains(0)
        K=herm(cross(D,A),cross(D,B))
        assert all(not w.contains(0) for w in (ma,mb,ca,cb,K))
        gram=tuple(herm(u,v) for u,v in ((D,D),(D,A),(D,B),(A,A),(A,B),(B,B)))
        yield md/ca,ma/ca,mb/cb,cb/ca,K,gram


def pair_coefficients(P,Q,polar_form,trilinear,normalize=line):
    D,A,B=map(normalize,(cross(P,Q),polar_form(P,P),polar_form(Q,Q)))
    r,u,v=cross(A,B),cross(B,D),cross(D,A)
    assert not dot(D,r).contains(0)
    tri=trilinear
    ca,cb=3*tri(v,r,r),3*tri(u,r,r)
    md,ma,mb=6*tri(r,u,v),3*tri(u,u,v),3*tri(u,v,v)
    # Common scaling of the cubic representatives does not affect feasibility.
    md,ma,mb,cb=md/ca,ma/ca,mb/ca,cb/ca
    div=mb/cb
    assert min(ma.abs_lower(),div.abs_lower(),cb.abs_lower())>0
    K=herm(cross(D,A),cross(D,B))
    assert not K.contains(0)
    gram=tuple(herm(a,b) for a,b in ((D,D),(D,A),(D,B),(A,A),(A,B),(B,B)))
    return (md,ma,div,cb,K,gram), (D,A)


def assess(data,z,outer):
    md,ma,mb_by_cb,cb,K,h=data
    dd,da,db,aa,ab,bb=h
    # p=P/t, q=Q/t; z is p or its reciprocal.
    t,p=(z,acb(1)) if outer else (acb(1),z)
    q=(md*t/2-p)/cb
    h2,j2=p*p-ma*t*t,q*q-mb_by_cb*t*t
    G=t*t.conjugate()*dd+p*t.conjugate()*da.conjugate()+t*q.conjugate()*db+p*q.conjugate()*ab
    phase=h2*j2.conjugate()*K*cb.conjugate()*G.conjugate()
    if not phase.imag.contains(0) or phase.real>0:
        return 'scale'
    # Pair sums/differences reduce the cross vacuum block to two real norms.
    # These cleared identities extend to all routed limits.
    t2=abs(t)**2
    av=t.conjugate()*da.conjugate()+q.conjugate()*ab
    bu=t.conjugate()*db.conjugate()+p.conjugate()*ab.conjugate()
    au=t.conjugate()*da.conjugate()+p.conjugate()*aa
    bv=t.conjugate()*db.conjugate()+q.conjugate()*bb
    un=t2*dd.real+abs(p)**2*aa.real+2*(t*p.conjugate()*da).real
    vn=t2*dd.real+abs(q)**2*bb.real+2*(t*q.conjugate()*db).real
    g=abs(G)
    hlen,jlen=abs(h2),abs(j2)
    d1,d2=hlen*abs(av)**2-g**2,jlen*abs(bu)**2-g**2
    c=abs(cb)
    tk=t2*abs(K)
    n1=(un-hlen*aa.real)*g-jlen*c*tk
    n2=(vn-jlen*bb.real)*g-hlen*tk/c
    if n1*d1<0 or n2*d2<0 or not (n1*n2-d1*d2).contains(0):
        return 'norms'
    if not G.contains(0):
        for rad,own,other,edge,num,den in ((h2,au,av,G,n1,d1),(j2,bv,bu,G.conjugate(),n2,d2)):
            if den.contains(0):
                continue
            phase2=rad*(own+other*(num*g/den)/edge)**2
            if phase2.real<0 or not phase2.imag.contains(0):
                return 'pair phase'
    H,J=sqrt_pair(h2),sqrt_pair(j2)
    # Pfaffian of the imaginary Gram in the pair-sum/pair-difference basis.
    # A common complex scale t^2 and the real pair basis change preserve its vanishing.
    tc,pc,qc,hc,jc = (z.conjugate() for z in (t,p,q,H,J))
    jj=j2.conjugate()
    wa=(h2*hc*(tc*da.conjugate()+pc*aa)/(cb*cb.conjugate())).imag
    wb=(j2*jc*(tc*db.conjugate()+qc*bb)).imag
    ac=(h2*jj*ab/cb).imag
    ad=(h2*jc*(tc*da.conjugate()+qc*ab)/cb).imag
    bc=(H*jj*(t*db+p*ab)/cb).imag
    bd=(H*jc*G/cb).imag
    if not (wa*wb-ac*bd+ad*bc).contains(0):
        return 'pfaffian'
    if outer:
        # Choose the large slope in each pair to avoid cancellation at infinity.
        if (p-H).abs_lower()>(p+H).abs_lower():
            H=-H
        if (q-J).abs_lower()>(q+J).abs_lower():
            J=-J
        if (p+H).contains(0) or (q+J).contains(0):
            return None
        first=[(t,p+H),(acb(1),ma*t/(p+H))]
        last=[(t,q+J),(acb(1),mb_by_cb*t/(q+J))]
        hidden=[-t*cb*J,cb*J,-t*H,H]
    else:
        first=[(t,p+H),(t,p-H)]
        last=[(t,q+J),(t,q-J)]
        hidden=[-cb*J,cb*J,-H,H]
    Z=abs(cb)*abs(G)
    absK=abs(K)
    rows=first+last
    edges={}
    for i,j in combinations(range(4),2):
        a,b=rows[i]
        c,d=(u.conjugate() for u in rows[j])
        left,right=(da if i<2 else db),(da if j<2 else db)
        middle=(aa if j<2 else bb if i>=2 else ab)
        value=Z*(a*c*dd+b*c*left.conjugate()+a*d*right+b*d*middle)
        v=value+absK*hidden[i]*hidden[j].conjugate()
        edges[i,j],edges[j,i]=v,v.conjugate()
    for i,j,k in combinations(range(4),3):
        triad=edges[i,j]*edges[j,k]*edges[k,i]
        if triad.real>0 or not triad.imag.contains(0):
            return 'triangle'
    for i,j,k,l in ((0,1,2,3),(0,2,1,3),(0,3,1,2)):
        if not (edges[i,k]*edges[j,l]-edges[i,l]*edges[j,k]).contains(0):
            return 'minor'
    return None


def cover(data,outer,depth_limit=23):
    todo=[(0j,1.,0)]
    counts=Counter()
    depth=0
    while todo:
        mid,r,d=todo.pop()
        depth=max(d,depth)
        z=acb(arb(mid.real,r),arb(mid.imag,r))
        reason=assess(data,z,outer)
        if reason:
            counts[reason]+=1
        elif d==depth_limit:
            counts['pending']+=1
            print('first pending',mid,r,flush=True)
            # A single unresolved box is enough to fail this cover.
            break
        else:
            h=r/2
            todo.extend((mid+complex(i*h,j*h),h,d+1) for i in (-1,1) for j in (-1,1))
    return counts,depth


def physical_controls():
    from itertools import permutations
    from math import prod
    def unit(n):
        out=[[acb(int(i==j)) for j in range(n)] for i in range(n)]
        for a in (1,2,3):
            vec=[acb((i+a)**2%7-2,(i*i+3*a*i+a)%11-4) for i in range(n)]
            vv=herm(vec,vec).real
            out=[[v-2*herm(row,vec)*w/vv for v,w in zip(row,vec)] for row in out]
        return out
    basis=[[acb(int(i==j)) for i in range(3)] for j in range(3)]
    for routed in (False,True):
        frame=unit(4 if routed else 5)
        m=[[v/r[3] for v in r[:3]] for r in frame[:4]]
        if routed:
            m[3]=[acb(1,2),acb(-2,3),acb(4,1)]
        weights=[abs(r[3])**2 for r in frame[:4]]
        if routed:
            weights[3]=arb(0)
        tau=1/abs(frame[-1][3])**2
        mean=[sum(w*row[j] for w,row in zip(weights,m)) for j in range(3)]
        for i in range(3):
            for j in range(3):
                g=sum(w*row[i].conjugate()*row[j] for w,row in zip(weights,m))
                assert (g+tau*mean[i].conjugate()*mean[j]-int(i==j)).contains(0)
        P,Q=cross(m[0],m[1]),cross(m[2],m[3])
        def tr(u,v,w):
            return sum(prod(dot(row,t) for row,t in zip(rows,args))
                       for rows in combinations(m,3) for args in permutations((u,v,w)))/6
        data,(D,A)=pair_coefficients(P,Q,lambda p,q:[tr(e,p,q) for e in basis],tr)
        slopes=[]
        for row in m[:2]:
            d,e=cross(D,row),cross(A,row)
            pivot=max(range(3),key=lambda i:float(e[i].abs_lower()))
            slopes.append(-d[pivot]/e[pivot])
        p=sum(slopes)/2
        assert p.is_finite() and not p.contains(0)
        for coord,outer in ((p,False),(1/p,True)):
            reason=assess(data,coord,outer)
            assert reason is None, (routed,outer,reason)
        print('physical control retained; routed =',routed)


def boundary_centers(param,width):
    from pathlib import Path
    from codex_boundary_check import visible
    text=Path(__file__).with_name('CODEX_ROUND.md').read_text()
    seed=text.split('<!-- dyadic boundary -->')[1].split(chr(96)*3)[1].split()[1:26]
    rows=visible([arb(int(v))/2**240+arb(0,'1e-65') for v in seed])
    _,_,C=param
    dual=[cross(C[(i+1)%3],C[(i+2)%3]) for i in range(3)]
    for i,j in combinations(range(4),2):
        P=cross(rows[i][:3],rows[j][:3])
        x=dot(P,dual[0])/dot(P,dual[2])
        center=x.mid()
        assert acb(arb(center.real,width),arb(center.imag,width)).contains(x)
        yield str(i+1)+str(j+1),center


def plane_centers():
    from pathlib import Path
    report=Path(__file__).with_name('CODEX_ROUND3.md').read_text()
    return report.split('<!-- small plane residuals -->')[1].split('~~~')[1].strip().splitlines()


def candidate_boxes(params):
    for row in plane_centers():
        ti,_,xr,xi,pr,pi=row.split()
        xc,pc=acb(arb(xr),arb(xi)),acb(arb(pr),arb(pi))
        for power in range(5,61):
            w=arb(2)**-power
            dx=arb(0,w)
            dp=arb(0,w*(1+abs(pc)).upper())
            x,p=xc+acb(dx,dx),pc+acb(dp,dp)
            def third(r):
                assert not r[2].contains(0)
                return [u/r[2] for u in r]
            try:
                reasons=[assess(coefficients(params[int(ti)],x,s,third),1/p,True) for s in (1,-1)]
            except (AssertionError,ZeroDivisionError):
                continue
            if all(reasons):
                print('plane candidate',ti,xr,'width power',power,'exclusions',*reasons)
                break
        else:
            raise ArithmeticError('uncertified candidate '+row)


def main():
    start=monotonic()
    physical_controls()
    params=setup()
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument('--width-power',type=int,default=46)
    parser.add_argument('--x',nargs=2,type=float,default=(.3125,.21875))
    parser.add_argument('--type',type=int,choices=range(3))
    parser.add_argument('--taylor',action='store_true')
    parser.add_argument('--boundary',action='store_true')
    parser.add_argument('--candidates',action='store_true')
    parser.add_argument('--candidate-fibres',action='store_true')
    args=parser.parse_args()
    if args.candidates:
        candidate_boxes(params)
        return
    w=arb(2)**-args.width_power
    for ti,param in enumerate(params):
        if args.type is not None and ti!=args.type: continue
        centers=boundary_centers(param,w) if args.boundary else [('x',acb(*args.x))]
        if args.candidate_fibres:
            centers=[(str(n),acb(arb(v[2]),arb(v[3])).mid()) for n,v in
                     enumerate(map(str.split,plane_centers()),1) if int(v[0])==ti]
        for name,center in centers:
            x=acb(arb(center.real,w),arb(center.imag,w))
            ds=taylor_coefficients(param,center,w) if args.taylor else (coefficients(param,x,ss) for ss in (1,-1))
            for sheet,data in zip((1,-1),ds):
                for outside in (False,True):
                    res,depth=cover(data,outside)
                    print(ti,name,sheet,'outer' if outside else 'inner',dict(res),'depth',depth,flush=True)
                    if res['pending']:
                        raise ArithmeticError('incomplete slope cover')
    print('elapsed seconds',round(monotonic()-start,2))


if __name__=='__main__':
    main()
