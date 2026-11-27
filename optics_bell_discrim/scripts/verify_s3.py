# Independent numerical checks of Astra's support-<=3 proof (astra/O1_ideas.txt).
import numpy as np, itertools, math
from scipy.stats import unitary_group
from opt_run import probs, psucc, PATS
rng=np.random.default_rng(11)
Ks=[np.eye(2),np.diag([1.,-1]),np.array([[0,1.],[1,0]]),np.array([[0,1.],[-1,0]])]
def Nmat(U,e):
    A=U[0:2];B=U[2:4];t=U[4]; N=np.zeros((2,2),complex)
    for (p,q,m) in itertools.permutations(e):
        N+=t[m]*np.outer(A[:,p],B[:,q])
    fac=np.prod([math.factorial(c) for c in np.bincount(e,minlength=5)])
    return N/2/np.sqrt(fac)*2   # N as in THEORY T1 (sum over 3! orderings /2), then M=N/sqrt(e!)
def build(t,W):
    # t: real nonneg 3-vector unit; W: 4x4 unitary mapping modes1-4 -> (D1,D2,O1,O2); block ports 0,1,2 ; outside 3,4
    V=np.linalg.svd(t.reshape(1,3))[2][1:3]   # 2x3 real orthonormal rows spanning t-perp
    U=np.zeros((5,5),complex)
    U[0:4,0:3]=W[:,0:2]@V; U[0:4,3:5]=W[:,2:4]; U[4,0:3]=t
    assert np.allclose(U@U.conj().T,np.eye(5)); return U,V
err1=err9=0; worst5=worst6=-9
for trial in range(200):
    s=rng.dirichlet([1,1,1]); t=np.sqrt(s); W=unitary_group.rvs(4,random_state=rng)
    U,V=build(t,W); P=probs(U)
    # (1) Psucc formula consistency: p(e|K)=|<K,M>|^2/2
    for n,e in enumerate(PATS):
        M=Nmat(U,e); pr=np.array([abs(np.sum(K*M))**2/2 for K in Ks]); err1=max(err1,np.abs(pr-P[n]).max())
    AD=W[0:2,0:2];BD=W[2:4,0:2];AO=W[0:2,2:4];BO=W[2:4,2:4]
    x=abs(np.linalg.det(AD)); y=abs(np.linalg.det(BD))
    # sectors by number of photons in outside ports {3,4}
    OO=DO=0; Fs={}
    for e in PATS:
        no=sum(1 for i in e if i>=3); d=abs(np.linalg.det(Nmat(U,e)))
        if no==2: OO+=d
        elif no==1: DO+=d
        else:
            F=np.linalg.inv(AD)@Nmat(U,e)@np.linalg.inv(BD).T; Fs[e]=F
    worst5=max(worst5,OO-x*y); worst6=max(worst6,DO-(1-x*x-y*y))
    # (9) det F_iij = -2 s_i s_k ; det F_123 = 1-2S ; F real symmetric (up to common phase)
    for e,F in Fs.items():
        c=np.bincount(np.array(e),minlength=3)[:3]
        if c.max()==2:
            i=int(np.argmax(c==2)); k=[q for q in range(3) if c[q]==0][0]; target=-2*s[i]*s[k]
        elif c.max()==1: target=1-2*np.sum(s**2)
        else: target=0
        err9=max(err9,abs(np.linalg.det(F)-target), np.abs(F-F.T).max(), np.abs(F.imag).max())
print("max err p-formula",err1)
print("max (OO - xy)",worst5," max (DO - (1-x^2-y^2))",worst6)
print("max err of (9) & realness/symmetry of F",err9)
