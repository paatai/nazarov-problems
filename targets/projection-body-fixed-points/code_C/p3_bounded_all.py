"""Record (objective, on_boundary) for every bounded run, to check that interior local minima are not near-solutions."""
import json, os, sys, warnings
import numpy as np
from scipy.optimize import least_squares
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p3_bounded import fun  # noqa: E402
warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__))
seed, ntrial, B = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
rng = np.random.default_rng(seed)
lo = -B * np.ones(16); hi = B * np.ones(16); lo[0], hi[0] = 0.0, 3 * B
rows = []
for t in range(ntrial):
    lx0 = rng.uniform(lo + 0.5, hi - 0.5)
    sol = least_squares(fun, lx0, args=(10.0, 0.0), bounds=(lo, hi), xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=4000)
    bd = bool(np.any(np.isclose(sol.x, lo, atol=1e-3)) or np.any(np.isclose(sol.x, hi, atol=1e-3)))
    rows.append((float(np.sum(sol.fun ** 2)), bd, sol.x.tolist()))
inner = sorted([r for r in rows if not r[1]], key=lambda r: r[0])
outer = sorted([r for r in rows if r[1]], key=lambda r: r[0])
print("interior minima:", len(inner), "best interior obj:", inner[0][0] if inner else None)
print("boundary minima:", len(outer), "best boundary obj:", outer[0][0] if outer else None)
if inner:
    print("best interior lx", np.round(inner[0][2], 3))
json.dump({"B": B, "interior_objs": [r[0] for r in inner], "boundary_objs": [r[0] for r in outer][:10],
           "best_interior_lx": inner[0][2] if inner else None},
          open(os.path.join(HERE, f"p3_bounded_all_seed{seed}_B{B}.json"), "w"), indent=1)
