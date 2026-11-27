# T7 check: tau supported on 2 outputs => p(e|b) = |alpha_b(rest)|^2 q(e12|n), Psucc(U)=Psucc_CL(W) <= 1/2
import numpy as np, itertools
from scipy.stats import unitary_group
from opt_run import probs, psucc, PATS
rng=np.random.default_rng(7)
for trial in range(5):
    W=unitary_group.rvs(4,random_state=rng)     # modes1-4 -> (h,c3,c4,c5)
    th,ph=rng.uniform(0,2*np.pi,2); G=np.array([[np.cos(th),-np.exp(-1j*ph)*np.sin(th)],[np.exp(1j*ph)*np.sin(th),np.cos(th)]])  # (h,g)->(c1,c2) rows
    # U[i,j]: a_i -> sum_j U_ij c_j ; a_i(i<4) = sum W_ik d_k with d=(h,c3,c4,c5); a5 = g ; h = G[0,0]c1+G[0,1]c2, g=G[1,0]c1+G[1,1]c2
    U=np.zeros((5,5),complex)
    for i in range(4):
        U[i,0:2]=W[i,0]*G[0]; U[i,2:5]=W[i,1:4]
    U[4,0:2]=G[1]
    assert np.allclose(U@U.conj().T,np.eye(5))
    P=probs(U)
    # ratios across Bell labels should be identical for patterns sharing the same rest r (columns 3-5) and same n
    groups={}
    for n,e in enumerate(PATS):
        rest=tuple(x for x in e if x>=2); groups.setdefault(rest,[]).append(n)
    dev=0
    for rest,idx in groups.items():
        rows=P[idx]; tot=rows.sum(0)
        for r in rows:
            if r.sum()>1e-12: dev=max(dev,np.abs(r/r.sum()-tot/tot.sum()).max())
    print("trial",trial,"max label-profile deviation within rest-groups",dev," Psucc",psucc(P,1e-9))
