"""Hostile audit L: recheck the WORST double-precision apparent (HM) violations of t_HM.py (same generator and seed) with
mpmath at 50 and 80 digits; also a few n ~ 120-175 extreme cases (constructor's unrechecked regime)."""
import sys
import numpy as np
import mpmath as mp
from core import eta
from t_HM import config, eta_mp

if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 2026
    ntrial = int(sys.argv[2]) if len(sys.argv) > 2 else 3000
    rng = np.random.default_rng(seed)
    cases = []
    for trial in range(ntrial):
        kind = trial % 3
        n = int(rng.integers(3, 50))
        b = float(rng.choice([0.01, 0.1, 0.3, 0.5, 0.7, 0.9, 0.99]))
        gaps = config(rng, kind, n)
        if gaps.min() <= 1e-14:
            continue
        n = len(gaps)
        c = np.exp(rng.uniform(-10, 10, n))
        r = int(rng.integers(0, n))
        e = eta(gaps, c, b, r)
        inc = np.max(np.diff(e))
        if inc > 1e-10:
            cases.append((inc, trial, kind, n, b, np.roll(gaps, -r), np.roll(c, -r)))
    cases.sort(key=lambda x: -x[0])
    print(f"seed {seed}: {len(cases)} cases with double-precision increase > 1e-10; rechecking the worst 12", flush=True)
    worst = -mp.inf
    for inc, trial, kind, n, b, g, c in cases[:12]:
        mp.mp.dps = 50
        v50 = eta_mp(g, c, b)
        mp.mp.dps = 80
        v80 = eta_mp(g, c, b)
        worst = max(worst, v80)
        print(f"trial {trial} kind {kind} n={n} beta={b}: double {inc:+.3e} -> 50 dig {mp.nstr(v50, 4)}, 80 dig {mp.nstr(v80, 4)}",
              flush=True)
    print(f"max over rechecked (80 digits): {mp.nstr(worst, 4)}", flush=True)
    # large-n extreme cases
    rng = np.random.default_rng(seed + 1)
    mp.mp.dps = 50
    for k in range(3):
        n = int(rng.integers(120, 176))
        b = [0.5, 0.9, 0.99][k]
        gaps = config(rng, 1, n)
        if gaps.min() <= 1e-14:
            continue
        n = len(gaps)
        c = np.exp(rng.uniform(-12, 12, n))
        e = eta(gaps, c, b, 0)
        inc = np.max(np.diff(e))
        v = eta_mp(gaps, c, b)
        print(f"large extreme n={n} beta={b}: double {inc:+.3e} -> 50 digits {mp.nstr(v, 4)}", flush=True)
