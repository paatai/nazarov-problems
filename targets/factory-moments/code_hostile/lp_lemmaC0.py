"""Hostile audit, numerical check N4 (evidence only) for the elementary replacement of HNP Result 11 proposed in
audit_hostile.md (Lemma C0): if P = sum_k c_k p_{m,k}, c_k >= 0, and P <= 1 on [1/8, 7/8], then |P''(x0)| <= K m for
x0 in [1/4, 3/4], with the proven constant K = 2 (16/3)^2 8 e^{1/4} ~ 584.

LP: maximize +-P''(x0) over c >= 0 subject to P(y) <= 1 on a grid of [1/8, 7/8] only (no constraint elsewhere).
Variables are rescaled, v_k = c_k s_k with s_k = max_grid p_{m,k}, so that the constraint matrix has entries in [0, 1].
Reports R = max |P''(x0)| / m.
"""
import numpy as np
from scipy.optimize import linprog
from scipy.special import gammaln


def logp(m, y):
    k = np.arange(m + 1)
    lc = gammaln(m + 1) - gammaln(k + 1) - gammaln(m - k + 1)
    return lc[None, :] + k[None, :] * np.log(y)[:, None] + (m - k)[None, :] * np.log1p(-y)[:, None]


def run(m, x0, ngrid=1500):
    y = np.linspace(1 / 8, 7 / 8, ngrid)
    LP = logp(m, y)
    logs = LP.max(axis=0)
    Acon = np.exp(LP - logs[None, :])
    k = np.arange(m + 1)
    lx = logp(m, np.array([x0]))[0]
    ratio = ((k - m * x0) ** 2 - (k - m * x0) * (1 - 2 * x0) - m * x0 * (1 - x0)) / (x0 * (1 - x0)) ** 2
    obj = np.exp(lx - logs) * ratio
    best = 0.0
    for sgn in (1, -1):
        res = linprog(-sgn * obj, A_ub=Acon, b_ub=np.ones(ngrid), bounds=[(0, None)] * (m + 1), method="highs")
        if res.status != 0:
            return float("nan")
        best = max(best, -res.fun)
    return best / m


if __name__ == "__main__":
    print("N4: LP test of Lemma C0 (bound only on [1/8,7/8]); R = max|P''(x0)|/m; proven bound K ~ 584")
    for m in [8, 16, 32, 64, 128, 256, 512]:
        row = "  ".join(f"x0={x0:.3f}: {run(m, x0):7.3f}" for x0 in [0.25, 0.375, 0.5])
        print(f"  m={m:4d}  {row}")
