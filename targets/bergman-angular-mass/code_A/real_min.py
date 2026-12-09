"""Part (c), real coefficients: numerical upper bounds for
    delta_n^R(eps) = inf over real polynomials p, deg p <= n, p(0) = 0, of mu_p(Sigma_eps) / ||p||_1,
with Sigma_eps the sector around the positive real axis (the case not covered by C2; no rotation allowed).
Same objective and sharp re-evaluation as sector_min.py; the imaginary parts are pinned to 0 by L-BFGS-B bounds.
Usage: python3 real_min.py EPS_DEG NMAX [restarts]
"""
import sys
import json
import numpy as np
from scipy.optimize import minimize
from quad import disk_grid, powers
from sector_min import make_obj, sharp_ratio


def run(eps_deg, nmax, restarts=4, seed=0):
    eps = np.radians(eps_deg)
    rng = np.random.default_rng(seed)
    results, prev = {}, None
    for n in range(1, nmax + 1):
        nt, nr = max(256, 8 * n), max(64, 3 * n)
        z, w = disk_grid(nr, nt)
        zf, wf = disk_grid(2 * nr, 2 * nt)
        obj = make_obj(powers(z, n, start=1), w, np.cos(eps))
        bounds = [(None, None)] * n + [(0.0, 0.0)] * n
        starts = [] if prev is None else [np.concatenate([prev, [0.0]])]
        starts += [rng.standard_normal(n) for _ in range(restarts if n > 1 else 2)]
        if n == 1:
            starts = [np.array([1.0]), np.array([-1.0])]
        best = None
        for c0 in starts:
            x = np.concatenate([c0, np.zeros(n)])
            for tau in [0.3, 0.1, 0.03, 0.01]:
                x = minimize(obj, x, args=(tau,), jac=True, method="L-BFGS-B", bounds=bounds,
                             options={"maxiter": 300}).x
            c = x[:n] / np.max(np.abs(x[:n]))
            r = sharp_ratio(c.astype(complex), zf, wf, eps)
            if best is None or r < best[0]:
                best = (r, c)
        prev = best[1]
        results[n] = best[0]
        print(f"real coefficients eps={eps_deg} n={n:3d} delta_n^R <= {best[0]:.5f}", flush=True)
        json.dump({"eps_deg": eps_deg, "delta_n_real_upper": results, "best_coeffs": list(prev)},
                  open(f"real_min_eps{int(eps_deg)}.json", "w"))


if __name__ == "__main__":
    run(float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else 4)
