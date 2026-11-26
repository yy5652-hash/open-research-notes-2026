"""Four-real-coordinate inverse. Deterministic floating search and interval root checks."""
import cmath
import itertools
import math
import random
import sys

from flint import acb, acb_mat, acb_poly, arb, arb_mat, ctx
from codex2_tangent_boxes import T
from codex2_zero_herald import setup

ctx.prec = 320


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def cross(a,b):
    return [a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3] for i in range(3)]


def polar(t,a,b):
    return [dot(a,[dot(v,b) for v in plane]) for plane in t]


def herm(a,b):
    return dot(a,[z.conjugate() for z in b])


class Jet:
    """Derivative along four real coordinates. Coefficients are complex balls."""
    def __init__(self,v,d=(0,0,0,0)):
        self.v,self.d = acb(v),tuple(map(acb,d))
    def __add__(self,b):
        if not isinstance(b,Jet):
            return Jet(self.v+b,self.d)
        return Jet(self.v+b.v,[a+c for a,c in zip(self.d,b.d)])
    __radd__ = __add__
    def __neg__(self):
        return Jet(-self.v,[-x for x in self.d])
    def __sub__(self,b):
        return self+(-b)
    def __rsub__(self,b):
        return -self+b
    def __mul__(self,b):
        if not isinstance(b,Jet):
            return Jet(self.v*b,[x*b for x in self.d])
        return Jet(self.v*b.v,[x*b.v+self.v*y for x,y in zip(self.d,b.d)])
    __rmul__ = __mul__
    def reciprocal(self):
        z=1/self.v
        assert z.is_finite()
        return Jet(z,[-x*z*z for x in self.d])
    def __truediv__(self,b):
        return self*(b.reciprocal() if isinstance(b,Jet) else 1/b)
    def __rtruediv__(self,b):
        return self.reciprocal()*b
    def sqrt(self):
        assert self.v.real>0 or not self.v.imag.contains(0)
        z=self.v.sqrt()
        assert z.is_finite() and not z.contains(0)
        return Jet(z,[x/(2*z) for x in self.d])
    def conjugate(self):
        return Jet(self.v.conjugate(),[x.conjugate() for x in self.d])
    @property
    def real(self):
        return Jet(self.v.real,[x.real for x in self.d])
    @property
    def imag(self):
        return Jet(self.v.imag,[x.imag for x in self.d])


def terms(config,x,p,sheet,metric=None):
    a,b,C,t=config
    sqrt=(lambda z:z.sqrt()) if isinstance(x,Jet) else cmath.sqrt
    y=sheet*sqrt(x*(x*x+a*x+b))
    P=[(x*v+y*w)+k for v,w,k in zip(*C)]
    Q=[(x*b*v-y*b*w)+x*x*k for v,w,k in zip(*C)]
    D,A,B=([z/r[2] for z in r] for r in (cross(P,Q),polar(t,P,P),polar(t,Q,Q)))
    r,u,v=cross(A,B),cross(B,D),cross(D,A)
    uv=polar(t,u,v)
    rr=polar(t,r,r)
    ca=3*dot(v,rr)
    cb=3*dot(u,rr)/ca
    md,ma,mb=6*dot(r,uv)/ca,3*dot(u,uv)/ca,3*dot(v,uv)/ca
    q=(md/2-p)/cb
    H,J=sqrt(p*p-ma),sqrt(q*q-mb/cb)
    rows=[]
    for l,z,w,k in ((A,p,H,cb),(B,q,J,1)):
        for sign in (1,-1):
            rows.append([(-2*sign*w/k)*(d+(z+sign*w)*a0) for d,a0 in zip(D,l)])
    metric_rows = rows if metric is None else [[dot(row,col) for col in zip(*metric)] for row in rows]
    g=lambda i,j:herm(metric_rows[i],rows[j])
    a12,a13,a14,a23,a24,a34=(g(i,j) for i,j in itertools.combinations(range(4),2))
    s=(a14*a23-a13*a24)/(a13+a24-a14-a23)
    # off the real slice use the real part in K, once Im(s)=0 has been imposed.
    z=s.real
    k12,k13,k14,k23,k34=[v+z for v in (a12,a13,a14,a23,a34)]
    u=-k12.conjugate()*k13/k23
    e=u.real*k34+k13.conjugate()*k14
    return (s.imag,u.imag,e.real,e.imag), (s,u), rows


def config_data():
    return [(a,b,C,T) for a,b,C in setup()]


