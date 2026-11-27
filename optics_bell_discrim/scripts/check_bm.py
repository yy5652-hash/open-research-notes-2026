import numpy as np, bsm1, bsm2
U=np.eye(5,dtype=complex); h=1/np.sqrt(2)
for (i,j) in [(0,2),(1,3)]:
    U[i,i]=h;U[i,j]=h;U[j,i]=h;U[j,j]=-h
print("BM psucc",bsm1.psucc(U))
rng=np.random.default_rng(1); U=bsm1.U_from(rng.normal(size=25))
print("impl diff",np.abs(bsm1.probs(U)-bsm2.probs(U)).max())
