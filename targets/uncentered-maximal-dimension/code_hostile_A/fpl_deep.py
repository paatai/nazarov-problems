"""Hostile audit: deeper voxel sets (large depth) in d = 2, 3, 4 for (FPL)/(PL).  Same LP/MILP as fpl_adversarial.py.
Output: fpl_deep.out (stdout), fpl_deep.json."""
import os, sys, json, time
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "code_A"))
import fpl_lp_nd as F  # noqa: E402

res = []


def run(name, U, integral=True, tl=120):
    t0 = time.time()
    r = F.tau(U, integral=integral, tl=tl)
    r.update({"name": name, "sec": round(time.time() - t0, 1)})
    res.append(r)
    print(json.dumps(r), flush=True)
    json.dump(res, open(os.path.join(HERE, "fpl_deep.json"), "w"), indent=1)


if __name__ == "__main__":
    rng = np.random.default_rng(5)
    for N, pos in [(32, (15, 15)), (32, (10, 17)), (40, (19, 19)), (40, (13, 22))]:
        U = np.ones((N, N), bool); U[pos] = False
        run(f"2d_sq{N}_hole_{pos}", U)
    U = np.ones((36, 36), bool)
    for _ in range(4):
        U[tuple(rng.integers(3, 33, 2))] = False
    run("2d_sq36_4holes", U)
    for N in (11, 13):
        U = np.ones((N,) * 3, bool); U[(N // 2,) * 3] = False
        run(f"3d_cube{N}_hole_center", U)
        U = np.ones((N,) * 3, bool); U[N // 2 - 2, N // 2, N // 2 + 1] = False
        run(f"3d_cube{N}_hole_offcenter", U)
    U = np.ones((12,) * 3, bool)
    for _ in range(3):
        U[tuple(rng.integers(2, 10, 3))] = False
    run("3d_cube12_3holes", U)
    for N in (7, 8):
        U = np.ones((N,) * 4, bool); U[(N // 2,) * 4] = False
        run(f"4d_cube{N}_hole_center", U, tl=300)
    U = np.ones((7,) * 4, bool); U[2, 3, 4, 3] = False; U[4, 2, 3, 3] = False
    run("4d_cube7_2holes", U, tl=300)
