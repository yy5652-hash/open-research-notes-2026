"""Exact upper bounds for missing Pauli cosets along an isotropic flag."""


def missing_bounds(t, rank):
    if not 0 <= rank <= t:
        raise ValueError("rank must be between zero and the number of ancillas")
    missing = 4**t - 3**t
    yield missing
    for logical_qubits in range(t, t - rank, -1):
        side = 2**logical_qubits
        numerator = missing * (missing + side - 2)
        missing = numerator // (4 * (side**2 - 1))
        yield missing


if __name__ == "__main__":
    bounds = list(missing_bounds(73, 36))
    assert len(bounds) == 37 and bounds[-1] == 0
    for rank, bound in enumerate(bounds):
        print(rank, bound)
