"""Adversarial voxel sets: lattices of unit holes (period D) in a large square, staggered holes, two-level cheese.
Output: run_fpl3.txt (evidence only)."""
import sys
import time
import numpy as np
from fpl_lp import solve, show
from run_fpl2 import verify, cheese2

rng = np.random.default_rng(11)


def hole_lattice(N, D, off=0, stagger=False):
    V = np.ones((N, N), bool)
    for i in range(off, N, D):
        for j in range(off, N, D):
            jj = j + (D // 2 if (stagger and ((i - off) // D) % 2) else 0)
            if 0 <= i < N and 0 <= jj < N:
                V[i, jj] = False
    return V


def random_holes(N, nh):
    V = np.ones((N, N), bool)
    idx = rng.choice(N * N, size=nh, replace=False)
    V.ravel()[idx] = False
    return V


cases = [
    ("hole lattice N=13 D=3 off=2", hole_lattice(13, 3, 2)),
    ("hole lattice N=16 D=4 off=2", hole_lattice(16, 4, 2)),
    ("hole lattice N=17 D=5 off=3", hole_lattice(17, 5, 3)),
    ("staggered holes N=16 D=4", hole_lattice(16, 4, 2, stagger=True)),
    ("random 9 holes N=16", random_holes(16, 9)),
    ("random 20 holes N=16", random_holes(16, 20)),
    ("cheese 2 levels m=3 inner 2", cheese2(3, 2)),
    ("cheese 2 levels m=4 inner 1", cheese2(4, 1)),
]
if __name__ == "__main__":
    ks = [int(a) for a in sys.argv[1:]] or [1, 2]
    out = []
    for name, V in cases:
        line = [f"== {name}  (|V| = {V.sum()} voxels)", show(V)]
        print(line[0], flush=True)
        for k in ks:
            t0 = time.time()
            r = solve(V, k=k, pad_vox=1)
            vc, mc = verify(V, r)
            line.append(f"  k={k}: tau_k = {r['tau']:.6f}  converged={r['converged']}  iters={r['iters']}  "
                        f"cols used={len(r['used'])}  verified cost/|V| = {vc:.6f}  min coverage = {mc:.6f}  "
                        f"integral={all(abs(l - round(l)) < 1e-7 for _, l in r['used'])}  time={time.time() - t0:.1f}s")
            print(line[-1], flush=True)
        out.append("\n".join(line))
    with open("run_fpl3.txt", "w") as fh:
        fh.write("\n".join(out) + "\n")
