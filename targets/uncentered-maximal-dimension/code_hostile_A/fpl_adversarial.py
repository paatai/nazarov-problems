"""Hostile audit: adversarial voxel sets for (FPL)/(PL).

LP (as in constructor A): minimise sum lam_Q |Q| over grid-aligned cubes Q inside V that share a point with a voxel outside V,
subject to coverage >= 1 on every voxel of V.  excess = LP/|V| - 1 (0 certifies FPL for V; > 0 is inconclusive, we then
refine every voxel into 2^d sub-voxels and recompute).  MILP (equalities, 0/1) tests the exact partition (PL).
Families chosen to be *deep* (few boundary voxels): big squares/cubes with one or a few single-voxel holes, multiscale
holes (2D Swiss cheese of the N024 paper, Sierpinski carpet), jacks, staircases, 4D sets.
Run single-threaded at nice -n 10.  Output: fpl_adversarial.json, fpl_adversarial.out (stdout).
"""
import os, sys, json, time, itertools
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "code_A"))
import fpl_lp_nd as F  # noqa: E402  (constructor's cubes()/tau(), read-only)

RES = []
WORST = {"excess": -1.0}


def run(name, U, integral=True, tl=20, refine_if_bad=True):
    U = np.asarray(U, bool)
    if U.sum() == 0:
        return
    t0 = time.time()
    r = F.tau(U, integral=integral, tl=tl)
    if refine_if_bad and r["excess"] > 1e-9:
        Ur = np.kron(U, np.ones((2,) * U.ndim, bool))
        r["refined_excess"] = F.tau(Ur, integral=False)["excess"]
    r["name"] = name
    r["dim"] = U.ndim
    r["sec"] = round(time.time() - t0, 2)
    RES.append(r)
    if r["excess"] > WORST["excess"]:
        WORST.update({"excess": r["excess"], "name": name})
    print(json.dumps(r), flush=True)
    json.dump({"worst": WORST, "runs": RES}, open(os.path.join(HERE, "fpl_adversarial.json"), "w"), indent=1)


def swiss2d(m, Ns):
    """N024 Swiss cheese in 2D on the finest grid (side g_k), levels k = len(Ns)."""
    k = len(Ns)
    # resolution: 1/g_k = prod(N_i) * m^k
    res = int(np.prod(Ns)) * m ** k
    U = np.ones((res, res), bool)
    for i in range(1, k + 1):
        # level-i subcube side in finest units
        g_i = res // (int(np.prod(Ns[:i])) * m ** i)
        idx = np.arange(res) // g_i               # global subcube index b_j
        B1, B2 = np.meshgrid(idx, idx, indexing="ij")
        hole = ((B1 + B2) % m == 0)
        U &= ~hole
    return U


def carpet(level):
    U = np.ones((1, 1), bool)
    for _ in range(level):
        U = np.block([[U, U, U], [U, np.zeros_like(U), U], [U, U, U]])
    return U


