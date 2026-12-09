"""Voxelized polygons with slanted boundaries, k = 1 and 2.  Output: run_fpl5.txt (evidence only)."""
import time
import numpy as np
from fpl_lp import solve
from run_fpl2 import verify


def grid(N):
    x = np.arange(N) + 0.5
    return np.meshgrid(x, x, indexing="ij")


def triangle(N):
    X, Y = grid(N)
    return X + Y <= N


def diamond(N):
    X, Y = grid(N)
    c = N / 2
    return np.abs(X - c) + np.abs(Y - c) <= c


def star(N, arms=5):
    X, Y = grid(N)
    c = N / 2
    th = np.arctan2(Y - c, X - c)
    r = np.hypot(X - c, Y - c)
    return r <= c * (0.55 + 0.45 * np.cos(arms * th))


def diamond_hole(N):
    V = diamond(N)
    V[N // 2, N // 2] = False
    return V


cases = [("triangle 16", triangle(16)), ("diamond 16", diamond(16)), ("star 20", star(20)),
         ("diamond 17 minus centre", diamond_hole(17)), ("triangle 24", triangle(24))]
out = []
for name, V in cases:
    for k in (1, 2):
        t0 = time.time()
        r = solve(V, k=k, pad_vox=1)
        vc, mc = verify(V, r)
        line = (f"== {name} (|V| = {V.sum()}), k={k}: tau_k = {r['tau']:.6f} converged={r['converged']} "
                f"verified cost/|V| = {vc:.6f} min coverage = {mc:.6f} cols used={len(r['used'])} time={time.time() - t0:.1f}s")
        print(line, flush=True)
        out.append(line)
with open("run_fpl5.txt", "w") as fh:
    fh.write("\n".join(out) + "\n")
