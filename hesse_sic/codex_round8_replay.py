"""Exact complex-frame replay for the overlap postprocessing and radial maps."""
from codex_round3_protocol import Q, Mat, I, sample, trace
from codex_round6_reserve import pair_polynomials
from codex_round4_marginals import branch

def fl(q):return Q(q.numerator,q.denominator)

def check(n):
    frame=sample(n); p=[trace(e)/3 for e in frame]; P=[e/(3*v) for e,v in zip(frame,p)]
    z=min(p);s=Q(2769,4000);_,pair=pair_polynomials(); b0,b1=map(fl,pair)
    r=Q(659,1000); induced=-(z*b1)/3
    phi=lambda e,t:t*e+(1-t)*trace(e)*I/3
    for i,e in enumerate(frame):
        shift=Mat(6,6);mixture=Mat(6,6);bought=Mat(6,6);scalar=Q(0)
        for j,h in enumerate(frame):
            x=trace(P[i]*P[j]); transition=trace(e*P[j])
            mixture+=transition*h; bought+=transition*phi(h,s)
            if j==i:continue
            q,es=branch((P[i],P[j],P[j])); _,rev=branch((P[j],P[i],P[i]))
            coef=3*p[i]*p[j]*z
            shift+=coef*(es[0]+rev[1]+rev[2]);scalar+=coef*q
        assert bought==phi(mixture,s) and trace(mixture)==trace(e)
        retained=phi(e,r)-shift+induced*bought/s
        pure=r-z*(b0+b1/3); reserve=scalar/p[i]-induced/s
        assert retained==pure*e+(1-pure-reserve)*p[i]*I
    # A separate marginal check applies the virtual filter to realified complex effects.
    A=P[0]; B=I-A; Y=Q(203,200);Z=Q(24,25); t=Q(1983,2500)
    L=lambda g:B*g*B+Y*(A*g*B+B*g*A)+Z*(A*g*A)
    rr=Q(423,500)
    inv=lambda g:(g-(1-rr)*trace(g)*I/3)/rr
    assert all(phi(L(inv(phi(g,rr))),t)==phi(L(g),t) for g in frame)
    assert sum((phi(L(g),t) for g in frame),Mat(6,6))+phi((1-Z)*A,t)==I
    print('EXACT complex matrix identities',n,flush=True)

if __name__=='__main__':
    for size in (5,6,9):check(size)
