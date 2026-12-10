"""Sparse LP for exact fractional partitions of planar voxel sets (FPL^=), constructor B.

For a voxel set V (bool array, V[i, j] = cell [i, i+1] x [j, j+1]) let S(V) be the lattice squares
Q = [a, a+s] x [b, b+s] (cell units) with Q inside V and Q touching the boundary of V (some cell of the
1-ring around Q is not in V; corner contact counts).  We solve

    tau(V) = min  sum_q lam_q s_q^2 / |V|   s.t.  sum_q lam_q 1_{Q_q} >= 1 on every cell of V,  lam >= 0,

over Q in S(V).  tau(V) = 1 iff V has an exact fractional partition by squares of S(V) (then (FPL) holds for V
with eta = 0).  Coverage is encoded by the 2-D difference operator: c = coverage, D c (i,j) = c(i,j) - c(i-1,j)
- c(i,j-1) + c(i-1,j-1) = sum_q lam_q Delta_q(i,j), where Delta_q has the four corner entries +1,-1,-1,+1.
Each square costs 4 nonzeros, each cell 4.  Solver: HiGHS (interior point + crossover).
"""
import time
import numpy as np
import scipy.sparse as sp
import highspy


def prefix2(A):
    P = np.zeros((A.shape[0] + 1, A.shape[1] + 1), dtype=np.int64)
    P[1:, 1:] = np.cumsum(np.cumsum(A.astype(np.int64), axis=0), axis=1)
    return P


def block(P, s):
    return P[s:, s:] - P[:-s, s:] - P[s:, :-s] + P[:-s, :-s]


def inside_touching_squares(V, smax=None):
    """Return int arrays (a, b, s): squares [a,a+s)x[b,b+s) of cells, inside V, touching the boundary of V."""
    V = np.asarray(V, dtype=bool)
    W, H = V.shape
    P = prefix2(V)
    Vp = np.zeros((W + 2, H + 2), dtype=bool)
    Vp[1:-1, 1:-1] = V
    Pp = prefix2(Vp)
    A, B, S = [], [], []
    smax = min(W, H) if smax is None else min(smax, W, H)
    for s in range(1, smax + 1):
        inner = block(P, s)                  # (W-s+1, H-s+1)
        outer = block(Pp, s + 2)             # (W+2-(s+2)+1, ...) = same shape
        m = (inner == s * s) & (outer < (s + 2) ** 2)
        if not m.any():
            if not (inner == s * s).any():
                break
            continue
        a, b = np.nonzero(m)
        A.append(a); B.append(b); S.append(np.full(len(a), s))
    if not A:
        return np.zeros(0, int), np.zeros(0, int), np.zeros(0, int)
    return np.concatenate(A), np.concatenate(B), np.concatenate(S)


def build_lp(V, a, b, s):
    """Columns: lam (len a) then c (W*H). Rows: grid points (W*H). Returns csc matrix and bounds."""
    V = np.asarray(V, dtype=bool)
    W, H = V.shape
    nq = len(a)
    ncell = W * H
    idx = lambda i, j: i * H + j
    rows, cols, vals = [], [], []
    q = np.arange(nq)
    # lam columns: -Delta_q (moved to the left-hand side: D c - sum lam Delta = 0)
    for (di, dj, sg) in [(0, 0, 1), (1, 0, -1), (0, 1, -1), (1, 1, 1)]:
        ii = a + di * s
        jj = b + dj * s
        ok = (ii < W) & (jj < H)
        rows.append(idx(ii[ok], jj[ok])); cols.append(q[ok]); vals.append(-sg * np.ones(ok.sum()))
    # c columns: D c
    I, J = np.meshgrid(np.arange(W), np.arange(H), indexing="ij")
    I = I.ravel(); J = J.ravel()
    cc = nq + idx(I, J)
    for (di, dj, sg) in [(0, 0, 1), (1, 0, -1), (0, 1, -1), (1, 1, 1)]:
        ii = I + di
        jj = J + dj
        ok = (ii < W) & (jj < H)
        rows.append(idx(ii[ok], jj[ok])); cols.append(cc[ok]); vals.append(sg * np.ones(ok.sum()))
    rows = np.concatenate(rows); cols = np.concatenate(cols); vals = np.concatenate(vals)
    Amat = sp.csc_matrix((vals, (rows, cols)), shape=(ncell, nq + ncell))
    cost = np.concatenate([(s.astype(float)) ** 2, np.zeros(ncell)])
    lo = np.concatenate([np.zeros(nq), np.where(V.ravel(), 1.0, 0.0)])
    hi = np.concatenate([np.full(nq, np.inf), np.where(V.ravel(), np.inf, 0.0)])
    return Amat, cost, lo, hi


