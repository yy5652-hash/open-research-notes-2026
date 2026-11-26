"""Finite exact and numerical checks for CODEX_ROUND5.md."""
from fractions import Fraction
from itertools import combinations

import numpy as np


SIZE = 16
SITES = tuple(range(4))
PAIRS = tuple(combinations(SITES, 2))
OPEN_RANKS = (2, 3, 4)


def density(vectors):
    return vectors[..., :, None] * vectors[..., None, :].conj()


def reductions(states, sites):
    rest = tuple(site for site in SITES if site not in sites)
    order = sites + rest + tuple(4 + site for site in sites + rest)
    axes = (0,) + tuple(axis + 1 for axis in order)
    dimension = 2 ** len(sites)
    traced = SIZE // dimension
    tensor = states.reshape((-1,) + (2,) * 8).transpose(axes)
    reduced = np.trace(
        tensor.reshape(-1, dimension, traced, dimension, traced), axis1=2, axis2=4
    )
    embedded = reduced[:, :, None, :, None] * np.eye(traced)[None, None, :, None, :]
    restored = embedded.reshape((-1,) + (2,) * 8).transpose(np.argsort(axes))
    return reduced, restored.reshape(-1, SIZE, SIZE)


def layer(states, order):
    return sum(reductions(states, sites)[1] for sites in combinations(SITES, order))


def integer_reductions(matrix):
    """Bit-mask partial traces and lifts using only bounded integer operations."""
    indices = np.arange(SIZE)
    for count in (1, 2, 3):
        total = np.zeros_like(matrix)
        reduced = {}
        for sites in combinations(SITES, count):
            mask = sum(1 << site for site in sites)
            kept = indices[(indices & mask) == indices]
            rest = indices[(indices & mask) == 0]
            block = sum(matrix[np.ix_(kept | word, kept | word)] for word in rest)
            reduced[sites] = block
            for word in rest:
                total[np.ix_(kept | word, kept | word)] += block
        yield total, reduced


def squared_size(real, imag):
    return int(np.sum(real * real + imag * imag))


def exact_checks():
    rng = np.random.default_rng(654503)
    states = [(rng.integers(-4, 5, SIZE), rng.integers(-4, 5, SIZE)) for _ in range(24)]
    dicke = np.array([5 if i == 0 else 2 if i.bit_count() == 2 else 0 for i in range(SIZE)])
    states += [(np.eye(SIZE, dtype=np.int64)[0], np.zeros(SIZE, dtype=np.int64))]
    states += [(dicke, np.zeros(SIZE, dtype=np.int64))]
    signs = np.array([(-1) ** word.bit_count() for word in range(SIZE)])
    ranks_checked = 0
    for real, imag in states:
        norm = squared_size(real, imag)
        raw_real = np.outer(real, real) + np.outer(imag, imag)
        raw_imag = np.outer(imag, real) - np.outer(real, imag)
        lr, li = list(integer_reductions(raw_real)), list(integer_reductions(raw_imag))
        local_purity = sum(
            squared_size(lr[0][1][(i,)], li[0][1][(i,)]) for i in SITES
        )
        a1 = Fraction(2 * local_purity, norm * norm) - 4
        spin_real = int(np.sum(signs * (real * real[::-1] - imag * imag[::-1])))
        spin_imag = int(np.sum(signs * (real * imag[::-1] + imag * real[::-1])))
        tau = Fraction(spin_real**2 + spin_imag**2, norm * norm)
        pairs_purity = sum(
            squared_size(lr[1][1][(0, j)], li[1][1][(0, j)]) for j in (1, 2, 3)
        )
        assert 3 - Fraction(pairs_purity, norm * norm) == (4 - a1 - tau) / 2
        assert Fraction(squared_size(lr[2][0], li[2][0]), norm * norm) == 8 + 3*a1 + 2*tau
        if real is dicke:
            assert a1 == Fraction(2500, 2401) and tau == Fraction(576, 2401)
            assert Fraction(4, 5) < a1 and 3*a1 + 2*tau - a1*a1/4 < 4

        # Integer numerator of a real orthogonal Householder matrix.
        u = rng.integers(1, 5, SIZE)
        divisor = int(u @ u)
        house = divisor * np.eye(SIZE, dtype=np.int64) - 2 * np.outer(u, u)
        assert np.array_equal(house.T @ house, divisor**2 * np.eye(SIZE, dtype=np.int64))
        for rank in OPEN_RANKS:
            constant = 2*rank + 12
            x = Fraction(constant, constant - 1)
            perm = rng.permutation(SIZE)
            hamming_prefix = sorted(range(SIZE), key=int.bit_count)[:rank]
            for columns, denominator in (
                (house[:, perm[:rank]], divisor**2),
                (np.eye(SIZE, dtype=np.int64)[:, hamming_prefix], 1),
            ):
                numerator = columns @ columns.T
                total = denominator * norm
                traces = [
                    Fraction(int(np.sum(numerator * lr[j][0])), total) for j in range(3)
                ]
                overlap = Fraction(int(np.sum(numerator * raw_real)), total)
                d1 = 3*rank + 1 - traces[0]
                d2 = 3*rank + 3 - traces[1]
                assert 0 <= d1 <= constant * d2
                tested = rank + x*traces[0] + x**2*traces[1] + x**3*traces[2] + x**4*overlap
                assert tested <= (1+x)**4 + (rank-1)*(1+x)**3
                ranks_checked += 1

    # Signless Laplacian certificate for every simple graph on four vertices.
    for mask in range(1 << len(PAIRS)):
        edges = [pair for j, pair in enumerate(PAIRS) if mask & (1 << j)]
        for edge in edges:
            row_sum = sum(len(set(edge) & set(other)) for other in edges)
            assert row_sum <= 1 + len(edges)
    print(f"Exact: {len(states)} swap and moment identities, {ranks_checked} projected "
          "comparisons at rank endpoints, 64 edge graphs.")


