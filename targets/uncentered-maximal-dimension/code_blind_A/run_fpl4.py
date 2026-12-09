"""Larger multi-scale voxel sets at k = 1 (integer squares).  Output: run_fpl4.txt (evidence only)."""
import time
import numpy as np
from fpl_lp import solve
from run_fpl2 import verify, cheese2

rng = np.random.default_rng(5)


def carpet(level):
    V = np.ones((1, 1), bool)
    for _ in range(level):
        n = V.shape[0]
        W = np.ones((3 * n, 3 * n), bool)
        for a in range(3):
            for b in range(3):
                if (a, b) == (1, 1):
                    W[n:2 * n, n:2 * n] = False
                else:
                    W[a * n:(a + 1) * n, b * n:(b + 1) * n] = V
        V = W
    return V


def sparse_multiscale_holes(level):
    # 3^level square; one unit hole at the centre of every 3^j-block for j >= 2
    N = 3 ** level
    V = np.ones((N, N), bool)
    for j in range(2, level + 1):
        B = 3 ** j
        for a in range(0, N, B):
            for b in range(0, N, B):
                V[a + B // 2, b + B // 2] = False
    return V


def two_scale_lattice(N, D1, D2):
    V = np.ones((N, N), bool)
    for i in range(D1 // 2, N - 1, D1):
        for j in range(D1 // 2, N - 1, D1):
            V[i:i + 2, j:j + 2] = False
    for i in range(1, N, D2):
        for j in range(1, N, D2):
            V[i, j] = False
    return V


cases = [
    ("cheese 2 levels m=3 inner 3 (27x27)", cheese2(3, 3)),
    ("carpet level 3 (27x27)", carpet(3)),
    ("sparse multiscale unit holes 27x27", sparse_multiscale_holes(3)),
    ("two-scale lattice N=24 (2x2 holes period 8, unit holes period 5)", two_scale_lattice(24, 8, 5)),
    ("hole lattice N=25 D=6", None),
    ("random 12 unit holes N=24", None),
    ("random voxels N=20 dens 0.85", rng.random((20, 20)) < 0.85),
]
V = np.ones((25, 25), bool)
for i in range(3, 25, 6):
    for j in range(3, 25, 6):
        V[i, j] = False
cases[4] = (cases[4][0], V)
V = np.ones((24, 24), bool)
V.ravel()[rng.choice(576, size=12, replace=False)] = False
cases[5] = (cases[5][0], V)

out = []
for name, V in cases:
    t0 = time.time()
    r = solve(V, k=1, pad_vox=1)
    vc, mc = verify(V, r)
    line = (f"== {name} (|V| = {V.sum()}): tau_1 = {r['tau']:.6f} converged={r['converged']} iters={r['iters']} "
            f"cols used={len(r['used'])} verified cost/|V| = {vc:.6f} min coverage = {mc:.6f} "
            f"integral={all(abs(l - round(l)) < 1e-7 for _, l in r['used'])} max side used={max(s for (_, _, s), _ in r['used'])} "
            f"time={time.time() - t0:.1f}s")
    print(line, flush=True)
    out.append(line)
with open("run_fpl4.txt", "w") as fh:
    fh.write("\n".join(out) + "\n")
