"""Exp 14: compounding test. Fix the record prefix (22 sites) and optimize data on [22, 22+W) (continuous, CMA),
maximizing the sup over sites j >= jmin only (the 'second peak').  If the best second peak stays below the
first peak, boosts do not compound.  Usage: python3 exp14_second_peak.py W jmin restarts maxiter"""
import sys, json
import numpy as np, cma
import numba as nb
from core import rhs, forcing_at

W = int(sys.argv[1]); jmin = int(sys.argv[2]); R = int(sys.argv[3]); maxiter = int(sys.argv[4])
pre = np.array([1.0, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.4119, 0.0001, 0.9784, 0.0, 0.9999,
                0.0659, 0.9965, 0.0785, 0.9607, 0.189])
P = len(pre)
T = (P + W) / 2.0 + 25
N = int(P + W + 3.2 * T + 60)
dt = 0.02


@nb.njit(cache=True)
def run_from(u0, fval, T, dt, jmin):
    u = u0.copy(); N = u.shape[0]
    k1 = np.empty(N); k2 = np.empty(N); k3 = np.empty(N); k4 = np.empty(N); tmp = np.empty(N)
    nsteps = int(np.ceil(T / dt)); best = 0.0
    for s in range(nsteps):
        rhs(u, fval, k1, 1)
        for j in range(N): tmp[j] = u[j] + 0.5 * dt * k1[j]
        rhs(tmp, fval, k2, 1)
        for j in range(N): tmp[j] = u[j] + 0.5 * dt * k2[j]
        rhs(tmp, fval, k3, 1)
        for j in range(N): tmp[j] = u[j] + dt * k3[j]
        rhs(tmp, fval, k4, 1)
        for j in range(N):
            u[j] += dt / 6.0 * (k1[j] + 2.0 * k2[j] + 2.0 * k3[j] + k4[j])
        for j in range(jmin, N):
            if u[j] > best: best = u[j]
    return best


@nb.njit(cache=True, parallel=True)
def batch(U0, T, dt, jmin):
    out = np.zeros(U0.shape[0])
    for b in nb.prange(U0.shape[0]):
        out[b] = run_from(U0[b], 1.0, T, dt, jmin)
    return out


def build(X):
    U0 = np.zeros((X.shape[0], N)); U0[:, :P] = pre; U0[:, P:P + W] = np.clip(X, 0, 1)
    return U0


rng = np.random.default_rng(7)
overall = (-1, None)
for r in range(R):
    es = cma.CMAEvolutionStrategy(rng.uniform(0, 1, W), 0.35, {"bounds": [0, 1], "popsize": 32, "verbose": -9,
                                                               "maxiter": maxiter, "seed": int(rng.integers(1e9))})
    best = (-1, None)
    while not es.stop():
        X = np.array(es.ask())
        s = batch(build(X), T, dt, jmin)
        es.tell(list(X), list(-s))
        k = np.argmax(s)
        if s[k] > best[0]:
            best = (s[k], X[k].copy())
    print(f"restart {r}: second-peak (j>={jmin}) = {best[0]:.6f}", flush=True)
    if best[0] > overall[0]:
        overall = best
print(json.dumps({"W": W, "jmin": jmin, "second_peak": float(overall[0]),
                  "data_tail": np.round(np.clip(overall[1], 0, 1), 4).tolist()}))
