"""Constructor K, scratch numerics (evidence only): sanity check of the inequality of Lemma K.9'
W Phi_1(gamma) <= (1/lambda') int_0^{2 gamma} Phi_1  on exact equilibria
(one atom W = (2p-1) m between particles of weight m; lambda' = min(1, ratios of non-adjacent gaps)).
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "code_J"))
sys.path.insert(0, os.path.dirname(__file__))
from qmin import phi, Vt  # noqa: E402
from dg_test import solve, ratios  # noqa: E402

for b in [0.3, 0.5, 0.9]:
    for n, p in [(400, 3), (800, 9), (1600, 17), (1600, 60)]:
        c = np.array([2 * p - 1.0] + [1.0] * n)
        q, cc, gn = solve(c, b)
        r = ratios(q, cc)
        lam = r[0]
        lamp = min(1.0, np.min(r[1:-1]))
        g = q[1] - q[0]
        W, m = cc[0], cc[1]
        lhs = W * float(phi(np.array([g]), b)[0])
        rhs = -float(Vt(np.array([2 * g]), b)[0]) / lamp
        rho2 = g * float(phi(np.array([g]), b)[0]) / (-float(Vt(np.array([2 * g]), b)[0]))
        print(f"beta={b} n={n} p={p} gamma={g:.4f} lambda={lam:.4f} lambda'={lamp:.4f} "
              f"lhs={lhs:.4f} rhs={rhs:.4f} ok={lhs <= rhs} bound={lamp * (2 - 1 / p) * rho2:.4f}", flush=True)
