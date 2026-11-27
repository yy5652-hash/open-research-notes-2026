"""Implementation 2 (independent): Fock amplitudes via permanents.
<out e| U |in f> = perm(U[f-rows, e-cols]) / sqrt(prod f! prod e!)  (a_i^dag -> sum_j U_ij c_j^dag)."""
import numpy as np, itertools, math
def perm(M):
    n=M.shape[0]; return sum(np.prod([M[i,s[i]] for i in range(n)]) for s in itertools.permutations(range(n)))
BELL=[[(+1,(0,2,4)),(+1,(1,3,4))],[(+1,(0,2,4)),(-1,(1,3,4))],
      [(+1,(0,3,4)),(+1,(1,2,4))],[(+1,(0,3,4)),(-1,(1,2,4))]]
PATS=list(itertools.combinations_with_replacement(range(5),3))
def probs(U):
    out=np.zeros((35,4))
    for n,e in enumerate(PATS):
        cnt=np.bincount(e,minlength=5); nf=np.sqrt(np.prod([math.factorial(c) for c in cnt]))
        for b,terms in enumerate(BELL):
            amp=sum(s*perm(U[np.ix_(list(rows),list(e))]) for s,rows in terms)/np.sqrt(2)/nf
            out[n,b]=abs(amp)**2
    return out
