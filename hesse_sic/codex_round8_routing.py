"""Restricted-overlap routing for the radial family, including the Naimark complement."""
from fractions import Fraction as F
from codex_round8_span import endpoint

def enrich(atoms,xmax):
    if xmax<=F(1,3) or xmax>=1:return atoms
    # g*(X-x)/(3X-1) = g*(a*(1-x)+b*x).
    a=xmax/(3*xmax-1); b=(xmax-1)/(3*xmax-1)
    dist=[(F(0),F(0)),(F(0),F(1)),(F(1,2),F(0)),(a,b)]
    result=set(atoms)
    for u,k,A,B,C,D in atoms:
        plane=1-u-2*A-B;axis=1-2*C-D
        # A tail outcome can be routed by a common classical probability.
        result.add((u,k,A+plane*a,B+plane*b,C+axis*a,D+axis*b))
    for u in (F(0),F(81649,100000),-F(81649,100000)):
        for pa,pb in (dist if u==0 else [((1-u)/2,F(0))]):
            for ca,cb in dist:
                result.add((u,F(0),pa,pb,ca,cb))
    return sorted(result)
