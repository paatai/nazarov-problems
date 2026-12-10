"""Bounded search for a strictly realizable solution of the finite (P_3) system (s_i = 1).
Log-variables (c, a, w, z, d) are confined to a box so that the degenerate limits (cube, K -> segment) found by the
unbounded penalty search are excluded.  Constraints (R1)-(R4) enter as hinge penalties.
Reports the minimal residual found and how many minimizers sit on the box boundary.
"""
import json
import os
import sys
import warnings

import numpy as np
from scipy.optimize import least_squares

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p3_penalty import quantities  # noqa: E402

warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__))


def r4_margins(q):
    out = []
    w, z, d = q["w"], q["z"], q["d"]
    for i in range(3):
        j, k = [x for x in range(3) if x != i]
        b = 4 * z[j] * z[k] + 4 * (z[j] * w[i, k] + z[k] * w[i, j])
        out.append((b - d[i]) / (b + d[i]))
    return np.array(out)


def fun(lx, lam, tau):
    r, m, q = quantities(lx)
    m = np.concatenate([m, r4_margins(q)])
    pen = np.sqrt(lam) * np.maximum(0.0, tau - m)
    out = np.concatenate([r, pen])
    out[~np.isfinite(out)] = 1e3
    return out


def run(seed, ntrial, B=6.0, lam=10.0, tau=0.0):
    rng = np.random.default_rng(seed)
    lo = -B * np.ones(16)
    hi = B * np.ones(16)
    lo[0], hi[0] = 0.0, 3 * B
    objs = []
    best = None
    nb = 0
    for t in range(ntrial):
        lx0 = rng.uniform(lo + 0.5, hi - 0.5)
        sol = least_squares(fun, lx0, args=(lam, tau), bounds=(lo, hi), xtol=1e-15, ftol=1e-15, gtol=1e-15,
                            max_nfev=4000)
        obj = float(np.sum(sol.fun ** 2))
        objs.append(obj)
        on_bd = bool(np.any(np.isclose(sol.x, lo, atol=1e-3)) or np.any(np.isclose(sol.x, hi, atol=1e-3)))
        nb += on_bd
        if best is None or obj < best["obj"]:
            r, m, q = quantities(sol.x)
            best = {"obj": obj, "on_boundary": on_bd, "lx": sol.x.tolist(), "res_max": float(np.max(np.abs(r))),
                    "marg_min": float(np.min(np.concatenate([m, r4_margins(q)])))}
    return best, sorted(objs), nb


if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    ntrial = int(sys.argv[2]) if len(sys.argv) > 2 else 40
    B = float(sys.argv[3]) if len(sys.argv) > 3 else 6.0
    best, objs, nb = run(seed, ntrial, B=B)
    print("best", json.dumps({k: best[k] for k in ["obj", "on_boundary", "res_max", "marg_min"]}))
    print("best lx", np.round(best["lx"], 3))
    print("objective quantiles (min, 10%, 50%):", objs[0], objs[len(objs) // 10], objs[len(objs) // 2])
    print("minimizers on boundary:", nb, "of", len(objs))
    with open(os.path.join(HERE, f"p3_bounded_seed{seed}_B{B}.json"), "w") as fh:
        json.dump({"best": best, "objs": objs[:20], "n_on_boundary": nb, "ntrial": len(objs)}, fh, indent=1)
