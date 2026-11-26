"""Ordinary positive-herald completions with any perpendicular opposite pair."""
from itertools import combinations
from pathlib import Path

from flint import ctx
from codex2_tangent_boxes import ONE, cross, dot, herm, lin, polar, sqrt_pair, tri
from codex2_zero_herald import isolate, orbit, setup

ctx.prec = 320


def normalized(row):
    pivot = max(row, key=lambda x: float(abs(x).lower()))
    assert not pivot.contains(0)
    return [x / pivot for x in row]


def candidates(param, box):
    _, beta, cols = param
    x, y = box[:2]
    P, Q = lin(cols, [x, y, ONE]), lin(cols, [beta*x, -beta*y, x*x])
    D, A, B = map(normalized, (cross(P, Q), polar(P, P), polar(Q, Q)))
    R, U, V = cross(A, B), cross(B, D), cross(D, A)
    assert not dot(D, R).contains(0)
    md, ma, mb = 6*tri(R, U, V), 3*tri(U, U, V), 3*tri(U, V, V)
    ca, cb = 3*tri(V, R, R), 3*tri(U, R, R)
    d, g, h = herm(D, D).real, herm(A, D), herm(B, D)
    assert all(not x.contains(0) for x in (ma, mb, ca, cb, g, h))
    for p in (-d/g, (md/2 + cb*d/h)/ca):
        q = (md/2 - ca*p)/cb
        H, J = sqrt_pair(p*p - ma/ca), sqrt_pair(q*q - mb/cb)
        assert not H.contains(0) and not J.contains(0)
        m = []
        for direction, avg, root, coef in ((A, p, H, cb), (B, q, J, ca)):
            for sign in (1, -1):
                m.append([(-2*sign*root/coef)*(u+(avg+sign*root)*v)
                          for u, v in zip(D, direction)])
        # Check independently that the reconstructed cubic is the target ray.
        test = [(i,j,1) for i in range(4) for j in range(4-i)]
        from math import prod
        f = [sum(prod(dot(row,z) for t,row in enumerate(m) if t != k)
                 for k in range(4)) for z in test]
        target = [tri(z,z,z) for z in test]
        pivot = max(range(10), key=lambda i: float(abs(target[i]).lower()))
        assert not f[pivot].contains(0)
        assert all((u*target[pivot]-v*f[pivot]).contains(0) for u,v in zip(f,target))
        yield m


def reject(m):
    scale = max(1, max(int(float(abs(z).upper()))+1 for row in m for z in row))
    m = [[z/scale for z in row] for row in m]
    h = [[herm(a,b) for b in m] for a in m]
    faces = []
    for i,j in combinations(range(4),2):
        k,l = [v for v in range(4) if v not in (i,j)]
        faces.append((h[i][k]*h[j][l]-h[i][l]*h[j][k],
                      h[i][k]+h[j][l]-h[i][l]-h[j][k]))
    # Normalized eliminants for two affine equations in the same scale.
    vals = [abs(a*d-b*c)/(1+abs(a*d)+abs(b*c)) for (a,b),(c,d) in combinations(faces,2)]
    best = max(x.lower() for x in vals)
    assert best > 0
    return best


def main():
    seed_text = Path(__file__).with_name('CODEX_ROUND2.md').read_text()
    seed_text = seed_text.split('<!-- vertex orbit seeds -->')[1].split('~~~')[1]
    for ti, param in enumerate(setup()):
        boxes = []
        for row in seed_text.strip().splitlines():
            kind, *vals = row.split()
            if int(kind) != ti:
                continue
            seed = [complex(float(a),float(b)) for a,b in zip(vals[::2],vals[1::2])]
            for v in orbit(param,seed):
                box = isolate(param,v)
                assert box is not None
                if not any(all(a.overlaps(b) for a,b in zip(box,old)) for old in boxes):
                    boxes.append(box)
        assert len(boxes) == 18
        keep = [v for v in boxes if all(v[i].conjugate().overlaps(v[i+2]) for i in (0,1))]
        values = [reject(m) for v in keep for m in candidates(param,v)]
        print(ti, 'isolated',len(boxes),'retained',len(keep),'ordered candidates',len(values),
              'normalized minor obstruction >', min(values).lower().str(8))


if __name__ == '__main__':
    main()
