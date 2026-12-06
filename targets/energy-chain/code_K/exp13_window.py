"""Exp 13: how much can optimized data in a window [J, J+W) (zero elsewhere, f == 1) boost the front?
CMA-ES with restarts from random 0/1-ish starts.  Usage: python3 exp13_window.py J W restarts maxiter"""
import sys, json, time
import numpy as np, cma
from core import rk4_batch, rk4_run

J = int(sys.argv[1]); W = int(sys.argv[2]); R = int(sys.argv[3]); maxiter = int(sys.argv[4])
T = J / 2.0 + 25.0
N = int(J + W + 3.2 * T + 60)
dt = 0.02
fv1 = np.ones((1, 1))


def build(X):
    U0 = np.zeros((X.shape[0], N)); U0[:, J:J + W] = np.clip(X, 0, 1)
    return U0


overall = (-1, None)
rng = np.random.default_rng(J * 1000 + W)
for r in range(R):
    x0 = rng.uniform(0, 1, W)
    es = cma.CMAEvolutionStrategy(x0, 0.35, {"bounds": [0, 1], "popsize": 32, "seed": int(rng.integers(1e9)),
                                             "verbose": -9, "maxiter": maxiter})
    best = (-1, None)
    while not es.stop():
        X = np.array(es.ask())
        s = rk4_batch(build(X), np.repeat(fv1, X.shape[0], 0), 1.0, T, dt, 1, -1)
        es.tell(list(X), list(-s))
        k = np.argmax(s)
        if s[k] > best[0]:
            best = (s[k], X[k].copy())
    print(f"J={J} restart {r}: {best[0]:.6f}  data={np.round(np.clip(best[1],0,1),3).tolist()}", flush=True)
    if best[0] > overall[0]:
        overall = best
u, s, js, ts, mw = rk4_run(build(overall[1][None, :])[0], np.ones(1), 1.0, T, 0.005, 1, -1, -1)
print(json.dumps({"J": J, "W": W, "best": float(overall[0]), "dt005": float(s), "j": int(js), "t": float(ts),
                  "data": np.round(np.clip(overall[1], 0, 1), 4).tolist()}))