def solve_highs(Amat, cost, lo, hi, rlo, rhi, solver="ipm", threads=2, time_limit=3600.0, crossover=True,
                verbose=False):
    h = highspy.Highs()
    if not verbose:
        h.setOptionValue("output_flag", False)
    lp = highspy.HighsLp()
    lp.num_col_ = Amat.shape[1]
    lp.num_row_ = Amat.shape[0]
    lp.col_cost_ = np.asarray(cost, float)
    lp.col_lower_ = np.asarray(lo, float)
    lp.col_upper_ = np.where(np.isinf(hi), highspy.kHighsInf, hi).astype(float)
    lp.row_lower_ = np.asarray(rlo, float)
    lp.row_upper_ = np.asarray(rhi, float)
    lp.a_matrix_.format_ = highspy.MatrixFormat.kColwise
    lp.a_matrix_.start_ = Amat.indptr.astype(np.int32)
    lp.a_matrix_.index_ = Amat.indices.astype(np.int32)
    lp.a_matrix_.value_ = Amat.data.astype(float)
    h.passModel(lp)
    h.setOptionValue("solver", solver)
    h.setOptionValue("threads", threads)
    h.setOptionValue("time_limit", float(time_limit))
    if solver == "ipm":
        h.setOptionValue("run_crossover", "on" if crossover else "off")
    t0 = time.time()
    h.run()
    st = h.modelStatusToString(h.getModelStatus())
    sol = h.getSolution()
    info = h.getInfo()
    return dict(status=st, obj=info.objective_function_value, x=np.array(sol.col_value),
                row_dual=np.array(sol.row_dual), col_dual=np.array(sol.col_dual), sec=time.time() - t0)


def tau_exact_partition(V, smax=None, solver="ipm", time_limit=3600.0, verbose=False):
    V = np.asarray(V, dtype=bool)
    t0 = time.time()
    a, b, s = inside_touching_squares(V, smax)
    Amat, cost, lo, hi = build_lp(V, a, b, s)
    m = Amat.shape[0]
    res = solve_highs(Amat, cost, lo, hi, np.zeros(m), np.zeros(m), solver=solver, time_limit=time_limit,
                      verbose=verbose)
    area = int(V.sum())
    lam = res["x"][:len(a)]
    out = dict(area=area, n_squares=int(len(a)), status=res["status"], tau=res["obj"] / area,
               excess=res["obj"] / area - 1, sec_total=round(time.time() - t0, 1), sec_lp=round(res["sec"], 1))
    out["_lam"] = lam
    out["_sq"] = (a, b, s)
    out["_c"] = res["x"][len(a):].reshape(V.shape)
    out["_row_dual"] = res["row_dual"]
    out["_col_dual"] = res["col_dual"]
    return out


def verify_partition(V, a, b, s, lam, tol=1e-7):
    """Float check: coverage of every cell of V within tol of 1 and zero outside; returns max deviation."""
    V = np.asarray(V, dtype=bool)
    W, H = V.shape
    D = np.zeros((W + 1, H + 1))
    keep = lam > 1e-12
    for (di, dj, sg) in [(0, 0, 1), (1, 0, -1), (0, 1, -1), (1, 1, 1)]:
        np.add.at(D, (a[keep] + di * s[keep], b[keep] + dj * s[keep]), sg * lam[keep])
    c = np.cumsum(np.cumsum(D, axis=0), axis=1)[:W, :H]
    dev_in = np.abs(c[V] - 1).max() if V.any() else 0.0
    dev_out = np.abs(c[~V]).max() if (~V).any() else 0.0
    return float(dev_in), float(dev_out), int(keep.sum())


def two_holes(L, g, h=1, R=None, cy=None):
    """L x L voxel square with two h x h holes in row band [cy, cy+h), horizontal gap g between them, centred."""
    V = np.ones((L, L), dtype=bool)
    cy = (L - h) // 2 if cy is None else cy
    x0 = (L - (2 * h + g)) // 2
    V[x0:x0 + h, cy:cy + h] = False
    V[x0 + h + g:x0 + 2 * h + g, cy:cy + h] = False
    return V


if __name__ == "__main__":
    import sys, json
    L = int(sys.argv[1]) if len(sys.argv) > 1 else 48
    g = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    h = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    V = two_holes(L, g, h)
    r = tau_exact_partition(V, verbose=False)
    dv = verify_partition(V, *r["_sq"], r["_lam"])
    print(json.dumps({k: v for k, v in r.items() if not k.startswith("_")}), "verify(dev_in, dev_out, support)=", dv)
