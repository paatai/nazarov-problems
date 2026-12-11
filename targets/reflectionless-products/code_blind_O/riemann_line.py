"""Sanity check (evidence only): for t >= 0, L > 0,
   (1/L) int_t^{t+L} s^{-beta} ds <= (t + kappa_beta L)^{-beta},  kappa_beta = (1-beta)^{1/beta},
with equality at t = 0; and failure for kappa slightly above kappa_beta at t = 0+.
"""
import numpy as np

def mean_pow(t, L, b):
    return ((t + L) ** (1 - b) - t ** (1 - b)) / ((1 - b) * L)

worst = np.inf
for b in [0.05, 0.1, 0.3, 0.5, 0.7, 0.9, 0.97]:
    k = (1 - b) ** (1 / b)
    for L in [1e-3, 1e-1, 1.0, 10.0]:
        t = np.concatenate([[0.0], np.logspace(-8, 4, 4000) * L])
        lhs = mean_pow(t, L, b)
        rhs = (t + k * L) ** (-b)
        rel = (rhs - lhs) / rhs
        worst = min(worst, rel.min())
        # kappa above kappa_beta fails near t = 0
        rhs2 = (t + 1.02 * k * L) ** (-b)
        assert (rhs2 - lhs)[0] < 0
print("smallest relative margin (should be >= -1e-12):", worst)
