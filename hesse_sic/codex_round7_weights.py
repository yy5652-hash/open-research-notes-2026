"""A distinct-label simulator and exact one-dimensional weight certificates."""
from fractions import Fraction as F
from pathlib import Path
from codex_round4_certificate import NORMAL,OBJECTIVE,controls,propose,verify
from codex_round5_repair import add,mul,bernstein

raw=tuple(map(F,('2.948','-1.62118','2.85210','2.91294','2.99299','-1.00659','-1.00659')))
mass=sum(x*y for x,y in zip(raw,NORMAL))
PAR=tuple(v/mass for v in raw)
u,v,w,d,e,f,g=PAR
assert f==g
q0,qs,qe=u+v,2*v+w,u+3*v+w
b=2*(2*d+f-e)/3
c=sum(x*y for x,y in zip(OBJECTIVE,PAR))

def certificate(n,lo,t,slope):
    z=lo/3
    cc=c-b*z
    lam=1-cc/t
    # Equal triples and z of each reciprocal binary branch have been removed.
    reserve=[3*z*(q0+qs/3),-3*z*(q0+qs),qe]
    den=add([1-cc],[-x for x in reserve])
    diff=add(reserve,[-lam])
    h=add([slope/n]+[0],[0]+add(diff,[-slope]))
    short=add(mul(h,den),[0]+[3*cc*v for v in diff])
    hi=min(F(1,3),1-(n-1)*z)
    for p in (den,h,short):
        assert min(min(bernstein(p,z+(hi-z)*j/64,z+(hi-z)*(j+1)/64)) for j in range(64))>0
    print('EXACT all',n,'rays, min trace >=',lo,'visibility',t,flush=True)

def main(regenerate):
    cs=controls(6)
    if regenerate:
        rows=list(propose(cs,PAR))
        verify(cs,PAR,rows)
        content='"""Exact dyadic PPT matrices for the round-seven three-slot kernel."""\nROWS = (\n'
        content+=''.join('    '+repr(r)+',\n' for r in rows)+')\n'
        with Path('codex_round7_witness.py').open('x') as out:out.write(content)
    else:
        from codex_round7_witness import ROWS
        verify(cs,PAR,ROWS)
    for n in range(5,10):
        z=F(1,n)
        a=qe*z*z+3*z*(q0*(1-z)+qs*(F(1,3)-z))
        t=(c-b*z)/(1-a)
        print('EXACT balanced',n,t,'decimal',float(t),flush=True)
    for n,lo,t,s in [(5,'0.570','0.7932','-0.0162'),(5,'.4','.74','.00082'),(6,'.25','.70','.00916'),(6,'.29','.71','.0051')]:
        certificate(n,F(lo),F(t),F(s))

if __name__=='__main__':
    import sys
    main('--generate' in sys.argv)
