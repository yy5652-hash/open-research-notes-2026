"""Independent polar-sector verifier. Run with the research Python and -B."""
import argparse
import array
import ctypes as ct
import math
import os
import subprocess
import tempfile
from functools import lru_cache
from itertools import product
from collections import Counter
from pathlib import Path
from flint import arb as A, acb as C, ctx

ctx.prec = 224
ROOT = Path(__file__).resolve().parent
DP = ct.POINTER(ct.c_double)
ZERO = A(0)


def dll(folder):
    lib = Path(folder) / "round2.dylib"
    subprocess.run(["clang++", "-std=c++17", "-O3", "-frounding-math",
                    "-ffp-contract=off", "-fno-fast-math", "-ffp-model=strict",
                    "-dynamiclib", str(ROOT / "round2_polar.cpp"), "-o", str(lib)],
                   check=True, env={**os.environ, "TMPDIR": str(folder),
                                   "CLANG_MODULE_CACHE_PATH": str(Path(folder)/"modules")})
    obj = ct.CDLL(str(lib))
    obj.neg_cells.argtypes = [ct.c_int, ct.c_int, DP, DP, DP, DP, ct.c_int, DP]
    obj.neg_cells.restype = ct.c_double
    obj.plane_cells.argtypes = [ct.c_int, ct.c_int, DP, DP, DP]
    if obj.rounding_test() != 1:
        raise ArithmeticError("floating point environment failed its directed-rounding test")
    return obj


def endpoints(x):
    if not x.is_finite():
        raise ArithmeticError("nonfinite precomputed ball")
    lo, hi = float(x.lower()), float(x.upper())
    if A(lo) > x.lower():
        lo = math.nextafter(lo, -math.inf)
    if A(hi) < x.upper():
        hi = math.nextafter(hi, math.inf)
    if not (A(lo) <= x.lower() and A(hi) >= x.upper()):
        raise ArithmeticError("unsafe conversion")
    return lo, hi


def exact_float(x):
    y = float(x)
    if not x == A(y):
        raise ArithmeticError("coefficient is not an exact dyadic binary64")
    return y


def ptr(a):
    return ct.cast(a.buffer_info()[0], DP)


def moments(lo, hi, degree):
    ell, u = (-(lo**2)/2).exp(), (-(hi**2)/2).exp()
    # I_j = integral r^(j+1) exp(-r^2/2) dr, I_-1 from erf.
    root = A(2).sqrt()
    s = [(A.pi()/2).sqrt()*((hi/root).erf()-(lo/root).erf()), ell-u]
    for k in range(1, 2*degree+1):
        s.append(lo**k*ell-hi**k*u+k*s[-2])
    return s[1:]


def harmonics(theta, half, degree):
    return [(A(1),ZERO,A(1),ZERO)]+[
        ((k*theta).cos()*(k*half).sin()/(k*half),
         (k*theta).sin()*(k*half).sin()/(k*half),
         (k*theta+k*half.union(-half)).cos(), (k*theta+k*half.union(-half)).sin())
        for k in range(1,degree+1)]


def pairs(d):
    return [(i,j) for j in range(d+1) for i in range(j+1)]


