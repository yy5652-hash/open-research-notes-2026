"""Quartic phase-independent certificate. All proof comparisons use 224-bit Arb."""
from collections import Counter, defaultdict
from itertools import product
from math import comb, factorial, sqrt
from flint import arb as A, ctx
from round2_verify import moments
from round2_radial import tail, radial_kernel

ctx.prec = 224
ZERO = A(0)
ONE = A(1)
D = 4


def spatial_table():
    # Exact radial power coefficients of each phase character in mean_theta F^2.
    rows = defaultdict(Counter)
    for a in range(5):
        for b in range(a, 5):
            for c in range(5-b+a):
                d = c+b-a
                left, right = sorted((tuple(sorted((b,c))), tuple(sorted((a,d)))))
                coeff = rows[left, right]
                for i in range(a+1):
                    u = (-1)**i * factorial(i)*comb(a,i)*comb(b,i)
                    for j in range(c+1):
                        v = (-1)**j * factorial(j)*comb(c,j)*comb(d,j)
                        coeff[a+b+c+d-2*i-2*j] += (1 if a==b else 2)*u*v
    return rows


def hankel_plane(values, reverse):
    """Positive Hankel dual certificate in Hardy H1, one radial shell."""
    vals=list(reversed(values)) if reverse else values
    floats=[float(x.mid()) for x in vals]
    # Hilbert-Schmidt coefficients start the search. Positive vector gives a
    # rigorous Schur bound regardless of how it was chosen.
    raw=[x/(i+1) for i,x in enumerate(floats)]
    v=[1.]*5
    for _ in range(5):
        y=[sum(raw[i+j]*v[j] for j in range(5-i)) for i in range(5)]
        scale=max(y)
        if scale<=0: return ZERO,[ZERO]*5
        v=[u/scale+1e-12 for u in y]
    weights=[A(x) for x in raw]
    v=[A(x) for x in v]
    bound=max((sum(weights[i+j]*v[j] for j in range(5-i))/v[i]).upper() for i in range(5))
    coeff=[x/bound for x in weights]
    if reverse: coeff.reverse()
    return sum(a*b for a,b in zip(values,coeff)).lower(), coeff


class Radial:
    def __init__(self, nr=160):
        self.rows = spatial_table()
        self.keys = list(self.rows)
        self.exponents = [tuple((a+b).count(i) for i in range(5)) for a,b in self.keys]
        self.diag = [j for j,(a,b) in enumerate(self.keys) if a==b]
        self.shells = []
        for j in range(nr):
            l, h = A(10*j)/nr, A(10*(j+1))/nr
            m = moments(l,h,8)
            vals = [sum(k*m[i] for i,k in self.rows[key].items()) for key in self.keys]
            ranges={(i,k):radial_kernel(i,k,(l+h)/2,(h-l)/2)
                    for k in range(5) for i in range(k+1)}
            means=[sum((-1)**j*factorial(j)*comb(i,j)**2*m[2*i-2*j] for j in range(i+1))
                   for i in range(5)]
            self.shells.append((m[:5],vals,ranges,means))
        self.tail = [sum(factorial(i)**2*tail(i-k,A(50))/(factorial(k)*factorial(i-k)**2)
                         for k in range(i+1)) for i in range(5)]

    def minorant(self, chart, anchor, box):
        # Produces a polynomial in the FOUR free moduli that lower bounds the gap.
        mono = [prod_pow(anchor,e) for e in self.exponents]
        C = ZERO
        L = [ZERO]*5
        T = [ZERO]*len(mono)
        quadratic=[ZERO]*5
        amps=[a.union(b) for a,b in box]
        amps.insert(chart,ONE)
        for m, vals, ranges, means in self.shells:
            mass = m[0]
            # Any positive w works. Midpoint simply chooses a tight one.
            msq = sum(vals[j]*mono[j] for j in self.diag)/mass
            w = max(A('1e-12'), msq.mid()).sqrt().mid()
            diagonal=sum(abs(v)**2*ranges[i,i] for i,v in enumerate(amps))
            swing=2*sum(amps[i].abs_upper()*amps[j].abs_upper()*ranges[i,j].abs_upper()
                        for j in range(5) for i in range(j))
            if diagonal.abs_lower()>swing:
                sign=1 if diagonal>0 else -1
                quadratic=[q+sign*x for q,x in zip(quadratic,means)]
            else:
                C += mass*w/2
                for k,x in enumerate(vals):
                    T[k] += x/(2*w)
            best = ZERO
            for den in ((1,2,3,4,5),(5,4,3,2,1)):
                norm = sum((a*b)**2/v for a,b,v in zip(anchor,m,den)).sqrt()
                if norm.lower()>best:
                    best = norm.lower()
                    plane = [a*b*b/(v*norm.upper()) for a,b,v in zip(anchor,m,den)]
            values=[a*b for a,b in zip(anchor,m)]
            for reverse in (False,True):
                gain, coeff=hankel_plane(values,reverse)
                if gain>best:
                    best=gain
                    plane=[c*b for c,b in zip(coeff,m)]
            for i,(a,b) in enumerate(zip(anchor,m)):
                if (a*b).lower()>best:
                    best=(a*b).lower()
                    plane = [b if k==i else ZERO for k in range(5)]
            if best>0:
                L=[a+b for a,b in zip(L,plane)]
        pq=defaultdict(lambda: ZERO)
        def add(e,value):
            pq[e[:chart]+e[chart+1:]] += value
        add((0,)*5,-C)
        for i in range(5):
            for j in range(5):
                e=tuple((k==i)+(k==j) for k in range(5))
                add(e,L[i].lower()*L[j].lower())
            e=tuple(2*int(k==i) for k in range(5))
            add(e,-self.tail[i]-quadratic[i])
        for k,e in enumerate(self.exponents):
            add(e,-(T[k] if k in self.diag else abs(T[k])))
        return dict(pq)


