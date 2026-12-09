"""Hostile audit: scaled-down analogues of Trotter's non-tileable set (Trotter 1985, Thm 3: the square (-100,100)^2 minus two
closed squares of side 0.01 centred at (-1/2-0.005, 0) and (1/2+0.005, 0)).  The true set is a voxel set after scaling by 200
(40000^2 voxels with two 2x2 holes 200 apart), far beyond LP size; here: L x L voxel squares with two single-voxel holes in the
middle row, g voxels apart.  LP = (FPL) test, MILP = (PL) test (False = proven infeasible, None = time limit).
Output: trotter_test.out (stdout), trotter_test.json."""
import os, sys, json, time
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "code_A"))
import fpl_lp_nd as F  # noqa: E402  (constructor's tau(), read-only)


def two_holes(L, g):
    U = np.ones((L, L), bool)
    r = L // 2
    c0 = (L - g - 2) // 2
    U[r, c0] = False
    U[r, c0 + g + 1] = False
    return U


if __name__ == "__main__":
    res = []
    for L, g, tl in [(32, 6, 60), (32, 12, 60), (48, 8, 90), (48, 16, 90), (48, 24, 90), (64, 16, 120), (64, 32, 120)]:
        t0 = time.time()
        r = F.tau(two_holes(L, g), integral=True, tl=tl)
        r.update({"name": f"sq{L}_two_holes_gap{g}", "sec": round(time.time() - t0, 1)})
        res.append(r)
        print(json.dumps(r), flush=True)
        json.dump(res, open(os.path.join(HERE, "trotter_test.json"), "w"), indent=1)
