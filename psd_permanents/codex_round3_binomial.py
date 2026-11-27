"""Exact Bernstein matrix covers with two fixed monomials and a binary choice in packet 3."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations_with_replacement, permutations, product
from codex_round3_two_free import EXP, PAIRS, WEIGHTS, coarse_norm, multifactorial, positive, sumexp

MODES = range(10)
RELABEL = [[PAIRS.index(tuple(sorted(p[j] for j in pair))) for pair in PAIRS]
           for p in permutations(range(4))]
QUARTICS = sorted({sumexp((a,b)) for a,b in product(MODES,repeat=2)})


@lru_cache(None)
def retentions(core):
    for perm,mapping in zip(permutations(range(4)),RELABEL):
        target = tuple(sorted(mapping[x] for x in core))
        if target in WEIGHTS:
            # New coordinate perm[j] is old coordinate j.
            return {tuple(q[perm[j]] for j in range(4)): weight
                    for q,weight in zip(QUARTICS,WEIGHTS[target])}
    return {}


@lru_cache(None)
def groups(c,d):
    # Quotient lattice labels modulo the line through EXP[c]-EXP[d].
    direction = tuple(x-y for x,y in zip(EXP[c],EXP[d]))
    pivot = next(i for i,x in enumerate(direction) if x)
    bins = defaultdict(list)
    for a,b in product(MODES,repeat=2):
        diff = tuple(x-y for x,y in zip(EXP[a],EXP[b]))
        key = tuple(direction[pivot]*v - diff[pivot]*u for u,v in zip(direction,diff))
        bins[key].append((a,b))
    return tuple(bins.values())


def forms(core, blend, ratio):
    a0,b0,c,d = core
    # Drop a nonnegative sum of squared output coefficients in the fine norm.
    base = sumexp((a0,b0,c))
    weights = retentions((a0,b0,c))
    outputs = {}
    for e,a,b in product((c,d),MODES,MODES):
        idx = (a0,b0,e,a,b)
        alpha = sumexp(idx)
        diff = tuple(x-y for x,y in zip(alpha,base))
        keep = 4000 - blend*(1000-weights.get(diff,1000))
        outputs[e,a,b] = (alpha,sorted(idx),keep*multifactorial(alpha),coarse_norm(idx))
    matrices = []
    for group in groups(c,d):
        matrix = []
        for a,b in group:
            row = []
            for x,y in group:
                coeff = [0,0,0]
                for i,e in enumerate((c,d)):
                    for j,f in enumerate((c,d)):
                        total,types,fine,coarse = outputs[e,a,y]
                        target,modes,_,_ = outputs[f,x,b]
                        if total == target:
                            coeff[i+j] += ratio.denominator*fine
                            if modes==types:
                                coeff[i+j] -= 4000*ratio.numerator*coarse
                row.append(tuple(coeff))
            matrix.append(row)
        matrices.append(matrix)
    return matrices


def test(blocks,lo,hi):
    # Quadratic Bernstein matrices on [lo,hi]; each point is their convex combination.
    for u,v in ((lo,lo),(lo,hi),(hi,hi)):
        for block in blocks:
            mat = [[2*u.denominator*v.denominator*a
                    + (u.numerator*v.denominator+u.denominator*v.numerator)*b
                    + 2*u.numerator*v.numerator*c for a,b,c in row] for row in block]
            if not positive(mat):
                return False
    return True


def classes():
    tally = Counter()
    for a,b in combinations_with_replacement(MODES,2):
        for c,d in permutations(MODES,2):
            key = min((*sorted((p[a],p[b])),p[c],p[d]) for p in RELABEL)
            tally[key] += 1
    assert sum(tally.values()) == 4950
    return tally


def check(core,ratio,limit=5):
    cache = {}
    blends = [0,2,1,3,4] if retentions(core[:3]) else [0]
    def visit(lo,hi,depth):
        for k in blends:
            if k not in cache:
                cache[k]=forms(core,k,ratio)
            if test(cache[k],lo,hi):
                return 1
        if depth==limit:
            return 0
        mid=(lo+hi)/2
        left=visit(lo,mid,depth+1)
        if not left:
            return 0
        right=visit(mid,hi,depth+1)
        return left+right if right else 0
    return visit(Q(0),Q(1),0)


def run():
    counts = classes()
    # Here the third quadratic is supported on axes 2 and 3. A unitary
    # Takagi factorization converts it to z_2^2 + t z_3^2, covered directly.
    via_takagi = (0,4,7,8)
    diagonal_case = (0,4,7,9)
    assert PAIRS[7]==(2,2) and PAIRS[8]==(2,3) and PAIRS[9]==(3,3)
    assert diagonal_case in counts and via_takagi in counts
    leaves = 0
    for core in counts:
        if core != via_takagi:
            n = check(core,Q(101,100))
            assert n, core
            leaves += n
    print(f'{len(counts)-1} direct classes, {leaves} closed positive intervals, '
          f'one class by unitary reduction; {sum(counts.values())} profiles at ratio 101/100')


if __name__=='__main__':
    run()
