"""Random search for voxel sets with tau_1(V) > 1 (integer squares only).  Output: search_fpl.txt (evidence only)."""
import sys
import time
import numpy as np
from fpl_lp import solve, show
from run_fpl2 import verify

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
ntrial = int(sys.argv[2]) if len(sys.argv) > 2 else 600
t0 = time.time()
worst = (0.0, None)
bad = []
stats = []
for t in range(ntrial):
    N = int(rng.integers(5, 12))
    mode = rng.integers(0, 3)
    if mode == 0:            # i.i.d. voxels
        V = rng.random((N, N)) < rng.uniform(0.55, 0.97)
    elif mode == 1:          # full square with a few random holes
        V = np.ones((N, N), bool)
        nh = int(rng.integers(1, max(2, N * N // 8)))
        V.ravel()[rng.choice(N * N, size=nh, replace=False)] = False
    else:                    # union of random rectangles
        V = np.zeros((N, N), bool)
        for _ in range(int(rng.integers(2, 6))):
            a, b = rng.integers(0, N, size=2)
            w, h = rng.integers(2, N + 1, size=2)
            V[a:a + w, b:b + h] = True
        nh = int(rng.integers(0, 4))
        if nh:
            V.ravel()[rng.choice(N * N, size=nh, replace=False)] = False
    if V.sum() == 0:
        continue
    r = solve(V, k=1, pad_vox=1)
    vc, mc = verify(V, r)
    assert abs(vc - r["tau"]) < 1e-6 and mc > 1 - 1e-7, (vc, mc, r["tau"])
    stats.append(vc)
    if r["tau"] > worst[0]:
        worst = (r["tau"], V.copy())
    if r["tau"] > 1 + 1e-7 or not r["converged"]:
        bad.append((r["tau"], r["converged"], V.copy()))
lines = [f"trials = {len(stats)} (each primal certificate independently verified: admissibility, coverage >= 1, cost), time = {time.time() - t0:.0f}s",
         f"max tau_1 = {max(stats):.9f}, min tau_1 = {min(stats):.9f}",
         f"number with tau_1 > 1 + 1e-7 or not converged: {len(bad)}"]
for tau, conv, V in bad[:10]:
    lines += [f"tau_1 = {tau:.6f} converged = {conv}", show(V)]
txt = "\n".join(lines)
print(txt)
with open(f"search_fpl_seed{sys.argv[1] if len(sys.argv) > 1 else 0}.txt", "w") as fh:
    fh.write(txt + "\n")
