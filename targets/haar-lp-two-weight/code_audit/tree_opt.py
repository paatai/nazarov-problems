"""Auditor's general-tree search for M1 / M2 / M2' (evidence only).

Weights on [0,1) constant on 2^n leaves, parametrized node by node:
<v>_{I-} = <v>_I (1 + a_I), <v>_{I+} = <v>_I (1 - a_I), a_I = tanh(alpha_I), and likewise w with b_I.
Maximize log rho for rho in {rho_LT, rho_MQ, rho3_LT, rho3_MQ} (see tree_consts.py;
rho3_MQ = MQ^{(p-2)/2} / max(B1, B3^{p-1}), a sharpened form of M1) with L-BFGS-B
(finite differences) from random and structured starts, for several depths n.
Usage: python3 tree_opt.py p key [n1 n2 ...]
"""
import sys
import numpy as np
from scipy.optimize import minimize
from tree_consts import consts


def leaves(params, n):
    m = 2 ** n - 1
    a = np.tanh(params[:m])
    b = np.tanh(params[m:])
    v = np.ones(1)
    w = np.ones(1)
    idx = 0
    for l in range(n):
        k = 2 ** l
        al, bl = a[idx:idx + k], b[idx:idx + k]
        idx += k
        v = np.stack([v * (1 + al), v * (1 - al)], axis=1).ravel()
        w = np.stack([w * (1 + bl), w * (1 - bl)], axis=1).ravel()
    return v + 1e-300, w + 1e-300


def objective(params, n, p, key):
    v, w = leaves(params, n)
    c = consts(v, w, p)
    if key == "rho3_MQ":
        c[key] = c["MQ"] ** ((p - 2) / 2) / max(c["B1"], c["B3"] ** (p - 1))
    r = c[key]
    if not np.isfinite(r) or r <= 0:
        return 50.0
    return -np.log(r)


def run(n, p, key, restarts, seed):
    rng = np.random.default_rng(seed)
    m = 2 ** n - 1
    best = (np.inf, None)
    for t in range(restarts):
        if t % 3 == 0:
            x0 = rng.normal(0, 1.0, 2 * m)
        elif t % 3 == 1:
            x0 = np.concatenate([rng.normal(1.5, 0.5, m), rng.normal(-1.0, 0.7, m)])
        else:
            x0 = np.concatenate([rng.normal(-1.5, 0.5, m), rng.normal(-1.5, 0.5, m)])
        res = minimize(objective, x0, args=(n, p, key), method="L-BFGS-B",
                       bounds=[(-6, 6)] * (2 * m), options={"maxiter": 200, "maxfun": 60000})
        if res.fun < best[0]:
            best = (res.fun, res.x)
    v, w = leaves(best[1], n)
    c = consts(v, w, p)
    if key == "rho3_MQ":
        c[key] = c["MQ"] ** ((p - 2) / 2) / max(c["B1"], c["B3"] ** (p - 1))
    return np.exp(-best[0]), c


if __name__ == "__main__":
    p = float(sys.argv[1])
    key = sys.argv[2]
    ns = [int(s) for s in sys.argv[3:]] or [3, 4, 5, 6]
    for n in ns:
        r, c = run(n, p, key, restarts=6, seed=n)
        print(f"p={p} {key} n={n:2d} max={r:.4g}  " + " ".join(
            f"{k}={c[k]:.3g}" for k in ["B1", "B2", "B3", "B4", "B5", "LT", "MQ"]), flush=True)
