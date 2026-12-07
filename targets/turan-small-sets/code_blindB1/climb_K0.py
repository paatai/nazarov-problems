"""Adversarial hill-climb (evidence only) for the ratio sup_I|h'/h - Q_h'/Q_h| / (13.6(n-1) + 3.81 sigma)."""
import sys
import time
import numpy as np
from check_K0 import test_one

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 3)
TMAX = float(sys.argv[2]) if len(sys.argv) > 2 else 500.0
t_start = time.time()
best_overall = 0.0
while time.time() - t_start < TMAX:
    n = int(rng.integers(2, 6))
    sigma = float(np.exp(rng.uniform(np.log(0.2), np.log(25))))
    inner = np.sort(rng.uniform(0, 1, n - 2))
    logc = rng.uniform(-3, 3, n)
    argc = rng.uniform(0, 2 * np.pi, n)

    def ratio(inner, logc, argc, sigma):
        lam = sigma * np.concatenate([[0.0], np.clip(inner, 1e-3, 1 - 1e-3), [1.0]])
        if np.min(np.diff(lam)) < 1e-3 * sigma:
            return -1
        c = np.exp(logc + 1j * argc)
        with np.errstate(all="ignore"):
            r = test_one(c, lam)
        return -1 if r is None else r[0] / r[1]

    cur = ratio(inner, logc, argc, sigma)
    for it in range(60):
        step = 0.5 * 0.97 ** it
        ni = np.sort(np.clip(inner + step * 0.2 * rng.normal(size=inner.shape), 0, 1))
        nl = logc + step * rng.normal(size=n)
        na = argc + step * rng.normal(size=n)
        ns = sigma * np.exp(0.2 * step * rng.normal())
        r = ratio(ni, nl, na, ns)
        if r > cur:
            cur, inner, logc, argc, sigma = r, ni, nl, na, ns
    if cur > best_overall:
        best_overall = cur
        print(f"new best ratio {cur:.4f}  n={n} sigma={sigma:.3f} lam/sigma={np.round(inner, 3)} log|c|={np.round(logc, 2)}",
              flush=True)
print("FINAL best ratio", best_overall, flush=True)