class Grid:
    def __init__(self, native, d, nr, na):
        if d not in (2,3): raise ValueError("supported polynomial degrees are 2 and 3")
        self.native, self.d, self.cells = native,d,nr*na
        self.basis,self.w,self.form,self.disk = (array.array('d') for _ in range(4))
        half=A.pi()/na
        angle=[harmonics((2*k+1)*half,half,d) for k in range(na)]
        centers=[C(0,(2*k+1)*half).exp() for k in range(na)]
        for row in range(nr):
            lo,hi=A(8*row)/nr,A(8*(row+1))/nr
            r=lo.union(hi)
            m=moments(lo,hi,d)
            mass=m[0]/na
            radial=[]
            for i,j in pairs(d):
                h=[(-1)**k*math.factorial(k)*math.comb(i,k)*math.comb(j,k)
                   for k in range(i+1)]
                mean=sum(h[k]*m[i+j-2*k] for k in range(i+1))/m[0]
                # Horner in r^2, in descending powers.
                pol=A(h[0])
                for t in h[1:]:
                    pol=pol*r**2+t
                mid=(lo+hi)/2
                step=(hi-lo)/2
                powers=[(i+j-2*k,v) for k,v in enumerate(h)]
                taylor=[sum(v*math.comb(n,l)*mid**(n-l) for n,v in powers if n>=l)
                        for l in range(i+j+1)]
                err=sum(abs(x)*step**l for l,x in enumerate(taylor) if l)
                tight=A(taylor[0])+A(0,err)
                rng=pol*r**(j-i)
                radial.append((i,j,mean,rng if d==2 else tight.intersection(rng)))
            for trig,unit in zip(angle,centers):
                z=(lo+hi)/2*unit
                x,y=float(z.real),float(z.imag)
                delta=(hi-lo)/2+hi*half+abs(z-C(x,y))
                self.disk.extend((x,y,endpoints(delta)[1]))
                self.w.append(endpoints(mass)[1])
                for j in range(d+1):
                    for v in trig[j][:2]:
                        self.basis.extend(endpoints(m[j]/na*v))
                for i,j,mean,ran in radial:
                    k=j-i
                    for v in range(1+(k>0)):
                        self.form.extend(endpoints(ran*trig[k][2+v]))
                        self.form.extend(endpoints(mean*trig[k][v]))
        self.neg=lru_cache(maxsize=65536)(self._neg)

    def support(self,p):
        n=2*(self.d+1)
        q=(ct.c_double*n)(*p)
        out=(ct.c_double*(2*n))()
        if self.native.plane_cells(self.cells,self.d,ptr(self.basis),q,out)!=1:
            raise ArithmeticError("invalid witness")
        return [A(out[2*k]).union(A(out[2*k+1])) for k in range(n)]

    def _neg(self,p):
        c=[C(p[i],p[i+1]) for i in range(0,len(p),2)]
        co=[]
        for i,j in pairs(self.d):
            z=c[i].conjugate()*c[j]
            if i==j:
                co.append(exact_float(z.real))
            else:
                co.extend([exact_float(2*z.real),exact_float(-2*z.imag)])
        u=self.native.neg_cells(self.cells,len(co),ptr(self.form),ptr(self.w),
                                (ct.c_double*len(co))(*co),(ct.c_double*len(p))(*p),self.d,ptr(self.disk))
        if not math.isfinite(u) or u<0:
            raise ArithmeticError("invalid integral")
        # Angular integral of all negative derivative terms on r>8.
        return A(u)+odd_tail(c,A(32))


def pois(y,j):
    return sum(y**k/math.factorial(k) for k in range(j+1))


def odd_tail(c,y):
    total=ZERO
    for j in range(1,len(c),2):
        for k in range(j,len(c)):
            n=k-j
            total+=abs(c[k])**2*(math.factorial(k)//math.factorial(n))**2*(
                2**n*math.factorial(n))*pois(y,n)/math.factorial(j)
    return total*(-y).exp()


