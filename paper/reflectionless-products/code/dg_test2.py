"""Constructor K, scratch numerics (evidence only): adversarial cases for (DG).

(DG): gap_r >= kappa * (m_r + m_{r+1})/2 for the k-reflectionless periodic discrete configuration
(total mass 1).  Cases: one heavy atom W in a fine medium (n light particles), W from 0.9 to 0.002;
heavy atoms separated by little medium; very wide random weights; beta near 0 and near 1;
a 'Cantor-type' discretisation (fat Cantor level L, one atom per hole, K particles per slab).
"""
import os
import sys
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "code_J"))
from qmin import scheme, build  # noqa: E402
from dg_test import run_case  # noqa: E402

if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    rng = np.random.default_rng(7)
    betas = [0.1, 0.5, 0.9, 0.97]
    if which in ("all", "heavy"):
        for b in betas:
            for W in [0.9, 0.5, 0.1, 0.02]:
                for n in [100, 400]:
                    c = [W] + [(1.0 - W) / n] * n
                    run_case(f"atom {W:g} + medium n={n}", c, b)
    if which in ("all", "random"):
        for b in betas:
            for trial in range(3):
                run_case(f"loguniform 1e-12..1 n=80 #{trial}", 10 ** rng.uniform(-12, 0, 80), b)
            # two heavy atoms with a little medium between them, lots of medium elsewhere
            c = [0.3] + [1e-3] * 10 + [0.3] + [0.39 / 100] * 100
            run_case("H,10x1e-3,H,medium", c, b)
            c = [0.3, 1e-6, 0.3] + [0.4 / 100] * 100
            run_case("H,1e-6,H,medium", c, b)
    if which in ("all", "cantor"):
        for b in [0.5, 0.8, 0.97]:
            for L in [3, 4, 5]:
                ints, holes = scheme(L, 0.5)
                s, c, kind = build(ints, holes, 12)
                run_case(f"Cantor L={L} K=12", c, b)
