"""Exp 09: local refinement (CMA-ES, small sigma) of the best 0/1 configuration over continuous data values on
[0,L) and piecewise-constant forcing (K pieces of length fdt, then f=1).
Usage: python3 exp09_refine.py PATTERN K fdt T seed sigma maxiter"""
import sys, json, time
import numpy as np, cma
from core import rk4_batch, rk4_run

pat = sys.argv[1]; K = int(sys.argv[2]); fdt = float(sys.argv[3]); T = float(sys.argv[4]); seed = int(sys.argv[5])
sig = float(sys.argv[6]); maxiter = int(sys.argv[7])
L = len(pat)
N = int(L + 3.2 * T + 60)
dt = 0.02
x0 = np.concatenate([np.array([float(c) for c in pat]), np.ones(K)])
x0 = np.clip(x0, 0.02, 0.98)


def build(X):
    B = X.shape[0]
    U0 = np.zeros((B, N)); U0[:, :L] = np.clip(X[:, :L], 0, 1)
    FV = np.concatenate([np.clip(X[:, L:], 0, 1), np.ones((B, 1))], axis=1)
    return U0, FV


es = cma.CMAEvolutionStrategy(x0, sig, {"bounds": [0, 1], "popsize": 48, "seed": seed, "verbose": -9, "maxiter": maxiter})
best = (-1, None); t0 = time.time(); it = 0
while not es.stop():
    X = np.array(es.ask())
    U0, FV = build(X)
    s = rk4_batch(U0, FV, fdt, T, dt, 1, -1)
    es.tell(list(X), list(-s))
    k = np.argmax(s)
    if s[k] > best[0]:
        best = (s[k], X[k].copy())
    it += 1
    if it % 50 == 0:
        print(f"it {it}: best {best[0]:.6f} sigma {es.sigma:.3g} ({time.time()-t0:.0f}s)", flush=True)
U0, FV = build(best[1][None, :])
u, s, js, ts, mw = rk4_run(U0[0], FV[0], fdt, T, 0.005, 1, -1, -1)
res = {"pat": pat, "K": K, "fdt": fdt, "sup": float(best[0]), "sup_dt005": float(s), "j": int(js), "t": float(ts),
       "data": np.round(U0[0, :L], 4).tolist(), "forcing": np.round(FV[0], 4).tolist()}
print(json.dumps(res))
with open(f"res09_{pat}_K{K}_s{seed}.json", "w") as fh:
    json.dump(res, fh)
