"""Check the upper-knot certificate and search for three-qubit violations."""

from fractions import Fraction
from itertools import product

import numpy as np


BITS = tuple(product((0, 1), repeat=3))
SUPPORTS = tuple(tuple(i for i, bit in enumerate(bits) if bit) for bits in BITS)


def compositions(total, size):
    if size == 1:
        yield (total,)
        return
    for value in range(total + 1):
        for rest in compositions(total - value, size - 1):
            yield (value, *rest)


def check_exact():
    largest = Fraction(0)
    checked = 0
    for counts in compositions(8, 8):
        probabilities = [Fraction(count, 8) for count in counts]
        marginals = [
            sum(prob for prob, bits in zip(probabilities, BITS) if bits[i])
            for i in range(3)
        ]
        total = sum(marginals)
        if not 0 < total < 1:
            continue
        if any(m > Fraction(1, 2) or 2 * m > total for m in marginals):
            continue
        local_bias = [1 - 2 * m for m in marginals]
        score = Fraction(0)
        for prob, bits, support in zip(probabilities, BITS, SUPPORTS):
            signed_sum = sum((1 - 2 * bit) * bias for bit, bias in zip(bits, local_bias))
            denominator = 2 * total + max(0, 1 + signed_sum)
            expected = (
                4,
                2 + 4 * sum(marginals[i] for i in support),
                4 * sum(marginals[i] for i in support),
                2 * total,
            )[len(support)]
            assert denominator == expected
            if prob:
                bound = Fraction(1, 4) + sum(Fraction(1, 16) / marginals[i] for i in support)
                assert 1 / denominator <= bound
                score += prob / denominator
        active = sum(m > 0 for m in marginals)
        assert score <= Fraction(1, 4) + Fraction(active, 16) <= Fraction(7, 16)
        largest = max(largest, score)
        checked += 1

    # The referee's rational obstruction to the previous relaxation.
    slack, update, overlap_loss = Fraction(1, 2), Fraction(12, 7), Fraction(1, 4)
    penalty = 4 - slack
    assert slack**2 + (penalty - update) * slack - penalty * update * overlap_loss == -Fraction(5, 14)
    print(f"exact: {checked} probability vectors; largest score {largest}; referee obstruction -5/14")


def normalize(vectors):
    return vectors / np.linalg.norm(vectors, axis=-1, keepdims=True)


def check_numerical():
    rng = np.random.default_rng(262904)
    random_states = normalize(rng.normal(size=(4096, 8)) + 1j * rng.normal(size=(4096, 8)))
    perturbations = normalize(rng.normal(size=(2048, 7)) + 1j * rng.normal(size=(2048, 7)))
    eps = np.repeat(10.0 ** -np.array([1, 3, 5, 7]), 512)
    near_product = np.column_stack((np.sqrt(1 - eps**2), eps[:, None] * perturbations))
    basis = np.eye(8)
    controls = normalize(
        np.array([basis[0], basis[0] + basis[7], basis[0] + basis[3], basis[1] + basis[2] + basis[4]])
    )
    states = np.concatenate((controls, random_states, near_product))
    tensors = states.reshape(-1, 2, 2, 2)
    eigenbases = []
    for site in range(3):
        slices = np.moveaxis(tensors, site + 1, 1).reshape(-1, 2, 4)
        marginal = slices @ slices.conj().swapaxes(-1, -2)
        eigenbases.append(np.linalg.eigh(marginal)[1][..., ::-1])
    rotated = np.einsum("nijk,nia,njb,nkc->nabc", tensors, *(base.conj() for base in eigenbases))
    probabilities = np.abs(rotated.reshape(-1, 8)) ** 2
    marginals = probabilities @ np.array(BITS)
    totals = marginals.sum(axis=1)
    applicable = (totals > 0) & (totals < 1)
    scores = np.zeros(np.count_nonzero(applicable))
    for probabilities_at_x, support in zip(probabilities[applicable].T, SUPPORTS):
        support_marginals = marginals[applicable][:, support].sum(axis=1)
        denominator = (4, 2 + 4 * support_marginals, 4 * support_marginals, 2 * totals[applicable])[
            len(support)
        ]
        scores += probabilities_at_x / denominator
    assert scores.max() <= 7 / 16 + 5e-13

    # Independent channel calculation via Pauli conjugations.
    density = states[:, :, None] * states[:, None, :].conj()
    index = np.arange(8)
    max_knot_gap = max_rank_gap = -np.inf
    retentions = (0.501, 0.55, 0.65, 0.75, 0.875, 0.95, 0.99, 0.9999)
    for r in retentions:
        output = density
        for bit in (1, 2, 4):
            flipped = index ^ bit
            xs = output[:, flipped[:, None], flipped]
            signs = 1 - 2 * ((index & bit) != 0)
            zs = signs[:, None] * signs
            output = ((1 + 3 * r) * output + (1 - r) * (xs + zs * output + zs * xs)) / 4
        spectrum = np.linalg.eigvalsh(8 * output)[:, ::-1]
        reference = np.array([(1 + r) ** (3 - sum(bits)) * (1 - r) ** sum(bits) for bits in BITS])
        reference = np.sort(reference)[::-1]
        knot = (1 + r) ** 2 * (1 - r)
        max_knot_gap = max(max_knot_gap, (np.maximum(spectrum - knot, 0).sum(axis=1)
                                        - (reference[0] - knot)).max())
        max_rank_gap = max(max_rank_gap, np.cumsum(spectrum - reference, axis=1).max())
    assert max(max_knot_gap, max_rank_gap) <= 5e-13
    print(f"numerical: {len(states)} states x {len(retentions)} retentions; max score {scores.max():.12g}")
    print(f"numerical: upper-knot excess {max_knot_gap:.3g}; all-rank excess {max_rank_gap:.3g}")


if __name__ == "__main__":
    check_exact()
    check_numerical()
