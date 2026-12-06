"""Littlewood case a_j = 1:  L(N) = inf over 1-separated lam of int_{-1/2}^{1/2} |sum_{j<=N} e^{2 pi i lam_j t}| dt.
Compared with the integer Dirichlet value ||D_N||_{L1(T)} and with the dilated Dirichlet kernels
lam_j = g j (Lemma R2).

usage: OMP_NUM_THREADS=1 python3 littlewood.py N1 N2 ...
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np, sys
from multiprocessing import Pool
from scipy.optimize import minimize, minimize_scalar
from core import gl_nodes, lam_from_gaps, l1norm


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
    return l1norm(lam, np.ones(N), M=int(16 * lam[-1] + 600)), res.x


def dil(N):
    f = lambda g: l1norm(g * np.arange(N), np.ones(N), M=int(16 * g * N + 600))
    r = minimize_scalar(f, bounds=(1.0, 2.0), method="bounded", options={"xatol": 1e-6})
    return r.fun, r.x


if __name__ == "__main__":
    for N in map(int, sys.argv[1:]):
        with Pool(8) as P:
            res = P.map(one, [(N, s) for s in range(16)], chunksize=1)
        best = min(res, key=lambda r: r[0])
        DN = l1norm(np.arange(N, dtype=float), np.ones(N), M=4 * N + 400)
        dv, dg = dil(N)
        g = best[1] + 1
        print(f"N={N}: min_real {best[0]:.4f} | best dilation g={dg:.4f}: {dv:.4f} | integer D_N {DN:.4f} | "
              f"real/int {best[0]/DN:.4f} | (2/pi^2)logN {2/np.pi**2*np.log(N):.4f} | gaps [{g.min():.3f},{g.max():.3f}]",
              flush=True)
