"""Part (b): numerical upper bounds for delta_n(eps) = inf over polynomials p, deg p <= n, p(0) = 0, of
mu_p(Sigma_eps) / ||p||_1.

The sector indicator is smoothed: chi(w) = logistic((Re w/|w| - cos eps)/tau); L-BFGS with an analytic gradient,
continuation tau = 0.3 -> 0.01, random restarts plus warm starts from the degree n-1 optimiser.
The reported value is the *sharp* ratio of the final polynomial on a finer grid, so every number is an honest upper bound
for delta_n(eps) up to quadrature error (~1e-3 relative for discontinuous integrands). Numerics are evidence only.
Usage: python3 sector_min.py EPS_DEG NMAX [restarts]
"""
import sys
import json
import numpy as np
from scipy.optimize import minimize
from quad import disk_grid, powers, sector_mass


def make_obj(Z, w, ceps):
    def obj(x, tau):
        m = Z.shape[1]
        c = x[:m] + 1j * x[m:]
        p = Z @ c
        rho = np.abs(p) + 1e-300
        q = p.real / rho
        arg = (q - ceps) / tau
        S = 0.5 * (1 + np.tanh(0.5 * arg))
        Sp = S * (1 - S) / tau  # dS/dq
        M = np.sum(rho * S * w)
        N = np.sum(rho * w)
        x_, y_ = p.real, p.imag
        hx = x_ / rho * S + Sp * y_ ** 2 / rho ** 2
        hy = y_ / rho * S - Sp * x_ * y_ / rho ** 2
        GM = np.conj(hx + 1j * hy) * w
        GN = np.conj(p / rho) * w
        gM = GM @ Z
        gN = GN @ Z
        ga = gM.real / M - gN.real / N
        gb = -gM.imag / M + gN.imag / N
        return np.log(M) - np.log(N), np.concatenate([ga, gb])
    return obj


def sharp_ratio(c, zf, wf, eps):
    n = len(c)
    vals = powers(zf, n, start=1) @ c
    s, t = sector_mass(vals, wf, eps)
    return s / t


def run(eps_deg, nmax, restarts=4, seed=0):
    eps = np.radians(eps_deg)
    rng = np.random.default_rng(seed)
    results = {}
    prev = None
    for n in range(1, nmax + 1):
        nt = max(256, 8 * n)
        nr = max(64, 3 * n)
        z, w = disk_grid(nr, nt)
        zf, wf = disk_grid(2 * nr, 2 * nt)
        Z = powers(z, n, start=1)
        obj = make_obj(Z, w, np.cos(eps))
        starts = []
        if prev is not None:
            starts.append(np.concatenate([prev, [0.0]]))
        for _ in range(restarts if n > 1 else 1):
            starts.append(rng.standard_normal(n) + 1j * rng.standard_normal(n))
        best = None
        for c0 in starts:
            x = np.concatenate([c0.real, c0.imag])
            for tau in [0.3, 0.1, 0.03, 0.01]:
                res = minimize(obj, x, args=(tau,), jac=True, method="L-BFGS-B", options={"maxiter": 300})
                x = res.x
            c = x[:n] + 1j * x[n:]
            c = c / np.max(np.abs(c))
            r = sharp_ratio(c, zf, wf, eps)
            if best is None or r < best[0]:
                best = (r, c)
        prev = best[1]
        results[n] = best[0]
        print(f"eps={eps_deg} n={n:3d} delta_n <= {best[0]:.5f}   (z: {eps/np.pi:.5f})", flush=True)
    return results, prev


if __name__ == "__main__":
    eps_deg = float(sys.argv[1])
    nmax = int(sys.argv[2])
    restarts = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    res, c = run(eps_deg, nmax, restarts)
    with open(f"sector_min_eps{int(eps_deg)}.json", "w") as fh:
        json.dump({"eps_deg": eps_deg, "delta_n_upper": res,
                   "best_coeffs_re": list(np.real(c)), "best_coeffs_im": list(np.imag(c))}, fh)
