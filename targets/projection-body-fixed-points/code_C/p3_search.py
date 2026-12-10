"""Search for positive solutions of the finite (P_3) system (p3_system.py), s_i = 1.

Unknowns are log-parametrized (all positive). For each converged solution we report the
realizability margins  4 w^i_j w^i_k - a_i,  zeta_i - a_i,  4 nu_ij nu_ik - zeta_i.
"""
import json
import os
import sys

import numpy as np
from scipy.optimize import least_squares

from p3_system import residuals, realizability, unpack, derived

HERE = os.path.dirname(os.path.abspath(__file__))


def run(seed, ntrials=400):
    rng = np.random.default_rng(seed)
    sols = []
    for t in range(ntrials):
        scale = 10 ** rng.uniform(-2, 1)
        y0 = np.log(np.concatenate([[64 * (1 + scale) * 10 ** rng.uniform(-0.5, 1.5)],
                                    scale * 10 ** rng.uniform(-1, 1, size=15)]))

        def f(y):
            x = np.exp(y)
            r = residuals(x)
            # normalize each equation by a natural size to avoid trivial scaling issues
            return r / (1.0 + np.abs(x[0]) * (1 + np.sum(np.abs(x[1:]))))

        try:
            res = least_squares(f, y0, xtol=1e-14, ftol=1e-14, gtol=1e-14, max_nfev=4000)
        except Exception:
            continue
        x = np.exp(res.x)
        r = residuals(x)
        rel = np.max(np.abs(r)) / (1 + x[0] * (1 + np.sum(x[1:])))
        if rel < 1e-10:
            g = realizability(x)
            sols.append({"x": x.tolist(), "rel_res": float(rel), "real_min": float(np.min(g)),
                         "real": g.tolist()})
    return sols


if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 300
    sols = run(seed, n)
    print("converged:", len(sols))
    feas = [s for s in sols if s["real_min"] > 0]
    print("realizable (all three crude constraints):", len(feas))
    # summary of which constraint fails
    if sols:
        G = np.array([s["real"] for s in sols])
        print("fraction violating each constraint:", np.mean(G < 0, axis=0).round(3).tolist())
        best = max(sols, key=lambda s: s["real_min"])
        c, a, w, z, zeta = unpack(np.array(best["x"]))
        print("best real_min", best["real_min"])
        print("c", c, "a", a, "z", z, "zeta", zeta)
        print("w", w)
    with open(os.path.join(HERE, f"p3_search_seed{seed}.json"), "w") as fh:
        json.dump({"n_converged": len(sols), "n_realizable": len(feas),
                   "best": max(sols, key=lambda s: s["real_min"]) if sols else None}, fh, indent=1)
