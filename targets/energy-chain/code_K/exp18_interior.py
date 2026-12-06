"""Exp 18: interior (f == 0) version of exp13: data = 1 on [0,B) (source block; its right end develops into a front),
then an optimized window [J, J+W) (continuous values, CMA with restarts), zero elsewhere, f == 0.
Usage: python3 exp18_interior.py B J W restarts maxiter"""
import sys, json
import numpy as np, cma
from core import rk4_batch, rk4_run

B = int(sys.argv[1]); J = int(sys.argv[2]); W = int(sys.argv[3]); R = int(sys.argv[4]); maxiter = int(sys.argv[5])
T = (J - B) / 2.0 + W / 2.0 + 20.0
N = int(J + W + 3.2 * T + 60)
dt = 0.02


def build(X):
    U0 = np.zeros((X.shape[0], N)); U0[:, :B] = 1.0; U0[:, J:J + W] = np.clip(X, 0, 1)
    return U0


rng = np.random.default_rng(B + 7 * J)
overall = (-1, None)
for r in range(R):
    es = cma.CMAEvolutionStrategy(rng.uniform(0, 1, W), 0.35, {"bounds": [0, 1], "popsize": 32, "verbose": -9,
                                                               "maxiter": maxiter, "seed": int(rng.integers(1e9))})
    best = (-1, None)
    while not es.stop():
        X = np.array(es.ask())
        s = rk4_batch(build(X), np.zeros((X.shape[0], 1)), 1.0, T, dt, 1, -1)
        es.tell(list(X), list(-s))
        k = np.argmax(s)
        if s[k] > best[0]:
            best = (s[k], X[k].copy())
    print(f"restart {r}: {best[0]:.6f}", flush=True)
    if best[0] > overall[0]:
        overall = best
u, s, js, ts, mw = rk4_run(build(overall[1][None, :])[0], np.zeros(1), 1.0, T, 0.005, 1, -1, -1)
U = build(np.zeros((1, W)))[0]
u2, s0, j0, t0, _ = rk4_run(U, np.zeros(1), 1.0, T, 0.005, 1, -1, -1)
print(json.dumps({"B": B, "J": J, "W": W, "best": float(overall[0]), "dt005": float(s), "j": int(js), "t": float(ts),
                  "without_window": float(s0), "data": np.round(np.clip(overall[1], 0, 1), 4).tolist()}))
