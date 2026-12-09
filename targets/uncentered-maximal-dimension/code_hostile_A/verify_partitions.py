"""Hostile audit: independent check of the (PL) certificates.

1. Independent enumeration of admissible grid cubes (closed cube inside V that contains a point of the boundary of V), written
   with explicit loops (no prefix sums), compared with constructor A's cubes() on random sets in d = 2, 3.
2. MILP (equalities, 0/1) with the independent cube list; the solution is rounded and checked *exactly*: every voxel of V is
   covered exactly once, every cube lies in V, and every cube has a voxel outside V among its 3^d-neighbours (=> meets dV).
Output: verify_partitions.out (stdout), verify_partitions.json.
"""
import os, sys, json, itertools, time
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import coo_matrix

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "code_A"))
import fpl_lp_nd as F  # noqa: E402


def my_cubes(U):
    d = U.ndim
    P = np.pad(U, 1, constant_values=False)
    out = []
    for pos in itertools.product(*[range(s) for s in U.shape]):
        for k in range(1, max(U.shape) + 1):
            if any(pos[a] + k > U.shape[a] for a in range(d)):
                break
            inside = P[tuple(slice(p + 1, p + 1 + k) for p in pos)].all()
            if not inside:
                break
            ring = P[tuple(slice(p, p + k + 2) for p in pos)]
            if not ring.all():
                out.append((tuple(pos), k))
    return out


def verify(U, sq, x):
    d = U.ndim
    P = np.pad(U, 1, constant_values=False)
    cover = np.zeros(U.shape, int)
    for (pos, k), v in zip(sq, x):
        if v < 0.5:
            continue
        sl = tuple(slice(p, p + k) for p in pos)
        assert U[sl].all(), "cube leaves V"
        assert not P[tuple(slice(p, p + k + 2) for p in pos)].all(), "cube does not meet boundary"
        cover[sl] += 1
    assert (cover[U] == 1).all() and (cover[~U] == 0).all(), "not an exact partition"
    return int((x > 0.5).sum())


def partition(U, tl=60):
    sq = my_cubes(U)
    vox = np.argwhere(U)
    index = -np.ones(U.shape, dtype=np.int64)
    index[tuple(vox.T)] = np.arange(len(vox))
    rows, cols = [], []
    for q, (pos, k) in enumerate(sq):
        ids = index[tuple(slice(p, p + k) for p in pos)].ravel()
        rows.extend(ids.tolist()); cols.extend([q] * len(ids))
    A = coo_matrix((np.ones(len(rows)), (rows, cols)), shape=(len(vox), len(sq))).tocsr()
    c = np.array([k ** U.ndim for (_, k) in sq], float)
    r = milp(c, constraints=LinearConstraint(A, lb=np.ones(len(vox)), ub=np.ones(len(vox))),
             integrality=np.ones(len(sq)), bounds=Bounds(0, 1), options={"time_limit": tl})
    if r.status != 0:
        return {"status": int(r.status)}
    x = np.round(r.x)
    npieces = verify(U, sq, x)
    sizes = sorted([k for (pos, k), v in zip(sq, x) if v > 0.5], reverse=True)
    return {"status": 0, "pieces": npieces, "largest": sizes[:6], "verified_exact": True}


if __name__ == "__main__":
    rng = np.random.default_rng(11)
    res = {"enum_compare": [], "partitions": []}
    mism = 0
    for i in range(60):
        d = 2 if i < 40 else 3
        N = 12 if d == 2 else 6
        U = F.blob(rng, N, d, rng.uniform(0.5, 2.0), rng.uniform(0.2, 0.7))
        a = sorted((tuple(p), k) for p, k in F.cubes(U))
        b = sorted(my_cubes(U))
        if a != b:
            mism += 1
    res["enum_compare"] = {"sets": 60, "mismatches": mism}
    print("enumeration mismatches:", mism, "of 60", flush=True)
    cases = []
    cases.append(("disc_R23.4_N48", F.ball(48, 23.4, 2)))
    U = np.ones((20, 20), bool); U[9, 9] = False; cases.append(("sq20_hole_9_9", U))
    U = np.ones((20, 20), bool); U[5, 9] = False; cases.append(("sq20_hole_5_9", U))
    U = np.ones((16, 16), bool); U[6, 9] = False; U[10, 4] = False; cases.append(("sq16_two_holes", U))
    cases.append(("3d_ball_R4.6", F.ball(10, 4.6, 3)))
    U = np.ones((8, 8, 8), bool); U[3, 4, 4] = False; cases.append(("3d_cube8_hole", U))
    U = np.ones((6,) * 4, bool); U[2, 2, 2, 2] = False; cases.append(("4d_cube6_hole", U))
    for name, U in cases:
        t0 = time.time()
        r = partition(U)
        r.update({"name": name, "vol": int(U.sum()), "sec": round(time.time() - t0, 2)})
        res["partitions"].append(r)
        print(json.dumps(r), flush=True)
    json.dump(res, open(os.path.join(HERE, "verify_partitions.json"), "w"), indent=1)
