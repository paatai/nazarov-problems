"""Evidence only (not part of any proof).

Planar field F = q * W with q = Laplacian of exp(-|x|^2/2), so that the integral of q is 0
(spectral density proportional to |xi|^4 exp(-|xi|^2), vanishing at the origin).
Counts components of {F >= l} (ES) and of {F = l} (LS) contained in the interior of
square boxes of side s, tiled over a periodic grid, and reports Var N / s^2 for several s.

LS in d = 2: #LS(box) = #ES(F, l; box) + #(components of {F < l} contained in the box).
Pixel connectivity: 8 for {F >= l}, 4 for {F < l} (dual pair).

Usage: OMP_NUM_THREADS=1 nice -n 10 python3 sim_variance.py [n_samples] [seed]
"""

import json
import sys

import numpy as np
from scipy import ndimage

N = 4096
H = 0.15
SIDES = (12.0, 24.0, 48.0, 96.0)
LEVELS = (0.0, 0.5, 1.0)

S8 = np.ones((3, 3), dtype=bool)
S4 = ndimage.generate_binary_structure(2, 1)


def field(rng):
    k = 2 * np.pi * np.fft.fftfreq(N, d=H)
    kx, ky = np.meshgrid(k, k, indexing="ij")
    k2 = kx**2 + ky**2
    spec = k2**2 * np.exp(-k2)
    amp = np.sqrt(spec)
    w = rng.standard_normal((N, N))
    f = np.fft.ifft2(amp * np.fft.fft2(w)).real
    f /= np.sqrt(spec.mean())
    return f.astype(np.float32)


def inside_count(mask, structure):
    lab, n = ndimage.label(mask, structure=structure)
    if n == 0:
        return 0
    border = np.unique(np.concatenate([lab[0, :], lab[-1, :], lab[:, 0], lab[:, -1]]))
    return n - int(np.count_nonzero(border))


def run(n_samples, seed):
    rng = np.random.default_rng(seed)
    per_sample = {}
    for _ in range(n_samples):
        f = field(rng)
        for s in SIDES:
            p = int(round(s / H))
            m = N // p
            for lev in LEVELS:
                es, ls = [], []
                for a in range(m):
                    for b in range(m):
                        box = f[a * p:(a + 1) * p, b * p:(b + 1) * p]
                        up = box >= lev
                        n_es = inside_count(up, S8)
                        n_lo = inside_count(~up, S4)
                        es.append(n_es)
                        ls.append(n_es + n_lo)
                for name, arr in (("ES", es), ("LS", ls)):
                    arr = np.asarray(arr, dtype=float)
                    key = f"{name}|l={lev}|s={s}"
                    per_sample.setdefault(key, []).append(
                        (arr.mean() / s**2, arr.var(ddof=1) / s**2, len(arr))
                    )
    out = {}
    for key, vals in per_sample.items():
        means = np.array([v[0] for v in vals])
        vars_ = np.array([v[1] for v in vals])
        out[key] = {
            "mean_over_area": float(means.mean()),
            "var_over_area": float(vars_.mean()),
            "var_over_area_se": float(vars_.std(ddof=1) / np.sqrt(len(vars_))) if len(vars_) > 1 else None,
            "boxes_per_sample": int(vals[0][2]),
            "samples": len(vals),
        }
    return out


if __name__ == "__main__":
    n_samples = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 20261221
    res = run(n_samples, seed)
    setup = {"N": N, "h": H, "sides": SIDES, "levels": LEVELS, "seed": seed, "kernel": "q = Laplacian(exp(-|x|^2/2)), int q = 0"}
    with open("sim_variance_results.json", "w") as fh:
        json.dump({"setup": setup, "results": res}, fh, indent=1)
    for key in sorted(res):
        r = res[key]
        print(f"{key:22s} mean/area={r['mean_over_area']:.5f} var/area={r['var_over_area']:.5f} +- {r['var_over_area_se']}")
