"""Numerical profile of C_N(Delta) = inf over Delta-separated N-point lam of
int_{-1/2}^{1/2}|sum a_j e^{2 pi i lam_j t}| dt / sum |a_j|/j
(equivalently Nazarov's normalised constant on an interval of length Delta for 1-separated lam).

usage: OMP_NUM_THREADS=1 python3 delta_profile.py seed.json N  D1 D2 ...
Starts: the seed configuration rescaled/clipped, plus dilated lattices; best of all is reported.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np, sys, json
from multiprocessing import Pool
from core import optimize_joint, best_coeffs, ratio


def run(args):
    D, N, g_seed, a_seed, kind = args
    gmin = D - 1.0
    gmax = max(3.0, 2 * D)
    rng = np.random.default_rng(int(100 * D) + kind)
    if kind == 0:
        g0 = np.clip(g_seed, gmin, gmax)
    elif kind == 1:
        g0 = np.clip(g_seed * D, gmin, gmax)
    else:
        step = rng.uniform(max(D, 1.0), 2 * np.ceil(D / 2 + 1e-9) * 1.0)
        g0 = np.full(N - 1, step - 1.0)
    a0 = a_seed + 0.05 * rng.normal(size=N)
    lam, a, _ = optimize_joint(N, g0=g0, a0=a0, gmax=gmax, gmin=gmin, eps=1e-3, maxiter=3000)
    lam, a, _ = optimize_joint(N, g0=np.clip(np.diff(lam) - 1, gmin, gmax), a0=a, gmax=gmax, gmin=gmin,
                               eps=1e-5, maxiter=6000)
    return D, float(ratio(lam, a, M=int(16 * lam[-1] + 600))), lam


if __name__ == "__main__":
    d = json.load(open(sys.argv[1]))
    N = int(sys.argv[2])
    Ds = [float(x) for x in sys.argv[3:]]
    lam = np.array(d["lam"]); a = np.array(d["a_re"]) + 1j * np.array(d["a_im"])
    assert len(lam) == N
    gs = np.diff(lam) - 1
    jobs = [(D, N, gs, a, k) for D in Ds for k in range(6)]
    with Pool(8) as P:
        out = P.map(run, jobs, chunksize=1)
    for D in Ds:
        cand = [o for o in out if o[0] == D]
        best = min(cand, key=lambda o: o[1])
        lamb = best[2]
        rpol, _ = best_coeffs(lamb)
        rpol = min(rpol, best[1])
        g = np.diff(lamb)
        print(f"N={N} Delta={D:.2f}: C_N(Delta) <= {rpol:.5f}   gaps in [{g.min():.3f},{g.max():.3f}]", flush=True)
