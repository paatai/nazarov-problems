"""Constrained random search (evolution strategy) over dyadic weight pairs of depth n:
maximize a target (LT or MT) subject to the scale-invariant (b_p)-constants B2..B5 <= K
(B1 is normalized to 1 by scaling).  Parametrization: multiplicative cascade,
<u>_{I-+} = <u>_I (1 +- c*tanh(theta_I)) with c = 0.98, so weights are positive.
Usage: python3 search.py p n K target seed iters [init.npy]
"""
import sys
import numpy as np
from conds import all_consts, normalized

CLIP = 0.98


def build(params, n):
    out = []
    for u in range(2):
        vals = np.ones(1)
        idx = 0
        for l in range(n):
            t = CLIP * np.tanh(params[u, idx: idx + 2 ** l])
            idx += 2 ** l
            new = np.empty(2 ** (l + 1))
            new[0::2] = vals * (1 + t)
            new[1::2] = vals * (1 - t)
            vals = new
        out.append(vals)
    return out[0], out[1]


KEYS = ["B2", "B3", "B4", "B5"]
import os
if os.environ.get("CB_KEYS"):
    KEYS = os.environ["CB_KEYS"].split(",")


def objective(params, n, p, K, target):
    v, w = build(params, n)
    c = all_consts(v, w, p)
    cn = normalized(c, p)
    if any(not np.isfinite(cn[k]) for k in cn):
        return -np.inf, cn
    pen = sum(max(0.0, np.log(cn[k]) - np.log(K)) for k in KEYS)
    return np.log(cn[target]) - 50.0 * pen, cn


def run(p, n, K, target, seed, iters, init=None):
    rng = np.random.default_rng(seed)
    M = 2 ** n - 1
    x = 0.3 * rng.standard_normal((2, M)) if init is None else init.copy()
    fx, cx = objective(x, n, p, K, target)
    step, succ = 0.3, 0
    for it in range(iters):
        mask = rng.random((2, M)) < 0.1
        y = x + step * rng.standard_normal((2, M)) * mask
        fy, cy = objective(y, n, p, K, target)
        if fy >= fx:
            x, fx, cx = y, fy, cy
            succ += 1
        if (it + 1) % 50 == 0:
            step *= 1.5 if succ / 50 > 0.2 else 0.8
            step = min(max(step, 1e-3), 2.0)
            succ = 0
    return x, fx, cx


if __name__ == "__main__":
    p = float(sys.argv[1]); n = int(sys.argv[2]); K = float(sys.argv[3])
    target = sys.argv[4]; seed = int(sys.argv[5]); iters = int(sys.argv[6])
    init = np.load(sys.argv[7]) if len(sys.argv) > 7 else None
    x, fx, cx = run(p, n, K, target, seed, iters, init)
    print(f"p={p} n={n} K={K} target={target} seed={seed}: obj={fx:.4f} "
          + " ".join(f"{k}={cx[k]:.3f}" for k in ["B2", "B3", "B4", "B5", "LT", "MT"]), flush=True)
    np.save(f"/tmp/cb_n004/best_{target}_p{p}_n{n}_K{K}_s{seed}.npy", x)
