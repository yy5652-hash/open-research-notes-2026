import itertools
import math
from fractions import Fraction

import numpy as np


def amplitudes(rng, count, dim):
    values = rng.standard_normal((count, dim)) + 1j * rng.standard_normal((count, dim))
    return values / np.linalg.norm(values, axis=-1, keepdims=True)


def outer(left, right):
    return left[..., :, None] * right[..., None, :].conj()


def discard_one_sum(matrices, n, sites=None):
    blocks = matrices.reshape(len(matrices), *([2] * (2 * n)))
    total = np.zeros_like(blocks)
    for i in range(1, n + 1) if sites is None else sites:
        reordered = np.moveaxis(blocks, (i, i + n), (-2, -1))
        marginal = np.trace(reordered, axis1=-2, axis2=-1)
        embedded = marginal[..., None, None] * np.eye(2)
        total += np.moveaxis(embedded, (-2, -1), (i, i + n))
    return total.reshape(matrices.shape)


def positive_trace(eigenvalues, shift=0):
    return np.maximum(eigenvalues - shift, 0).sum(axis=-1)


def support_masks(n, w):
    return [sum(1 << i for i in indices) for indices in itertools.combinations(range(n), w)]


def effective_terms(u, n):
    count = len(u)
    gamma = np.zeros(count)
    effective = np.zeros((count, n, n), dtype=complex)
    for w in range(2, n + 1):
        masks = support_masks(n, w)
        mass = (np.abs(u[:, masks]) ** 2).sum(axis=-1)
        gamma += (2 * w - w * w / n) * mass
        contraction = np.zeros((count, n, len(support_masks(n, w - 1))), dtype=complex)
        for j, lower in enumerate(support_masks(n, w - 1)):
            for i in range(n):
                if not lower & (1 << i):
                    contraction[:, i, j] = u[:, lower | (1 << i)]
        gram = contraction @ contraction.conj().swapaxes(-1, -2)
        occupations = gram.diagonal(axis1=-2, axis2=-1)
        effective += (2 if w == 2 else 1) * gram
        effective[:, np.arange(n), np.arange(n)] -= 2 * occupations
    return gamma, effective


def validate_local(rng):
    min_margin, largest_residual = np.inf, 0.0
    for n in range(2, 7):
        dim = 2 ** n
        single = support_masks(n, 1)
        high = [j for j in range(dim) if j.bit_count() >= 2]
        u = np.zeros((64, dim), dtype=complex)
        u[:, high] = amplitudes(rng, len(u), len(high))
        zero = np.eye(1, dim, dtype=complex)
        gamma, effect = effective_terms(u, n)
        cross = discard_one_sum(outer(u, zero) + outer(zero, u), n)
        diagonal = discard_one_sum(outer(u, u) - outer(zero, zero), n)
        ground_shift = diagonal[:, 0, 0] + (np.abs(cross[:, :, 0]) ** 2).sum(axis=-1) / n
        coupling = cross[:, high][:, :, single]
        direct_effect = diagonal[:, single][:, :, single] + coupling.conj().swapaxes(-1, -2) @ coupling
        assert np.max(np.abs(ground_shift + gamma)) < 1e-12
        assert np.max(np.abs(direct_effect - effect)) < 1e-12

        second_order = gamma - positive_trace(np.linalg.eigvalsh(effect))
        assert second_order.min() >= 4 / (n * (n - 1)) - 1e-12
        min_margin = min(min_margin, second_order.min())
        t = 1e-3
        states = np.sqrt(1 - t * t) * zero + t * u
        excess = positive_trace(np.linalg.eigvalsh(discard_one_sum(outer(states, states), n)), 1)
        residual = ((n - 1) - excess) / (t * t) - second_order
        largest_residual = max(largest_residual, np.max(np.abs(residual)))
    assert largest_residual < 0.03
    print(f"Second order: 320 directions, minimum sampled gap {min_margin:.6g}, max finite-step residual {largest_residual:.3g}")