def precise_configs():
    """Rebuild the same flex chart with enough precision for 50-digit intervals."""
    from codex_boundary_check import TARGET, component
    low=config_data()
    ctx.prec=512
    basis=[[acb(int(i==j)) for i in range(3)] for j in range(3)]
    t=[[[acb(0) for _ in range(3)] for _ in range(3)] for _ in range(3)]
    for n,pair in zip(TARGET['fock_basis_order'],TARGET['amplitudes']):
        z=acb(*(component(c) for c in pair))*arb(math.prod(map(math.factorial,n))).sqrt()/6
        for i,j,k in set(itertools.permutations(i for i,c in enumerate(n) for _ in range(c))):
            t[i][j][k]=z
    tri=lambda u,v,w:dot(u,polar(t,v,w))
    def flex(p):
        grad=polar(t,p,p)
        M=[[dot(row,p) for row in plane] for plane in t]
        cof=[cross(M[(i+1)%3],M[(i+2)%3]) for i in range(3)]
        dh=[sum(cof[i][j]*t[i][j][k] for i in range(3) for j in range(3)) for k in range(2)]
        return acb_mat([[dot(grad,p)],[dot(cof[0],M[0])]]),acb_mat([[3*grad[0],3*grad[1]],dh])
    old=low[0][2][1]
    mid=acb_mat([[(old[i]/old[2]).mid()] for i in range(2)])
    for _ in range(4):
        f,j=flex([*mid,1])
        mid=(mid-j.solve(f)).mid()
    r=arb(0,'1e-125')
    err=acb(r,r)
    P=[z+err for z in mid]+[acb(1)]
    f,j=flex([*mid,1])
    Y=j.inv().mid()
    _,bx=flex(P)
    defect=acb_mat([[1,0],[0,1]])-Y*bx
    assert max(sum(defect[i,j].abs_upper() for j in (0,1)) for i in (0,1))<1
    assert all(err.contains_interior(v) for v in -Y*f+defect*acb_mat([[err],[err]]))
    g=polar(t,P,P)
    i=max(range(3),key=lambda j:float(g[j].abs_lower()))
    w=basis[i]
    directions=[[v-g[j]*u/g[i] for v,u in zip(basis[j],w)] for j in range(3) if j!=i]
    v=max(directions,key=lambda z:float(dot(z,cross(P,w)).abs_lower()))
    A=3*tri(P,P,w)
    V=[z-k*(3*tri(v,P,w)/A) for z,k in zip(v,P)]
    W=[z-k*(3*tri(P,w,w)/(2*A)) for z,k in zip(w,P)]
    Y=[(-tri(v,v,v)/A).sqrt()*z for z in P]
    coeff=tri(V,V,V)
    roots=acb_poly([tri(W,W,W)/coeff,3*tri(V,W,W)/coeff,3*tri(V,V,W)/coeff,1]).roots(tol=1e-117,maxprec=768)
    center=sum(roots)/3
    scale=2.**math.ceil(math.log2(max(float((e-center).abs_upper()) for e in roots)))
    out=[]
    for i,e in enumerate(roots):
        b,c=[(r-e)/scale for j,r in enumerate(roots) if j!=i]
        out.append((-b-c,b*c,[[scale*z for z in V],[arb(scale).sqrt()**3*z for z in Y],
                                [v*e+w for v,w in zip(V,W)]],t))
    def distance(a,b):
        return max(abs(complex(u.mid())-complex(v.mid())) for row,col in zip(a[2],b[2]) for u,v in zip(row,col))
    indices=[min(range(3),key=lambda i:distance(out[i],q)) for q in low]
    assert len(set(indices))==3 and all(distance(out[i],q)<1e-14 for i,q in zip(indices,low))
    return [out[i] for i in indices]


def approximate(config):
    a,b,C,t=config
    def z(v): return complex(v.mid())
    return z(a),z(b),[[z(w) for w in col] for col in C],[[[z(v) for v in row] for row in q] for q in t]


