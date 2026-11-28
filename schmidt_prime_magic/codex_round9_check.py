"""Exact cube, support-rearrangement and orbit checks for round 9."""

from collections import defaultdict
from itertools import combinations, combinations_with_replacement, product
from random import Random

from codex_round8_check import (
    add, best_alignment, correlation_score, gram_score, orbit_entries,
    random_frame, rotate_rows, sub,
)


def cube_score(entries, p):
    """Sum signed real cube monomials directly with integer arithmetic."""
    total = 0
    for x, y, z, w in product(entries, repeat=4):
        a, b, c = (sub(point, x, p) for point in (y, z, w))
        face = add(y, b, p)
        other = (
            entries.get(face, 0) * entries.get(add(y, c, p), 0)
            * entries.get(add(z, c, p), 0) * entries.get(add(face, c, p), 0)
        )
        total += entries[x] * entries[y] * entries[z] * entries[w] * other
    return total


def collisions(slots, p):
    by_sum = defaultdict(list)
    for x, y in combinations_with_replacement(slots, 2):
        by_sum[(x + y) % p].append((x, y))
    return [pair for pairs in by_sum.values() for pair in combinations(pairs, 2)]


def baseline(values):
    return sum(x**4 for x in values) + 6 * sum(x*x*y*y for x, y in combinations(values, 2))


def support_score(values, collision):
    score = baseline(list(values.values()))
    if collision is None:
        return score
    first, second = collision
    if second[0] == second[1]:
        first, second = second, first
    if first[0] == first[1]:
        return score + 12 * values[first[0]]**2 * values[second[0]] * values[second[1]]
    x, y, z, w = (values[i] for i in first + second)
    return score + 24 * x*y*z*w


def aligned_entries(slots, amplitudes):
    return {(i, i): x for i, x in zip(slots, amplitudes) if x}


def rotated_frame(p, slots, moves, cosine=4, sine=3, denominator=5):
    matrix = [[int(i == j) for j in slots] for i in range(p)]
    for i, j in moves:
        for k, row in enumerate(matrix):
            if k != i and k != j:
                matrix[k] = [denominator * value for value in row]
        rotate_rows(matrix, i, j, cosine, sine, 1)
    return matrix


def diagonal_gradient(entries, p):
    gradient = [0] * p
    for x, a, b, c in product(range(p), repeat=4):
        cube = [(x + i*a + j*b + k*c) % p for i, j, k in product(range(2), repeat=3)]
        for omitted, site in enumerate(cube):
            term = 1
            for index, vertex in enumerate(cube):
                if index != omitted:
                    term *= entries.get((vertex, vertex), 0)
            gradient[site] += term
    return gradient


def exact():
    triples = 0
    for p in (5, 7, 11):
        for slots in combinations(range(p), 3):
            relation = collisions(slots, p)
            assert len(relation) <= 1
            amplitudes = [2, 3, 5]
            entries = aligned_entries(slots, amplitudes)
            q = dict(zip(slots, (x*x for x in amplitudes)))
            assert cube_score(entries, p) == correlation_score(entries, p)
            assert correlation_score(entries, p) == support_score(q, next(iter(relation), None))
            triples += 1

    cases = (
        (5, (0, 1, 2)), (7, (0, 1, 3)), (11, (0, 1, 2, 5)),
        (11, (0, 1, 3, 4)), (13, (0, 1, 3, 9)),
    )
    orbit_count = cube_count = 0
    for p, slots in cases:
        relation = collisions(slots, p)
        assert len(relation) <= 1
        collision = next(iter(relation), None)
        order = slots
        if collision:
            first, second = collision
            if second[0] == second[1]:
                first, second = second, first
            order = tuple(dict.fromkeys(first + second + slots))
        left_moves = [(slots[0], slots[1]), (slots[1], slots[-1])]
        outside = next(i for i in range(p) if i not in slots)
        right_moves = [(slots[0], outside), (outside, slots[-1]), (slots[0], slots[1])]
        left = rotated_frame(p, slots, left_moves)
        right = rotated_frame(p, slots, right_moves)
        for index, spec in enumerate(([7, 5, 3, 2], [7, 7, 7, 7], [8, 3, 1, 0])):
            amplitudes = spec[:len(slots)]
            q = dict(zip(order, (x*x for x in amplitudes)))
            target = support_score(q, collision)
            assert target == correlation_score(aligned_entries(order, amplitudes), p)
            for right_frame, scale in ((left, 5**4), (right, 5**5)):
                entries = orbit_entries(left, right_frame, amplitudes)
                value = correlation_score(entries, p)
                assert value == gram_score(entries, p)
                assert value <= target * scale**8
                if index == 0:
                    assert value == cube_score(entries, p)
                    cube_count += 1
                orbit_count += 1

    traps = planes = 0
    for p, slots in ((7, (0, 1, 3)), (13, (0, 1, 3, 9))):
        assert not collisions(slots, p)
        for spec in ([5, 3, 2, 1], [4, 4, 2, 2]):
            amplitudes = spec[:len(slots)]
            aligned = aligned_entries(slots, amplitudes)
            values = [aligned.get((i, i), 0) for i in range(p)]
            gradient = diagonal_gradient(aligned, p)
            score = correlation_score(aligned, p)
            assert score < best_alignment(amplitudes, p)
            for i, j in combinations(range(p), 2):
                if values[i] == values[j]:
                    continue
                assert (values[i] - values[j]) * (gradient[i] - gradient[j]) > 0
                basis = rotated_frame(p, slots, [(i, j)], 9999, 200, 10001)
                matrix = orbit_entries(basis, basis, amplitudes)
                assert correlation_score(matrix, p) < score * 10001**16
                planes += 1
            traps += 1
    print(f"exact: {triples} triple formulas, {orbit_count} restricted orbit inequalities, "
          f"{cube_count} three-way orbit score checks, {traps} Sidon traps, {planes} plane checks")


def screen():
    rng = Random(901305)
    excesses = []
    for p in (5, 7, 11):
        for rank in (3, 4):
            for _ in range(12):
                amplitudes = sorted((rng.uniform(0.2, 1.0) for _ in range(rank)), reverse=True)
                target = best_alignment(amplitudes, p)
                left = random_frame(p, rank, 0.85, rng, p)
                right = random_frame(p, rank, 0.85, rng, p)
                for right_frame in (left, right):
                    value = correlation_score(orbit_entries(left, right_frame, amplitudes), p)
                    excesses.append((value - target) / sum(x*x for x in amplitudes)**4)
    print(f"screen: {len(excesses)} orbit scores, largest normalized excess {max(excesses):.8g}")


if __name__ == "__main__":
    screen()
    exact()
