"""Sanity checks of the reconstructed chain of inequalities on random dyadic weights."""
import sys
import numpy as np
from constants import all_constants, bounds

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)


def random_weight(N, kind):
    if kind == "lognormal":
        return np.exp(rng.normal(0, 2.0, 2 ** N))
    if kind == "cascade":
        f = np.ones(1)
        for _ in range(N):
            m = rng.uniform(0.02, 1.98, len(f))
            f = np.stack([f * m, f * (2 - m)], 1).ravel()
        return f
    if kind == "sparse":
        f = np.full(2 ** N, 1e-3)
        idx = rng.choice(2 ** N, size=max(1, 2 ** N // 50), replace=False)
        f[idx] = rng.exponential(100.0, len(idx))
        return f
    raise ValueError(kind)


worst = {}
for trial in range(300):
    N = int(rng.integers(3, 10))
    p = float(rng.choice([2.2, 2.5, 3.0, 4.0, 6.0, 10.0]))
    kv, kw = rng.choice(["lognormal", "cascade", "sparse"], 2)
    v, w = random_weight(N, kv), random_weight(N, kw)
    if rng.random() < 0.3:  # correlated / anticorrelated pairs
        w = v ** rng.choice([-1.0 / (p - 1), 1.0, -1.0, 0.5]) * np.exp(rng.normal(0, 0.3, 2 ** N))
    res = all_constants(v, w, p)
    bd = bounds(res)
    ratios = dict(
        CM=res["CM"] / bd["CM_bound"],
        KX=res["KX"] / bd["KX_bound"],
        K=res["K"] / bd["K_bound"],
        Kfull=res["K"] / bd["K_bound_full"],
        CLT=res["CLT"] / bd["CLT_bound"],
    )
    for k, x in ratios.items():
        if x > worst.get(k, (0,))[0]:
            worst[k] = (x, N, p, kv, kw)
for k, x in worst.items():
    print(f"max ratio {k:5s} = {x[0]:.4g}   (N={x[1]}, p={x[2]}, v:{x[3]}, w:{x[4]})")
