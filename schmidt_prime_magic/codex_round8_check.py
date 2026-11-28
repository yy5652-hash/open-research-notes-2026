"""Exact identities and deterministic floating-point screens for round 8."""
from collections import defaultdict
from fractions import Fraction
from itertools import permutations
from math import cos, sin, sqrt
from random import Random
from sys import argv


def add(x, y, d):
    return ((x[0] + y[0]) % d, (x[1] + y[1]) % d)


def sub(x, y, d):
    return ((x[0] - y[0]) % d, (x[1] - y[1]) % d)


def abs2(value):
    return (value * value.conjugate()).real


def gram_score(f, d):
    """Two-copy score, with reversible shifts to avoid dividing by two."""
    rows = defaultdict(dict)
    for x, fx in f.items():
        for y, fy in f.items():
            rows[add(x, y, d)][sub(x, y, d)] = fx * fy
    gram = defaultdict(int)
    for row in rows.values():
        for r, value_r in row.items():
            for s, value_s in row.items():
                gram[r, s] += value_r.conjugate() * value_s
    return sum(map(abs2, gram.values()))


def correlation_score(f, d):
    """Independent clock Parseval evaluation by displacement autocorrelation."""
    shifts = defaultdict(dict)
    for x, fx in f.items():
        for y, fy in f.items():
            shifts[sub(y, x, d)][x] = fy * fx.conjugate()
    total = 0
    for row in shifts.values():
        correlation = defaultdict(int)
        for x, fx in row.items():
            for y, fy in row.items():
                correlation[sub(y, x, d)] += fx * fy.conjugate()
        total += sum(map(abs2, correlation.values()))
    return total


def diagonal(values):
    return {(i, i): value for i, value in enumerate(values) if value != 0}


def best_alignment(amplitudes, d):
    # Every ordered pair of distinct positions is affinely equivalent to (0,1).
    best = 0
    for slots in permutations(range(2, d), len(amplitudes) - 2):
        f = {(0, 0): amplitudes[0], (1, 1): amplitudes[1]}
        f.update({(i, i): value for i, value in zip(slots, amplitudes[2:]) if value})
        best = max(best, correlation_score(f, d))
    return best


def rotate_rows(matrix, i, j, cosine, sine, phase):
    for k in range(len(matrix[0])):
        x, y = matrix[i][k], matrix[j][k]
        matrix[i][k] = cosine * x - sine * phase.conjugate() * y
        matrix[j][k] = sine * phase * x + cosine * y


def orbit_entries(left, right, amplitudes):
    entries = {}
    for i, left_row in enumerate(left):
        for j, right_row in enumerate(right):
            value = sum(a * x * y.conjugate() for a, x, y in zip(amplitudes, left_row, right_row))
            if value:
                entries[i, j] = value
    return entries


def frame(d, rank):
    return [[int(i == j) for j in range(rank)] for i in range(d)]


def random_frame(d, rank, strength, rng, slots):
    result = frame(d, rank)
    blocks = (range(2), range(2, slots), range(slots))
    for block in blocks:
        for _ in range(5):
            first, second = rng.sample(block, 2)
            angle = rng.uniform(-1, 1) * (strength if block == blocks[2] else 1.2)
            phase_angle = rng.uniform(0, 6.28)
            phase = complex(cos(phase_angle), sin(phase_angle))
            rotate_rows(result, first, second, cos(angle), sin(angle), phase)
    return result


def screen():
    rng = Random(812083)
    cases = 0
    maximum_excess = float("-inf")
    largest_disagreement = 0.0
    for d in (5, 7, 11):
        ranks = (3, 4, 5) if d == 5 else (3, 4)
        for rank in ranks:
            for b in (1.0, 0.99, 0.6, 0.25):
                for c in (0.04 * b, 0.006 * b, 0.0003 * b):
                    tail = sorted([c] + [c * rng.random() for _ in range(rank - 3)], reverse=True)
                    spec = [1.0, b] + tail
                    norm = sqrt(sum(x * x for x in spec))
                    spec = [x / norm for x in spec]
                    target = best_alignment(spec, d)
                    for strength in (1.0, 0.07, c):
                        left = random_frame(d, rank, strength, rng, min(d, rank + 1))
                        right = random_frame(d, rank, strength, rng, min(d, rank + 1))
                        for right_frame in (left, right):
                            f = orbit_entries(left, right_frame, spec)
                            via_gram = gram_score(f, d)
                            via_correlation = correlation_score(f, d)
                            largest_disagreement = max(largest_disagreement, abs(via_gram - via_correlation))
                            maximum_excess = max(maximum_excess, via_gram - target)
                            cases += 1
    print(f"screen: {cases} orbit scores, max excess {maximum_excess:.3g}, "
          f"max independent score disagreement {largest_disagreement:.3g}")
    assert largest_disagreement < 1e-12
    assert maximum_excess < 1e-12


