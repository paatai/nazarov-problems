"""Constructor L, scratch numerics (evidence only): locate the worst extreme case of hm_check2 and recheck it
in high precision; then a moderate-range test (weights e^{+-6}, clusters of width >= 1e-2)."""
import numpy as np
import mpmath as mp
from hm_test import eta_of, worst_increase
from hm_check2 import eta_mp

if __name__ == "__main__":
    rng = np.random.default_rng(11)
    best = (-np.inf, None)
    for trial in range(1500):
        n = int(rng.integers(3, 200))
        b = float(rng.choice([0.02, 0.1, 0.5, 0.9, 0.98]))
        nc = int(rng.integers(1, 5))
        centers = rng.uniform(0, 1, nc)
        widths = 10.0 ** rng.uniform(-4, 0, nc)
        q = np.mod(np.concatenate([centers[i] + widths[i] * rng.uniform(0, 1, n // nc + 1) for i in range(nc)])[:n], 1.0)
        q = np.sort(q); q = q - q[0]
        if len(q) < 3 or np.min(np.diff(np.concatenate([q, [1.0]]))) < 1e-10:
            continue
        c = np.exp(rng.uniform(-12, 12, len(q)))
        wi = worst_increase(eta_of(q, c, b))
        if wi > best[0]:
            best = (wi, (q.copy(), c.copy(), b, trial))
    wi, (q, c, b, trial) = best
    print(f"worst extreme case: trial {trial}, n={len(q)}, beta={b}, double precision increase {wi:+.3e}", flush=True)
    if len(q) <= 80:
        mp.mp.dps = 80
        print(f"  80 digits: {mp.nstr(eta_mp(q, c, b), 5)}", flush=True)
    # count double-precision 'violations' above 1e-8 in moderate ranges
    rng = np.random.default_rng(13)
    worst = -np.inf
    cnt = 0
    for trial in range(2000):
        n = int(rng.integers(3, 120))
        b = float(rng.uniform(0.02, 0.98))
        nc = int(rng.integers(1, 5))
        centers = rng.uniform(0, 1, nc)
        widths = 10.0 ** rng.uniform(-2, 0, nc)
        q = np.mod(np.concatenate([centers[i] + widths[i] * rng.uniform(0, 1, n // nc + 1) for i in range(nc)])[:n], 1.0)
        q = np.sort(q); q = q - q[0]
        if len(q) < 3 or np.min(np.diff(np.concatenate([q, [1.0]]))) < 1e-7:
            continue
        c = np.exp(rng.uniform(-6, 6, len(q)))
        wi = worst_increase(eta_of(q, c, b))
        worst = max(worst, wi)
        cnt += wi > 1e-8
    print(f"moderate random configurations (2000 trials): max increase = {worst:+.3e}, cases above 1e-8: {cnt}", flush=True)
