# Check M_A B0 + M_B A0 = (M_A+M_B-I)(A0+B0) when M_A A0 = A0, M_B B0 = B0 (limit family of ROUND2 §3).
import numpy as np
from scipy.stats import unitary_group
rng=np.random.default_rng(2)
for _ in range(3):
    U=unitary_group.rvs(3,random_state=rng); V=unitary_group.rvs(3,random_state=rng)
    a0=np.r_[rng.uniform(0,1,2),0]; b0=np.r_[rng.uniform(0,1,1),0,0]
    ma=np.r_[1,1,rng.uniform()]; mb=np.r_[1,rng.uniform(),rng.uniform()]
    A0=(U*a0)@U.conj().T; B0=(V*b0)@V.conj().T; MA=(U*ma)@U.conj().T; MB=(V*mb)@V.conj().T
    print(np.abs(MA@B0+MB@A0-(MA+MB-np.eye(3))@(A0+B0)).max())