def normalize(vectors):
    return vectors / np.linalg.norm(vectors, axis=-1, keepdims=True)


def top_prefix(matrices):
    return np.linalg.eigvalsh(matrices)[:, ::-1].cumsum(axis=1)


def numerical_checks():
    rng = np.random.default_rng(557104)
    def gaussian(count, dimension):
        return rng.normal(size=(count, dimension)) + 1j * rng.normal(size=(count, dimension))

    product = np.eye(SIZE)[0]
    vectors = normalize(np.vstack([
        product, gaussian(4096, SIZE),
        *(product + amplitude * gaussian(768, SIZE) for amplitude in (1e-5, 1e-3, 0.03, 0.2)),
    ]))
    states = density(vectors)
    r1, r2, w = (layer(states, order) for order in (1, 2, 3))
    worst_gap = -np.inf
    worst_ratio_check = -np.inf
    for rank in OPEN_RANKS:
        constant = 2*rank + 12
        objective = constant * r2 - r1
        deficit_gap = top_prefix(objective)[:, rank-1] - (constant*(3*rank+3) - (3*rank+1))
        worst_ratio_check = max(worst_ratio_check, deficit_gap.max())
        x = constant / (constant - 1)
        output = np.eye(SIZE) + x*r1 + x*x*r2 + x**3*w + x**4*states
        expected = (1+x)**4 + (rank-1)*(1+x)**3
        worst_gap = max(worst_gap, (top_prefix(output)[:, rank-1] - expected).max())
    assert worst_ratio_check < 3e-12 and worst_gap < 3e-12

    # Alternate two exact variational maximizers in floating point, to attack
    # the stronger conjecture K_k(R_2-R_1) <= 2.
    peaks = []
    for rank in OPEN_RANKS:
        trial = normalize(np.vstack([gaussian(64, SIZE), product + 0.02*gaussian(64, SIZE)]))
        for _ in range(32):
            states = density(trial)
            _, eigenvectors = np.linalg.eigh(layer(states, 2) - layer(states, 1))
            basis = eigenvectors[:, :, -rank:]
            projections = basis @ basis.conj().transpose(0, 2, 1)
            _, dual = np.linalg.eigh(layer(projections, 2) - layer(projections, 1))
            trial = dual[:, :, -1]
        states = density(trial)
        peaks.append(top_prefix(layer(states, 2) - layer(states, 1))[:, rank-1].max())

    magic = np.array([[1j, 1, 0, 0], [0, 0, 1, 1j], [0, 0, 1, -1j], [1j, -1, 0, 0]]) / np.sqrt(2)
    coeff = normalize(np.vstack([gaussian(1024, 4), [1, 1, 0, 0]]))
    diagonal = np.kron(magic, magic)[:, [0, 5, 10, 15]]
    triple = layer(density(coeff @ diagonal.T), 3)
    exact_structure = [np.full(len(coeff), 2.0)] + [np.zeros(len(coeff)) for _ in range(3)]
    for i, j in PAIRS:
        middle = abs(coeff[:, i])**2 + abs(coeff[:, j])**2
        split = 2*(coeff[:, i] * coeff[:, j].conj()).real
        exact_structure += [middle + split, middle - split]
    value = np.linalg.eigvalsh(triple)
    residual = np.max(abs(value - np.sort(np.array(exact_structure).T, axis=1)))
    assert residual < 2e-13
    assert np.maximum(value - 1, 0).sum(axis=1).max() < 2 + 2e-13
    print(f"Numerical: {len(vectors)} states, endpoint excess {worst_gap:.3g}, "
          f"deficit excess {worst_ratio_check:.3g}, {len(coeff)} block spectra, "
          f"spectral residual {residual:.3g}.")
    print("Alternating search, R2-R1 rank 2–4 maxima: " + ", ".join(f"{p:.13g}" for p in peaks))


if __name__ == "__main__":
    exact_checks()
    numerical_checks()
