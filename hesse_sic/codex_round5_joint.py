"""Exact four-label construction, its universal induction, and marginal replays."""
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import isqrt, factorial
from collections import Counter

from codex_round3_protocol import I, Mat, Q, sample, trace
from codex_round4_certificate import controls, PARAMETERS, pd, pt
from codex_round4_witness import WITNESSES
from codex_round4_gain import check as endpoint_checks
from codex_round4_marginals import branch

C = F(659,1000)
EPS = F(1,10**6)
STEPS = ((212689,678647),(83029,668239),(47456,665285),
         (23520,664616),(23242,663964),(21660,663401))


def strict_controls():
    from codex_round4_certificate import np
    cs = controls(16)
    assert len(cs) == len(WITNESSES) == 65
    for control,row in zip(cs,WITNESSES):
        y = np.zeros((9,9),dtype=object)
        k = 0
        for i in range(9):
            for j in range(i,9):
                y[i,j] = y[j,i] = F(row[k],1<<30)
                k += 1
        value = sum(a*b for a,b in zip(PARAMETERS,control))
        # Normalization divides by (1+x^2)^2 <= 4.
        assert pd(y) and pd(value-pt(y)-4*EPS*np.eye(9,dtype=int))
    print('EXACT 65 strict controls with a uniform physical reserve',EPS)


def induction():
    previous = F(5,6)
    for n,(numerator,bound) in enumerate(STEPS,4):
        m = F(numerator,1000000)
        b = 3*F(32 if n<=6 else 44,1000)
        lam = b*m+(F(1,4)-b)*m*m
        a = F(1,4)-b
        g = lambda x: b*x*x+a*x**3
        y = F(1,n-1)
        assert (3*C-1)*b > (1-C)*(2*b*y+3*a*y*y)
        reserve = g(m)+(n-1)*g((1-m)/(n-1))
        gain = (reserve-lam)/2
        recycle = (C+gain)/(1+gain-lam)
        unit = 10**15
        lower = F(isqrt(int((1-3*m)*unit**2)),unit)
        assert lower**2 <= 1-3*m and 0 < m < F(1,n) and gain >= 0
        deletion = previous*(1-3*((1-lower)/(1+lower))**2)
        target = F(bound,10**6)
        assert min(recycle,deletion)>target, (n,float(recycle),float(deletion),float(target))
        print('EXACT',n,'labels',target)
        previous = target


def positive(a):
    # These replays ask only for positive definite nonzero tuple residues.
    return all(Mat([[a[i,j] for j in range(k)] for i in range(k)]).det()>0
               for k in range(1,7))


def replay(frame):
    p = [trace(e)/3 for e in frame]
    assert sum(frame,Mat(6,6))==I and all(p)
    rays = [e/(3*w) for e,w in zip(frame,p)]
    out = [Mat(6,6) for _ in p]
    mass = Q(0)
    saved = Q(0)
    count_four = 0
    for labels in combinations_with_replacement(range(len(p)),3):
        prob = Q(6)
        for k in Counter(labels).values():
            prob /= factorial(k)
        for a in labels:
            prob *= p[a]
        q, slots = branch([rays[a] for a in labels])
        by_label = {a:Mat(6,6) for a in labels}
        for a,f in zip(labels,slots):
            by_label[a] += f
        if len(by_label)==1:
            reserve = {labels[0]:Q(1,4)}
        elif len(by_label)==2:
            repeated = Counter(labels).most_common(1)[0][0]
            # Works for the pure frames used in these independent marginals.
            reserve = {repeated:Q(44,1000)}
        else:
            reserve = {a:Q(1,10**6) for a in labels}
        taken = sum(reserve.values())
        remainder = {a:f-reserve.get(a,0)*I for a,f in by_label.items()}
        assert all(positive(f) for f in remainder.values())
        assert sum(remainder.values(),Mat(6,6))==(q-taken)*I
        if len(remainder)==3:
            assert all(trace(f)==q-taken for f in remainder.values())
        for d,prob_d in enumerate(p):
            weight = prob*prob_d
            joint = remainder.copy()
            for a,z in reserve.items():
                joint[a] = joint[a]+3*z*(I-rays[d])/2
                joint[d] = joint.get(d,Mat(6,6))+3*z*rays[d]/2
            count_four += len(joint)==4
            branch_mass = q+taken/2
            assert sum(joint.values(),Mat(6,6)) == branch_mass*I
            for a,f in joint.items():
                out[a] += weight*f
            mass += weight*branch_mass
        saved += prob*taken
    t = (Q(659,1000)+saved/2)/(1+saved/2)
    assert mass == 1+saved/2 and count_four
    assert all(e/mass==t*f+(1-t)*w*I for e,f,w in zip(out,frame,p))
    print('EXACT labelled quadruples',len(p),'labels, four distinct on',count_four,
          'branches; achieved',round(float(t),9))


if __name__=='__main__':
    strict_controls()
    endpoint_checks()
    induction()
    for n in (5,6,9):
        replay(sample(n))
