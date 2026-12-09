"""N4: fractional partition lemma (FPL) for squares in R^2, tested by linear programming on pixel sets.

For a pixel set U (union of closed unit pixels, U = interior), let tau(U) = min sum_Q lam_Q |Q| over grid-aligned squares
Q contained in U that touch the complement (some pixel outside U shares at least a corner with Q), subject to
sum_Q lam_Q 1_Q >= 1 on every pixel of U.  Always tau(U) >= |U|.  If tau(U) = |U| then (FPL) holds for this U in the continuum,
because every such Q is a square inside the closure of U that meets the boundary of U.  If tau(U) > |U| the test is
inconclusive (finer squares may help); we then refine the grid (each pixel -> 2x2) and recompute.
We also record whether an exact partition (0/1 solution) is found by the MILP solver (PL for this U).
Output: fpl_lp_2d.json.
"""
import json, sys, time
import numpy as np
from scipy.optimize import linprog, milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix, csr_matrix


def squares(U):
    """U: bool array (h,w). Returns list of (i,j,k): k x k squares with top-left (i,j), inside U, touching the outside."""
    h, w = U.shape
    P = np.pad(U.astype(np.int64), 1)                    # outside the grid = outside U
    S = np.zeros((h + 3, w + 3), dtype=np.int64)
    S[1:, 1:] = np.cumsum(np.cumsum(P, 0), 1)
    def box(i0, j0, i1, j1):                             # sum of P[i0:i1, j0:j1]
        return S[i1, j1] - S[i0, j1] - S[i1, j0] + S[i0, j0]
    out = []
    for k in range(1, min(h, w) + 1):
        for i in range(h - k + 1):
            for j in range(w - k + 1):
                pi, pj = i + 1, j + 1                    # padded coordinates
                if box(pi, pj, pi + k, pj + k) != k * k:
                    continue
                if box(pi - 1, pj - 1, pi + k + 1, pj + k + 1) < (k + 2) ** 2:
                    out.append((i, j, k))
    return out


def tau(U, integral=False):
    sq = squares(U)
    idx = -np.ones(U.shape, dtype=np.int64)
    pix = np.argwhere(U)
    idx[tuple(pix.T)] = np.arange(len(pix))
    A = lil_matrix((len(pix), len(sq)))
    for q, (i, j, k) in enumerate(sq):
        for a in range(i, i + k):
            for b in range(j, j + k):
                A[idx[a, b], q] = 1.0
    A = csr_matrix(A)
    c = np.array([k * k for (_, _, k) in sq], dtype=float)
    res = linprog(c, A_ub=-A, b_ub=-np.ones(len(pix)), bounds=(0, None), method="highs")
    out = {"area": int(len(pix)), "n_squares": len(sq), "tau_lp": float(res.fun)}
    if integral:
        r2 = milp(c, constraints=LinearConstraint(A, lb=np.ones(len(pix)), ub=np.ones(len(pix))),
                  integrality=np.ones(len(sq)), bounds=Bounds(0, 1), options={"time_limit": 60})
        out["exact_partition_found"] = bool(r2.status == 0)
    return out


def disc(N, R, c=None):
    c = (N - 1) / 2 if c is None else c
    y, x = np.mgrid[0:N, 0:N]
    return (x - c) ** 2 + (y - c) ** 2 <= R * R


def shapes(rng):
    N = 24
    yield "disc_R10", disc(N, 10.5)
    yield "annulus_R11_r5", disc(N, 11.5) & ~disc(N, 5.5)
    y, x = np.mgrid[0:N, 0:N]
    yield "triangle", (x + y <= N - 1)
    yield "diamond", (np.abs(x - 11.5) + np.abs(y - 11.5) <= 11)
    yield "plus", ((np.abs(x - 11.5) <= 4) | (np.abs(y - 11.5) <= 4))
    Q = np.ones((N, N), bool); Q[8:16, 8:16] = False
    yield "square_frame", Q
    cheese = np.ones((N, N), bool)
    for a in range(0, N, 4):
        for b in range(0, N, 4):
            if ((a + b) // 4) % 3 == 0:
                cheese[a:a + 2, b:b + 2] = False
    yield "cheese_mod3", cheese
    for r in range(12):
        Z = rng.random((N // 3, N // 3)) < 0.55
        Z = np.kron(Z, np.ones((3, 3), bool))
        yield f"random_blocks_{r}", Z
    for r in range(8):
        Z = rng.random((N, N)) < 0.7
        yield f"random_pixels_{r}", Z
    for r in range(6):
        Z = np.zeros((N, N), bool)
        for _ in range(5):
            i, j = rng.integers(0, N - 4, 2); hh, ww = rng.integers(3, 12, 2)
            Z[i:i + hh, j:j + ww] = True
        yield f"random_rects_{r}", Z


if __name__ == "__main__":
    rng = np.random.default_rng(1)
    res = []
    for name, U in shapes(rng):
        t0 = time.time()
        r = tau(U, integral=True)
        r["name"] = name
        r["excess"] = r["tau_lp"] / r["area"] - 1
        if r["excess"] > 1e-9:
            r["refined"] = tau(np.kron(U, np.ones((2, 2), bool)))
            r["refined_excess"] = r["refined"]["tau_lp"] / r["refined"]["area"] - 1
        r["sec"] = round(time.time() - t0, 1)
        res.append(r)
        print(json.dumps(r), flush=True)
        json.dump(res, open("fpl_lp_2d.json", "w"), indent=1)
