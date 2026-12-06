"""Uniform minimality test at Delta = 1:  m(N, j0) = inf ||sum_j a_j e_{lam_j}||_{L1(I)} over
1-separated lam_1<...<lam_N and a with a_{j0} = 1.   (Integer lam: m = 1.)

usage: OMP_NUM_THREADS=1 python3 um.py N j0 starts gmax
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np, sys, time
from multiprocessing import Pool
from scipy.optimize import minimize
from core import gl_nodes, lam_from_gaps, l1norm, l1norm_acc


def obj(params, N, j0, t, w, eps):
    g = params[: N - 1]
    x = np.insert(params[N - 1: 2 * N - 2], j0 - 1, 1.0)
    y = np.insert(params[2 * N - 2:], j0 - 1, 0.0)
    lam = lam_from_gaps(g)
    a = x + 1j * y
    E = np.exp(2j * np.pi * np.outer(t, lam))
    p = E @ a
    phi = np.sqrt(np.abs(p) ** 2 + eps ** 2)
    u = w * np.conj(p) / phi
    G = u @ E
    dx = np.delete(G.real, j0 - 1)
    dy = np.delete(-G.imag, j0 - 1)
    dlam = (u @ (E * (2j * np.pi * t)[:, None]) * a).real
    dg = np.cumsum(dlam[::-1])[::-1][1:]
    return float(w @ phi), np.concatenate([dg, dx, dy])


def one(args):
    N, j0, s, gmax = args
    rng = np.random.default_rng(1000 * s + 17 * N + j0)
    kind = s % 3
    g0 = [rng.uniform(0, gmax, N - 1), rng.uniform(0, 0.05, N - 1), np.full(N - 1, rng.uniform(0, 1))][kind]
    a0 = 0.3 * (rng.normal(size=N - 1) + 1j * rng.normal(size=N - 1))
    M = int(8 * (N * (1 + gmax)) + 300)
    t, w = gl_nodes(M)
    x0 = np.concatenate([g0, a0.real, a0.imag])
    bounds = [(0, gmax)] * (N - 1) + [(None, None)] * (2 * N - 2)
    for eps in (1e-3, 1e-5):
        res = minimize(obj, x0, args=(N, j0, t, w, eps), jac=True, method="L-BFGS-B", bounds=bounds,
                       options={"maxiter": 4000, "maxfun": 16000})
        x0 = res.x
    g = res.x[: N - 1]
    lam = lam_from_gaps(g)
    a = np.insert(res.x[N - 1: 2 * N - 2], j0 - 1, 1.0) + 1j * np.insert(res.x[2 * N - 2:], j0 - 1, 0.0)
    return l1norm_acc(lam, a), np.round(g, 3), l1norm(lam, a, M=int(16 * lam[-1] + 600))


if __name__ == "__main__":
    N, j0, starts, gmax = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
    t0 = time.time()
    with Pool(8) as P:
        res = P.map(one, [(N, j0, s, gmax) for s in range(starts)], chunksize=1)
    res.sort(key=lambda r: r[0])
    print(f"N={N} j0={j0} min ||f||_1 = {res[0][0]:.5f}  (plain GL {res[0][2]:.5f})   (time {time.time()-t0:.0f}s)")
    print("   gaps-1:", res[0][1].tolist())
