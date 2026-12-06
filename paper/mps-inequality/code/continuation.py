"""Continuation in N: interpolate the best (gap profile, coefficients) at N0 to larger N, then
re-optimise jointly and polish with the exact SOCP.

usage: OMP_NUM_THREADS=1 python3 continuation.py seed.json N1 [N2 ...]
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np, sys, json, time
from multiprocessing import Pool
from core import optimize_joint, best_coeffs, ratio


def interp_seed(d, N, jitter, rng):
    lam = np.array(d["lam"]); a = np.array(d["a_re"]) + 1j * np.array(d["a_im"])
    N0 = len(lam)
    g0 = np.diff(lam) - 1
    x0 = (np.arange(N0 - 1) + 0.5) / (N0 - 1)
    x1 = (np.arange(N - 1) + 0.5) / (N - 1)
    g = np.interp(x1, x0, g0) + jitter * rng.normal(size=N - 1)
    s0 = np.arange(1, N0 + 1) / N0
    s1 = np.arange(1, N + 1) / N
    # j*a_j is the natural scale-free quantity for the weight 1/j
    ja = np.arange(1, N0 + 1) * a
    jb = np.interp(s1, s0, ja.real) + 1j * np.interp(s1, s0, ja.imag)
    b = jb / np.arange(1, N + 1)
    return np.clip(g, 0, 3.0), b


def one(args):
    d, N, s = args
    rng = np.random.default_rng(s)
    g0, a0 = interp_seed(d, N, 0.0 if s == 0 else 0.03, rng)
    lam, a, _ = optimize_joint(N, g0=g0, a0=a0, gmax=3.0, eps=1e-3, maxiter=3000)
    lam, a, _ = optimize_joint(N, g0=np.clip(np.diff(lam) - 1, 0, 3), a0=a, gmax=3.0, eps=1e-5, maxiter=6000)
    return float(ratio(lam, a, M=int(16 * lam[-1] + 600))), lam.tolist(), a.real.tolist(), a.imag.tolist()


if __name__ == "__main__":
    d = json.load(open(sys.argv[1]))
    for N in map(int, sys.argv[2:]):
        t0 = time.time()
        with Pool(8) as P:
            res = P.map(one, [(d, N, s) for s in range(8)], chunksize=1)
        res.sort(key=lambda r: r[0])
        lam = np.array(res[0][1]); a = np.array(res[0][2]) + 1j * np.array(res[0][3])
        rpol, apol = best_coeffs(lam, b0=a)
        rint, _ = best_coeffs(np.arange(N, dtype=float), b0=np.ones(N))
        g = np.diff(lam)
        print(f"N={N}: joint {res[0][0]:.5f}  polished {rpol:.5f}  integer {rint:.5f}  real/int {rpol/rint:.4f}"
              f"  gaps in [{g.min():.3f},{g.max():.3f}]  ({time.time()-t0:.0f}s)", flush=True)
        d = {"N": N, "best_ratio": rpol, "int_ratio": rint, "lam": lam.tolist(), "a_re": apol.real.tolist(),
             "a_im": apol.imag.tolist()}
        json.dump(d, open(f"cont_N{N}.json", "w"))