def validate_single_excitation(rng):
    max_excess = -np.inf
    for n in range(2, 8):
        amplit = np.vstack((np.eye(n), amplitudes(rng, 128, n), amplitudes(rng, 128, n) / 20))
        amplit[-128:, 0] += 1
        amplit /= np.linalg.norm(amplit, axis=-1, keepdims=True)
        q = np.abs(amplit) ** 2
        states = np.zeros((len(amplit), 2 ** n), dtype=complex)
        single = support_masks(n, 1)
        states[:, single] = amplit
        layer = discard_one_sum(outer(states, states), n)
        effect_a = (n - 2) * outer(amplit, amplit)
        effect_a[:, np.arange(n), np.arange(n)] += 2 * q - 1
        effect_b = outer(amplit, amplit)
        effect_b[:, np.arange(n), np.arange(n)] -= 2 * q
        ev_a, ev_b = np.linalg.eigvalsh(effect_a), np.linalg.eigvalsh(effect_b)
        assert np.max(ev_a[:, -2]) < 1e-12 and np.max(ev_b[:, -2]) < 1e-12
        assert np.max(ev_b[:, -1] - 2 * (1 - q.max(axis=-1))) < 1e-12
        observed = positive_trace(np.linalg.eigvalsh(layer), 1)
        predicted = positive_trace(ev_a) + positive_trace(ev_b)
        assert np.max(np.abs(observed - predicted)) < 1e-12
        max_excess = max(max_excess, (observed - (n - 1)).max())
    assert max_excess < 1e-12
    print(f"Single excitation: 1563 states, largest excess over the bound {max_excess:.3g}")


def search_four(rng):
    haar = amplitudes(rng, 4096, 16)
    sparse = amplitudes(rng, 2048, 16)
    sparse *= rng.random(sparse.shape) < 0.25
    sparse[:, 0] = haar[:len(sparse), 0]
    sparse /= np.linalg.norm(sparse, axis=-1, keepdims=True)
    near = amplitudes(rng, 2048, 16)
    near[:, [0, 1, 2, 4, 8]] = 0
    near /= np.linalg.norm(near, axis=-1, keepdims=True)
    t = np.geomspace(1e-6, 0.5, len(near))[:, None]
    near *= t
    near[:, 0] = np.sqrt(1 - t[:, 0] ** 2)
    states = np.vstack((haar, sparse, near))
    layer = discard_one_sum(outer(states, states), 4)
    excess = positive_trace(np.linalg.eigvalsh(layer), 1) - 3
    assert excess.max() < 1e-12
    print(f"Four qubits: {len(states)} inputs, largest excess over the bound {excess.max():.3g}")


def validate_pair_cut(rng):
    states = amplitudes(rng, 1024, 16)
    matrix = states.reshape(-1, 4, 4)
    schmidt = np.linalg.eigvalsh(matrix @ matrix.conj().swapaxes(-1, -2))
    pair_sums = np.stack([schmidt[:, i] + schmidt[:, j]
                          for i, j in itertools.combinations(range(4), 2)], axis=-1)
    density = outer(states, states)
    left = discard_one_sum(density, 4, (1, 2)) - density
    right = discard_one_sum(density, 4, (3, 4)) - density
    assert np.max(np.abs(np.linalg.eigvalsh(left)[:, -6:] - np.sort(pair_sums, axis=1))) < 1e-12
    assert np.max(np.abs(np.linalg.eigvalsh(right)[:, -6:] - np.sort(pair_sums, axis=1))) < 1e-12
    mask = schmidt[:, -1] <= 0.5
    assert mask.any()
    assert positive_trace(np.linalg.eigvalsh((left + right)[mask]), 1).max() <= 1 + 1e-12
    print(f"Pair cut: 1024 Schmidt spectrum checks, {mask.sum()} inputs satisfy the spectral criterion")


def alternating_search(rng):
    for identity_weight in (0, 2):
        maxima = []
        for rank in range(1 if identity_weight else 2, 5):
            state = amplitudes(rng, 48, 16)
            for _ in range(96):
                density = outer(state, state)
                layer = discard_one_sum(density, 4) - identity_weight * density
                _, vectors = np.linalg.eigh(layer)
                top = vectors[:, :, -rank:]
                projection = top @ top.conj().swapaxes(-1, -2)
                dual = discard_one_sum(projection, 4) - identity_weight * projection
                _, vectors = np.linalg.eigh(dual)
                state = vectors[:, :, -1]
            density = outer(state, state)
            layer = discard_one_sum(density, 4) - identity_weight * density
            excess = np.linalg.eigvalsh(layer)[:, -rank:].sum(axis=-1) - (rank + 3 - identity_weight)
            maxima.append(excess.max())
        assert max(maxima) < 1e-11
        print(f"Alternating search, identity subtraction {identity_weight}: " + ", ".join(f"{x:.3g}" for x in maxima))


def replace_site(blocks, site, n, d):
    rotated = np.moveaxis(blocks, (site, site + n), (-2, -1))
    marginal = np.trace(rotated, axis1=-2, axis2=-1)
    return np.moveaxis(marginal[..., None, None] * np.eye(d, dtype=int), (-2, -1), (site, site + n))