def chart_seeds(configs,label):
    from pathlib import Path
    from codex_boundary_check import visible
    text=Path(__file__).with_name('CODEX_ROUND.md').read_text().split('<!-- dyadic '+label+' -->')[1]
    coords=[arb(int(i))/2**240 for i in text.split(chr(96)*3)[1].split()[1:26]]
    L=[[complex(z.mid()) for z in r[:3]] for r in visible(coords)]
    for i,j in itertools.combinations(range(4),2):
        k,l=[v for v in range(4) if v not in (i,j)]
        P,Q=cross(L[i],L[j]),cross(L[k],L[l])
        choices=[]
        for ti,(a,b,C,t) in enumerate(configs):
            v=[dot(P,cross(C[(m+1)%3],C[(m+2)%3])) for m in range(3)]
            x=v[0]/v[2]
            for sheet in (-1,1):
                y=sheet*cmath.sqrt(x*(x*x+a*x+b))
                pp=[x*f+y*g+h for f,g,h in zip(*C)]
                qq=[x*b*f-y*b*g+x*x*h for f,g,h in zip(*C)]
                distance=sum(abs(z)**2 for z in cross(qq,Q))/(herm(Q,Q)*herm(qq,qq)).real
                distance+=sum(abs(z)**2 for z in cross(pp,P))/(herm(P,P)*herm(pp,pp)).real
                D,A=([z/r[2] for z in r] for r in (cross(pp,qq),polar(t,pp,pp)))
                slopes=[]
                for h in (i,j):
                    d,e=cross(D,L[h]),cross(A,L[h])
                    pivot=max(range(3),key=lambda n:abs(e[n]))
                    slopes.append(-d[pivot]/e[pivot])
                choices.append((distance,ti,sheet,x,sum(slopes)/2))
        _,ti,sheet,x,p=min(choices,key=lambda c:c[0])
        yield ti,sheet,x,p


def search():
    from scipy.optimize import root
    rng=random.Random(194703)
    configs=list(map(approximate,config_data()))
    informed=list(chart_seeds(configs,"boundary"))+list(chart_seeds(configs,"signed"))
    for ti,config in enumerate(configs):
        found=[]
        starts=[]
        for kind,sh,x,p in informed:
            if kind==ti:
                for width in (0,0.02,0.12,0.5):
                    pert=lambda z:z+width*(abs(z)+0.1)*complex(rng.gauss(0,1),rng.gauss(0,1))
                    xx,pp=pert(x),pert(p)
                    starts.append((sh,[xx.real,xx.imag,pp.real,pp.imag]))
        for k in range(80):
            sheet=(-1,1)[k%2]
            x0=[rng.uniform(-1,1) for _ in range(2)]+[rng.uniform(-2,2) for _ in range(2)]
            starts.append((sheet,x0))
        for sheet,x0 in starts:
            def fun(v):
                try:
                    eq,_,rows=terms(config,complex(*v[:2]),complex(*v[2:]),sheet)
                    scale=max(sum(abs(z)**2 for z in r) for r in rows)
                    return [eq[0]/scale,eq[1]/scale,eq[2]/scale**2,eq[3]/scale**2]
                except (ZeroDivisionError,OverflowError,ValueError):
                    return [1e6]*4
            fit=root(fun,x0,options={'maxfev':130,'xtol':1e-11,'factor':0.5})
            if not fit.success or max(map(abs,fun(fit.x)))>1e-12:
                continue
            x,p=complex(*fit.x[:2]),complex(*fit.x[2:])
            _,(s,u),rows=terms(config,x,p,sheet)
            scale=max(sum(abs(z)**2 for z in r) for r in rows)
            if min(abs(s.real),abs(u.real))<1e-8*scale or max(abs(x),abs(p))>100:
                continue
            if any(sh==sheet and max(abs(x-xx),abs(p-pp))<1e-5 for sh,xx,pp in found):
                continue
            found.append((sheet,x,p))
            print('seed',ti,sheet,*[format(a,'.16g') for a in fit.x],
                  'signs',int(s.real>0),int(u.real>0),flush=True)
        print('search',ti,len(starts),'starts','retained chart centers',len(found),flush=True)


def start_metric(rows):
    """A change of data metric that makes this very quadrilateral physical."""
    M=acb_mat([[acb(z) for z in row] for row in rows])
    star=lambda m:m.transpose().conjugate()
    L=star(M)
    q=[(-1)**i*acb_mat([[L[j,k] for k in range(4) if k!=i] for j in range(3)]).det()
       for i in range(4)]
    q=acb_mat([[z] for z in q])
    d=[sum(abs(v)**2 for v in row) for row in rows]
    s=0.25/sum(1/w for w in d)
    A=acb_mat([[(w if i==j else 0)-s for j in range(4)] for i,w in enumerate(d)])
    v=A*q
    H=A-v*star(v)/(star(q)*v)[0,0]
    left=(L*M).solve(L)
    G=left*H*star(left)
    return [[complex(G[i,j].mid()) for j in range(3)] for i in range(3)]


