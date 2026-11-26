"""Exact constants for five large core traces and the five-cluster Hesse region."""
from fractions import Fraction as F
from codex_round7_contactgrid import cert_min

if __name__=='__main__':
    for w,r in [(F(41,100),F(743,1000)),(F(147,250),F(4,5))]:
        assert cert_min(5,w,r)
        print('EXACT five-ray conditional guarantee',w,r)
    t=F(1983,2500); r=F(4,5); s=F(2,3); a=t/r
    epsilon=F(1,2000)
    error=3*epsilon/(1-3*epsilon)
    assert F(59,100)/(1+3*epsilon)>=F(147,250)
    assert 3*t/s*(epsilon+error)+a*(r/s-1)*error < 1-a
    print('EXACT five clusters, minimum cluster trace 0.59, projector radius',epsilon,'visibility',t)

def intermediate_example():
    from flint import fmpq as Q,fmpq_mat as Mat
    def eye(n):return Mat([[int(i==j) for j in range(n)] for i in range(n)])
    def tr(X):return sum(X[i,i] for i in range(3))
    z=Mat([[Q(x,10)] for x in (1,1,7,7)])
    h=Mat([[0],[0],[0],[1]])-z
    U=eye(4)-h*h.transpose()/(1-z[3,0])
    assert U*U.transpose()==eye(4)
    v=Mat([[Q(1,3)],[Q(2,3)],[Q(2,3)]])
    P=v*v.transpose()
    F=eye(3)-P/4
    core=[]
    for i in range(4):
        y=F*Mat([[U[j,i]] for j in range(3)])
        core.append(y*y.transpose())
    frame=core+[Q(7,16)*P]
    assert sum(frame,Mat(3,3))==eye(3)
    K=eye(3)+P/3
    assert sorted(tr(K*E*K) for E in core)==[Q(51,100)]*2+[Q(99,100)]*2
    assert Mat([[tr(E*G) for G in frame] for E in frame]).det()>0
    # Commuting with every effect has just the scalar solution, also over C.
    units=[Mat([[int((i,j)==(k,l)) for j in range(3)] for i in range(3)]) for k in range(3) for l in range(3)]
    assert Mat([sum(((A*E-E*A).entries() for E in frame),[]) for A in units]).rank()==8
    weights=[tr(E) for E in frame]
    assert Q(23,100)<min(weights)<Q(111,200)
    print('EXACT intermediate irreducible five-ray example, traces',weights)
if __name__=='__main__':
    x=(6*F(1983,2500)-1)/4
    assert F(1,2)<x<1 and 8*x**3-6*x-1>0
    intermediate_example()