def polynomial_layers(matrices, n, d):
    coeffs = [matrices.reshape(len(matrices), *([d] * (2 * n)))]
    for site in range(1, n + 1):
        traced = [replace_site(blocks, site, n, d) for blocks in coeffs]
        coeffs = [traced[0], *(traced[k] + coeffs[k-1] for k in range(1, len(traced))), coeffs[-1]]
    return [term.reshape(matrices.shape) for term in coeffs[1:]]


def polynomial_value(coeffs, x):
    return sum(x**k * term for k, term in enumerate(coeffs))


def validate_high_noise(rng):
    maximum_residual = 0.0
    maximum_direct_difference = 0.0
    maximum_sampled_coefficient = -np.inf
    settings = [(3, 2), (4, 2), (5, 2), (2, 3), (3, 3), (3, 4)]
    for n, d in settings:
        dim = d**n
        labels = np.array(list(itertools.product(range(d), repeat=n)))
        weight = (labels != 0).sum(axis=1)
        blocks = [np.flatnonzero(weight == w) for w in range(n + 1)]
        high = np.flatnonzero(weight >= 2)
        zero = np.eye(1, dim, dtype=complex)
        normal = np.zeros((24, dim), dtype=complex)
        normal[:, high] = amplitudes(rng, len(normal), len(high))
        cross = polynomial_layers(outer(normal, zero) + outer(zero, normal), n, d)
        diagonal = polynomial_layers(outer(normal, normal) - outer(zero, zero), n, d)
        t = 1e-3
        state = np.sqrt(1 - t*t) * zero + t * normal
        all_states = np.vstack((zero, state, amplitudes(rng, 24, dim)))
        state_density = outer(all_states, all_states)
        layer = polynomial_layers(state_density, n, d)

        for x in (-0.01, -0.001, 0, 0.001, 0.01):
            retention = x / (d + x)
            b = (1 - retention) / d
            data = state_density.reshape(len(state_density), *([d] * (2 * n)))
            for site in range(1, n + 1):
                data = b * replace_site(data, site, n, d) + retention * data
            normalized = polynomial_value(layer, x)
            prediction = b**n * (np.eye(dim) + x * normalized)
            direct_difference = abs(prediction - data.reshape(state_density.shape)).max()
            maximum_direct_difference = max(maximum_direct_difference, direct_difference)

            alpha = np.array([sum((1 + x)**h for h in range(n-w)) for w in range(n+1)])
            c, z = polynomial_value(cross, x), polynomial_value(diagonal, x)
            values = np.linalg.eigvalsh(normalized)
            assert np.max(np.abs(values[0] - np.sort(alpha[weight]))) < 1e-12
            assert values[:, 0].min() >= -1e-12 and values[:, -1].max() <= alpha[0] + 1e-12
            prefix_trace = np.zeros(len(normal))
            for w, group in enumerate(blocks[:-1]):
                assert np.abs(c[:, group][:, :, group]).max() < 1e-12
                effect = z[:, group][:, :, group].copy()
                for v, other in enumerate(blocks):
                    if v != w:
                        coupling = c[:, group][:, :, other]
                        effect += (coupling @ coupling.conj().swapaxes(-1, -2)) / (alpha[w] - alpha[v])
                if w == 0:
                    assert effect[:, 0, 0].real.max() < -1
                else:
                    coefficient = prefix_trace + positive_trace(np.linalg.eigvalsh(effect))
                    if x == 0:
                        assert coefficient.max() <= -1 / ((n-1)*(d-1)) + 1e-12
                    maximum_sampled_coefficient = max(maximum_sampled_coefficient, coefficient.max())
                    gap = positive_trace(values, alpha[w]) - positive_trace(values[0], alpha[w])
                    assert gap.max() < 1e-12
                    residual = gap[1:1+len(normal)] / (t*t) - coefficient
                    maximum_residual = max(maximum_residual, abs(residual).max())
                prefix_trace += np.trace(effect, axis1=-2, axis2=-1).real
    assert maximum_direct_difference < 1e-12 and maximum_residual < 0.03
    print(f"High noise: {len(settings)} (n,d) settings, 144 normal directions, 5 parameters each")
    print(f"Largest sampled inner coefficient {maximum_sampled_coefficient:.6g}, finite-step residual {maximum_residual:.3g}, channel residual {maximum_direct_difference:.3g}")


