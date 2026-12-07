"""Adversarial test of the Missing Lemma (MT Sigma): maximize the root value of C_{MT Sigma}
(normalized by B1^{2/(p-2)}) subject to the normalized B2..B5 <= K, with the cascade
parametrization and evolution strategy of search.py.  At the end, report the sup over all R.
Usage: python3 search_mts.py p n K seed iters [init.npy]
"""
import sys
import numpy as np
from conds import averages, all_consts, normalized
from search import build, KEYS
from verify_sec4b import corona_data
from mts_extremizers import c_mts


def mts_root(v, w, p):
    X, Y = averages(v), averages(w)
    _, _, _, acc, run = corona_data(X, Y)
    return float(np.mean((acc[-1] + run[-1]) ** (p / (p - 2)) * w) / X[0][0])


def objective(params, n, p, K):
    v, w = build(params, n)
    c = all_consts(v, w, p)
    cn = normalized(c, p)
    if any(not np.isfinite(cn[k]) for k in cn):
        return -np.inf, cn, np.nan
    m = mts_root(v, w, p) / c["B1"] ** (2 / (p - 2))
    pen = sum(max(0.0, np.log(cn[k]) - np.log(K)) for k in KEYS)
    return np.log(m) - 50.0 * pen, cn, m


def run(p, n, K, seed, iters, init=None):
    rng = np.random.default_rng(seed)
    M = 2 ** n - 1
    x = 0.3 * rng.standard_normal((2, M)) if init is None else init.copy()
    fx, cx, mx = objective(x, n, p, K)
    step, succ = 0.3, 0
    for it in range(iters):
        mask = rng.random((2, M)) < 0.1
        y = x + step * rng.standard_normal((2, M)) * mask
        fy, cy, my = objective(y, n, p, K)
        if fy >= fx:
            x, fx, cx, mx = y, fy, cy, my
            succ += 1
        if (it + 1) % 50 == 0:
            step *= 1.5 if succ / 50 > 0.2 else 0.8
            step = min(max(step, 1e-3), 2.0)
            succ = 0
    return x, fx, cx, mx


if __name__ == "__main__":
    p = float(sys.argv[1]); n = int(sys.argv[2]); K = float(sys.argv[3])
    seed = int(sys.argv[4]); iters = int(sys.argv[5])
    init = np.load(sys.argv[6]) if len(sys.argv) > 6 else None
    x, fx, cx, mx = run(p, n, K, seed, iters, init)
    v, w = build(x, n)
    full = c_mts(v, w, p) / all_consts(v, w, p)["B1"] ** (2 / (p - 2))
    print(f"p={p} n={n} K={K} seed={seed}: MTSigma_root={mx:.3f} MTSigma_sup={full:.3f} "
          + " ".join(f"{k}={cx[k]:.3f}" for k in ["B2", "B3", "B4", "B5", "LT", "MT"]), flush=True)
    np.save(f"/tmp/cb_n004/mts_p{p}_n{n}_K{K}_s{seed}.npy", x)
