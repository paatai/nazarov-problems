"""Constructor L, scratch numerics (evidence only): extreme-range (HM) tests with n <= 60; every apparent
double-precision violation (> 1e-9) is recomputed with 60 significant digits."""
import numpy as np
import mpmath as mp
from hm_test import eta_of, worst_increase
from hm_check2 import eta_mp

mp.mp.dps = 60

if __name__ == "__main__":
    rng = np.random.default_rng(17)
    apparent, rechecked, worst_mp = 0, 0, -mp.inf
    worst_double_ok = -np.inf
    for trial in range(4000):
        n = int(rng.integers(3, 61))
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
        if wi > 1e-9:
            apparent += 1
            if rechecked < 12:
                v = eta_mp(q, c, b)
                rechecked += 1
                worst_mp = max(worst_mp, v)
                print(f"trial {trial}: n={len(q)} beta={b} double {wi:+.3e} -> 60 digits {mp.nstr(v, 4)}", flush=True)
        else:
            worst_double_ok = max(worst_double_ok, wi)
    print(f"extreme tests n<=60: apparent violations {apparent}/4000, rechecked {rechecked}, "
          f"max over rechecked (60 digits) {mp.nstr(worst_mp, 4)}", flush=True)