def exact_density(labels, n, d):
    dim = len(labels)
    index = {label: i for i, label in enumerate(labels)}
    raw = np.zeros((dim, dim), dtype=object)
    for site in range(n):
        for shared, sign in ((0, 1), (d - 1, -1)):
            left = [shared] * n
            right = [shared] * n
            left[site], right[site] = 0, 1
            i, j = index[tuple(left)], index[tuple(right)]
            raw[i, j] = raw[j, i] = sign
    for i, j in itertools.combinations(range(dim), 2):
        if sum(a != b for a, b in zip(labels[i], labels[j])) >= 2 and (i + j) % 3 == 0:
            raw[i, j] = raw[j, i] = (-1)**i
    for i in range(dim):
        raw[i, i] = sum(abs(value) for value in raw[i]) + 1 + i % 3
    trace = np.trace(raw)
    return np.array([[Fraction(value, trace) for value in row] for row in raw], dtype=object)


def exact_trace_checks():
    count = 0
    for n, d, t in ((2, 3, Fraction(1, 16)), (4, 2, Fraction(1, 23))):
        labels = list(itertools.product(range(d), repeat=n))
        index = {label: i for i, label in enumerate(labels)}
        dim = len(labels)
        rho = exact_density(labels, n, d)
        probs = rho.diagonal()
        ident = np.eye(dim, dtype=int)
        vector = np.arange(1, dim + 1, dtype=object)
        scale = Fraction(2, vector @ vector)
        rotation = ident - (vector[:, None] * vector[None, :]) * scale
        assert np.array_equal(rotation @ rotation.T, ident)
        scores = [[sum(a == b for a, b in zip(u, z)) for z in labels] for u in labels]
        sorted_ref = sorted(scores[0], reverse=True)
        coefficient = sum(math.comb(n, j) * (d**j - 1) * t**(j-1) for j in range(2, n+1))
        assert coefficient <= (1-t)**(n-1)
        assert coefficient == ((1+d*t)**n - (1+t)**n)/t - n*(d-1)

        for x in (-t, t):
            f = [((1+x)**l - 1) / x for l in range(n+1)]
            out = rho.reshape(1, *([d] * (2*n)))
            for i in range(1, n+1):
                out = replace_site(out, i, n, d) + x * out
            normalized = (out.reshape(dim, dim) - ident) * (1 / x)
            for k in range(1, dim+1):
                test = rotation[:, :k] @ rotation[:, :k].T
                weights = test.diagonal()
                m = sorted_ref[k-1]
                deficits = [sum(max(l-m, 0)*(1-q) + max(m-l, 0)*q for l, q in zip(row, weights))
                            for row in scores]
                delta = probs @ deficits
                diagonals = [sum(q*f[l] for l, q in zip(row, weights)) for row in scores]
                diag_value = probs @ diagonals
                ref = sum(f[l] for l in sorted_ref[:k])
                assert ref - diag_value >= (1-t)**(n-1) * delta
                off_value = Fraction(0)
                for u, v in itertools.product(range(dim), repeat=2):
                    if u == v or not rho[u, v]:
                        continue
                    common = [i for i in range(n) if labels[u][i] == labels[v][i]]
                    h = n - len(common)
                    pair_abs = Fraction(0)
                    pair_bound = (1+t)**(n-1)-1 if h == 1 else t**(h-1)*(1+t)**(n-h)
                    for rest in itertools.product(range(d), repeat=len(common)):
                        z, w = list(labels[u]), list(labels[v])
                        for i, level in zip(common, rest):
                            z[i] = w[i] = level
                        b = sum(labels[u][i] == z[i] for i in common)
                        zi, wi = index[tuple(z)], index[tuple(w)]
                        entry = x**(h-1)*(1+x)**b - (h == 1)
                        term = rho[u, v] * test[wi, zi] * entry
                        off_value += term
                        pair_abs += abs(term)
                    assert pair_abs <= pair_bound * (probs[u]*deficits[u] + probs[v]*deficits[v]) / 2
                direct = (test.T * normalized).sum()
                assert direct == diag_value + off_value
                assert abs(off_value) <= coefficient * delta and direct <= ref
                count += 1
    print(f"Exact rational shell certificates: {count} signed rank checks, including h=1 cancellation")


if __name__ == "__main__":
    generator = np.random.default_rng(83167)
    search_four(generator)
    validate_local(generator)
    validate_single_excitation(generator)
    validate_pair_cut(generator)
    alternating_search(generator)
    validate_high_noise(generator)
    exact_trace_checks()
