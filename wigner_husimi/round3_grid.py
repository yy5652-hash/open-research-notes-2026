"""Positive trigonometric reconstruction and radial Bernstein bounds for five levels."""
import argparse
from array import array
import ctypes as ct
from math import comb,factorial
import os
from pathlib import Path
import subprocess
import tempfile
from fractions import Fraction as Q
from math import floor,ceil
from collections import Counter
from flint import arb as A, acb as C, ctx
from round2_verify import moments, odd_tail, ptr, DP, endpoints, pairs
from round2_bernstein import coefficients, weights
from round2_carrier import line_moments
ctx.prec=224
ROOT=Path(__file__).resolve().parent
D=4


def pack(rows):
    data=array('d')
    err=A(0)
    mag=A(0)
    for row in rows:
        for x in row:
            val=float(x.mid())
            data.append(val)
            err+=abs(x-A(val)).upper()
            mag+=abs(x).upper()
    # Absolute error for either real dot/reduction, allowing factors up to 4,
    # a factor 2 for complex coordinates, and nested sums of all rows.
    bound=16*(err+(len(rows)+100)*A(2)**-52*mag)+A('1e-15')
    if not bound<A('0.000001'):
        raise ArithmeticError(('table precision',bound))
    return data


def grid(nr,na,density,boxed=False):
    # Wigner table, coefficient-major for vectorized reductions.
    m=na-D-1
    v=[(A.pi()*(i+1)/(m+2)).sin() for i in range(m+1)]
    a=[sum(v[j]*v[j+k] for j in range(m+1-k))/sum(t*t for t in v) for k in range(5)]
    phase=[[C(0,2*A.pi()*j*k/na).exp()/a[k] for j in range(na)] for k in range(5)]
    rows=[]
    for s in range(nr):
        l,h=A(10*s)/nr,A(10*(s+1))/nr
        w=weights(8,l,h,moments(l,h,D))
        rb={}
        for i,j in pairs(D):
            pol=[(i+j-2*k,(-1)**k*factorial(k)*comb(i,k)*comb(j,k)) for k in range(i+1)]
            rb[i,j]=coefficients(8,l,h-l,pol)
        for t in range(9):
            for u in range(na):
                row=[]
                for i,j in pairs(D):
                    z=rb[i,j][t]*w[t]*phase[j-i][u]/na
                    row.append(z.real)
                    if j>i:row.append(z.imag)
                rows.append(row)
    wdata=pack(rows)
    wdata=array('d',(wdata[j*25+k] for k in range(25) for j in range(len(rows))))
    # Polar complex moments after removing a fixed angular carrier on each shell.
    # Carrier is arbitrary and integral, with sinc(0)=1; maximizing at center is optional.
    basis=[]
    half=A.pi()/density
    for s in range(nr*2):
        l,h=A(10*s)/(2*nr),A(10*(s+1))/(2*nr)
        moments_s=moments(l,h,D)
        lead=min(4,max(0,int(float((h+l)/2)*1.25)))
        for u in range(density):
            theta=(2*u+1)*half
            row=[]
            for k in range(5):
                ell=k-lead
                sinc=(ell*half).sin()/(ell*half) if ell else 1
                z=moments_s[k]*sinc*C(0,ell*theta).exp()/density
                row.extend([z.real,z.imag])
            basis.append(row)
    bounds=array('d')
    if boxed:
        for k in range(25):
            sides=[endpoints(row[k]) for row in rows]
            for i in range(2): bounds.extend(x[i] for x in sides)
    return len(rows),wdata,len(basis),pack(basis),bounds


def cartesian(density,tick):
    f=A(tick)/64
    edges=[(A(j)/density,A(j+1)/density) for j in range(-8*density,8*density)]
    xx=[line_moments(l,h,A(0),4) for l,h in edges]
    yy=[[C(0,1)**k*v for k,v in enumerate(line_moments(l,h,f,4))] for l,h in edges]
    basis=[]
    for x in xx:
        for y in yy:
            row=[]
            for k in range(5):
                z=sum(comb(k,j)*x[k-j]*y[j] for j in range(k+1))
                row.extend([z.real,z.imag])
            basis.append(row)
    return len(basis),pack(basis)


def build(folder):
    lib=Path(folder)/'grid.dylib'
    subprocess.run(['clang++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math',
                    '-dynamiclib',str(ROOT/'round3_grid.cpp'),'-o',str(lib)],check=True,
                    env={**os.environ,'TMPDIR':folder,'CLANG_MODULE_CACHE_PATH':folder+'/modules'})
    obj=ct.CDLL(str(lib))
    obj.register_grid.argtypes=[ct.c_int,DP,ct.c_int,DP]
    obj.solve_chart.argtypes=[ct.c_int,ct.c_double,ct.c_longlong,ct.c_int]
    return obj


