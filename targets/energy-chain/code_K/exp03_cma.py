"""Exp 03: CMA-ES maximization of sup_{j,t} u_j(t) over data on a window [0,L) (zero beyond, or periodic
continuation) and/or piecewise-constant forcing with K pieces of length fdt (f = f_last after).
Usage: python3 exp03_cma.py MODE L K fdt T seed [maxiter] [popsize] [fafter]
MODE: 'data1' (data only, f==1), 'data0' (data only, f==0), 'both', 'force' (zero data), 'per' (periodic data, f==1)
"""
import sys, time, json
import numpy as np, cma
from core import rk4_batch, rk4_run

mode = sys.argv[1]
L = int(sys.argv[2]); K = int(sys.argv[3]); fdt = float(sys.argv[4]); T = float(sys.argv[5]); seed = int(sys.argv[6])
maxiter = int(sys.argv[7]) if len(sys.argv) > 7 else 300
popsize = int(sys.argv[8]) if len(sys.argv) > 8 else 48
fafter = float(sys.argv[9]) if len(sys.argv) > 9 else 1.0
dt = 0.02
N = int(L + 3.2 * T + 80)
rng = np.random.default_rng(seed)

nd = L if mode in ("data1", "data0", "both", "per") else 0
nf = K if mode in ("both", "force") else 0
dim = nd + nf


def build(X):
    B = X.shape[0]
    U0 = np.zeros((B, N))
    if nd:
        D = np.clip(X[:, :nd], 0, 1)
        if mode == "per":
            reps = int(np.ceil(N / L))
            U0[:] = np.tile(D, (1, reps))[:, :N]
        else:
            U0[:, :L] = D
    if nf:
        FV = np.concatenate([np.clip(X[:, nd:], 0, 1), np.full((B, 1), fafter)], axis=1)
    else:
        FV = np.full((B, 1), 0.0 if mode == "data0" else 1.0)
    return U0, FV


jm = N - 60 if mode == "per" else -1
x0 = rng.uniform(0.2, 0.8, dim)
es = cma.CMAEvolutionStrategy(x0, 0.3, {"bounds": [0, 1], "popsize": popsize, "seed": seed, "verbose": -9,
                                         "maxiter": maxiter})
best = (-1, None)
t0 = time.time()
it = 0
while not es.stop():
    X = np.array(es.ask())
    U0, FV = build(X)
    s = rk4_batch(U0, FV, fdt, T, dt, 1, jm)
    es.tell(list(X), list(-s))
    k = np.argmax(s)
    if s[k] > best[0]:
        best = (s[k], X[k].copy())
    it += 1
    if it % 25 == 0:
        print(f"it {it}: best {best[0]:.6f}  sigma {es.sigma:.3g}  ({time.time()-t0:.0f}s)", flush=True)
Xb = best[1][None, :]
U0, FV = build(Xb)
u, s, js, ts, mw = rk4_run(U0[0], FV[0], fdt, T, 0.005, 1, -1, jm)
res = {"mode": mode, "L": L, "K": K, "fdt": fdt, "T": T, "seed": seed, "sup_dt002": float(best[0]), "sup_dt0005": float(s),
       "j": int(js), "t": float(ts), "data": np.round(U0[0, :L], 4).tolist() if nd else None,
       "forcing": np.round(FV[0], 4).tolist()}
print(json.dumps(res))
with open(f"res03_{mode}_L{L}_K{K}_T{int(T)}_s{seed}.json", "w") as fh:
    json.dump(res, fh)
