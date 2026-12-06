"""Littlewood case a_j = 1:  L(N) = inf over 1-separated lam of int_{-1/2}^{1/2} |sum_{j<=N} e^{2 pi i lam_j t}| dt.
Compared with the integer Dirichlet value ||D_N||_{L1(T)} and with the dilated Dirichlet kernels
lam_j = g j (constructor_A.md, Lemma 2.1).

The optimiser uses plain GL. Reported values use l1norm_acc, with an error estimate from doubling the panels. The integer
and dilation values use the closed form of |D_N| (check_constants.py). The best gaps are saved in littlewood_N{N}.json.

usage: OMP_NUM_THREADS=1 python3 -u littlewood.py N1 N2 ...
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import json
import sys
from multiprocessing import Pool

import numpy as np
from scipy.optimize import minimize, minimize_scalar

from check_constants import L, dilated
from core import gl_nodes, lam_from_gaps, l1norm_acc


def obj(g, N, t, w, eps):
    lam = lam_from_gaps(g)
    E = np.exp(2j * np.pi * np.outer(t, lam))
    p = E.sum(axis=1)
    phi = np.sqrt(np.abs(p) ** 2 + eps ** 2)
    u = w * np.conj(p) / phi
    dlam = (u @ (E * (2j * np.pi * t)[:, None])).real
    dg = np.cumsum(dlam[::-1])[::-1][1:]
    return float(w @ phi), dg


def one(args):
    N, s = args
    rng = np.random.default_rng(s)
    if s == 0:
        g0 = np.full(N - 1, 0.9)
    elif s == 1:
        g0 = np.zeros(N - 1) + 0.01
    else:
        g0 = np.clip(rng.uniform(0.5, 1.0) + 0.1 * rng.normal(size=N - 1), 0, 3)
    M = int(8 * N * 4 + 400)
    t, w = gl_nodes(M)
    for eps in (1e-2, 1e-4):
        res = minimize(obj, g0, args=(N, t, w, eps), jac=True, method="L-BFGS-B",
                       bounds=[(0, 3.0)] * (N - 1), options={"maxiter": 4000})
        g0 = res.x
    lam = lam_from_gaps(res.x)
    return l1norm_acc(lam, np.ones(N)), res.x


def dil(N):
    gs = np.arange(1.0, 2.0, 0.005)
    vals = [dilated(N, g) for g in gs]
    k = int(np.argmin(vals))
    r = minimize_scalar(lambda g: dilated(N, g), bounds=(gs[max(k - 1, 0)], gs[min(k + 1, len(gs) - 1)]),
                        method="bounded", options={"xatol": 1e-7})
    return r.fun, r.x


if __name__ == "__main__":
    for N in map(int, sys.argv[1:]):
        with Pool(8) as P:
            res = P.map(one, [(N, s) for s in range(16)], chunksize=1)
        best = min(res, key=lambda r: r[0])
        lam = lam_from_gaps(best[1])
        err = abs(l1norm_acc(lam, np.ones(N), per_unit=16) - best[0])
        DN = L(N)
        dv, dg = dil(N)
        g = best[1] + 1
        with open(f"littlewood_N{N}.json", "w") as fh:
            json.dump({"N": N, "value": best[0], "err_est": err, "gaps": list(map(float, g)),
                       "all_values": sorted(float(r[0]) for r in res)}, fh)
        print(f"N={N}: min_real {best[0]:.5f} (+-{err:.1e}) | best dilation g={dg:.4f}: {dv:.5f} | integer D_N {DN:.5f} | "
              f"real/int {best[0]/DN:.4f} | min_real-(2/pi^2)logN {best[0]-2/np.pi**2*np.log(N):.4f} | "
              f"gaps [{g.min():.3f},{g.max():.3f}]", flush=True)