def metric_search(starts=36, seed=176703):
    from scipy.optimize import root
    rng=random.Random(seed)
    for ti,config in enumerate(map(approximate,config_data())):
        finished=0
        retained=[]
        for k in range(starts):
            sheet=(-1,1)[k%2]
            v=[rng.uniform(-1,1) for _ in range(4)]
            def unpack(v):return complex(*v[:2]),complex(*v[2:])
            _,_,rows=terms(config,*unpack(v),sheet)
            G=start_metric(rows)
            def error(pos,metric):
                try:
                    r,signature,rs=terms(config,*unpack(pos),sheet,metric)
                    s,u=signature
                    scale=max(sum(abs(z)**2 for z in row) for row in rs)
                    # Incorporate relative tests to resist drift towards degenerate quadrilaterals.
                    return [r[0]/max(abs(s),1e-8*scale),r[1]/max(abs(u),1e-8*scale),
                            r[2]/max(abs(u)*scale,1e-8*scale**2),
                            r[3]/max(abs(u)*scale,1e-8*scale**2)]
                except (ZeroDivisionError,ValueError,OverflowError):
                    return [1e8]*4
            if max(map(abs,error(v,G)))>1e-6:
                continue
            t,step=0.,0.1
            for _ in range(45):
                new=min(1.,t+step)
                metric=[[(1-new)*G[i][j]+new*int(i==j) for j in range(3)] for i in range(3)]
                fit=root(error,v,args=(metric,),options={'maxfev':80,'xtol':1e-10,'factor':0.2})
                if max(map(abs,error(fit.x,metric)))<2e-8 and max(abs(a-b)/(1+abs(b)) for a,b in zip(fit.x,v))<0.7:
                    t,v=new,list(fit.x)
                    step=min(0.25,1.4*step)
                    if t==1:
                        finished+=1
                        _,(s,u),_=terms(config,*unpack(v),sheet)
                        if not any(sh==sheet and max(abs(a-b) for a,b in zip(v,old))<1e-5 for sh,old in retained):
                            retained.append((sheet,v))
                            print('metric seed',ti,sheet,*[format(a,'.16g') for a in v],
                                  'signs',int(s.real>0),int(u.real>0),flush=True)
                        break
                else:
                    step/=2
                    if step<0.002:
                        break
        print('metric paths',ti,'starts',starts,'at identity',finished,'retained',len(retained),flush=True)


def independent_plane(rows):
    """Recover both signs from real linear algebra on the skew Gram plane."""
    pairs=list(itertools.combinations(range(4),2))
    h=[[herm(a,b) for b in rows] for a in rows]
    a=[[z.imag for z in row] for row in h]
    p,q=max(pairs,key=lambda ij:float(abs(a[ij[0]][ij[1]]).lower()))
    d=a[p][q]
    assert not d.contains(0)
    x=[a[i][q]/d for i in range(4)]
    y=[a[p][i]/d for i in range(4)]
    assert all((a[i][j]-d*(x[i]*y[j]-y[i]*x[j])).contains(0) for i,j in pairs)
    eq=[[x[i]*x[j],x[i]*y[j]+x[j]*y[i],y[i]*y[j],1] for i,j in pairs]
    rhs=[-h[i][j].real for i,j in pairs]
    ids=max(itertools.combinations(range(6),4),key=lambda ii:
            float(abs(arb_mat([eq[i] for i in ii]).det()).lower()))
    sol=arb_mat([eq[i] for i in ids]).solve(arb_mat([[rhs[i]] for i in ids]))
    v,w,z,s=list(sol)
    assert all((dot(row,list(sol))-b).contains(0) for row,b in zip(eq,rhs))
    assert (v*z-w*w-d*d).contains(0)
    return v,s


