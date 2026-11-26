"""Small deterministic searches in 3x3 balanced Gram factors (no files written)."""
import os

for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[key] = "1"

import numpy as np
from scipy.optimize import minimize


def measure(raw, complex_data):
    factors = raw.reshape(2, 2 if complex_data else 1, 3, 3)
    x, y = factors[:, 0].copy()
    if complex_data:
        x = x + 1j * factors[0, 1]
        y = y + 1j * factors[1, 1]
    x /= np.linalg.norm(x)
    y /= np.linalg.norm(y)
    u, singular, vh = np.linalg.svd(x @ y.conj().T, full_matrices=False)
    numerator = (u * singular) @ u.conj().T + (vh.conj().T * singular) @ vh
    denominator = x @ x.conj().T + y @ y.conj().T
    return np.linalg.norm(numerator) / np.linalg.norm(denominator), singular


def main():
    rng = np.random.default_rng(231109)
    for complex_data, starts in ((False, 8), (True, 4)):
        endpoint, observed = (0, None), []
        for _ in range(starts):
            raw = rng.normal(size=18 * (2 if complex_data else 1))
            result = minimize(lambda v: -measure(v, complex_data)[0], raw,
                              method="L-BFGS-B", options={"maxiter": 100, "ftol": 1e-13})
            ratio, singular = measure(result.x, complex_data)
            observed.append((ratio, singular[-1] / singular[0]))
            if ratio > endpoint[0]:
                endpoint = ratio, singular
        print("complex" if complex_data else "real", "starts", starts, "best", endpoint,
              "smallest/largest at best", max(observed)[1])


if __name__ == "__main__":
    main()
