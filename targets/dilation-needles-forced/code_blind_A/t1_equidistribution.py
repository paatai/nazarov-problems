# Curated by Paata Ivanisvili
"""Test of the equidistribution lemma used to pass from functions to open sets.

Claim: for every segment J, every a in [0,1] and eps > 0
    | mes{w in J : 0 < frac(|w|^2/eps) < a} - a*mes(J) | <= 5*sqrt(eps).
On a line |w|^2 = (t-t0)^2 + c0 with t the arc length, so the measure is computed
exactly by summing over the level intervals.
"""
import numpy as np

rng = np.random.default_rng(1)


def half(c0, l, r, a, eps):
    """mes{u in [l,r] : 0 < frac((u^2+c0)/eps) < a}, 0 <= l <= r, by exact roots."""
    if r <= l:
        return 0.0
    k = np.arange(np.floor((l * l + c0) / eps), np.floor((r * r + c0) / eps) + 1)
    p = np.sqrt(np.maximum(k * eps - c0, 0.0))
    q = np.sqrt(np.maximum((k + a) * eps - c0, 0.0))
    return float(np.maximum(np.minimum(q, r) - np.maximum(p, l), 0.0).sum())


def measure(t0, c0, lo, hi, a, eps):
    right = half(c0, max(lo - t0, 0.0), max(hi - t0, 0.0), a, eps)
    left = half(c0, max(t0 - hi, 0.0), max(t0 - lo, 0.0), a, eps)
    return right + left


worst = 0.0
for eps, trials in ((1e-1, 4000), (1e-2, 4000), (1e-3, 3000), (1e-4, 1000)):
    w = 0.0
    for _ in range(trials):
        t0 = rng.uniform(-3, 3) if rng.random() < 0.8 else rng.uniform(-0.1, 0.1)
        c0 = rng.uniform(0, 4)
        lo = rng.uniform(-2, 2)
        hi = lo + rng.uniform(0, 3)
        a = rng.random()
        err = abs(measure(t0, c0, lo, hi, a, eps) - a * (hi - lo))
        w = max(w, err / np.sqrt(eps))
    worst = max(worst, w)
    print(f"eps={eps:g}: max error/sqrt(eps) = {w:.4f}", flush=True)
print("bound 5 respected:", bool(worst <= 5))
