"""n = 3: exact fractional partition of small voxel sets by lattice cubes Q subset V meeting dV (LP feasibility, k = 1).
Output: fpl3d.txt (evidence only)."""
import time
import numpy as np
import scipy.sparse as sp
from scipy.optimize import linprog

rng = np.random.default_rng(3)


def solve3(V):
    N = V.shape
    P = np.zeros(tuple(n + 2 for n in N), bool)
    P[1:-1, 1:-1, 1:-1] = V
    cells = np.argwhere(V)
    cid = -np.ones(N, int)
    cid[tuple(cells.T)] = np.arange(len(cells))
    rows, cols, j = [], [], 0
    for s in range(1, min(N) + 1):
        for a in range(N[0] - s + 1):
            for b in range(N[1] - s + 1):
                for c in range(N[2] - s + 1):
                    if V[a:a + s, b:b + s, c:c + s].all() and not P[a:a + s + 2, b:b + s + 2, c:c + s + 2].all():
                        ids = cid[a:a + s, b:b + s, c:c + s].ravel()
                        rows += list(ids)
                        cols += [j] * len(ids)
                        j += 1
    A = sp.csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(len(cells), j))
    res = linprog(np.zeros(j), A_eq=A, b_eq=np.ones(len(cells)), bounds=(0, None), method="highs")
    return res.status, j


cases = []
for N in (5, 7, 9):
    V = np.ones((N, N, N), bool)
    V[N // 2, N // 2, N // 2] = False
    cases.append((f"cube {N}^3 minus centre voxel", V))
V = np.ones((9, 9, 9), bool)
for t in rng.choice(729, size=6, replace=False):
    V.ravel()[t] = False
cases.append(("cube 9^3 minus 6 random voxels", V))
for t in range(3):
    cases.append((f"random 7^3 dens 0.9 #{t}", rng.random((7, 7, 7)) < 0.9))
x = np.arange(10) + 0.5 - 5
X, Y, Z = np.meshgrid(x, x, x, indexing="ij")
cases.append(("ball R=5 voxelized", X ** 2 + Y ** 2 + Z ** 2 <= 25))
out = []
for name, V in cases:
    t0 = time.time()
    st, nq = solve3(V)
    line = f"{name} (|V| = {V.sum()}): exact fractional partition {'FOUND' if st == 0 else 'NOT found (status %d)' % st}, #boundary cubes = {nq}, time = {time.time() - t0:.1f}s"
    print(line, flush=True)
    out.append(line)
open("fpl3d.txt", "w").write("\n".join(out) + "\n")