def certify(config,sheet,seed):
    def equations(vec):
        x=Jet(acb(vec[0],vec[1]),(1,1j,0,0))
        p=Jet(acb(vec[2],vec[3]),(0,0,1,1j))
        eq,signs,rows=terms(config,x,p,sheet)
        return arb_mat([[v.v.real] for v in eq]),arb_mat([[v.real for v in row.d] for row in eq]),(signs,rows)
    v=arb_mat([[arb(w)] for w in seed])
    for _ in range(5):
        f,j,_=equations(list(v))
        v=(v-j.solve(f)).mid()
    f,j,_=equations(list(v))
    Y=j.inv().mid()
    rad=arb(0,'1e-72')
    b=arb_mat([[rad] for _ in range(4)])
    _,jb,(signs,rows)=equations(list(v+b))
    eye=arb_mat([[int(i==j) for j in range(4)] for i in range(4)])
    defect=eye-Y*jb
    rho=max(sum(abs(defect[i,j]) for j in range(4)).upper() for i in range(4))
    assert rho<1 and all(rad.contains_interior(z) for z in -Y*f+defect*b)
    assert all(abs(z-arb(w))<arb('1e-5') for z,w in zip(v+b,seed))
    if seed[0]=='0.04468630332041457':
        assert all(abs(z-arb(float(w)))<arb(2)**-44 for z,w in zip(list(v+b)[:2],seed[:2]))
    s,u=[v.v.real for v in signs]
    assert (s>0 or s<0) and (u>0 or u<0)
    rows=[[z.v for z in row] for row in rows]
    v,s2=independent_plane(rows)
    assert s2.overlaps(s) and v*u>0
    edges=[[herm(a,b)+s for b in rows] for a in rows]
    sigma=1 if u>0 else -1
    alpha=[abs(u).sqrt()]
    alpha.extend(-sigma*edges[0][j].conjugate()/alpha[0] for j in (1,2,3))
    assert all((edges[i][j]+sigma*alpha[i]*alpha[j].conjugate()).contains(0)
               for i,j in itertools.combinations(range(4),2))
    from codex_boundary_check import B,permanents
    output=permanents([row+[acb(1)] for row in rows])
    pivot=max(range(10),key=lambda i:float(B[i].abs_lower()))
    assert not output[pivot].contains(0)
    assert all((f*B[pivot]-bb*output[pivot]).contains(0) for f,bb in zip(output,B))
    return s,u,rho


def shortlist():
    from scipy.optimize import root
    lines=list(sys.stdin)
    configs=precise_configs()
    models=list(map(approximate,configs))
    attempted=physical=0
    for row in lines:
        if row.startswith('type '):
            print(row.rstrip())
        if not row.startswith(('shortlist ','candidate ')): continue
        fields=row.split()
        ti,sh=map(int,fields[1:3])
        start=list(map(float,fields[3:7]))
        config=models[ti]
        def fun(v):
            try:
                eq,(s,u),rows=terms(config,complex(*v[:2]),complex(*v[2:]),sh)
                scale=max(sum(abs(z)**2 for z in r) for r in rows)
                return [eq[0]/max(abs(s),1e-10*scale),eq[1]/max(abs(u),1e-10*scale),
                        eq[2]/max(abs(u)*scale,1e-10*scale**2),eq[3]/max(abs(u)*scale,1e-10*scale**2)]
            except (ValueError,OverflowError,ZeroDivisionError):
                return [1e8]*4
        fit=root(fun,start,options={'maxfev':400,'xtol':1e-11,'factor':0.1})
        attempted+=1
        if max(map(abs,fun(fit.x)))>1e-8: continue
        pos=[format(z,'.17g') for z in fit.x]
        try:
            s,u,_=certify(configs[ti],sh,pos)
        except (ValueError,ZeroDivisionError,AssertionError):
            continue
        print('certified shortlist',ti,sh,*pos,s.str(9),u.str(9))
        if s>0 and u>0: physical+=1
    print('shortlist attempted',attempted,'certified physical',physical)


def main():
    if '--shortlist' in sys.argv:
        shortlist()
    elif '--native-data' in sys.argv:
        for a,b,c,t in map(approximate,config_data()):
            for z in [a,b,*[w for col in c for w in col],*[w for plane in t for row in plane for w in row]]:
                print(z.real,z.imag)
    elif '--metrics' in sys.argv:
        import argparse
        parser=argparse.ArgumentParser()
        parser.add_argument('--metrics',action='store_true')
        parser.add_argument('--metric-starts',type=int,default=36)
        parser.add_argument('--metric-seed',type=int,default=176703)
        args=parser.parse_args()
        metric_search(args.metric_starts,args.metric_seed)
    elif '--search' in sys.argv:
        search()
    else:
        from pathlib import Path
        report=Path(__file__).with_name('CODEX_ROUND3.md').read_text()
        txt=report.split('<!-- ordinary inverse seeds -->')[1].split('~~~')[1]
        configs=precise_configs()
        for row in txt.strip().splitlines():
            ti,sh,*pos=row.split()
            s,u,rho=certify(configs[int(ti)],int(sh),pos)
            print(ti,sh,'s',s.str(53),'u',u.str(53),'contraction',rho.str(5))


if __name__=='__main__':
    main()
