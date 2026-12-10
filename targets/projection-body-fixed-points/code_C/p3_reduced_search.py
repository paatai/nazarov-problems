"""Search the 4-dimensional solution set of the reduced (P_3) system for points satisfying all positivity /
realizability constraints.  Stage 1: random starts, least squares on the 6 residuals (log variables).
Stage 2: from each converged point, SLSQP maximizing the feasibility margin subject to residuals = 0.
"""
import json
import os
import sys
import warnings

import numpy as np
from scipy.optimize import least_squares, minimize

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p3_reduced import solve_all, feasibility_margin  # noqa: E402

warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__))
NAMES = ["kappa"] * 3 + ["d"] * 3 + ["a"] * 3 + ["box_C"] * 3 + ["box_N"] * 3 + ["NL_gt_G"] * 3


def resid(lp):
    p = np.exp(np.clip(lp, -40, 40))
    out = solve_all(p)
    if out is None:
        return np.ones(6) * 1e3
    r, _ = out
    if not np.all(np.isfinite(r)):
        return np.ones(6) * 1e3
    return r


def margin(lp):
    p = np.exp(np.clip(lp, -40, 40))
    out = solve_all(p)
    if out is None:
        return -1.0, None
    r, f = out
    m, ms = feasibility_margin(f)
    return m, ms


def run(seed, ntrial):
    rng = np.random.default_rng(seed)
    stats = {"converged": 0, "feasible": 0, "viol_counts": {}, "best": None}
    best = -np.inf
    for t in range(ntrial):
        lp0 = rng.normal(0, 1.5, 10)
        lp0[9] = np.log(64) + rng.normal(0, 2)
        sol = least_squares(resid, lp0, xtol=1e-14, ftol=1e-14, gtol=1e-14, max_nfev=4000)
        if np.max(np.abs(sol.fun)) > 1e-10:
            continue
        stats["converged"] += 1
        m, ms = margin(sol.x)
        if ms is None:
            continue
        worst = NAMES[int(np.argmin(ms))]
        stats["viol_counts"][worst] = stats["viol_counts"].get(worst, 0) + 1
        # stage 2: maximize margin on the solution manifold
        cons = [{"type": "eq", "fun": lambda x: resid(x[:10])}]

        def negt(x):
            return -x[10]

        def ineq(x):
            mm, mss = margin(x[:10])
            if mss is None:
                return -np.ones(18)
            return np.array(mss) - x[10]
        x0 = np.concatenate([sol.x, [m]])
        cons.append({"type": "ineq", "fun": ineq})
        try:
            opt = minimize(negt, x0, constraints=cons, method="SLSQP",
                           options={"maxiter": 300, "ftol": 1e-12})
            x = opt.x[:10]
            if np.max(np.abs(resid(x))) < 1e-8:
                m2, ms2 = margin(x)
            else:
                m2, ms2 = m, ms
                x = sol.x
        except Exception:
            m2, ms2, x = m, ms, sol.x
        if m2 > 0:
            stats["feasible"] += 1
        if m2 > best:
            best = m2
            p = np.exp(x)
            _, f = solve_all(p)
            stats["best"] = {"margin": float(m2), "margins": [float(v) for v in ms2],
                             "p": [float(v) for v in p],
                             "derived": {k: [float(v) for v in f[k]] for k in f}}
    return stats


if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    ntrial = int(sys.argv[2]) if len(sys.argv) > 2 else 100
    st = run(seed, ntrial)
    print(json.dumps({k: st[k] for k in ["converged", "feasible", "viol_counts"]}, indent=1))
    if st["best"] is not None:
        print("best margin", st["best"]["margin"])
        print("margins", np.round(st["best"]["margins"], 4))
        print("p", np.round(st["best"]["p"], 5))
    with open(os.path.join(HERE, f"p3_reduced_seed{seed}.json"), "w") as fh:
        json.dump(st, fh, indent=1)
