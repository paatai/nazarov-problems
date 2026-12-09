"""Numerical probe of the half-plane lemma (L) of constructor_A section 4.

With zeta = (1+z)/(1-z) (disk -> right half-plane H) and f = (F o zeta) zeta'^2, the map F -> f is an isometry
L^1_a(H) -> L^1_a(D), and arg F(zeta(z)) = arg f(z) + 4 arg(1-z). Hence
    delta_H(eps) = inf over f in L^1_a(D), f != 0 (no condition at 0), of  int |f| 1[f(z)(1-z)^4 in Sigma_eps] dA / ||f||_1.
Polynomials are dense in L^1_a(D), so minimising over polynomials of degree <= n (constant term allowed) gives upper bounds
for delta_H. Same optimiser as sector_min.py with the basis z^k (k >= 0) multiplied by the unimodular twist ((1-z)/|1-z|)^4.
Usage: python3 halfplane_min.py EPS_DEG NMAX [restarts]
"""
import sys
import json
import numpy as np
from scipy.optimize import minimize
from quad import disk_grid, powers, sector_mass
from sector_min import make_obj


def twisted(z, n):
    u = ((1 - z) / np.abs(1 - z)) ** 4
    return u[:, None] * powers(z, n, start=0)


def run(eps_deg, nmax, restarts=3, seed=0):
    eps = np.radians(eps_deg)
    rng = np.random.default_rng(seed)
    prev, res = None, {}
    for n in range(0, nmax + 1):
        nt, nr = max(512, 16 * n), max(128, 4 * n)
        z, w = disk_grid(nr, nt)
        zf, wf = disk_grid(2 * nr, 2 * nt)
        Z = twisted(z, n)
        Zf = twisted(zf, n)
        obj = make_obj(Z, w, np.cos(eps))
        starts = [] if prev is None else [np.concatenate([prev, [0.0]])]
        starts += [rng.standard_normal(n + 1) + 1j * rng.standard_normal(n + 1) for _ in range(restarts)]
        best = None
        for c0 in starts:
            x = np.concatenate([c0.real, c0.imag])
            for tau in [0.3, 0.1, 0.03, 0.01]:
                x = minimize(obj, x, args=(tau,), jac=True, method="L-BFGS-B", options={"maxiter": 300}).x
            c = x[:n + 1] + 1j * x[n + 1:]
            c = c / np.max(np.abs(c))
            s, t = sector_mass(Zf @ c, wf, eps)
            if best is None or s / t < best[0]:
                best = (s / t, c)
        prev = best[1]
        res[n] = best[0]
        print(f"half-plane eps={eps_deg} n={n:3d} delta_H,n <= {best[0]:.5f}", flush=True)
        json.dump({"eps_deg": eps_deg, "delta_H_upper": res, "best_coeffs_re": list(prev.real),
                   "best_coeffs_im": list(prev.imag)}, open(f"halfplane_eps{int(eps_deg)}.json", "w"))


if __name__ == "__main__":
    run(float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else 3)
