"""Adversarial test of the packing condition (P_a) of Sec. 7: maximize the root value of the normalized
K_a (a = 1/(p-1) by default) subject to normalized B2..B5 <= K, as in search_mts.py.
Usage: python3 search_pack.py p n K seed iters [a]"""
import sys
import numpy as np
from conds import averages, all_consts, normalized
from search import build, KEYS
from packing import packing


def pack_root(v, w, p, a):
    X, Y = averages(v), averages(w)
    n = len(X) - 1
    lam_par = np.array([X[0][0] * Y[0][0]]); m_par = np.array([-np.inf]); tot = 0.0
    for k in range(1, n + 1):
        par = np.arange(2 ** k) // 2
        m = np.maximum(m_par[par], lam_par[par])
        lam = X[k] * Y[k]
        inQ = np.ceil(np.log2(m)) < np.log2(np.maximum(lam, 1e-300))
        tot += float(np.sum(np.where(inQ, (X[k] * Y[k] ** (p - 1)) ** a * X[k], 0.0))) * 2.0 ** (-k)
        lam_par, m_par = lam, m
    return tot / X[0][0]


def objective(params, n, p, K, a):
    v, w = build(params, n)
    c = all_consts(v, w, p)
    cn = normalized(c, p)
    if any(not np.isfinite(cn[k]) for k in cn):
        return -np.inf, cn, np.nan
    m = pack_root(v, w, p, a) / c["B1"] ** a
    pen = sum(max(0.0, np.log(cn[k]) - np.log(K)) for k in KEYS)
    return np.log(m) - 50.0 * pen, cn, m


if __name__ == "__main__":
    p = float(sys.argv[1]); n = int(sys.argv[2]); K = float(sys.argv[3])
    seed = int(sys.argv[4]); iters = int(sys.argv[5])
    a = float(sys.argv[6]) if len(sys.argv) > 6 else 1 / (p - 1)
    rng = np.random.default_rng(seed); M = 2 ** n - 1
    x = 0.3 * rng.standard_normal((2, M))
    fx, cx, mx = objective(x, n, p, K, a)
    step, succ = 0.3, 0
    for it in range(iters):
        mask = rng.random((2, M)) < 0.1
        y = x + step * rng.standard_normal((2, M)) * mask
        fy, cy, my = objective(y, n, p, K, a)
        if fy >= fx:
            x, fx, cx, mx = y, fy, cy, my
            succ += 1
        if (it + 1) % 50 == 0:
            step *= 1.5 if succ / 50 > 0.2 else 0.8
            step = min(max(step, 1e-3), 2.0)
            succ = 0
    v, w = build(x, n)
    full = packing(v, w, p, a) / all_consts(v, w, p)["B1"] ** a
    print(f"p={p} n={n} K={K} seed={seed} a={a:.3f}: K_a_root={mx:.3f} K_a_sup={full:.3f} "
          + " ".join(f"{k}={cx[k]:.3f}" for k in ["B2", "B3", "B4", "B5", "LT", "MT"]), flush=True)
    np.save(f"/tmp/cb_n004/pack_p{p}_n{n}_K{K}_s{seed}.npy", x)
