"""Same as p3_bounded.py but with no realizability penalties: only the 12 equations, all variables > 0 (log box)."""
import json, os, sys, warnings
import numpy as np
from scipy.optimize import least_squares
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p3_penalty import quantities  # noqa: E402
warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__))


def fun(lx):
    r, m, q = quantities(lx)
    r = np.array(r)
    r[~np.isfinite(r)] = 1e3
    return r


if __name__ == "__main__":
    seed = int(sys.argv[1]); ntrial = int(sys.argv[2]); B = float(sys.argv[3])
    rng = np.random.default_rng(seed)
    lo = -B * np.ones(16); hi = B * np.ones(16); lo[0], hi[0] = 0.0, 3 * B
    objs, nb, best = [], 0, None
    for t in range(ntrial):
        lx0 = rng.uniform(lo + 0.5, hi - 0.5)
        sol = least_squares(fun, lx0, bounds=(lo, hi), xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=4000)
        obj = float(np.sum(sol.fun ** 2)); objs.append(obj)
        bd = bool(np.any(np.isclose(sol.x, lo, atol=1e-3)) or np.any(np.isclose(sol.x, hi, atol=1e-3)))
        nb += bd
        if best is None or obj < best[0]:
            r, m, q = quantities(sol.x)
            best = (obj, bd, sol.x.tolist(), [float(v) for v in m])
    objs.sort()
    print("B", B, "best obj", best[0], "on boundary", best[1], "n_on_boundary", nb, "of", ntrial)
    print("best lx", np.round(best[2], 3))
    print("margins at best", np.round(best[3], 3))
    print("obj quantiles", objs[0], objs[len(objs)//10], objs[len(objs)//2])
    json.dump({"B": B, "best_obj": best[0], "best_on_boundary": best[1], "n_on_boundary": nb, "ntrial": ntrial,
               "best_lx": best[2], "objs_head": objs[:10]},
              open(os.path.join(HERE, f"p3_bounded_nopen_seed{seed}_B{B}.json"), "w"), indent=1)
