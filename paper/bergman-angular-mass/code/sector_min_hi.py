"""Higher-degree continuation of sector_min.py: warm start from a stored optimiser, zero-padded, plus random perturbations.
Usage: python3 sector_min_hi.py WARM.json OUT.json n1 n2 ...   (each degree warm-starts from the previous best)
"""
import sys
import json
import numpy as np
from scipy.optimize import minimize
from quad import disk_grid, powers
from sector_min import make_obj, sharp_ratio


def main():
    warm, out = sys.argv[1], sys.argv[2]
    degs = [int(a) for a in sys.argv[3:]]
    d = json.load(open(warm))
    eps = np.radians(d["eps_deg"])
    c = np.array(d["best_coeffs_re"]) + 1j * np.array(d["best_coeffs_im"])
    rng = np.random.default_rng(7)
    res_all = dict(d.get("delta_n_upper", {}))
    for n in degs:
        nt, nr = max(256, 8 * n), max(64, 3 * n)
        z, w = disk_grid(nr, nt)
        zf, wf = disk_grid(2 * nr, 2 * nt)
        Z = powers(z, n, start=1)
        obj = make_obj(Z, w, np.cos(eps))
        base = np.concatenate([c, np.zeros(n - len(c))])
        best = None
        for trial in range(3):
            c0 = base + (0 if trial == 0 else 0.05 * (rng.standard_normal(n) + 1j * rng.standard_normal(n)))
            x = np.concatenate([c0.real, c0.imag])
            for tau in ([0.03, 0.01] if trial == 0 else [0.1, 0.03, 0.01]):
                r = minimize(obj, x, args=(tau,), jac=True, method="L-BFGS-B", options={"maxiter": 600})
                x = r.x
            cc = x[:n] + 1j * x[n:]
            cc = cc / np.max(np.abs(cc))
            val = sharp_ratio(cc, zf, wf, eps)
            if best is None or val < best[0]:
                best = (val, cc)
        c = best[1]
        res_all[str(n)] = best[0]
        print(f"eps={d['eps_deg']} n={n:3d} delta_n <= {best[0]:.5f}", flush=True)
        json.dump({"eps_deg": d["eps_deg"], "delta_n_upper": res_all,
                   "best_coeffs_re": list(np.real(c)), "best_coeffs_im": list(np.imag(c))}, open(out, "w"))


if __name__ == "__main__":
    main()
