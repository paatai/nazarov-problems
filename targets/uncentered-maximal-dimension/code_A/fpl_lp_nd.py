"""N4b: (FPL)/(PL) LP test in dimension d = 2, 3 for larger or adversarial voxel sets.

Same LP as fpl_lp_2d.py, for voxel sets U in Z^d and grid-aligned cubes inside U touching the complement
(some voxel outside U shares at least a corner with the cube).  tau(U) = |U| certifies (FPL) for this U in the continuum;
an integral optimum certifies (PL).  Families: large balls/annuli/smoothed random blobs in 2D (N = 48), voxel balls and
random sets in 3D (N = 10), and 400 random small sets in 2D and 3D (adversarial sampling).
Output: fpl_lp_nd.json (summary + worst excess per family).
"""
import json, itertools, time, sys
import numpy as np
from scipy.optimize import linprog, milp, LinearConstraint, Bounds
from scipy.sparse import coo_matrix
from scipy.ndimage import gaussian_filter


def cubes(U):
    d = U.ndim
    P = np.pad(U.astype(np.int64), 1)
    S = P.copy()
    for ax in range(d):
        S = np.cumsum(S, axis=ax)
    S = np.pad(S, [(1, 0)] * d)
    def box(lo, hi):                                      # sum of P over [lo, hi) (padded coords)
        tot = 0
        for corner in itertools.product((0, 1), repeat=d):
            idx = tuple(hi[a] if c else lo[a] for a, c in enumerate(corner))
            tot += (-1) ** (d - sum(corner)) * S[idx]
        return tot
    out = []
    shape = U.shape
    for pos in itertools.product(*[range(s) for s in shape]):
        if not U[pos]:
            continue
        for k in range(1, min(shape) + 1):
            if any(pos[a] + k > shape[a] for a in range(d)):
                break
            lo = [p + 1 for p in pos]; hi = [p + 1 + k for p in pos]
            if box(lo, hi) != k ** d:
                break                                     # larger cubes from this corner also leave U
            if box([l - 1 for l in lo], [h + 1 for h in hi]) < (k + 2) ** d:
                out.append((pos, k))
    return out


def tau(U, integral=False, tl=30):
    sq = cubes(U)
    vox = np.argwhere(U)
    index = -np.ones(U.shape, dtype=np.int64)
    index[tuple(vox.T)] = np.arange(len(vox))
    rows, cols = [], []
    for q, (pos, k) in enumerate(sq):
        sl = tuple(slice(p, p + k) for p in pos)
        ids = index[sl].ravel()
        rows.extend(ids.tolist()); cols.extend([q] * len(ids))
    A = coo_matrix((np.ones(len(rows)), (rows, cols)), shape=(len(vox), len(sq))).tocsr()
    c = np.array([k ** U.ndim for (_, k) in sq], dtype=float)
    res = linprog(c, A_ub=-A, b_ub=-np.ones(len(vox)), bounds=(0, None), method="highs")
    out = {"vol": int(len(vox)), "n_cubes": len(sq), "excess": float(res.fun) / len(vox) - 1}
    if integral:
        r2 = milp(c, constraints=LinearConstraint(A, lb=np.ones(len(vox)), ub=np.ones(len(vox))),
                  integrality=np.ones(len(sq)), bounds=Bounds(0, 1), options={"time_limit": tl})
        out["partition"] = {0: True, 2: False}.get(r2.status, None)   # None = time limit / undecided
    return out


def ball(N, R, d, hole=None):
    g = np.indices((N,) * d) - (N - 1) / 2
    r2 = (g ** 2).sum(0)
    U = r2 <= R * R
    if hole is not None:
        U &= r2 > hole * hole
    return U


def blob(rng, N, d, sigma, q):
    Z = gaussian_filter(rng.standard_normal((N,) * d), sigma)
    return Z > np.quantile(Z, q)


if __name__ == "__main__":
    rng = np.random.default_rng(7)
    fam = {}
    def run(name, U, integral=True):
        if U.sum() == 0:
            return
        t0 = time.time()
        r = tau(U, integral=integral)
        r["sec"] = round(time.time() - t0, 1)
        f = fam.setdefault(name.split(":")[0], {"count": 0, "worst_excess": -1, "partition_found_all": True, "items": []})
        f["count"] += 1
        f["worst_excess"] = max(f["worst_excess"], r["excess"])
        if integral and r.get("partition") is not True:
            f["partition_found_all"] = False
        if len(f["items"]) < 12:
            f["items"].append({"name": name, **r})
        print(name, r, flush=True)
        json.dump(fam, open("fpl_lp_nd.json", "w"), indent=1)

    N = 48
    run("2d_large:disc_R23", ball(N, 23.4, 2))
    run("2d_large:annulus_23_10", ball(N, 23.4, 2, hole=10.3))
    y, x = np.mgrid[0:N, 0:N]
    run("2d_large:triangle", x + y <= N - 1)
    run("2d_large:ellipse", ((x - 23.5) / 23.5) ** 2 + ((y - 23.5) / 9.5) ** 2 <= 1)
    for i in range(6):
        run(f"2d_large:blob_{i}", blob(rng, N, 2, 4.0, 0.4))
    for R in [3.5, 4.2, 4.6]:
        run(f"3d:ball_R{R}", ball(10, R, 3))
    run("3d:shell", ball(10, 4.6, 3, hole=2.2))
    for i in range(6):
        run(f"3d:blob_{i}", blob(rng, 10, 3, 1.5, 0.45))
    for i in range(300):
        run(f"2d_random_small:{i}", blob(rng, 14, 2, rng.uniform(0.5, 2.5), rng.uniform(0.2, 0.7)), integral=(i % 10 == 0))
    for i in range(100):
        run(f"3d_random_small:{i}", blob(rng, 7, 3, rng.uniform(0.5, 1.5), rng.uniform(0.2, 0.7)), integral=(i % 10 == 0))
