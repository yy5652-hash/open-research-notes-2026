"""Deterministic floating-point attempts to refute the requested cases."""
from time import monotonic

import numpy as np
from numba import njit

from permlib import perm

permanent = njit(cache=False)(perm.py_func)


def margin(vectors):
    gram = np.ascontiguousarray(vectors.conj().T @ vectors)
    size = gram.shape[0] // 2
    pairs = gram.reshape(size, 2, size, 2)
    coarse = np.ascontiguousarray(
        pairs[:, 0, :, 0] * pairs[:, 1, :, 1]
        + pairs[:, 0, :, 1] * pairs[:, 1, :, 0]
    )
    return np.log(permanent(gram).real / permanent(coarse).real)


def samples(m, rank, rng):
    size = 2 * m
    # Generic, cluster near coordinate directions, and nearly orthogonal blocks.
    for trial in range(600):
        vectors = rng.normal(size=(rank, size)) + 1j * rng.normal(size=(rank, size))
        noise = (0.01, 0.1, 0.4)[trial % 3]
        if trial % 6 >= 3:
            vectors *= noise
            centers = rng.permutation(np.arange(size) % rank)
            if trial % 2 == 0:
                centers = np.repeat(np.arange(m) % rank, 2)
            vectors[centers, np.arange(size)] += 1
        yield vectors / np.linalg.vector_norm(vectors, axis=0)


if __name__ == "__main__":
    rng = np.random.default_rng(261126)
    start = monotonic()
    for m, rank in [(5, 3), (6, 3), (7, 3), (8, 3), (5, 10)]:
        best = min(margin(vectors) for vectors in samples(m, rank, rng))
        print(f"{m=} {rank=} min_sample_log_margin={best:.8g}", flush=True)
    print(f"elapsed_seconds={monotonic() - start:.3f}")
