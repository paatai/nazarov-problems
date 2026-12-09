"""Run the FPL LP on small voxel sets in R^2. Output: run_fpl.txt (evidence only)."""
import sys
import time
import numpy as np
from fpl_lp import solve, show
from run_fpl2 import verify

rng = np.random.default_rng(1)


def square(N):
    return np.ones((N, N), bool)


def square_hole(N, h=1):
    V = np.ones((N, N), bool)
    c = (N - h) // 2
    V[c:c + h, c:c + h] = False
    return V


def plus(N, w):
    V = np.zeros((N, N), bool)
    c = (N - w) // 2
    V[c:c + w, :] = True
    V[:, c:c + w] = True
    return V


def disk(R):
    N = 2 * R
    x = np.arange(N) + 0.5 - R
    X, Y = np.meshgrid(x, x, indexing="ij")
    return X ** 2 + Y ** 2 <= R ** 2


def annulus(R, r):
    N = 2 * R
    x = np.arange(N) + 0.5 - R
    X, Y = np.meshgrid(x, x, indexing="ij")
    return (X ** 2 + Y ** 2 <= R ** 2) & (X ** 2 + Y ** 2 > r ** 2)


def lshape(N):
    V = np.ones((N, N), bool)
    V[N // 2:, N // 2:] = False
    return V


def cheese1(m):
    # one level of the N024 Swiss cheese: remove subcubes with a1 + a2 = 0 mod m
    a = np.arange(m)
    A1, A2 = np.meshgrid(a, a, indexing="ij")
    return (A1 + A2) % m != 0


def two_holes(N):
    V = np.ones((N, N), bool)
    V[N // 3, N // 3] = False
    V[2 * N // 3, 2 * N // 3] = False
    return V


def random_set(N, dens):
    return rng.random((N, N)) < dens


cases = [
    ("square 4", square(4)),
    ("L-shape 6", lshape(6)),
    ("plus 7 w3", plus(7, 3)),
    ("cheese m=4", cheese1(4)),
    ("square 5 minus centre voxel", square_hole(5)),
    ("square 7 minus centre voxel", square_hole(7)),
    ("square 6 minus centre 2x2", square_hole(6, 2)),
    ("disk R=4", disk(4)),
    ("annulus R=4 r=1.5", annulus(4, 1.5)),
    ("square 7 two holes", two_holes(7)),
]
for t in range(4):
    cases.append((f"random 6x6 dens 0.8 #{t}", random_set(6, 0.8)))

ks = [int(a) for a in sys.argv[1:]] or [1, 2, 4]
out = []
for name, V in cases:
    line = [f"== {name}  (|V| = {V.sum()} voxels)", show(V)]
    for k in ks:
        t0 = time.time()
        r = solve(V, k=k, pad_vox=1)
        vc, mc = verify(V, r)
        line.append(f"  k={k}: tau_k = {r['tau']:.6f}  verified cost/|V| = {vc:.6f}  min coverage = {mc:.6f}  converged={r['converged']}  iters={r['iters']}  "
                    f"cols used={len(r['used'])}  time={time.time() - t0:.1f}s")
    txt = "\n".join(line)
    print(txt, flush=True)
    out.append(txt)
with open("run_fpl.txt", "w") as fh:
    fh.write("\n".join(out) + "\n")
