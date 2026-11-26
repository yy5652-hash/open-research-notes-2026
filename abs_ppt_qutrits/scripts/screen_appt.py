"""Numerical scouting only. The exact certificates are checked separately."""

import itertools

import cvxpy as cp
import numpy as np


def hildebrand(x):
    matrices = []
    for middle, cross in [(6, 5), (5, 6)]:
        upper = x[7] - x[0]
        corner = x[cross] - x[1]
        lower = x[4] - x[2]
        matrices.append(cp.bmat([[2 * x[8], upper, corner],
                                 [upper, 2 * x[middle], lower],
                                 [corner, lower, 2 * x[3]]]))
    return matrices


def sacchi(w, z, refined=False):
    witness = np.eye(9) / 3
    witness[1, 3] = witness[3, 1] = w
    witness[0, 8] = witness[8, 0] = z
    if refined:
        vector = np.eye(9)[1] + np.eye(9)[3]
        witness -= np.outer(vector, vector) / 3
    return witness


def filtered_choi(left, right):
    paired = np.array([0, 4, 8])
    witness = np.zeros((9, 9))
    witness[np.ix_(paired, paired)] = 2 * np.eye(3) - 1
    witness[[1, 5, 6], [1, 5, 6]] = 1
    weights = np.sqrt(np.outer(left, right).ravel())
    return weights[:, None] * witness * weights[None, :]


def ordered_weights(witness):
    return np.linalg.eigvalsh(witness / np.trace(witness))


def main():
    spectra = {
        "two (1,8)": [3, *([1] * 8)],
        "two (3,6)": [2, 2, 2, *([1] * 6)],
        "two (6,3)": [*([3] * 6), 1, 1, 1],
        "rank eight": [*([1] * 8), 0],
        "three (1,2,6)": [11, 6, 6, *([4] * 6)],
        "three (1,1,7)": [13, 11, *([5] * 7)],
    }
    endpoint = sacchi(2 / 3, 2 / 3)
    refined = sacchi(2 / 3, 2 / 3, refined=True)
    reference_choi = filtered_choi([1, 1, 1], [1, 1, 1])
    named = {"Sacchi endpoint": endpoint, "Sacchi refinement": refined,
             "Choi": reference_choi}
    for name, levels in spectra.items():
        spectrum = np.array(levels) / sum(levels)
        lm_min = [np.linalg.eigvalsh(matrix.value)[0] for matrix in hildebrand(spectrum)]
        objectives = [ordered_weights(w) @ spectrum for w in named.values()]
        assert min(lm_min) >= -1e-12 and min(abs(v) for v in lm_min) < 1e-12, name
        print(f"{name}: LMI min {np.round(lm_min, 10)}; pairing {np.round(objectives, 10)}", flush=True)

    x = cp.Variable(9)
    weights = cp.Parameter(9)
    constraints = [cp.sum(x) == 1, x[-1] >= 0, x[:-1] >= x[1:]]
    constraints.extend(matrix >> 0 for matrix in hildebrand(x))
    problem = cp.Problem(cp.Minimize(weights @ x), constraints)

    def solve(witness):
        weights.value = ordered_weights(witness)
        value = problem.solve(solver=cp.CLARABEL, tol_gap_abs=2e-9,
                              tol_gap_rel=2e-9, tol_feas=2e-9)
        if problem.status not in (cp.OPTIMAL, cp.OPTIMAL_INACCURATE):
            raise RuntimeError(problem.status)
        return value

    for name, witness in named.items():
        value = solve(witness)
        print(f"{name}: min {value:.11f}; x={np.round(x.value, 9)}", flush=True)
        print(f"  status {problem.status}; order multipliers {np.round(constraints[2].dual_value, 8)}", flush=True)
        for constraint in constraints[-2:]:
            print(f"  LMI dual {np.round(constraint.dual_value, 8).tolist()}", flush=True)

    sacchi_grid = [(solve(sacchi(w, z)), w, z)
                   for w, z in itertools.product(np.linspace(0, 2 / 3, 6), repeat=2)]
    print(f"Sacchi grid ({len(sacchi_grid)}): worst {min(sacchi_grid)}", flush=True)
    choi_grid = []
    for a, b, c, d in itertools.product([0.25, 1, 4], repeat=4):
        choi_grid.append((solve(filtered_choi([1, a, b], [1, c, d])), (a, b, c, d)))
    print(f"Filtered Choi grid ({len(choi_grid)}): worst {min(choi_grid)}", flush=True)


if __name__ == "__main__":
    main()
