"""Exact finite-frame replay of the paired binary reserves and the repaired signals."""
from itertools import combinations
from codex_round3_protocol import I,Q,Mat,sample,trace
from codex_round4_marginals import branch
from codex_round6_overlap import LINES,ROWS
from codex_round6_reserve import BASE

def rat(f):
    return Q(f.numerator,f.denominator)

def psd(a):
    # The tested examples have strict slack.
    return all(Mat([[a[i,j] for j in range(k)] for i in range(k)]).det()>0 for k in range(1,7))

def replay(n,target):
    effects=sorted(sample(n),key=trace)
    p=[trace(e)/3 for e in effects]
    rays=[e/(3*w) for e,w in zip(effects,p)]
    reserve=[w**3/4 for w in p]
    for i,j in combinations(range(n),2):
        pi,pj=p[i],p[j]
        P,R=rays[i],rays[j]
        q,s=branch((P,R,R))
        q2,u=branch((R,P,P))
        assert q==q2
        x=trace(P*R)
        pair=rat(BASE)+max(rat(a)-rat(b)*x for a,b in LINES)
        at_i=s[0]+u[1]+u[2]
        assert psd(at_i-pair*I) and psd(2*q*I-at_i-pair*I)
        assert psd(s[1]+s[2]-rat(BASE)*I)
        matched=3*pi*pj*pi
        reserve[i]+=matched*pair
        reserve[j]+=matched*pair+3*pi*pj*(pj-pi)*rat(BASE)
    c=Q(659,1000)
    t=Q(target,100000)
    lam=1-c/t
    cost=Q(0)
    pool=Mat(6,6)
    retained=[]
    deficits=[]
    for idx,(w,e,P) in enumerate(zip(p,effects,rays)):
        weighted_mass=w*(1-w)-idx*w**2/4
        a=Q(132,1000)*w+Q(118,1000)*w*w+3*max(
            rat(A)*weighted_mass-rat(B)*w*(Q(1,3)-w) for A,B in LINES)
        assert reserve[idx]>=w*a
        # Use the actual larger verified reserve in the end-to-end replay.
        b=(1-c)*w-reserve[idx]
        f=min(Q(1),(1-c-lam)*w/b)
        R=c*e+b*I
        repair=3*c*(1-f)*w
        cost+=repair
        retained.append(f*R+repair*P)
        deficits.append((1-c-lam)*w-f*b)
        pool+=(1-f)*R+repair*(I-P)
    left=sum(reserve)-lam-cost
    assert left>=0 and min(deficits)>=0
    pool+=left*I
    assert pool==sum(deficits)*I
    for m,b,w,e in zip(retained,deficits,p,effects):
        assert (m+b*I)/(1-lam)==t*e+(1-t)*w*I
    print('EXACT scalar extraction, budget and labelled marginals',n,t)

if __name__=='__main__':
    for n,t,_ in ROWS:
        replay(n,t)
