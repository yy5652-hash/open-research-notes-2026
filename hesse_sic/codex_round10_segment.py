"""Tensor interpolation also in the common light trace; all solver inputs are rational."""
from argparse import ArgumentParser
from fractions import Fraction as F
from itertools import product
from time import monotonic
from codex_round10_interval import I, Jet, UNIT, ZERO, ONE
from codex_round10_profile import fields, row_bound, node_values, target, polygon, Cone

R=F(1481,2000)  # round 8, five arbitrary ranks


def curvature(box,axis):
    jets=[Jet(I.hull(a,b),ONE if j==axis else ZERO) for j,(a,b) in enumerate(box)]
    A,K,B,C,H,G=[[v.e.bound() for v in group] for group in fields(*jets)]
    pmin=box[2][0]
    qmin=3*(1-box[2][1])/2
    return max(F(row_bound(A),UNIT)/pmin,
               F(row_bound([k+b+c for k,b,c in zip(K,B,C)]),UNIT)/pmin,
               F(row_bound([h+g for h,g in zip(H,G)]),UNIT)/qmin)


def parts(ab,n):
    a,b=ab
    return [(a+(b-a)*i/n,a+(b-a)*(i+1)/n) for i in range(n)]


def run(args):
    started=monotonic()
    if args.upgrade:
        assert args.mesh and args.audit and args.t<args.upgrade<args.strong
    cone=None if args.mesh else Cone()
    phases=polygon()
    budget=(1-args.t/args.strong)*R/(3*args.t)-F(1,10**6)
    assert budget>0 and F(1,3)<args.plo<=args.phi<F(1,2)
    seen=set()
    leaves=steps=tests=0
    worst=F(0)
    misses=[]
    def certify(x,y,p):
        nonlocal tests
        if (x,y,p) in seen:
            return
        if cone:
            values=node_values(x,y,p)
            for lp,hp in phases:
                if not cone.certify(target(values,lp,hp,args.strong,p)):
                    raise RuntimeError(f'uncertified x={x} y={y} p={p} phases={lp,hp}')
                tests+=1
        seen.add((x,y,p))
    def visit(box,depth):
        nonlocal steps,leaves,worst
        steps+=1
        widths=[b-a for a,b in box]
        try:
            errors=[]
            for j in range(3):
                curv=max(curvature(subbox,j) for subbox in product(*(parts(ab,args.pieces) for ab in box)))
                errors.append(curv*widths[j]**2/4)
            close=sum(errors)<=budget
        except ArithmeticError:
            close=False
            errors=[2*widths[0],widths[1],8*widths[2]]
        if close:
            if args.audit:
                from codex_round10_sharp import cell_bound
                loss=cell_bound(box,args.pieces)
                worst=max(worst,loss)
                if args.upgrade and loss>(1-args.upgrade/args.strong)*R/(3*args.upgrade):
                    misses.append((box,max(range(3),key=errors.__getitem__)))
            for vertex in product(*box):
                certify(*vertex)
            leaves+=1
            if leaves%200==0:
                print('progress',leaves,len(seen),tests,'sec',int(monotonic()-started),flush=True)
            return
        assert depth<24,box
        j=max(range(3),key=errors.__getitem__)
        for half in parts(box[j],2):
            child=list(box)
            child[j]=half
            visit(child,depth+1)
    visit(((F(0),F(5,12)),(F(0),F(1)),(args.plo,args.phi)),0)
    if args.audit:
        certified=1/(1/args.strong+3*worst/R)
        print('audited visibility, rounded down',int(100000*certified),'/ 100000',
              'upgrade cells',len(misses),flush=True)
    print('complete',steps,leaves,len(seen),tests,'solves',cone.nsolve if cone else 0,
          'p',args.plo,args.phi,'t',args.t,'sec',round(monotonic()-started,1),flush=True)
    if args.upgrade:
        from codex_round10_sharp import cell_bound
        cone=Cone()
        original=len(seen)
        limit=(1-args.upgrade/args.strong)*R/(3*args.upgrade)
        accepted=0
        def improve(box,axis,depth):
            nonlocal accepted
            assert depth<9
            for interval in parts(box[axis],2):
                child=list(box)
                child[axis]=interval
                if cell_bound(child,args.pieces)<=limit:
                    for vertex in product(*child):
                        certify(*vertex)
                    accepted+=1
                else:
                    improve(child,(axis+1)%3,depth+1)
        for box,axis in misses:
            improve(box,axis,0)
        print('upgrade complete',args.upgrade,'extra nodes',len(seen)-original,
              'extra controls',tests,'replacing leaves',len(misses),'by',accepted,
              'sec',round(monotonic()-started,1),flush=True)


if __name__=='__main__':
    ap=ArgumentParser()
    for key,val in [('plo','11/25'),('phi','23/50'),('strong','33/40'),('t','159/200')]:
        ap.add_argument('--'+key,type=F,default=F(val))
    ap.add_argument('--mesh',action='store_true')
    ap.add_argument('--pieces',type=int,default=2)
    ap.add_argument('--audit',action='store_true')
    ap.add_argument('--upgrade',type=F)
    run(ap.parse_args())
