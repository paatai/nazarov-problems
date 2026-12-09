"""Larger voxel sets with deep interior points and holes; independent verification of each primal solution.
Output: run_fpl2.txt (evidence only)."""
import sys
import time
import numpy as np
from fpl_lp import solve, show

rng = np.random.default_rng(7)


def verify(V, r):
    """Check, in exact geometry, that the returned squares are admissible and cover V with the claimed cost."""
    V = np.asarray(V, bool)
    k, pad = r["k"], r["pad"]
    N0, N1 = V.shape
    cover = np.zeros((N0 * k, N1 * k))
    cost = 0.0
    for (a, b, s), lam in r["used"]:
        # square in voxel units: [x0, x0 + S] x [y0, y0 + S]
        x0, y0, S = (a - pad) / k, (b - pad) / k, s / k
        # Q inside int V  <=>  every voxel whose closure meets Q is in V (outside the grid counts as not in V)
        i0, i1 = int(np.floor(x0 - 1e-12)), int(np.ceil(x0 + S + 1e-12))  # voxels [i, i+1] meeting [x0, x0+S]
        j0, j1 = int(np.floor(y0 - 1e-12)), int(np.ceil(y0 + S + 1e-12))
        inside = True
        for i in range(i0, i1):
            for j in range(j0, j1):
                if not (0 <= i < N0 and 0 <= j < N1 and V[i, j]):
                    inside = False
        assert not inside, ("inadmissible square", a, b, s)
        cost += lam * S * S
        aa, bb = a - pad, b - pad
        cover[max(aa, 0):max(min(aa + s, N0 * k), 0), max(bb, 0):max(min(bb + s, N1 * k), 0)] += lam
    Fk = np.kron(V, np.ones((k, k), bool))
    mincov = cover[Fk].min()
    return cost / V.sum(), mincov


def square_holes(N, holes):
    V = np.ones((N, N), bool)
    for (i, j) in holes:
        V[i, j] = False
    return V


def disk(R, holes=()):
    N = 2 * R
    x = np.arange(N) + 0.5 - R
    X, Y = np.meshgrid(x, x, indexing="ij")
    V = X ** 2 + Y ** 2 <= R ** 2
    for (i, j) in holes:
        V[i, j] = False
    return V


def cheese2(m, n_inner):
    # two levels of the Swiss cheese pattern: outer m x m cells, each surviving cell refined n_inner x n_inner,
    # then holes (a1 + a2 = 0 mod m) removed inside each block of m x m fine voxels
    a = np.arange(m)
    A1, A2 = np.meshgrid(a, a, indexing="ij")
    P = (A1 + A2) % m != 0
    big = np.kron(P, np.ones((m * n_inner, m * n_inner), bool))
    small = np.tile(P, (m * n_inner, m * n_inner))
    return big & small


cases = [
    ("square 9 minus centre voxel", square_holes(9, [(4, 4)])),
    ("square 11 minus centre voxel", square_holes(11, [(5, 5)])),
    ("square 10 minus off-centre voxel", square_holes(10, [(3, 6)])),
    ("square 11 minus 3 voxels", square_holes(11, [(3, 3), (7, 5), (4, 8)])),
    ("disk R=6 minus centre 2x2", disk(6, [(5, 5), (5, 6), (6, 5), (6, 6)])),
    ("disk R=6 minus off-centre voxel", disk(6, [(4, 7)])),
]
for t in range(3):
    V = rng.random((10, 10)) < 0.92
    cases.append((f"random 10x10 dens 0.92 #{t}", V))
for t in range(2):
    V = rng.random((12, 12)) < 0.75
    cases.append((f"random 12x12 dens 0.75 #{t}", V))
cases.append(("cheese 2 levels m=3, inner 1", cheese2(3, 1)))

if __name__ == "__main__":
    ks = [int(a) for a in sys.argv[1:]] or [1, 2]
    out = []
    for name, V in cases:
        line = [f"== {name}  (|V| = {V.sum()} voxels)", show(V)]
        for k in ks:
            t0 = time.time()
            r = solve(V, k=k, pad_vox=1)
            vc, mc = verify(V, r)
            line.append(f"  k={k}: tau_k = {r['tau']:.6f}  converged={r['converged']}  iters={r['iters']}  "
                        f"cols used={len(r['used'])}  verified cost/|V| = {vc:.6f}  min coverage = {mc:.6f}  "
                        f"time={time.time() - t0:.1f}s")
            print(line[-1], flush=True)
        txt = "\n".join(line)
        print(txt, flush=True)
        out.append(txt)
    with open("run_fpl2.txt", "w") as fh:
        fh.write("\n".join(out) + "\n")
