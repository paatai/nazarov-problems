"""Constructor K, scratch numerics (evidence only).

(1) Continuum limit of the gap ratio next to one atom W in a medium of n equal particles:
    ratio = gap/((W + m)/2), m = (1-W)/n, for n = 200..1600; the minimal ratio over all gaps is
    also printed.  The field residual max_r |F(q_r) - mean F| (field, not weighted gradient) is printed.
(2) Re-run of the failed wide-range random case with the field residual.
"""
import os
import sys
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "code_J"))
from qmin import phi  # noqa: E402
from dg_test import solve, ratios  # noqa: E402


def field_resid(q, c, b):
    D = q[:, None] - q[None, :]
    F = np.sum(phi(D, b) * c[None, :], axis=1)
    return np.max(np.abs(F - np.mean(F)))


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "atom"
    if which == "atom":
        for b in [0.5, 0.97]:
            for W in [0.5, 0.1, 0.02]:
                for n in [200, 400, 800, 1600]:
                    c = np.array([W] + [(1.0 - W) / n] * n)
                    q, cc, gn = solve(c, b)
                    r = ratios(q, cc)
                    g = 0.5 * ((q[1] - q[0]) + (q[0] + 1 - q[-1]))
                    print(f"beta={b} W={W} n={n:5d} fieldres={field_resid(q, cc, b):.1e} "
                          f"atom gap ratio={g / (0.5 * (cc[0] + cc[1])):.4f} 2g/W={2 * g / W:.4f} "
                          f"min ratio={r.min():.4f}", flush=True)
    else:
        rng = np.random.default_rng(7)
        for b in [0.1]:
            for trial in range(3):
                c = 10 ** rng.uniform(-12, 0, 80)
                if trial != 1:
                    continue
                q, cc, gn = solve(c, b, tol=1e-14)
                r = ratios(q, cc)
                i = int(np.argmin(r))
                print(f"beta={b} trial {trial}: gradres={gn:.1e} fieldres={field_resid(q, cc, b):.1e} "
                      f"min ratio={r.min():.4f} at weights {cc[i]:.2e},{cc[(i + 1) % len(cc)]:.2e}", flush=True)