def norm(p):
    return sum(math.factorial(i//2)*A(x)**2 for i,x in enumerate(p))


def sq(x):
    return (x.abs_lower()**2).union(x.abs_upper()**2)


def analytic2(box):
    b,u,v=[A(x).union(A(y)) for x,y in box]
    c=C(u,v)
    if b.upper()<=A(3)/32 and abs(c).upper()<=(A(3)/32)**2/2:
        return 'local'
    if b.lower()>1 or abs(c).lower()>A(1)/2:
        return None
    t=sq(b)
    disc=C(t-4*u,-4*v)
    D=abs(disc)
    # The larger modulus of the reciprocal roots is independent of the
    # sign of the square root, including boxes touching the discriminant.
    re=((D+disc.real).upper()/2).nonnegative_part().sqrt()
    inv=((t.upper()+D.upper()+2*b.upper()*re)/4).sqrt()
    if not inv>0: return None
    H=1/inv.upper()
    width=A(2)
    if abs(c).upper()>0:
        J=D.lower().nonnegative_part().sqrt()/abs(c).upper()
        if J>4: width=1+1/(J-3)
    if not H>width: return None
    y=H**2/2
    e=sq(u-t/4)+sq(v)
    ks=[t.upper()/2,2*e.upper(),3*t.upper()*e.upper()]
    gain=2*(sq(u-t/2)+sq(v))+8*t*e
    loss=2*(1+sum(ks))*(-y).exp()*sum(s*pois(y,j+1) for j,s in enumerate(ks))
    y_w=(H-width)**2/2
    # (P')^2 = 4cP + disc; complete the square in |P|.
    cap=(D.upper()+2*abs(c).upper()**2)*(-y_w).exp()
    if gain>loss+2*cap: return 'roots'
    return None


def modulus_floor(z):
    # Separate Cartesian endpoint distances; a complex magnitude ball can
    # include zero even when an entire side of the rectangle excludes it.
    return (z.real.abs_lower()**2+z.imag.abs_lower()**2).sqrt().lower()


def analytic3(box,grids):
    p=[C(1),C(A(box[0][0]).union(A(box[0][1])))]
    for j in (1,3):
        p.append(C(*[A(x).union(A(y)) for x,y in box[j:j+2]]))
    mag=[abs(z).upper() for z in p]
    if all(mag[k]<=(A(1)/16)**k for k in range(1,4)):
        return "cubic local"
    if mag[1]>1 or mag[2]>A(1)/2 or mag[3]>A(1)/4: return None
    # Schur recursion applied to R^3 times the monic reciprocal f(w/R).
    def stable(R):
        v=[z*R**i for i,z in enumerate(p)]
        while len(v)>1:
            if not abs(v[-1])<abs(v[0]): return False
            v=[v[0].conjugate()*a-v[-1]*b.conjugate() for a,b in zip(v[:-1],v[:0:-1])]
        return True
    lo,hi=0.,32.
    for _ in range(10):
        mid=(lo+hi)/2
        if stable(A(mid)): lo=mid
        else: hi=mid
    H=A(lo)
    if H>A(25)/8:
        lossW=2*odd_tail([C(v) for v in mag],(H-A(25)/8)**2/2)
    else: lossW=None
    norm_max=sum(math.factorial(k)*v**2 for k,v in enumerate(mag)).upper()
    a,b,c,d=p
    wr=[2*c-b*b,6*d-2*b*c,-2*c*c,-4*c*d,-3*d*d]
    hw=max((modulus_floor(v)*(1+A(k)/2).gamma()).lower()
           for k,v in enumerate(wr))
    t=min(A(1),(hw/(2*norm_max)).lower())
    gain=(t*hw-t**2*norm_max).lower()
    if lossW is not None and gain>lossW: return "cubic curvature"
    # Positive weighted Cauchy remainders in the coefficients of (sqrt P)^2.
    h=[C(1)]
    y=H**2/2
    sos=ZERO
    series=ZERO
    tail=ZERO
    for k in range(1,6):
        pk=p[k] if k<4 else 0
        h.append((pk-sum(h[j]*h[k-j] for j in range(1,k)))/2)
        term=2**k*math.factorial(k)*abs(h[k]).upper()**2
        series+=term
        # Circular means are nondecreasing: outside H keep their bound at H.
        tail+=term*pois(y,k-1)
        for i in range(k+1):
            r=h[i]*h[k-i]-pk*math.comb(k,i)/(2**k)
            sos+=2**k*math.factorial(i)*math.factorial(k-i)*modulus_floor(r)**2
        if k>=3:
            beyond=sum(2**(i+j)*math.factorial(i)*math.factorial(j)*
                       modulus_floor(h[i])**2*modulus_floor(h[j])**2
                       for i in range(k+1) for j in range(k+1) if i+j>k)
            gain=max(gain,(sos+beyond-2*(1+series)*(-y).exp()*tail).lower())
    if lossW is not None and gain>lossW: return "cubic series"
    if gain>0 and max(hi-lo for lo,hi in box)<=1/4:
        for grid in grids:
            if hasattr(grid,'bernstein') and gain>2*grid.bernstein.box_upper(p):
                return "cubic uniform Bernstein"
    return None


def coefficients(d,chart,point):
    # The fixed coefficient is 1; choose another coefficient real by rotation.
    real=1 if chart==0 else 0
    p=[0.]*(2*(d+1))
    p[2*chart]=1.
    p[2*real]=point[0]
    rest=[i for i in range(d+1) if i not in (real,chart)]
    for k,i in enumerate(rest):
        p[2*i:2*i+2]=point[2*k+1:2*k+3]
    return tuple(p)


def solve(grids,d,chart,domain,limit,depthlimit):
    # Tensor interpolation cancels cross-coordinate variances exactly.
    real=1 if chart==0 else 0
    levels=[real]+[i for i in range(d+1) if i not in (real,chart) for _ in range(2)]
    costs=[]
    for k in levels:
        p=tuple(float(j==2*k) for j in range(2*(d+1)))
        costs.append(math.factorial(k)+2*grids[0].neg(p))
    todo=[(domain,0)]
    count=Counter()
    visited=0
    worst=None
    vol=0.
    while todo:
        box,depth=todo.pop()
        visited+=1
        if visited>limit: raise RuntimeError(f"box budget; chart {chart} pending {len(todo)+1}")
        if d==3 and any(sum(min(A(x)**2,A(y)**2) if x*y>0 else ZERO
                              for x,y in box[j:j+2])>1 for j in (1,3)):
            count['outside dominance']+=1
            vol+=2.**(-depth)
            continue
        if chart==0:
            tag=analytic2(box) if d==2 else analytic3(box,grids)
            if tag:
                count[tag]+=1
                vol+=2.**(-depth)
                continue
        mid=tuple((x+y)/2 for x,y in box)
        half=tuple((y-x)/2 for x,y in box)
        center=coefficients(d,chart,mid)
        penalty=sum(k*A(h)**2 for k,h in zip(costs,half))
        vertices=list(dict.fromkeys(coefficients(d,chart,v) for v in product(*box)))
        accepted=False
        for lev,grid in enumerate(grids):
            if lev>0 and max(half)>[0,1/8,1/24,1/80][lev]: break
            plane=(grid.carrier.support(center) if hasattr(grid,"carrier") else grid.support(center))
            def ell(p):
                return sum(a*b for a,b in zip(plane,p) if b)
            scale=ell(center).mid()
            if not scale>0: continue
            gaps=[]
            if chart==0 and hasattr(grid,"bernstein") and max(half)<=1/8:
                budgets=[2*scale*ell(p)-scale**2-norm(p) for p in vertices]
                budget=min(b.lower() for b in budgets)
                if budget>0:
                    v=[C(1),C(A(box[0][0]).union(A(box[0][1])))]
                    for i in (1,3):
                        v.append(C(*[A(lo).union(A(hi)) for lo,hi in box[i:i+2]]))
                    margin=budget-2*grid.bernstein.box_upper(v)
                    if margin>0:
                        count[f'uniform{lev}']+=1
                        worst=margin.lower() if worst is None else min(worst,margin.lower())
                        accepted=True
                        vol+=2.**(-depth)
                        break
            for p in vertices:
                budget=2*scale*ell(p)-scale**2-norm(p)-penalty
                if not budget>0: break
                gap=budget-2*grid.neg(p)
                if not gap>0: break
                gaps.append(gap.lower())
            else:
                count[f'polar{lev}']+=1
                lowest=min(gaps)
                worst=lowest if worst is None else min(worst,lowest)
                vol+=2.**(-depth)
                accepted=True
                break
        if accepted: continue
        if depth==depthlimit: raise RuntimeError(f"uncovered chart {chart} {box}")
        j=max(range(len(half)),key=lambda k:float(costs[k])*half[k]**2)
        a,b=box[j]
        for span in ((mid[j],b),(a,mid[j])):
            todo.append((box[:j]+(span,)+box[j+1:],depth+1))
        if visited%5000==0: print("visited",chart,visited,"fraction",vol,"pending",len(todo),flush=True)
    if 2*sum(count.values())!=visited+1: raise ArithmeticError("incomplete binary partition")
    print("PASS",d,chart,visited,dict(count),"min polar margin",worst,flush=True)
    return visited


def fock_negative(k):
    # Independent radial oracle: roots bracketed in u=|Z|^2/2.
    brackets=[[],[(0,1)],[(0,1),(1,2)],[(0,1),(1,2),(2,4)]][k]
    co=[(-1)**(j+k)*math.factorial(k)*math.comb(k,j)*2**j//math.factorial(j)
        for j in range(k+1)]
    def value(x): return sum(a*x**i for i,a in enumerate(co))
    roots=[A(0)]
    for low,high in brackets:
        l,h=A(low),A(high)
        if not value(l)*value(h)<0: raise ArithmeticError("invalid Fock root bracket")
        for _ in range(180):
            m=(l+h)/2
            v=value(m)
            if v==0: l=h=m; break
            sign=value(l)*v
            if sign<0: h=m
            elif sign>0: l=m
            else: raise ArithmeticError("indeterminate radial root sign")
        roots.append(l.union(h))
    def upper(x):
        return (-x).exp()*sum(a*math.factorial(j)*pois(x,j) for j,a in enumerate(co))
    return sum((upper(r)-upper(l) for l,r in zip(roots,roots[1:])
                if value((l+r)/2)<0),ZERO)


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('mode',choices=['qutrit','cubic','chart4','check'])
    ap.add_argument('--chart',type=int)
    ap.add_argument('--kernel',choices=['polar','bernstein'],default='polar')
    args=ap.parse_args()
    if args.mode=='qutrit' and args.chart is not None and args.chart not in range(3):
        ap.error('qutrit chart must be 0, 1 or 2')
    if args.mode=='chart4' and args.chart not in range(4):
        ap.error('chart4 requires --chart 0, 1, 2 or 3')
    d=2 if args.mode=='qutrit' else 3
    if not 768*(-A(200)/9).exp() < (A(3)/32)**4:
        raise ArithmeticError("qutrit curvature endpoint")
    with tempfile.TemporaryDirectory(dir=ROOT,prefix=".polar-") as work:
        code=dll(work)
        specs=[(24,48),(48,96),(96,192)] if d==2 else [(24,48),(48,96),(96,192)]
        grids=[Grid(code,d,*s) for s in specs]
        if args.mode=="chart4" and args.kernel=="bernstein":
            from round2_bernstein import Bernstein
            for level,(g,(nr,na)) in enumerate(zip(grids,[(7,12),(12,20),(18,32)])):
                bb=Bernstein(code,d,nr,na)
                if args.chart==0:
                    from round2_carrier import CarrierGrid
                    g.carrier=CarrierGrid(code,2**(level+1),d)
                g.bernstein=bb
                g.neg=bb.neg
        print("grids ready",specs,flush=True)
        if args.mode=='check':
            for k in range(4):
                p=tuple(float(i==2*k) for i in range(8))
                g=grids[-1]
                plane=g.support(p)
                exact=A(2)**(A(k)/2)*(1+A(k)/2).gamma()
                if not (plane[2*k].upper()<exact or plane[2*k].contains(exact)):
                    raise ArithmeticError("invalid Fock lower bound")
                ref=fock_negative(k)
                if not g.neg(p)>=ref.upper(): raise ArithmeticError("invalid Fock K upper")
                if not plane[2*k].lower()>exact*99/100: raise ArithmeticError("weak Fock support")
                print(k,"G lower",plane[2*k],"K upper",g.neg(p),"K oracle",ref,flush=True)
            return
        if d==2:
            for chart in range(3):
                if args.chart is not None and args.chart!=chart: continue
                domain=((0.,1.),(0. if chart==2 else -1.,1.),(0.,1.))
                solve(grids,d,chart,domain,300000,55)
        elif args.mode=='chart4':
            chart=args.chart
            box=((0.,1.), ((0.,1.) if chart>=2 else (-1.,1.)), (0.,1.),(-1.,1.),(-1.,1.))
            solve(grids,3,chart,box,1600000,90)
        else:
            cubic(grids)
        if args.mode=='qutrit' and args.chart is None:
            print("CERTIFIED all qutrit charts",flush=True)
        elif args.mode=='cubic':
            print("CERTIFIED specified cubic-leading subbox",flush=True)
        else:
            print("CERTIFIED polynomial degree",d,"chart",args.chart,flush=True)


def cubic(grids):
    # In chart 3 the leading coefficient is one and the constant can be
    # made real and nonnegative. Do not quotient any residual phases.
    span=1/4
    box=((0.,span),)+((-span,span),)*4
    solve(grids,3,3,box,250000,35)


if __name__=='__main__':
    main()
