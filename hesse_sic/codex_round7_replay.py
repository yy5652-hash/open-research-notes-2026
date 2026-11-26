"""Separate rational matrix replay of signed exchange and radius-limited profile certificates."""
from itertools import combinations,combinations_with_replacement
from codex_round3_protocol import Q,I,Mat,sample,trace
from codex_round4_marginals import branch
from codex_round7_exchange import C,BASE,Q0,B0,C1,LINES,ROWS
from codex_round7_weights import PAR,c,b,qe,q0,qs

def rat(x):
    return Q(int(x.numerator),int(x.denominator))

def positive(a):
    return all(Mat([[a[i,j] for j in range(k)] for i in range(k)]).det()>0 for k in range(1,7))

def pool(n,j,v):
    p0,q0,b0,c1=map(rat,(BASE,Q0,B0,C1))
    frame=sorted(sample(n),key=trace)
    p=[trace(e)/3 for e in frame]; rays=[e/(3*w) for w,e in zip(p,frame)]
    out=[Mat(6,6) for _ in frame]
    reserve=[w**3/4 for w in p]
    z=Q(j,1000)
    for i,k,h in combinations(range(n),3):
        _,slots=branch(tuple(rays[l] for l in (i,k,h)))
        for l,m in zip((i,k,h),slots):out[l]+=6*p[i]*p[k]*p[h]*m
    for i in range(n):
        mass,_=branch((rays[i],)*3)
        out[i]+=p[i]**3*(mass-Q(1,4))*I
    for i,k in combinations(range(n),2):
        wi,wk=p[i],p[k]; P,R=rays[i],rays[k]
        q,first=branch((P,R,R))
        _,second=branch((R,P,P))
        x=trace(P*R)
        for l,own,single,other,F1,F2,U,V in (
                (i,wi,wk,wi,first[0],second[0],P,R),
                (k,wk,wi,wk,second[0],first[0],R,P)):
            m=min(wi,wk)
            s=max(own*p0+m*(rat(A)-rat(B)*x)
                  +z*(q0-p0-rat(A)+(c1-q0+rat(B))*x)
                  -max(Q(0),z-m)*(q0+b0-p0-rat(A)) for A,B in LINES)
            rem=single*F1+other*(q*I-F2)-z*b0*(U-V)-s*I
            assert positive(rem)
            out[l]+=3*wi*wk*rem
            reserve[l]+=3*wi*wk*s
    cc=rat(C)-z*b0
    t=Q(v,100000); lam=1-cc/t
    pool=Mat(6,6); cost=Q(0); kept=[]; deficits=[]
    for e,w,a,m in zip(frame,p,reserve,out):
        scalar=(1-cc)*w-a
        assert m==cc*e+scalar*I and scalar>0
        f=min(Q(1),(1-cc-lam)*w/scalar)
        risk=3*cc*w*(1-f)
        cost+=risk
        kept.append(f*m+cc*(1-f)*e)
        pool+=(1-f)*m+risk*I-cc*(1-f)*e
        deficits.append((1-cc-lam)*w-f*scalar)
    rest=sum(reserve)-lam-cost
    assert rest>=0 and min(deficits)>=0
    assert pool+rest*I==sum(deficits)*I
    assert all((m+d*I)/(1-lam)==t*e+(1-t)*w*I for m,d,w,e in zip(kept,deficits,p,frame))
    print('EXACT complex signed marginals',n,t)

def optimized_branch(A,B,C):
    u,v,w,d,e,f,g=map(rat,PAR)
    x,y,z=trace(B*C),trace(C*A),trace(A*B)
    m=u+v*(x+y+z)+w*trace(A*(B*C+C*B))/2
    ts=[]
    for a,b,c in ((A,B,C),(B,C,A),(C,A,B)):
        T=d*a+e*(b*c+c*b)/2+f*trace(b*c)*a+g*(b*a*c+c*a*b)/2
        ts.append(T-trace(T)*I/3)
    return m,[m*I/3+t-sum(ts,Mat(6,6))/3 for t in ts]

def distinct(n):
    es=sample(n); p=[trace(e)/3 for e in es]
    P=[e/(3*w) for e,w in zip(es,p)]
    z=min(p);cc=rat(c)-rat(b)*z
    out=[Mat(6,6) for _ in p]
    for ids in combinations_with_replacement(range(n),3):
        q,slots=optimized_branch(*(P[i] for i in ids))
        if len(set(ids))==1:continue
        if len(set(ids))==3:
            weight=6*p[ids[0]]*p[ids[1]]*p[ids[2]]
        else:
            i,j=sorted(set(ids),key=ids.count)
            weight=3*p[i]*p[j]*(p[j]-z)
        for i,m in zip(ids,slots):out[i]+=weight*m
    for i,w in enumerate(p):
        a=rat(qe)*w*w+3*z*(rat(q0)*(1-w)+rat(qs)*(Q(1,3)-w))
        assert out[i]==cc*es[i]+(1-cc-a)*w*I
    print('EXACT distinct-plus-unmatched kernel',n)

if __name__=='__main__':
    for n,j,v,_ in ROWS:pool(n,j,v)
    for n in (5,6,9):distinct(n)

def shifted_pairs(n):
    from codex_round7_induct import B0 as shifted, Q0 as intercept,C1 as endpoint
    frame=sample(n); p=[trace(e)/3 for e in frame]
    rays=[e/(3*w) for w,e in zip(p,frame)]
    z=min(p)
    amounts=[Q(0) for _ in p]
    shifts=[Mat(6,6) for _ in p]
    for i,j in combinations(range(n),2):
        P,R=rays[i],rays[j]
        q,S=branch((P,R,R))
        _,T=branch((R,P,P))
        x=trace(P*R)
        a=rat(intercept)*(1-x)+rat(endpoint)*x
        for l,sign,start in [(i,1,S[0]+q*I-T[0]),(j,-1,T[0]+q*I-S[0])]:
            delta=sign*rat(shifted)*(P-R)
            rem=start-delta-a*I
            # These lower lines may be tight, so check all principal minors.
            for size in range(1,7):
                for idx in combinations(range(6),size):
                    assert Mat([[rem[r,k] for k in idx] for r in idx]).det()>=0
            shifts[l]+=3*z*p[i]*p[j]*delta
            amounts[l]+=3*z*p[i]*p[j]*a
    for i,(e,w) in enumerate(zip(frame,p)):
        assert shifts[i]==rat(shifted)*z*(e-w*I)
        assert amounts[i]==3*z*w*(rat(intercept)*(1-w)+(rat(endpoint)-rat(intercept))*(Q(1,3)-w))
    print('EXACT shifted signed exchange',n)
if __name__=='__main__':
    for n in (5,6,9):shifted_pairs(n)
