"""Exact four-outcome control cover for adding a small ray to a noisy simulator."""
from collections import Counter
from itertools import product, combinations, combinations_with_replacement
from codex_round3_four import Q, UPPER, PVMLibrary, dot, midpoint
import codex_round3_four as four
from codex_round6_columns import enrich

R=Q(5,6)
T=Q(7,10)
W=Q(467,1000)


def target(points):
    # Round 3 provides the homogeneous Phi_T(G) control.
    assert four.T==T
    original=four.control(points)
    mass=original[0]
    cores=[original[1+6*i:7+6*i] for i in range(3)]
    # Subtract the same share of the core total from the three basis slots.
    return [mass]+[(core[k]-(1-R)*sum(c[k] for c in cores)/3)/R
                   for core in cores for k in range(6)]


def library(h):
    lib=PVMLibrary(h)
    import numpy as np
    for labels in product(range(4),repeat=3):
        dest=[[Q(int(a==b and labels[a]==i)) for a,b in UPPER] for i in range(3)]
        lib.cols.append((Q(1),*dest[0],*dest[1],*dest[2]))
    axes={col[1:7] for col in lib.cols if sum(col[j] for j in (1,4,6))==1}
    zero=(Q(0),)*6
    ident=tuple(Q(i==j) for i,j in UPPER)
    # Arbitrary binary projective assignments on every sampled rational axis.
    for axis in sorted(axes):
        for i in range(4):
            for j in range(4):
                if i==j:
                    continue
                dst=[zero]*4
                dst[i]=axis
                dst[j]=tuple(v-w for v,w in zip(ident,axis))
                lib.cols.append((Q(1),*dst[0],*dst[1],*dst[2]))
    lib.matrix=np.array([[float(v.p)/float(v.q) for v in col] for col in lib.cols]).T.copy()
    lib.extra=set(lib.cols)
    return lib


def cover(side=Q(13,32)):
    four.T=T
    counts=Counter()
    libs=[library(2)]
    passed=set()
    failed={}
    def check(points,depth):
        key=tuple(sorted(points))
        if key in passed:
            return True
        if failed.get(key)==(len(libs[-1].cols),depth>=9):
            return False
        rhs=target(key)
        # Floating-point rejection merely requests subdivision.
        import numpy as np
        a=np.zeros((4,3,3))
        for i in range(3):
            for (j,k),v in zip(UPPER,rhs[1+6*i:7+6*i]):
                a[i,j,k]=a[i,k,j]=float(v)
        a[3]=float(rhs[0])*np.eye(3)-sum(a[:3])
        if np.min(np.linalg.eigvalsh(a)) < -1e-10:
            return False
        if any(lib.certify(rhs) for lib in libs):
            passed.add(key)
            return True
        if depth>=9:
            lib=libs[-1]
            for _ in range(12):
                if not enrich(lib,rhs):
                    break
                if lib.certify(rhs):
                    passed.add(key)
                    return True
        failed[key]=(len(libs[-1].cols),depth>=9)
        return False
    def visit(vertices,depth):
        counts['visited']+=1
        if counts['visited']%100==0:
            print(dict(counts),len(passed),flush=True)
        qlo=sum(min(v[i] for v in vertices)**2 for i in range(3))
        qhi=max(dot(v,v) for v in vertices)
        assert qhi<1
        if 4*qlo>W*(1+qlo)**2:
            counts['outside']+=1
            return
        # Apply the rank-one four-frame cap, then a classical stochastic map.
        w=4*qhi/(1+qhi)**2
        s=2*(1-w)/(2+w)
        if s>0 and (1-T/s)*(1-w+(1-R)*w/3)>=1-R and T<=R*s:
            counts['small']+=1
            return
        ctrls=list(combinations_with_replacement(vertices,4))
        if all(check(z,depth) for z in ctrls):
            counts['control']+=1
            return
        if len(libs)<2 and depth>=18:
            libs.append(library(2+len(libs)))
            if all(check(z,depth) for z in ctrls):
                counts['control']+=1
                return
        assert depth<31,(depth,vertices,counts)
        edge=max(combinations(range(4),2),key=lambda ij:sum((a-b)**2 for a,b in zip(vertices[ij[0]],vertices[ij[1]])))
        m=midpoint(*(vertices[i] for i in edge))
        counts['split']+=1
        for i in edge:
            child=list(vertices)
            child[i]=m
            visit(child,depth+1)
    assert 4*side**2>W*(1+side**2)**2
    visit([tuple(side*int(i<j) for i in range(3)) for j in range(4)],0)
    assert sum(counts[x] for x in ('small','outside','control'))==counts['split']+1
    print('EXACT five-ray lift',T,'through trace',W,dict(counts),'distinct controls',len(passed),flush=True)


if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument('--large',action='store_true',help='attempt the 0.70 lift through trace 0.467')
    parser.add_argument('--cap15',action='store_true',help='try the Hesse-threshold cap through trace 0.15')
    args=parser.parse_args()
    if args.large:
        cover()
    elif args.cap15:
        T,W=Q(1983,2500),Q(3,20)
        cover(Q(13,64))
    else:
        T,W=Q(1983,2500),Q(1,10)
        cover(Q(1,6))
