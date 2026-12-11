"""Constructor K, scratch numerics (evidence only): the sharper inequality (DG-min)
gap_r >= min(c_r, c_{r+1})  (total mass 1), sharp for equal weights; ratio printed = gap_r / min(c_r, c_{r+1}).
"""
import os
import sys
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "code_J"))
from qmin import phi  # noqa: E402
from dg_test import solve  # noqa: E402


def field_resid(q, c, b):
    D = q[:, None] - q[None, :]
    F = np.sum(phi(D, b) * c[None, :], axis=1)
    return np.max(np.abs(F - np.mean(F)))


def minratio_min(q, c):
    g = np.diff(np.append(q, q[0] + 1.0))
    mn = np.minimum(c, np.roll(c, -1))
    r = g / mn
    i = int(np.argmin(r))
    return r[i], c[i], c[(i + 1) % len(c)]


if __name__ == "__main__":
    rng = np.random.default_rng(11)
    for b in [0.3, 0.7, 0.95]:
        worst = 10
        for trial in range(30):
            n = int(rng.integers(3, 40))
            kind = trial % 3
            if kind == 0:
                c = rng.uniform(0.5, 1.5, n)
            elif kind == 1:
                c = 10 ** rng.uniform(-4, 0, n)
            else:
                c = np.where(rng.random(n) < 0.2, 10 ** rng.uniform(-1, 0, n), 10 ** rng.uniform(-3, -2.5, n))
            q, cc, gn = solve(c, b, tol=1e-13)
            fr = field_resid(q, cc, b)
            r, a1, a2 = minratio_min(q, cc)
            worst = min(worst, r)
            if r < 1.0 or trial < 3:
                print(f"beta={b} trial={trial} kind={kind} n={n} fieldres={fr:.1e} gap/min(c)={r:.4f} "
                      f"at {a1:.2e},{a2:.2e}", flush=True)
        print(f"beta={b}: worst gap/min(c) over 30 trials = {worst:.4f}", flush=True)
