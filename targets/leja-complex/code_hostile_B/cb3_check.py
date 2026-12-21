"""Hostile audit B, Lemma C-B3: I_tau >= I_1 (indeed I_tau >= I_1 / tau, since m >= 1) and invariance of I_tau under
similarities z -> lam z + c, on random planar configurations, against brute force over switching sequences."""
import itertools
import math
import numpy as np
from common import log_itau_blockdp


def brute(y, tau):
    q = len(y) - 1
    den = float(np.sum(np.log(np.abs(y[1:] - y[0]))))
    best = np.inf
    for r in range(q):
        for S in itertools.combinations(range(1, q), r):
            n = (0,) + S + (q,)
            v = (len(n) - 1) * math.log(1 / tau)
            for l in range(len(n) - 1):
                v += float(np.sum(np.log(np.abs(y[n[l + 1]] - y[n[l]:n[l + 1]]))))
            best = min(best, v - den)
    return best


if __name__ == "__main__":
    rng = np.random.default_rng(7)
    worst_dp, worst_inv, viol = 0.0, 0.0, 0
    for _ in range(400):
        q = int(rng.integers(1, 11))
        y = rng.normal(size=q + 1) + 1j * rng.normal(size=q + 1)
        lam = complex(rng.normal(), rng.normal()) * 10 ** rng.uniform(-3, 3)
        c = complex(rng.normal(), rng.normal()) * 100
        l1 = log_itau_blockdp(y, 1.0)
        for tau in (1.0, 0.7, 0.3):
            lt = log_itau_blockdp(y, tau)
            worst_dp = max(worst_dp, abs(lt - brute(y, tau)))
            worst_inv = max(worst_inv, abs(lt - log_itau_blockdp(lam * y + c, tau)))
            if lt < l1 + math.log(1 / tau) - 1e-12:
                viol += 1
    print("400 random configurations, tau in {1, 0.7, 0.3}:")
    print("  max |block DP - brute force| = %.2e" % worst_dp)
    print("  max |log I_tau(y) - log I_tau(lam y + c)| = %.2e" % worst_inv)
    print("  violations of I_tau >= I_1 / tau: %d" % viol)