def interpolate(values):
    """Monomial coefficients from equally spaced integer samples."""
    coefficients = [Fraction(0)] * len(values)
    for i, value in enumerate(values):
        basis = [1]
        denominator = 1
        for j in range(len(values)):
            if i == j:
                continue
            extended = [0] * (len(basis) + 1)
            for power, coefficient in enumerate(basis):
                extended[power] -= j * coefficient
                extended[power + 1] += coefficient
            basis = extended
            denominator *= i - j
        for power, coefficient in enumerate(basis):
            coefficients[power] += Fraction(value * coefficient, denominator)
    return coefficients


def check_score(f, d):
    first = gram_score(f, d)
    assert first == correlation_score(f, d)
    return first


def exact():
    rng = Random(870171)
    off_order = tail_quadratic = heavy_split = orbit_count = curvature = 0
    for d in (5, 7, 11):
        for _ in range(5):
            a, b = rng.randrange(1, 8), rng.randrange(1, 8)
            base = {**diagonal([a, b]), (2, 2): rng.randrange(1, 8)}
            off = {ij: rng.choice((-3, -1, 1, 2)) for ij in
                   ((0, 1), (2, 3), (1, 3), (3, 2), (4, 1))}
            polynomial = interpolate([
                check_score(base | {ij: t * x for ij, x in off.items() if t}, d)
                for t in range(9)
            ])
            assert polynomial[1:4] == [0, 0, 0]
            off_order += 1

            q = [rng.randrange(0, 5) for _ in range(d - 2)]
            x, y = q[-1], q[0]
            polynomial = interpolate([check_score(diagonal([a, b] + [t * z for z in q]), d)
                                      for t in range(9)])
            assert polynomial[0] == a**8 + 6 * a**4 * b**4 + b**8
            assert polynomial[1] == 0
            assert polynomial[2] == 12*a**4*b**2*x*x + 12*a**2*b**4*y*y + 8*a**3*b**3*x*y
            tail_quadratic += 1

            s = a + b
            polynomial = interpolate([check_score(diagonal([s+t, s-t]), d) for t in range(9)])
            assert polynomial == [8*s**8, 0, 32*s**6, 0, 176*s**4, 0, 32*s**2, 0, 8]
            heavy_split += 1

            # Rational Givens mixing (0,2), with cosine (1-t^2)/(1+t^2).
            # The score denominator is (1+t^2)^16 for a PSD conjugation.
            norm = a**8 + 6*a**4*b**4 + b**8
            values = []
            for t in range(33):
                den = 1 + t*t
                basis = frame(d, 2)
                basis[1][1] = den
                rotate_rows(basis, 0, 2, 1-t*t, 2*t, 1)
                values.append(check_score(orbit_entries(basis, basis, [a, b]), d))
            polynomial = interpolate(values)
            assert polynomial[0] == norm
            assert polynomial[1] == 0
            # F deficit quadratic is at least the clock-only commutator deficit.
            assert 16 * norm - polynomial[2] >= 8 * a**8
            curvature += 1

        ranks = (3, 4, 5) if d == 5 else (3, 4)
        for rank in ranks:
            for b in (200, 197, 85):
                spec = [200, b, 7, 3, 1][:rank]
                target = best_alignment(spec, d)
                left, right = frame(d, rank), frame(d, rank)
                # Rational rotations, with one common denominator per rotation.
                for basis, moves in ((left, [(0, 1), (2, 3), (1, 4)]),
                                     (right, [(0, 1), (2, 4), (0, 3)])):
                    for i, j in moves:
                        for k, row in enumerate(basis):
                            if k not in (i, j):
                                basis[k] = [5 * z for z in row]
                        rotate_rows(basis, i, j, 4, 3, 1)
                for right_frame in (left, right):
                    assert check_score(orbit_entries(left, right_frame, spec), d) <= target * 5**48
                    orbit_count += 1
    print(f"exact: {off_order} off-diagonal orders, {tail_quadratic} tail quadratics, "
          f"{heavy_split} heavy splits, {curvature} heavy curvatures, {orbit_count} orbit comparisons")


if __name__ == "__main__":
    if "--screen" in argv:
        screen()
    else:
        exact()
