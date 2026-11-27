"""Closed ordered-spectrum cover. Floats propose a tilt; rationals certify each leaf."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations
from math import factorial, log
from codex_rank3_certificate import envelope, log_bounds
from codex_round2_purity import harmonic
from codex_round3_rows import verify

BASE = Q(17,16)
LOGB = log_bounds(BASE)[0]
TYPES = [(r,k) for r in (1,2,3) for k in range(11)]
TILTS = {}
for r,k in TYPES:
    scale = Q(factorial(13)*factorial(r+k-1),factorial(3+k)*factorial(r-1))
    constant = log_bounds(scale)[0] - (10-k)*harmonic(3+k) - k*harmonic(r+k-1)
    slope = 10*(harmonic(r+k-1)-harmonic(r-1))
    TILTS[r,k] = (constant,slope)


@lru_cache(maxsize=None)
def mean_log_upper(r,k,powers):
    t = [BASE**n for n in powers]
    mean = (sum(t)+Q(k,r)*sum(t[:r]))/(4+k)
    return log_bounds(mean)[1]


def witness(center):
    values = [float(x) for x in center]
    best = None
    for r,k in TYPES:
        # Pool adjacent averages until the proposed diagonal entries decrease.
        groups = []
        for j,x in enumerate(values):
            w = (1+(k/r if j < r else 0))/(4+k)
            groups.append((1+10*x,w,1))
            while len(groups)>1 and groups[-2][0]*groups[-1][1] < groups[-1][0]*groups[-2][1]:
                v,w,n = groups.pop()
                v0,w0,n0 = groups.pop()
                groups.append((v+v0,w+w0,n+n0))
        levels = [log(v/w) for v,w,n in groups for _ in range(n)]
        powers = tuple(round((x-levels[-1])/log(float(BASE))) for x in levels)
        const,slope = TILTS[r,k]
        t = [float(BASE)**n for n in powers]
        score = (float(const)+float(slope)*sum(values[:r])
                 + log(float(BASE))*sum((1+10*x)*n for x,n in zip(values,powers))
                 -14*log((sum(t)+(k/r)*sum(t[:r]))/(4+k)))
        if best is None or score > best[0]:
            best = score,r,k,powers
    return best[1:]


def split(vertices):
    i,j = max(combinations(range(4),2),
              key=lambda edge: sum((x-y)**2 for x,y in zip(vertices[edge[0]],vertices[edge[1]])))
    middle = tuple((x+y)/2 for x,y in zip(vertices[i],vertices[j]))
    a,b = list(vertices),list(vertices)
    a[i] = middle
    b[j] = middle
    return tuple(a),tuple(b)


@lru_cache(maxsize=None)
def purity(v):
    return sum(x*x for x in v)


@lru_cache(maxsize=None)
def coarse_log(p):
    value = 5*log_bounds(2*envelope(5*p))[1]
    if 25*p <= Q(19,2):
        value = min(value, SMALL_LOG)
    return value


SMALL_LOG = log_bounds(32*Q(21,5))[1]


def run(threshold=Q(37,100)):
    verify(Q(19,2),Q(21,5))
    # Uniform probability on the first j coordinates gives each simplex vertex.
    initial = tuple(tuple(Q(1,j) if i<j else Q(0) for i in range(4)) for j in range(1,5))
    stack = [(initial,0)]
    positive = excluded = maxdepth = 0
    min_margin = None
    while stack:
        vertices,depth = stack.pop()
        hi = max(map(purity,vertices))
        if hi < threshold:
            excluded += 1
            continue
        center = tuple(sum(col)/4 for col in zip(*vertices))
        r,k,powers = witness(center)
        assert powers[-1] == 0 and all(a>=b for a,b in zip(powers,powers[1:]))
        const,slope = TILTS[r,k]
        # The certified log lower bound is affine in the four eigenvalues.
        lower = (const - 14*mean_log_upper(r,k,powers) +
                 min(slope*sum(v[:r])+LOGB*sum((1+10*x)*n for x,n in zip(v,powers))
                     for v in vertices))
        margin = lower - coarse_log(hi)
        if margin > Q(1,10000):
            positive += 1
            maxdepth = max(maxdepth,depth)
            min_margin = margin if min_margin is None else min(min_margin,margin)
            continue
        if depth >= 45:
            raise AssertionError((vertices,hi,float(margin)))
        stack.extend((child,depth+1) for child in split(vertices))
    print(f'purity >= {threshold}: {positive} certified, {excluded} below threshold, '
          f'depth {maxdepth}, log ratio >= {int(min_margin*10**9)}/1000000000')


if __name__ == '__main__':
    run()