def prod_pow(x,e):
    result=ONE
    for v,k in zip(x,e):
        if k: result *= v**k
    return result


def box_bound(poly,box):
    # Multilinear interpolation: upper error ≤ sum h_i² sup positive f_ii / 8.
    high=tuple(b for a,b in box)
    low=tuple(a for a,b in box)
    penalty=ZERO
    for i,(a,b) in enumerate(box):
        second=ZERO
        for e,v in poly.items():
            if e[i]<2: continue
            d=e[:i]+(e[i]-2,)+e[i+1:]
            second+=e[i]*(e[i]-1)*v*prod_pow(high if v.upper()>0 else low,d)
        penalty+=max(ZERO,second.upper())*(b-a)**2/8
    return min(sum(v*prod_pow(pt,e) for e,v in poly.items()).lower() for pt in product(*box))-penalty


def certify(rad,chart,width=ONE):
    box=tuple((ZERO,width) for _ in range(4))
    stack=[(box,0,None)]
    count=Counter()
    smallest=None
    while stack:
        box,depth,poly=stack.pop()
        if poly is not None:
            lower=box_bound(poly,box)
        if poly is None or (lower<=0 and depth%4==0):
            anchor=[(lo+hi)/2 for lo,hi in box]
            anchor.insert(chart,ONE)
            poly=rad.minorant(chart,anchor,box)
            lower=box_bound(poly,box)
            count['witnesses']+=1
        if lower>0:
            count['leaves']+=1
            smallest=lower.lower() if smallest is None else min(smallest,lower.lower())
            continue
        if depth>=24:
            raise ArithmeticError(f'unresolved at {box}')
        i=depth%4
        a,b=box[i]
        mid=(a+b)/2
        for span in ((mid,b),(a,mid)):
            stack.append((box[:i]+(span,)+box[i+1:],depth+1,poly))
        count['splits']+=1
    if count['leaves']!=count['splits']+1:raise ArithmeticError('partition')
    print('CERTIFIED chart',chart,'width',width,'counts',dict(count),'min',smallest,flush=True)


if __name__=='__main__':
    from argparse import ArgumentParser
    from fractions import Fraction
    parser=ArgumentParser()
    parser.add_argument('--width',default='1')
    args=parser.parse_args()
    width=Fraction(args.width)
    if width<=0:raise ValueError('width must be positive')
    radial=Radial()
    certify(radial,4,A(width.numerator)/width.denominator)