def curve(obj,negative):
    from round3_vacuum import analytic
    obj.curve_box.argtypes=[ct.POINTER(ct.c_int),ct.POINTER(ct.c_int)]
    obj.curve_box.restype=ct.c_double
    def coeff(b,j):
        return [b**(i-j)*factorial(j)/factorial(i) for i in range(5)]
    counts=Counter()
    scale=2**24
    for chart,(start,end) in enumerate([(Q(1,32),Q(1)),(Q(1),Q(2)),(Q(2),Q(3)),(Q(3),Q(4))]):
        todo=[(start,end,0)]
        while todo:
            a,b,depth=todo.pop()
            box=[]
            for l,h in zip(coeff(a,chart),coeff(b,chart)):
                box.extend([(floor(min(l,h)*scale),ceil(max(l,h)*scale)),(0,0)])
            coords=[(l/scale,h/scale) for l,h in box]
            integer=ct.c_int*10
            v=obj.curve_box(integer(*(l for l,h in box)),integer(*(h for l,h in box)))
            tag=analytic(coords,negative) if v<=0 and chart==0 else 0
            if v>0 or tag:
                counts['grid' if v>0 else 'analytic'+str(tag)]+=1
            elif depth<28:
                mid=(a+b)/2
                todo.extend([(a,mid,depth+1),(mid,b,depth+1)])
            else:raise ArithmeticError(('curve unresolved',a,b))
    print('PASS E4 curve bridge [1/32,4]',dict(counts),flush=True)


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('chart',type=int,choices=range(5))
    ap.add_argument('--width',type=float,default=1.)
    ap.add_argument('--limit',type=int,default=3000000)
    ap.add_argument('--part',type=int,choices=(0,1,2,3,4,5,6),default=0)
    ap.add_argument('--curve',action='store_true')
    ap.add_argument('--slices',type=int,choices=(1,4,8,16,32),default=None)
    ap.add_argument('--only-slice',type=int)
    args=ap.parse_args()
    if (args.chart==1 and args.part not in (0,2,3,4)) or (args.chart>=2 and args.part):
        ap.error('the selected chart does not have this part')
    if args.slices is None:
        args.slices=16 if (args.chart,args.part) in ((0,1),(1,4)) else 1
    if args.width not in (1.,.5,.25,.125,.0625):raise ValueError('dyadic width')
    if not 2*odd_tail([C(2)]*5,A(50))<A('1e-10'):raise ArithmeticError('exterior')
    with tempfile.TemporaryDirectory(dir=ROOT,prefix='.round3-') as folder:
        obj=build(folder)
        grids=[]
        negative=[]
        if args.chart==0:
            from round3_vacuum import analytic,local_constants
            from round2_verify import dll
            local_constants()
            native=dll(folder)
            native.bern_box.argtypes=[ct.c_int,ct.c_int,DP,DP,DP]
            native.bern_box.restype=ct.c_double
            def negative_function(n,table):
                def upper(p):
                    coeff=[]
                    for i,j in pairs(4):
                        z=p[i].conjugate()*p[j]
                        coeff.extend([2*z.real,-2*z.imag] if i!=j else [abs(p[i])**2])
                    ends=[endpoints(x) for x in coeff]
                    ty=ct.c_double*len(coeff)
                    value=native.bern_box(n,len(coeff),ptr(table),
                        ty(*(x[0] for x in ends)),ty(*(x[1] for x in ends)))
                    if not 0<=value<1e20:raise ArithmeticError('box K')
                    return A(value)+odd_tail(p,A(50))
                return upper
            cbtype=ct.CFUNCTYPE(ct.c_int,ct.POINTER(ct.c_int),ct.POINTER(ct.c_int))
            @cbtype
            def callback(l,h):
                try:return analytic([(l[j]/2**24,h[j]/2**24) for j in range(10)],negative)
                except Exception as exc:
                    print('analytic failure',repr(exc),flush=True)
                    return -1
            obj.register_vacuum.argtypes=[cbtype]
            obj.register_vacuum(callback)
            obj.register_plane.argtypes=[ct.c_int,DP]
        for level,spec in enumerate([(7,20,24),(12,32,48),(20,48,64)]):
            n,w,b,h,bounds=grid(*spec,boxed=args.chart==0)
            grids.append((w,h))
            obj.register_grid(n,ptr(w),b,ptr(h))
            if args.chart==0:
                negative.append(negative_function(n,bounds))
                for tick in range(0,65,4):
                    count,carrier=cartesian(2**level,tick)
                    grids.append(carrier)
                    obj.register_plane(count,ptr(carrier))
        if args.curve:
            if args.chart!=0: raise ValueError("curve uses the vacuum tables")
            curve(obj,negative)
            return
        if args.chart==0 and args.part==1 and args.width==1 and args.only_slice is None:
            # A short independent theorem, sharing exactly the same spatial tables.
            if obj.solve_chart(0,1.,200000,2)!=1:raise ArithmeticError('even subspace incomplete')
            print('PASS complete parity-invariant five-level sector via even chart and Round 2',flush=True)
        if args.only_slice is not None and not 0<=args.only_slice<args.slices:
            raise ValueError('slice index')
        indices=range(args.slices-1,-1,-1) if args.only_slice is None else [args.only_slice]
        for index in indices:
            if args.slices>1:
                axis=8 if (args.chart==1 and args.part==4) or (args.chart==0 and args.part==4) else 2
                if args.chart==1 and args.part in (2,3):axis=2*args.part
                if args.chart==0 and args.part==5:axis=4
                obj.set_slab(axis,index,args.slices)
            result=obj.solve_chart(args.chart,args.width,args.limit,args.part)
            if result!=1:raise ArithmeticError(('chart incomplete',args.chart,args.part,index))
            if args.slices>1:print('CERTIFIED slab',args.chart,args.part,index,args.slices,flush=True)
if __name__=='__main__': main()
