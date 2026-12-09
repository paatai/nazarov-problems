"""Fractional-partition LP for (FPL_{2,1}) on voxel sets V in R^2 (evidence only).

tau_k(V) = min { sum_Q lam_Q |Q| / |V| : sum_Q lam_Q 1_Q >= 1 on V, lam >= 0 },
Q ranging over closed axis-parallel squares with corners in (1/k) Z^2, Q not inside int V,
Q inside the box [-pad, N+pad]^2 (in voxel units).  Column generation; pricing by prefix sums.
tau_k(V) is an upper bound for the continuum value tau(V) (the FPL constant of V), and
tau_k -> tau as k -> infinity along k = 1, 2, 4, ... (squares can be enlarged to lattice squares).
The final duals y (one per fine cell of V) satisfy sum_{cells in Q} y <= |Q| for every admissible
lattice square Q at resolution k, and sum y = tau_k |V|.
"""
import numpy as np
import scipy.sparse as sp
from scipy.optimize import linprog


def fine_mask(V, k):
    return np.kron(np.asarray(V, dtype=np.int64), np.ones((k, k), dtype=np.int64))


def prefix(A):
    P = np.zeros((A.shape[0] + 1, A.shape[1] + 1), dtype=float)
    P[1:, 1:] = np.cumsum(np.cumsum(A, axis=0), axis=1)
    return P


def block_sums(P, s):
    # sums over all s x s blocks: result[a, b] = sum A[a:a+s, b:b+s]
    return P[s:, s:] - P[:-s, s:] - P[s:, :-s] + P[:-s, :-s]


def solve(V, k=1, pad_vox=1, max_iter=400, add_per_iter=400, tol=1e-9, verbose=False):
    V = np.asarray(V, dtype=bool)
    N0, N1 = V.shape
    F = fine_mask(V, k)
    pad = pad_vox * k
    G0, G1 = N0 * k + 2 * pad, N1 * k + 2 * pad      # padded fine grid
    Fp = np.zeros((G0, G1), dtype=np.int64)
    Fp[pad:pad + N0 * k, pad:pad + N1 * k] = F
    cells = np.argwhere(Fp == 1)
    ncell = len(cells)
    cell_id = -np.ones((G0, G1), dtype=np.int64)
    cell_id[cells[:, 0], cells[:, 1]] = np.arange(ncell)
    # admissibility: the closed square with cells [a, a+s) x [b, b+s) lies in int V iff all cells in
    # [a-1, a+s] x [b-1, b+s] are in V.  Use an extra ring of zeros.
    Fpp = np.zeros((G0 + 2, G1 + 2), dtype=np.int64)
    Fpp[1:-1, 1:-1] = Fp
    PF = prefix(Fpp)
    smax = min(G0, G1)
    adm = {}
    for s in range(1, smax + 1):
        cnt = block_sums(PF, s + 2)   # index (a, b) of Fpp block = cells [a-1, a+s] x [b-1, b+s] of Fp
        adm[s] = cnt < (s + 2) ** 2   # shape (G0 - s + 1, G1 - s + 1)
    # initial columns: smallest admissible square containing all of V (bounding square, grown if needed)
    cols = []
    colset = set()

    def add_col(a, b, s):
        key = (a, b, s)
        if key in colset:
            return False
        colset.add(key)
        cols.append(key)
        return True

    lo0, lo1 = cells.min(axis=0)
    hi0, hi1 = cells.max(axis=0) + 1
    s0 = max(hi0 - lo0, hi1 - lo1)
    a0, b0 = lo0, lo1
    while True:
        if a0 + s0 <= G0 and b0 + s0 <= G1 and adm[s0][a0, b0]:
            break
        s0 += 1
        if a0 + s0 > G0:
            a0 = max(0, G0 - s0)
        if b0 + s0 > G1:
            b0 = max(0, G1 - s0)
    add_col(a0, b0, s0)
    # plus all admissible fine cells (1x1 squares)
    A1 = adm[1]
    for (a, b) in np.argwhere(A1):
        if Fp[a, b]:
            add_col(int(a), int(b), 1)

    def build(cols):
        rows, cidx = [], []
        for j, (a, b, s) in enumerate(cols):
            ids = cell_id[a:a + s, b:b + s].ravel()
            ids = ids[ids >= 0]
            rows.append(ids)
            cidx.append(np.full(len(ids), j))
        rows = np.concatenate(rows)
        cidx = np.concatenate(cidx)
        A = sp.csr_matrix((np.ones(len(rows)), (rows, cidx)), shape=(ncell, len(cols)))
        c = np.array([s * s for (_, _, s) in cols], dtype=float)
        return A, c

    it = 0
    while True:
        it += 1
        A, c = build(cols)
        res = linprog(c, A_ub=-A, b_ub=-np.ones(ncell), bounds=(0, None), method="highs")
        if res.status != 0:
            raise RuntimeError(res.message)
        y = -res.ineqlin.marginals
        Y = np.zeros((G0, G1))
        Y[cells[:, 0], cells[:, 1]] = y
        PY = prefix(Y)
        cand = []
        for s in range(1, smax + 1):
            sums = block_sums(PY, s)
            rc = s * s - sums
            rc = np.where(adm[s], rc, np.inf)
            idx = np.argwhere(rc < -tol * s * s)
            if len(idx):
                vals = rc[idx[:, 0], idx[:, 1]]
                order = np.argsort(vals)[: max(1, add_per_iter // 10)]
                for t in order:
                    cand.append((vals[t], int(idx[t, 0]), int(idx[t, 1]), s))
        if verbose:
            print(f"it {it}: obj/|V| = {res.fun / ncell:.6f}, ncols = {len(cols)}, neg = {len(cand)}")
        if not cand or it >= max_iter:
            break
        cand.sort()
        added = 0
        for (_, a, b, s) in cand[:add_per_iter]:
            added += add_col(a, b, s)
        if added == 0:
            break
    lam = res.x
    used = [(cols[j], lam[j]) for j in range(len(cols)) if lam[j] > 1e-9]
    return dict(tau=res.fun / ncell, y=y, cells=cells, used=used, iters=it, k=k, pad=pad,
                converged=(not cand), Fp=Fp)


def show(V):
    V = np.asarray(V, dtype=bool)
    return "\n".join("".join("#" if V[i, j] else "." for i in range(V.shape[0])) for j in reversed(range(V.shape[1])))
