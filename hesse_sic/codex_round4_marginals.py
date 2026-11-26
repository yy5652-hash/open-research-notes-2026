"""Independent ordered-branch replay over exact complex rational qutrit frames."""
from itertools import combinations_with_replacement
from math import factorial
from collections import Counter

from codex_round3_protocol import I, Mat, Q, sample, trace

T = Q(659,1000)
mass_coeff = [Q(437731,225000), -Q(22713,20000), Q(171161,100000)]
word_coeff = [Q(567127,300000), Q(1960223,1000000),
              -Q(745547,1000000), -Q(614057,1000000)]


def branch(rays):
    a,b,c = rays
    x,y,z = trace(b*c), trace(c*a), trace(a*b)
    q = mass_coeff[0]+mass_coeff[1]*(x+y+z)+mass_coeff[2]*trace((b*c+c*b)*a)/2
    words = []
    for j in range(3):
        u,v,w = rays[j],rays[(j+1)%3],rays[(j+2)%3]
        raw = (word_coeff[0]*u+word_coeff[1]*(v*w+w*v)/2+
               word_coeff[2]*trace(v*w)*u+word_coeff[3]*(v*u*w+w*u*v)/2)
        words.append(raw-trace(raw)*I/3)
    mean = (words[0]+words[1]+words[2])/3
    effects = [q*I/3+u-mean for u in words]
    assert all(trace(e)==q and e==e.transpose() for e in effects)
    assert effects[0]+effects[1]+effects[2]==q*I
    for e in effects:
        # Strict positivity is available for these nonzero input rays.
        for k in range(1,7):
            assert Mat([[e[i,j] for j in range(k)] for i in range(k)]).det()>0
    return q,effects


def check(frame):
    assert sum(frame,Mat(6,6))==I
    p = [trace(e)/3 for e in frame]
    rays = [e/(3*w) if w else None for e,w in zip(frame,p)]
    out = [Mat(6,6) for _ in frame]
    total = Q(0)
    for labels in combinations_with_replacement(range(len(frame)),3):
        i,j,k = labels
        weight = p[i]*p[j]*p[k]
        if not weight:
            continue
        multiplicity = 6
        for num in Counter(labels).values():
            multiplicity //= factorial(num)
        weight *= multiplicity
        q, effects = branch([rays[a] for a in labels])
        total += weight*q
        for a,e in zip(labels,effects):
            out[a] += weight*e
    assert total==1
    assert out==[T*e+(1-T)*w*I for e,w in zip(frame,p)]


if __name__=='__main__':
    for n in (3,4,5,9):
        check(sample(n))
    f=sample(4)
    check([f[0]/3,2*f[0]/3,*f[1:],Mat(6,6)])
    print('EXACT marginals, masses and branch positivity on five frames')
