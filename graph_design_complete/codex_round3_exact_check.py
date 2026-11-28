"""Rational spot checks of the large-q CP-order proof."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import factorial, prod


def inverse(matrix):
    size = len(matrix)
    rows = [
        list(row) + [F(i == j) for j in range(size)]
        for i, row in enumerate(matrix)
    ]
    for j in range(size):
        pivot = rows[j][j]
        assert pivot
        rows[j] = [entry / pivot for entry in rows[j]]
        for i in range(size):
            if i != j:
                factor = rows[i][j]
                rows[i] = [a - factor * b for a, b in zip(rows[i], rows[j])]
    return [row[size:] for row in rows]


def cycle_count(a, b):
    move = dict(zip(a, b))
    seen = set()
    count = 0
    for i in move:
        if i not in seen:
            count += 1
            while i not in seen:
                seen.add(i)
                i = move[i]
    return count


def partitions(total, cap):
    if total == 0:
        yield ()
    for first in range(min(total, cap), 0, -1):
        for rest in partitions(total - first, first):
            yield (first,) + rest


def check_initialized(q, t, edges):
    """Construct the s=2 frame coefficients and both rigorous error bounds."""
    labels = list(permutations(range(t)))
    count = len(labels)
    lengths = [[t - cycle_count(a, b) for b in labels] for a in labels]
    g = [[F(1, q**k) for k in row] for row in lengths]
    single_inverse = inverse(g)
    pair_inverse = inverse([[entry**2 for entry in row] for row in g])
    global_inverse = inverse([[entry**3 for entry in row] for row in g])
    words = [
        w for w in product(range(count), repeat=3)
        if any(w[i] == w[j] for i, j in edges)
    ]
    equal_edges = [sum(w[i] == w[j] for i, j in edges) for w in words]

    c, gram = [], []
    for w in words:
        row = {}
        for a, v in enumerate(words):
            entry = F(0)
            for i, j in edges:
                if w[i] == w[j] and v[i] == v[j]:
                    outside = 3 - i - j
                    entry += pair_inverse[w[i]][v[i]] * single_inverse[w[outside]][v[outside]]
            if entry:
                row[a] = entry / len(edges)
        c.append(row)
        gram.append([prod(g[i][j] for i, j in zip(w, v)) for v in words])

    cg = [
        [sum(weight * gram[j][k] for j, weight in row.items()) for k in range(len(words))]
        for row in c
    ]
    entry_sum = F(0)
    bell_numerator = F(0)
    for i, w in enumerate(words):
        for j, v in enumerate(words):
            entry = sum(cg[i][k] * weight for k, weight in c[j].items())
            if len(set(w)) == len(set(v)) == 1:
                entry -= global_inverse[w[0]][v[0]]
            entry_sum += abs(entry)
            bell_numerator += entry * gram[i][j]

    dimension = q**3
    haar_min = min(
        F(factorial(t) * dimension**t, prod(dimension + j - i
            for i, width in enumerate(shape) for j in range(width)))
        for shape in partitions(t, t)
    )
    bell = bell_numerator / count
    upper = entry_sum / haar_min
    limit = (sum(F(matches, len(edges))**2 for matches in equal_edges) - count) / count
    assert 0 < bell <= upper
    return bell, upper, limit


def parity_error(q, edges):
    """Independently evaluate the exact t=2 Choi error after two edge gates."""
    ranks = [q*(q+1)//2, q*(q-1)//2]
    masses = [prod(ranks[(word >> i) & 1] for i in range(3)) for word in range(8)]
    transition = [[F(0) for _ in masses] for _ in masses]
    for word, mass in enumerate(masses):
        for i, j in edges:
            flipped = word ^ (1 << i) ^ (1 << j)
            denominator = (mass + masses[flipped]) * len(edges)
            transition[word][word] += F(mass, denominator)
            transition[word][flipped] += F(masses[flipped], denominator)
    return max(
        sum(transition[i][j] * transition[j][i] for j in range(8)) *
        F(sum(mass for j, mass in enumerate(masses) if (i ^ j).bit_count() % 2 == 0), masses[i]) - 1
        for i in range(8)
    )


def exact_coverage_check(n, q, s, edges):
    """Compare exact t=1 moment generating function with full edge histories."""
    indicators = [sum(1 << i for i in edge) for edge in edges]
    full = (1 << n) - 1
    weighted_count = 0
    for history in product(indicators, repeat=s):
        covered = 0
        for edge in history:
            covered |= edge
        weighted_count += q**(2 * (n - covered.bit_count()))
    from_histories = F(weighted_count, len(edges)**s)
    from_subsets = sum(
        (q*q-1)**u.bit_count() *
        F(sum(not edge & u for edge in indicators), len(edges))**s
        for u in range(full+1)
    )
    assert from_histories == from_subsets
    return from_subsets - 1


def strict_raw_coefficient_check(n, edges):
    baseline = F(n-2, n)
    rates = {}
    for size in range(1, n-1):
        rates[size] = max(
            F(sum(i not in u and j not in u for i, j in edges), len(edges))
            for u in combinations(range(n), size)
        )
    assert rates[1] >= baseline
    return any(rate > baseline**size for size, rate in rates.items()), rates


def main():
    triangle = list(combinations(range(3), 2))
    path = [(0, 1), (1, 2)]
    for t, q, edges in [(2, 2, triangle), (3, 3, triangle), (3, 300, triangle), (3, 300, path)]:
        bell, upper, limit = check_initialized(q, t, edges)
        assert limit == F(factorial(t)-1, len(edges))
        if q == 300:
            assert max(abs(bell-limit), abs(upper-limit)) < F(1, 10)
        if t == 2:
            actual = parity_error(q, edges)
            assert bell <= actual <= upper
            print("Independent t=2 parity error:", actual)
        print("initialized", t, q, len(edges), *(f"{float(x):.8f}" for x in (bell, upper, limit)))

    for q in (2, 5):
        for s in range(1, 6):
            assert exact_coverage_check(3, q, s, triangle) <= exact_coverage_check(3, q, s, path)

    complete = list(combinations(range(6), 2))
    octahedral = [edge for edge in complete if edge not in [(0, 1), (2, 3), (4, 5)]]
    cycle = [(i, (i+1) % 6) for i in range(6)]
    assert strict_raw_coefficient_check(6, complete)[0] is False
    assert strict_raw_coefficient_check(6, octahedral)[0] is False
    assert strict_raw_coefficient_check(6, cycle)[0] is True
    assert strict_raw_coefficient_check(6, cycle)[1][2] == F(1, 2)
    print("Exact history identity (10 checks) and subset-rate comparisons passed.")


if __name__ == "__main__":
    main()
