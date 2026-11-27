"""Exact graph covers for five low-cosine packets. Reuse the round-four checker."""
from fractions import Fraction as Q
from functools import lru_cache
from math import factorial
from pathlib import Path
from subprocess import PIPE, Popen, run
from tempfile import TemporaryDirectory
import os

from codex_rank3_certificate import exp_bounds_nonnegative
from codex_round4_angles import B, ceil
from codex_round2_spectral import sqrt_upper

ROOT = Path(__file__).resolve().parent
D = Q(5, 4)


def matching_floor(s):
    return min((1 + s/10)**2, 1 + s/4)


@lru_cache(maxsize=None)
def width_factors(low2,high2,q):
    # Eigenvalues of (Delta Pi+q Gamma) relative to R on its two-plane.
    vals=[]
    for j in range(50):
        x,y=Q(j,100),Q(j+1,100)
        if y*y<low2 or x*x>high2:continue
        for a,b,c,d in [(1+x,1+y,1-y,1-x),(1-y,1-x,1+x,1+y)]:
            vals.append((a*c**2/(2*(1+y*y)**2)+q*a/(1+y*y),
                         b*d**2/(2*(1+x*x)**2)+q*b/(1+x*x)))
    return min(l for l,h in vals),max(h for l,h in vals)


def cells(frame_cap, ambient, bins, purity_sum=None):
    rank_trace = Q(25, ambient)
    harmonic = sum(Q(1, j) for j in range(1, ambient))
    spherical = Q(factorial(ambient+9), factorial(ambient-1)) / exp_bounds_nonnegative(10*harmonic, 100)[1]
    raw_row = frame_cap
    total_raw = 5 * raw_row
    if purity_sum is not None:
        excess = purity_sum-Q(100,ambient)
        raw_row = min(raw_row,Q(10,ambient)+sqrt_upper((D/2-Q(1,ambient))*excess))
        total_raw = min(total_raw,purity_sum/2)

    for k in range(bins):
        a = 1 + Q(k, 4*bins)
        b = 1 + Q(k+1, 4*bins)
        minimum = max(Q(1), 5*a-4*D)
        pair = minimum + Q(47, 100)*max(0, 5*a-3*D-2*minimum)
        s0 = max(Q(0), 2*rank_trace-10*(Q(1, 2)+2*(b-1)/b**2))
        rank_bound = matching_floor(s0)
        triple_bound = Q(0)
        if ambient in (5,6):
            t = Q(5,ambient)
            neighbor = 2*(raw_row-minimum)/pair
            k0 = Q(2,5)-neighbor/30
            upper_g = 5*(Q(1,2)+2*(b-1)/b**2)
            # Constant coefficient of sum tr Gamma_i^2 is negative over these cells.
            assert -2*k0+Q(4,5)*(1-t)<0
            constant = 1+2*k0*5*t+Q(4,15)*(5*t*t-5)+(-2*k0+Q(4,5)*(1-t))*upper_g
            # M + q*Gamma sandwiched between multiples of sum R_i.
            lower_frame=max(0,10-(ambient-1)*frame_cap)/2
            upper_frame=frame_cap/2
            min_c2=max(0,5*(a-1)-1)
            max_c2=min(Q(1,4),5*(b-1))
            for q in (Q(0),Q(1,4),Q(3,10),Q(7,20),Q(2,5)):
                lb,ub=width_factors(min_c2,max_c2,q)
                span=ub*upper_frame-lb*lower_frame
                curvature=2*k0+Q(4,15)*(2*t-3-3*q)
                if curvature>0:
                    triple_bound=max(triple_bound,constant-Q(1,25)*ambient*span**2/curvature)
            rank_bound=max(rank_bound,triple_bound)
        floor = max(spherical / b**5, rank_bound)
        yield (ceil((raw_row-minimum)/pair*B), ceil((total_raw-5*a)/(2*pair)*B),
               int(floor*B**5), ceil(raw_row*B), ceil(total_raw*B),
               int(5*(a-1)*4096), int(rank_bound*B**5), int(s0*B**2), int(triple_bound*B**5), int(ambient==10 or purity_sum is not None), ceil(5*(b-1)*4096))


def verify(raw_row, ambient=5, bins=25, purity_sum=None):
    with TemporaryDirectory(prefix='.r5-check-', dir=ROOT) as tmp:
        tmp = Path(tmp)
        prog = tmp/'check'
        run(['clang++', '-std=c++17', '-O3', str(ROOT/'codex_round5_graph.cpp'), '-o', str(prog)],
            env=dict(os.environ, TMPDIR=str(tmp)), check=True, timeout=60)
        with Popen([prog], stdin=PIPE, stdout=PIPE, text=True) as proc:
            visits = []
            for k, args in enumerate(cells(raw_row, ambient, bins, purity_sum)):
                proc.stdin.write(' '.join(map(str,(k,*args)))+'\n')
                proc.stdin.flush()
                line = proc.stdout.readline().strip()
                words = line.split()
                if len(words)<5 or words[-5]!='case' or int(words[-4])!=k:
                    raise RuntimeError(f'invalid verifier response for bin {k}: {line}')
                if words[-3] != '1':
                    print('unresolved', k, line, flush=True)
                    if ambient==10 or purity_sum is not None:break
                    continue
                visits.append(int(words[-2]))
            proc.stdin.close()
            assert proc.wait(timeout=10) == 0
        print('frame cap',raw_row,'dimension',ambient,'s cap',purity_sum,
              'covered',len(visits),'of',bins,'visited in completed cells',sum(visits), flush=True)
        return len(visits)==bins


if __name__ == '__main__':
    assert verify(Q(129,64),5)
    assert verify(Q(17,10),6)
    assert verify(Q(5,3),10)
    delta=Q(1,400)
    assert verify(2+sqrt_upper(Q(4,5)*delta),5,purity_sum=20+delta)
