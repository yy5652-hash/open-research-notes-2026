"""A quintic over each generic opposite-vertex pair on the routed-row sheet."""
import numpy as np
from numpy.polynomial import Polynomial as Poly
from codex2_limits import GRID, inner, normalized, tangent_coefficients, tangent_flags, tensor


def conjugate(p):
    return Poly(p.coef.conj())


def candidates(F,D,A,B):
    M,ca,cb=tangent_coefficients(F,D,A,B)
    m,ma,mb=np.linalg.solve(np.stack([D,A,B]).T,M)
    # 2 ca p = m - cb(v+mb/(cb v)).
    pnum=Poly([-mb,m,-cb])
    pden=Poly([0,2*ca])
    num=-(inner(D,D)*pden+inner(A,D)*pnum)
    den=inner(D,B)*pden+inner(A,B)*pnum
    def at_ratio(poly):
        return sum(poly.coef[i]*num**i*den**(2-i) for i in range(len(poly.coef)))
    fixed=at_ratio(conjugate(num))-Poly([0,1])*at_ratio(conjugate(den))
    vlist=fixed.roots()
    assert len(vlist)==5
    rows=[]
    for v in vlist:
        if abs(v)<1e-10 or abs(den(v))<1e-10 or abs(v.conjugate()-num(v)/den(v))>1e-6:
            continue
        vp=mb/(cb*v)
        p=pnum(v)/pden(v)
        H=(p*p-ma/ca)**.5
        J=(v-vp)/2
        if min(abs(H),abs(J))<1e-9:
            continue
        L=np.array([D+(p+H)*A,D+(p-H)*A,D+v*B,D+vp*B])
        c=np.array([-cb/(2*H),cb/(2*H),-ca/(2*J),ca/(2*J)])
        out=L@GRID
        pred=sum(c[i]*np.prod(np.delete(out,i,axis=0),axis=0) for i in range(4))
        assert np.linalg.norm(pred-F)<3e-7*max(1,np.linalg.norm(F))
        basic=L/c[:,None]
        gram=basic[:3]@basic[:3].conj().T
        s=-gram[0,1].real
        err=max(abs(gram[i,j]+s) for i,j in ((0,1),(0,2),(1,2)))
        rows.append((err,s))
    return rows


def main():
    # Construct a control with <m_i,m_j>=-1 for i!=j<=3.
    rng=np.random.default_rng(972)
    rand=lambda n:rng.normal(size=n)+1j*rng.normal(size=n)
    U=np.linalg.qr(rand((4,4)))[0][:3]
    m=np.vstack([U[:,:3]/U[:,3,None],rand(3)])
    P,Q=np.cross(m[0],m[1]),np.cross(m[2],m[3])
    D=normalized(np.cross(P,Q))
    def grad_at(p):
        vals=m@p
        return sum(m[j]*sum(np.prod([vals[k] for k in range(4) if k not in (i,j)])
                            for i in range(4) if i!=j) for j in range(4))
    A,B=normalized(grad_at(P)),normalized(grad_at(Q))
    vals=m@GRID
    f=sum(np.prod(np.delete(vals,i,axis=0),axis=0) for i in range(4))
    rows=candidates(f,D,A,B)
    assert any(err<1e-8 and s>0 for err,s in rows)
    print('routed physical control candidates',len(rows),'best residual and s',min(rows))
    t=tensor()
    f=np.einsum('ijk,ia,ja,ka->a',t,GRID,GRID,GRID)
    data=[candidates(f,*flag) for flag in tangent_flags(t)]
    errs=[err for rows in data for err,s in rows if s>=0]
    print('B flags sampled',len(data),'quintic roots',5*len(data),'anti-fixed candidates',
          sum(map(len,data)),'nonnegative-s sample best residual',min(errs,default=None))


def interval_cell(problem,center,radius):
    from flint import acb, arb
    from codex2_tangent_boxes import herm
    from codex2_tangent_cover import make_model
    forms,g=problem
    out=make_model(forms,g,acb(center),radius)
    if out is None:
        return False
    half=arb(0,.5)
    local=acb(half,half)
    for sheet in out:
        vals=[p(local)+eps for p,eps in sheet]
        D,A,B=[vals[i:i+3] for i in (0,3,6)]
        md,ma,mb,ca,cb=vals[9:]
        d,a,b=[max(row,key=lambda v:float(abs(v).mid())).mid() for row in (D,A,B)]
        if any(z.contains(0) for z in (d,a,b,ma,mb,ca,cb)):
            return False
        D,A,B=([v/k for v in row] for k,row in zip((d,a,b),(D,A,B)))
        md,ma,mb,ca,cb=md*d*a*b,ma*a*a*b,mb*a*b*b,ca*d*d*b,cb*d*d*a
        dd,ad,db,ab=herm(D,D).real,herm(A,D),herm(D,B),herm(A,B)
        aa=herm(A,A).real
        for outer in (False,True):
            work=[(0j,1.,0)]
            while work:
                vc,vr,dep=work.pop()
                z=acb(arb(vc.real,vr),arb(vc.imag,vr))
                pn=(-mb*z*z+md*z-cb) if outer else (-mb+md*z-cb*z*z)
                pd=2*ca*z
                # First routed identity, cleared in projective slope coordinates.
                zc=z.conjugate()
                aV=zc*ad+ab if outer else ad+zc*ab
                dV=zc*dd+db if outer else dd+zc*db
                if not (pd*dV+pn*aV).contains(0):
                    continue
                H=pn*pn-(ma/ca)*pd*pd
                aU=pd.conjugate()*ad+pn.conjugate()*aa
                test=H*aU*aU
                if not test.imag.contains(0) or test.real<0:
                    continue
                if not z.contains(0):
                    v=1/z if outer else z
                    h2=H/(pd*pd)
                    j=(v-mb/(cb*v))/2
                    h13=4*h2*j.conjugate()*(aV/zc if outer else aV)/(cb*ca.conjugate())
                    if not h13.imag.contains(0) or h13.real>0:
                        continue
                    pp=pn/pd
                    normU=dd+2*(pp*ad).real+abs(pp)**2*aa
                    real12=-4*abs(h2)*(normU-abs(h2)*aa)/abs(cb)**2
                    if not (real12-h13.real).contains(0):
                        continue
                if dep>=13:
                    return False
                half=vr/2
                work.extend((vc+half*complex(i,j),half,dep+1) for i in (-1,1) for j in (-1,1))
    return True


def interval_controls():
    from codex2_tangent_boxes import weierstrass
    from codex2_tangent_cover import covariants, X
    cols,roots=weierstrass()
    for ti,e in enumerate(roots):
        a,b=[r-e for j,r in enumerate(roots) if j!=ti]
        forms=covariants(cols,roots,ti,False,True,slopes=True)
        param=([(v.a,v.b) for v in forms],X*(X-a)*(X-b))
        exponents=[]
        for i in (-1,0,1):
            for j in (-1,0,1):
                center=complex(.25*i+.0625,.25*j+.03125)
                for e in range(4,43,2):
                    try:
                        ok=interval_cell(param,center,2.**-e)
                    except (ZeroDivisionError,ValueError):
                        ok=False
                    if ok:
                        exponents.append(e)
                        break
        assert len(exponents)==9
        print('certified routed patches',ti,'both sheets; dyadic radius exponents',exponents)


if __name__=='__main__':
    import sys
    if '--interval' in sys.argv:
        interval_controls()
    else:
        main()
