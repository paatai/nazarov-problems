"""Constructor K, scratch numerics (evidence only): adversarial search for counterexamples to (DG).

Minimize, over the weights (log-parametrized, cyclic order = index order), the smallest ratio
gap_r / ((c_r+c_{r+1})/2) of the k-reflectionless periodic configuration (total mass 1).
Random restarts + Nelder-Mead.  Field residuals (not weighted gradients) are checked at the optimum.
"""
import os
import sys
import numpy as np
from scipy.optimize import minimize as sp_minimize

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "code_J"))
from qmin import phi  # noqa: E402
from dg_test import solve, ratios  # noqa: E402


def field_resid(q, c, b):
    D = q[:, None] - q[None, :]
    F = np.sum(phi(D, b) * c[None, :], axis=1)
    return np.max(np.abs(F - np.mean(F)))


def minratio(logc, b):
    c = np.exp(np.clip(logc, -25, 0))
    try:
        q, cc, gn = solve(c, b, tol=1e-12)
    except Exception:
        return 10.0
    if not np.all(np.isfinite(q)):
        return 10.0
    return ratios(q, cc).min()


if __name__ == "__main__":
    b = float(sys.argv[1])
    n = int(sys.argv[2])
    seed = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    rng = np.random.default_rng(seed)
    best = (10.0, None)
    for rs in range(6):
        x0 = rng.uniform(-12, 0, n)
        res = sp_minimize(minratio, x0, args=(b,), method="Nelder-Mead",
                          options=dict(maxfev=1500, xatol=1e-3, fatol=1e-5))
        c = np.exp(np.clip(res.x, -25, 0))
        q, cc, gn = solve(c, b, tol=1e-13)
        r = ratios(q, cc)
        i = int(np.argmin(r))
        fr = field_resid(q, cc, b)
        print(f"beta={b} n={n} restart={rs}: min ratio={r.min():.4f} fieldres={fr:.1e} "
              f"at weights {cc[i]:.2e},{cc[(i + 1) % n]:.2e}; log10 weights range "
              f"[{np.log10(cc.min()):.1f},{np.log10(cc.max()):.1f}]", flush=True)
        if r.min() < best[0]:
            best = (r.min(), np.round(np.log10(cc), 2))
    print("best", best[0], "log10 weights", best[1].tolist(), flush=True)
