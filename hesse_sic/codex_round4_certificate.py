"""Exact coefficient construction and rational PPT-dual certificates on a ray pair chart."""
from fractions import Fraction as F
from itertools import product
from math import comb, prod
import argparse

import numpy as np
PARAMETERS = tuple(map(F, (
    '437731/225000', '-22713/20000', '171161/100000', '567127/300000',
    '1960223/1000000', '-745547/1000000', '-614057/1000000')))


I = np.eye(3, dtype=int)
OBJECTIVE = [F(0), F(0), F(0), F(2, 3), F(-2, 9), F(2, 9), F(0)]
NORMAL = [F(1), F(1), F(1, 9), F(0), F(0), F(0), F(0)]


def feature_numerators(a, b, c):
    """18 times the seven output matrices, extended linearly to matrix units."""
    triples = [(a,b,c), (b,c,a), (c,a,b)]
    words = []
    for u, v, w in triples:
        words.append([2*u*v.trace()*w.trace(), (v@w+w@v)*u.trace(),
                      2*u*(v@w).trace(), v@u@w+w@u@v])
    mass = [6*a.trace()*b.trace()*c.trace(),
            6*sum(x.trace()*(y@z).trace() for x,y,z in triples),
            3*((a@b+b@a)@c).trace()]
    cols = [k*I for k in mass]
    for j in range(4):
        # Each word above is twice the table entry.
        d = 3*words[0][j]-sum(row[j] for row in words)
        cols.append(3*d-d.trace()*I)
    return np.array(cols)


def choi_samples():
    samples = []
    for k in range(5):
        b = np.outer([1,k,0], [1,k,0])
        c = np.outer([1,-k,0], [1,-k,0])
        t = np.empty((7,9,9), dtype=int)
        for i,j in product(range(3), repeat=2):
            t[:,3*i:3*i+3,3*j:3*j+3] = feature_numerators(np.outer(I[i],I[j]),b,c)
        assert np.array_equal(t, t.transpose(0,2,1))
        samples.append(t)
    return np.array(samples)


def polar_lagrange(k, points):
    roots = [j for j in range(5) if j != k]
    # Polarize the four affine factors by averaging over distinct assignments.
    from itertools import permutations
    return sum(prod(x-j for x,j in zip(points, order)) for order in permutations(roots)) / (24*prod(k-j for j in roots))


def controls(n):
    samples = choi_samples()
    result = []
    for cell in range(n):
        for j in range(5):
            if j == 0 and cell:
                continue
            points = [F(cell,n)]*(4-j)+[F(cell+1,n)]*j
            weights = [polar_lagrange(k, points)/18 for k in range(5)]
            result.append(sum(w*s for w,s in zip(weights,samples)))
    return result


def pt(a):
    return a.reshape(3,3,3,3).transpose(2,1,0,3).reshape(9,9)


def cvx_pt(a):
    import cvxpy as cp
    return cp.bmat([[a[j*3:j*3+3,i*3:i*3+3] for j in range(3)] for i in range(3)])


def optimize(cs):
    import cvxpy as cp
    par = cp.Variable(7)
    cons = [np.array(NORMAL,float)@par == 1]
    for control in cs:
        c = sum(float_mat*par[i] for i,float_mat in enumerate(np.array(control,float)))
        y = cp.Variable((9,9), symmetric=True)
        cons.extend([y >> 0, c-cvx_pt(y) >> 0])
    prob = cp.Problem(cp.Maximize(np.array(OBJECTIVE,float)@par),cons)
    prob.solve(solver='CLARABEL')
    print('relaxation',prob.status,prob.value,par.value,flush=True)


def pd(a):
    """Exact symmetric Schur complements."""
    assert np.array_equal(a,a.T)
    while len(a):
        d=a[0,0]
        if d<=0:
            return False
        a=a[1:,1:]-np.outer(a[1:,0],a[0,1:])/d
    return True


def propose(cs, par):
    import cvxpy as cp
    y = cp.Variable((9, 9), symmetric=True)
    m = cp.Variable()
    c = cp.Parameter((9, 9), symmetric=True)
    prob = cp.Problem(cp.Maximize(m), [y-m*np.eye(9) >> 0,
                                      c-cvx_pt(y)-m*np.eye(9) >> 0])
    for control in cs:
        exact = sum(a*b for a,b in zip(par,control))
        c.value = np.array(exact,float)
        prob.solve(solver='CLARABEL')
        if y.value is None:
            raise RuntimeError('no proposal')
        rounded = np.rint((y.value+y.value.T)*2**29).astype('int64')
        yield tuple(int(rounded[i,j]) for i in range(9) for j in range(i,9))


def verify(cs, par, witnesses):
    assert sum(a*b for a,b in zip(NORMAL,par)) == 1
    target = sum(a*b for a,b in zip(OBJECTIVE,par))
    assert len(cs) == len(witnesses)
    for k, (control, row) in enumerate(zip(cs, witnesses)):
        assert len(row) == 45 and all(type(v) is int for v in row)
        y = np.empty((9,9), dtype=object)
        for (i,j), v in zip(((i,j) for i in range(9) for j in range(i,9)),row):
            y[i,j] = y[j,i] = F(v,2**30)
        exact = sum(a*b for a,b in zip(par,control))
        if not (pd(y) and pd(exact-pt(y))):
            raise RuntimeError(f'uncertified control {k}')
    print('EXACT',len(cs),'controls, visibility',target,flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--cells',type=int,default=16)
    parser.add_argument('--optimize',action='store_true')
    parser.add_argument('--regenerate',action='store_true')
    args = parser.parse_args()
    assert not args.optimize or not args.regenerate
    cs = controls(args.cells)
    if args.optimize:
        optimize(cs)
    elif args.regenerate:
        rows = list(propose(cs, PARAMETERS))
        verify(cs, PARAMETERS, rows)
        from pathlib import Path
        with Path('codex_round4_witness.py').open('x') as out:
            print('"""Exact upper triangles of 9x9 SDP witnesses, in units of 2**-30."""',file=out)
            print('WITNESSES = (',file=out)
            for row in rows:
                print('    ' + repr(row) + ',',file=out)
            print(')',file=out)
    else:
        from codex_round4_witness import WITNESSES
        verify(cs, PARAMETERS, WITNESSES)
