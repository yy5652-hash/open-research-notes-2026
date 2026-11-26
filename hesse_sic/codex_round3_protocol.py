"""Independent, exact enumeration of the two-stage 1/2 simulation on sample frames.

Complex matrices are represented by 2-by-2 real blocks at each entry. The
general proof is algebraic. These finite tests exercise the actual labelled
branches, including rank-deficient cases.
"""
from flint import fmpq as Q, fmpq_mat as Mat


def eye(n):
    return Mat([[int(i == j) for j in range(n)] for i in range(n)])


I = eye(6)


def trace(a):
    return sum(a[i, i] for i in range(6))/2


def sample(n):
    if n == 3:
        v = I
    else:
        x = Mat(6, 2*(n-3))
        for i in range(3):
            for j in range(n-3):
                a = Q(((i+3)*(j+5)+2*i) % 11-5, 19)
                b = Q(((i+1)*(j+3)+i*j) % 7-3, 17)
                x[2*i, 2*j], x[2*i, 2*j+1] = a, -b
                x[2*i+1, 2*j], x[2*i+1, 2*j+1] = b, a
        g = x*x.transpose()
        core = (I+g).solve(I-g)
        rest = (I+g).solve(2*x)
        v = Mat([[core[i, j] if j < 6 else rest[i, j-6]
                  for j in range(2*n)] for i in range(6)])
    assert v*v.transpose() == I
    out = []
    for j in range(n):
        u = Mat([[v[i, 2*j], v[i, 2*j+1]] for i in range(6)])
        out.append(u*u.transpose())
    return out


def check(effects):
    marginals = [Mat(6, 6) for _ in effects]
    total = Q(0)
    for i, effect in enumerate(effects):
        w = trace(effect)
        if not w:
            continue
        p = effect/w
        q = I-p
        for j, ej in enumerate(effects):
            b = q*ej*q
            weight = trace(b)
            if not weight:
                continue
            r = b/weight
            last = q-r
            assert p*p == p and r*r == r and last*last == last
            assert p*r == Mat(6, 6) and r*last == Mat(6, 6)
            mass = w*weight/6
            total += mass
            marginals[i] += mass*p
            marginals[j] += mass*r
            probs = [trace(p*ek) for ek in effects]
            assert sum(probs) == 1 and min(probs) >= 0
            for k, prob in enumerate(probs):
                marginals[k] += (mass*prob)*last
    assert total == 1
    assert all(a == e/2 + trace(e)*I/6 for a, e in zip(marginals, effects))


if __name__ == '__main__':
    for n in (3, 4, 5, 9):
        check(sample(n))
    f = sample(5)
    check([f[0]/3, 2*f[0]/3, *f[1:], Mat(6, 6)])
    print("EXACT half-visibility protocol: all five frame tests passed")
