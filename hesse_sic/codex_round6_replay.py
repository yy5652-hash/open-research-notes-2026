"""Independent solver-free replay of all flag boxes, using rational interpolation."""
import base64
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
import json
import zlib
from codex_round6_flag_data import DATA

T=F(499,625)
S=3*T/(2+T)
G=(1-T)/(2+T)
PAIRS=list(combinations(range(4),2))
ROOT=((F(1,2),F(37,64)),(F(0),F(1)),(F(-1),F(0)),
      (F(-1),F(1)),(F(-1),F(1)))


def scalar(x,y):
    return sum(a*b for a,b in zip(x,y))


def quad(f,interval):
    a,b=interval
    left,right=f(a),f(b)
    middle=f((a+b)/2)
    return [left,tuple(2*m-(l+r)/2 for l,m,r in zip(left,middle,right)),right]


def patches(box):
    def normalize(values):
        assert all(d>0 for _,_,_,d in values)
        return [(x/d,y/d,z/d) for x,y,z,d in values]
    result=[normalize(quad(lambda k:(2*sign*k,F(0),1-k*k,1+k*k),box[0])) for sign in (1,-1)]
    for idx,sign in ((1,1),(3,-1)):
        def site(x,z):
            return 2*x,sign*(1-x*x-z*z),2*z,1+x*x+z*z
        components=[quad(lambda z:quad(lambda x:site(x,z),box[idx])[j],box[idx+1])
                    for j in range(3)]
        result.append(normalize([v for row in components for v in row]))
    return result


def edge_data(data):
    mass,z=data
    assert len(mass)==6 and len(z)==12 and all(type(x) is int and x>0 for x in mass)
    assert all(len(v)==3 and all(type(a) is int for a in v) for v in z)
    assert all(sum(col)==0 for col in zip(*z))
    means=[[0,0,0] for _ in range(4)]
    weights=[0]*4
    for e,(i,j) in enumerate(PAIRS):
        a,b=z[2*e:2*e+2]
        assert scalar(a,a)<=mass[e]**2 and scalar(b,b)<=mass[e]**2
        total=tuple(u+v for u,v in zip(a,b))
        assert scalar(total,total)<=(2*G*mass[e])**2
        for k,v in ((i,a),(j,b)):
            weights[k]+=mass[e]
            means[k]=[u+w for u,w in zip(means[k],v)]
    return means,weights


def replay():
    records,kernels=json.loads(zlib.decompress(base64.b85decode(DATA)))
    certificates=[edge_data(row) for row in kernels]
    stack=[(ROOT,F(1))]
    counts=Counter()
    volume=F(0)
    for record in records:
        box,mass=stack.pop()
        tag=record if isinstance(record,str) else record[0]
        counts[tag]+=1
        if tag=='split':
            index=max(range(5),key=lambda j:box[j][1]-box[j][0])
            l,h=box[index]
            m=(l+h)/2
            for sub in ((l,m),(m,h)):
                stack.append((box[:index]+(sub,)+box[index+1:],mass/2))
            continue
        volume+=mass
        if tag=='disk':
            def distance(x):
                a,b=x
                return max(0,a,-b)
            assert any(sum(distance(x)**2 for x in box[j:j+2])>1 for j in (1,3))
            continue
        controls=patches(box)
        if tag=='order':
            assert min(n[2] for n in controls[2])>max(n[2] for n in controls[3])
        elif tag=='longest':
            k=box[0][1]
            bound=1-2*(2*k/(1+k*k))**2
            assert any(max(scalar(a,b) for a in controls[i] for b in controls[j])<bound
                       for i,j in PAIRS[1:])
        elif tag=='hemisphere':
            assert all(scalar(record[1],n)>0 for group in controls for n in group)
        else:
            assert tag in ('edge','cached')
            means,weights=certificates[record[1]]
            assert all(scalar(n,means[i])>=S*weights[i]
                       for i,group in enumerate(controls) for n in group)
    assert not stack and volume==1
    a,b=ROOT[0]
    assert (2*a/(1+a*a))**2<F(2,3) and 2*b/(1+b*b)>S
    print('EXACT independent flag replay',T,'nodes',len(records),'witnesses',len(kernels),
          'counts',dict(counts),'domain volume fraction',volume)


if __name__=='__main__':
    replay()
