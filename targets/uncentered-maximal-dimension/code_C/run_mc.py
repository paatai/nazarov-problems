"""Evidence for Theorem C1: estimate rho_U(y) at many points of several voxel sets and compare with kappa_n.
Usage: nice -n 10 timeout 1500 python3 run_mc.py > mc_results.txt
"""
import numpy as np, json, time
from mc_rho import VoxelSet, cartesian, polar, kappa
from centered_transport import cheb_depth

rng = np.random.default_rng(12345)


def setup(V):
    S = VoxelSet(V)
    S.D = float(cheb_depth(np.asarray(V, bool)).max())
    return S


def candidate_points(V, S, k_random, rng):
    V = np.asarray(V, bool)
    d = cheb_depth(V)
    pts = []
    # centres of the deepest cells (local maxima of delta are near these)
    deep = np.argwhere(d == d.max())
    for c in deep[rng.permutation(len(deep))[:5]]:
        pts.append(c + 0.5)
    # uniformly random points of U
    cells = np.argwhere(V)
    for c in cells[rng.integers(0, len(cells), k_random)]:
        pts.append(c + rng.random(V.ndim))
    return [np.asarray(p, float) for p in pts]


def holes_cube(n, L, r):
    V = np.ones((L,) * n, bool)
    c = L // 2
    for i in range(n):
        for sgn in (-1, 1):
            idx = [c] * n
            idx[i] = c + sgn * r
            V[tuple(idx)] = False
    return V


tests = []
for n in (2, 3, 4, 5):
    tests.append((f"cube L=4, n={n}", np.ones((4,) * n, bool), [np.full(n, 2.0)], True))
tests.append(("cube L=21 with 2n unit holes at distance 5, n=3", holes_cube(3, 21, 5), [np.full(3, 10.5)], True))
tests.append(("cube L=21 with 2n unit holes at distance 5, n=4", holes_cube(4, 21, 5), [np.full(4, 10.5)], True))
for t in range(2):
    V = rng.random((14, 14)) < 0.85
    tests.append((f"2D random 14x14 p=.85 #{t}", V, None, False))
for t in range(2):
    V = rng.random((8, 8, 8)) < 0.85
    tests.append((f"3D random 8^3 p=.85 #{t}", V, None, False))
V = rng.random((5, 5, 5, 5)) < 0.9
tests.append(("4D random 5^4 p=.9", V, None, False))

for name, V, pts, cart in tests:
    t0 = time.time()
    S = setup(V)
    n = S.n
    if pts is None:
        pts = candidate_points(V, S, 25, rng)
    best = None
    rows = []
    for y in pts:
        if not S.inside(y[None])[0]:
            continue
        est, se, rmin = polar(S, y, m=1500, rng=rng)
        rows.append((est, se, rmin))
        if best is None or est < best[0]:
            best = (est, se, rmin, y.tolist())
    out = dict(name=name, n=n, kappa=round(kappa(n), 6), npoints=len(rows),
               min_rho_est=round(best[0], 5), se=round(best[1], 5),
               min_over_all_rays_of_ray_integral=round(min(r[2] for r in rows), 6),
               argmin=[round(v, 3) for v in best[3]])
    if cart:
        ce, cse = cartesian(S, np.asarray(pts[0]), N=400000, rng=rng)
        out["cartesian_at_first_point"] = [round(ce, 5), round(cse, 5)]
    out["sec"] = round(time.time() - t0, 1)
    print(json.dumps(out), flush=True)