if __name__ == "__main__":
    rng = np.random.default_rng(2026)
    # 1. big square with one hole voxel, all positions up to symmetry (N = 12), selected positions for N = 20
    N = 12
    for a in range(N // 2):
        for b in range(a, N // 2):
            U = np.ones((N, N), bool); U[a, b] = False
            run(f"2d_sq12_hole_{a}_{b}", U, tl=10)
    N = 20
    for (a, b) in [(9, 9), (7, 9), (5, 9), (3, 9), (6, 6), (4, 7), (2, 5), (1, 9)]:
        U = np.ones((N, N), bool); U[a, b] = False
        run(f"2d_sq20_hole_{a}_{b}", U, tl=20)
    # 2. big square with a few random single holes, and with k x k holes
    for r in range(25):
        N = 18
        U = np.ones((N, N), bool)
        h = rng.integers(1, 5)
        for _ in range(h):
            i, j = rng.integers(1, N - 1, 2)
            U[i, j] = False
        run(f"2d_sq18_{h}holes_r{r}", U, tl=10)
    for r in range(10):
        N = 20
        U = np.ones((N, N), bool)
        for _ in range(2):
            kk = rng.integers(2, 4); i, j = rng.integers(1, N - kk - 1, 2)
            U[i:i + kk, j:j + kk] = False
        run(f"2d_sq20_blockholes_r{r}", U, tl=10)
    # 3. multiscale: Swiss cheese (N024 pattern) and Sierpinski carpet
    run("2d_swiss_m3_N2_2", swiss2d(3, [2, 2]), tl=30)
    run("2d_swiss_m3_N1_3", swiss2d(3, [1, 3]), tl=30)
    run("2d_swiss_m4_N1_2", swiss2d(4, [1, 2]), tl=30)
    run("2d_swiss_m5_N1_1", swiss2d(5, [1, 1]), tl=30)
    run("2d_carpet_L3", carpet(3), tl=30)
    # anti-diagonal stripes (pinch points) and their complement-type patterns
    y, x = np.mgrid[0:24, 0:24]
    run("2d_antidiag_stripes_m5", (x + y) % 5 != 0)
    run("2d_antidiag_thick_m7", (x + y) % 7 > 1)
    # 4. staircases, spirals, T/H shapes, rooms with doorways
    run("2d_staircase", (x // 3 + y // 3) < 6)
    run("2d_T", ((y < 8) | ((x > 8) & (x < 15))))
    U = np.zeros((24, 24), bool); U[:10, :10] = True; U[14:, 14:] = True; U[8:16, 8:16] = True
    run("2d_rooms_overlap", U)
    U = np.zeros((24, 24), bool); U[:11, :11] = True; U[13:, 13:] = True; U[10:14, 4:20] = True
    run("2d_rooms_corridor", U)
    U = np.zeros((24, 30), bool); U[2:22, 0:12] = True; U[7:17, 12:18] = True; U[0:24, 18:30] = True
    run("2d_room_neck_room", U)
    # 5. 3D: cube with one hole, jack, octahedron, 3D swiss cheese pattern
    for N in (7, 8):
        for pos in [(N // 2, N // 2, N // 2), (N // 2 - 1, N // 2, N // 2), (2, 3, 3), (1, 3, 3), (2, 2, 3), (1, 1, 3)]:
            U = np.ones((N,) * 3, bool); U[pos] = False
            run(f"3d_cube{N}_hole_{pos}", U, tl=20)
    for r in range(8):
        N = 8
        U = np.ones((N,) * 3, bool)
        for _ in range(rng.integers(2, 5)):
            U[tuple(rng.integers(1, N - 1, 3))] = False
        run(f"3d_cube8_randholes_r{r}", U, tl=20)
    g = np.indices((9, 9, 9))
    c = np.abs(g - 4)
    run("3d_jack_w3", ((c <= 1).sum(0) >= 2))
    run("3d_octahedron", (c.sum(0) <= 5))
    run("3d_cube9_minus_corner4", ~((g >= 5).all(0)))
    run("3d_swiss_sum_mod3", ((g.sum(0)) % 3 != 0) | False)
    G = np.indices((9, 9, 9)) // 3
    run("3d_swiss_blocks_mod3", (G.sum(0) % 3 != 0))
    # 6. 4D: hypercube with one hole / random holes / cross-polytope
    for N in (4, 5):
        for pos in [(N // 2,) * 4, (1, 2, 2, 2), (1, 1, 2, 2)]:
            U = np.ones((N,) * 4, bool); U[pos] = False
            run(f"4d_cube{N}_hole_{pos}", U, tl=20)
    g4 = np.indices((6,) * 4)
    run("4d_cube6_hole_center", ~((g4 == 2).all(0)), tl=30)
    run("4d_crosspoly", (np.abs(g4 - 2.5).sum(0) <= 6), tl=30)
    for r in range(6):
        U = np.ones((5,) * 4, bool)
        for _ in range(rng.integers(2, 6)):
            U[tuple(rng.integers(0, 5, 4))] = False
        run(f"4d_cube5_randholes_r{r}", U, tl=20)
    print("WORST", WORST, flush=True)
