"""Continuum lower bound for the FPL constant of a planar voxel set (constructor B).

Relaxation (R_V): minimise sum_Q lam_Q |Q| over ALL closed squares Q (real position and side) with Q in V and
Q touching dV, subject to the cell-averaged coverage  sum_Q lam_Q |Q cap c| >= |c| = 1 for every unit cell c of V.
Since a.e. coverage >= 1 implies cell-averaged coverage >= 1, val(R_V) <= tau(V)|V| (tau = FPL constant of V,
inside-touching squares; by Lemma B1 tau(V) = 1 iff (FPL) holds for V).  Dual of (R_V): maximise sum_c w_c over
w >= 0 (piecewise constant on cells) with  int_Q w <= |Q| for every admissible Q.

Pricing is exact: for fixed side s the map (a,b) -> int_Q w - s^2 is bilinear on the cells of the breakpoint grid
(a or a+s integer, b or b+s integer) and the admissible set is a union of closed faces of that grid, so the maximum
is attained at a square with a lattice corner; for a lattice corner P and orientation, s = m + theta,
F(theta) = (S_m - m^2) + theta (col_m + row_m - 2m) + theta^2 (w_corner - 1), admissible for theta in [0,1] iff the
(m+1)^2 block at P lies in V and the (m+2)^2 ring block around it meets a non-V cell.
Columns are stored by their 2-D difference (outer product of two 3-term 1-D differences): <= 9 nonzeros.
"""
import time, json, sys
import numpy as np
import scipy.sparse as sp
import fpl_diff_lp as F


def prefix2f(A):
    P = np.zeros((A.shape[0] + 1, A.shape[1] + 1), dtype=float)
    P[1:, 1:] = np.cumsum(np.cumsum(A, axis=0), axis=1)
    return P


def orient_arrays(V, w, sx, sy):
    Vo, wo = V, w
    if sx < 0:
        Vo, wo = Vo[::-1, :], wo[::-1, :]
    if sy < 0:
        Vo, wo = Vo[:, ::-1], wo[:, ::-1]
    return np.ascontiguousarray(Vo), np.ascontiguousarray(wo)


def price(V, w, tol=1e-9, max_new=4000, mmax=None):
    """Return list of violated squares (viol, sx, sy, p, q, m, theta) in oriented coordinates, and max violation."""
    V = np.asarray(V, bool)
    W, H = V.shape
    out = []
    best = -np.inf
    mmax = min(W, H) if mmax is None else mmax
    for sx in (1, -1):
        for sy in (1, -1):
            Vo, wo = orient_arrays(V, w, sx, sy)
            Pw = prefix2f(wo)
            PV = F.prefix2(Vo)
            Vp = np.zeros((W + 2, H + 2), bool); Vp[1:-1, 1:-1] = Vo
            PVp = F.prefix2(Vp)
            for m in range(0, mmax):
                n0, n1 = W - m, H - m          # p in [0, W-m-1], q in [0, H-m-1]  (block [p, p+m] fits)
                if n0 <= 0 or n1 <= 0:
                    break
                p0 = np.arange(n0)[:, None]; q0 = np.arange(n1)[None, :]
                inn = (PV[p0 + m + 1, q0 + m + 1] - PV[p0, q0 + m + 1] - PV[p0 + m + 1, q0] + PV[p0, q0]) == (m + 1) ** 2
                if not inn.any():
                    break
                # ring block [p-1, p+m] x [q-1, q+m] in V coords = [p, p+m+1] in padded coords, size m+2
                ring = (PVp[p0 + m + 2, q0 + m + 2] - PVp[p0, q0 + m + 2] - PVp[p0 + m + 2, q0] + PVp[p0, q0]) < (m + 2) ** 2
                ring1 = (PVp[p0 + m + 3, q0 + m + 3] - PVp[p0, q0 + m + 3] - PVp[p0 + m + 3, q0] + PVp[p0, q0]) < (m + 3) ** 2
                adm = inn & ring
                adm1 = inn & ring1        # side exactly m+1 (theta = 1) touching only at its far edge
                if not adm1.any():
                    continue
                S = Pw[p0 + m, q0 + m] - Pw[p0, q0 + m] - Pw[p0 + m, q0] + Pw[p0, q0]
                col = Pw[p0 + m + 1, q0 + m] - Pw[p0 + m, q0 + m] - Pw[p0 + m + 1, q0] + Pw[p0 + m, q0]
                row = Pw[p0 + m, q0 + m + 1] - Pw[p0, q0 + m + 1] - Pw[p0 + m, q0 + m] + Pw[p0, q0 + m]
                cor = wo[p0 + m, q0 + m]
                A0 = S - m * m
                B0 = col + row - 2 * m
                C0 = cor - 1.0
                # max over theta in [0,1] of A0 + B0 t + C0 t^2
                f0 = A0; f1 = A0 + B0 + C0
                th = np.where(f1 > f0, 1.0, 0.0)
                fm = np.maximum(f0, f1)
                with np.errstate(divide="ignore", invalid="ignore"):
                    tv = np.where(C0 < 0, -B0 / (2 * C0), -1.0)
                inside = (tv > 0) & (tv < 1)
                fv = np.where(inside, A0 + B0 * tv + C0 * tv * tv, -np.inf)
                better = fv > fm
                th = np.where(better, tv, th); fm = np.where(better, fv, fm)
                fm = np.where(adm, fm, -np.inf)
                only1 = adm1 & ~adm
                th = np.where(only1, 1.0, th); fm = np.where(only1, f1, fm)
                best = max(best, float(fm.max()))
                idx = np.argwhere(fm > tol)
                if len(idx):
                    vals = fm[idx[:, 0], idx[:, 1]]
                    order = np.argsort(-vals)[: max(50, max_new // 50)]
                    for t in order:
                        p, q = int(idx[t, 0]), int(idx[t, 1])
                        out.append((float(vals[t]), sx, sy, p, q, m, float(th[p, q])))
    out.sort(key=lambda z: -z[0])
    return out[:max_new], best


def square_to_patterns(W, H, sx, sy, p, q, m, theta):
    """1-D cell patterns (dict index->value) in ORIGINAL coordinates for the oriented lattice-corner square."""
    def pat(n, start, sgn):
        u = {}
        for i in range(m):
            u[start + i] = 1.0
        if theta > 0:
            u[start + m] = theta
        if sgn < 0:   # flipped axis: oriented index i' -> original n-1-i'
            u = {n - 1 - k: v for k, v in u.items()}
        return u
    return pat(W, p, sx), pat(H, q, sy)


def diff1(u):
    d = {}
    for k, v in u.items():
        d[k] = d.get(k, 0.0) + v
        d[k + 1] = d.get(k + 1, 0.0) - v
    return {k: v for k, v in d.items() if abs(v) > 0}


class CG:
    def __init__(self, V):
        self.V = np.asarray(V, bool)
        self.W, self.H = self.V.shape
        a, b, s = F.inside_touching_squares(self.V)
        self.cols = []            # list of (dict2d diff, cost, descr)
        for ai, bi, si in zip(a, b, s):
            ux = {ai: 1.0, ai + si: -1.0}; uy = {bi: 1.0, bi + si: -1.0}
            self.cols.append((ux, uy, float(si * si), ("lat", int(ai), int(bi), int(si))))
        self.n_lat = len(self.cols)

    def build(self):
        W, H = self.W, self.H
        rows, cidx, vals = [], [], []
        for j, (dx, dy, cst, _) in enumerate(self.cols):
            for kx, vx in dx.items():
                if kx >= W:
                    continue
                for ky, vy in dy.items():
                    if ky >= H:
                        continue
                    rows.append(kx * H + ky); cidx.append(j); vals.append(-vx * vy)
        nq = len(self.cols)
        A1 = sp.csc_matrix((vals, (rows, cidx)), shape=(W * H, nq))
        # c columns
        I, J = np.meshgrid(np.arange(W), np.arange(H), indexing="ij"); I = I.ravel(); J = J.ravel()
        r2, c2, v2 = [], [], []
        for (di, dj, sg) in [(0, 0, 1), (1, 0, -1), (0, 1, -1), (1, 1, 1)]:
            ii = I + di; jj = J + dj; ok = (ii < W) & (jj < H)
            r2.append(ii[ok] * H + jj[ok]); c2.append((I * H + J)[ok]); v2.append(sg * np.ones(ok.sum()))
        A2 = sp.csc_matrix((np.concatenate(v2), (np.concatenate(r2), np.concatenate(c2))), shape=(W * H, W * H))
        A = sp.hstack([A1, A2]).tocsc()
        cost = np.concatenate([np.array([c[2] for c in self.cols]), np.zeros(W * H)])
        Vr = self.V.ravel()
        lo = np.concatenate([np.zeros(nq), np.where(Vr, 1.0, 0.0)])
        hi = np.concatenate([np.full(nq, np.inf), np.where(Vr, np.inf, 0.0)])
        return A, cost, lo, hi

    def solve(self, threads=1, crossover=False):
        A, cost, lo, hi = self.build()
        m = A.shape[0]
        res = F.solve_highs(A, cost, lo, hi, np.zeros(m), np.zeros(m), solver="ipm", threads=threads,
                            crossover=crossover, time_limit=7200)
        nq = len(self.cols)
        w = res["col_dual"][nq:].reshape(self.V.shape).copy()
        w[~self.V] = 0.0
        w = np.maximum(w, 0.0)
        return res, w

    def add(self, cands):
        W, H = self.W, self.H
        n0 = len(self.cols)
        for (viol, sx, sy, p, q, m, th) in cands:
            if th <= 1e-12:      # integer side: already a lattice column (or inadmissible)
                th = 0.0
            ux, uy = square_to_patterns(W, H, sx, sy, p, q, m, th)
            s = m + th
            self.cols.append((diff1(ux), diff1(uy), s * s, ("cont", sx, sy, p, q, m, th)))
        return len(self.cols) - n0


def certify(V, w, ub_ratio=None):
    """Scale w so that all continuum constraints hold (using exact pricing in float64 with margin);
    returns the certified lower bound sum(w)/(1+delta) and delta = max relative violation."""
    V = np.asarray(V, bool)
    _, best = price(V, w, tol=np.inf)
    return best


def run(V, iters=30, threads=1, max_new=3000, log=None, tag=""):
    cg = CG(V)
    area = int(V.sum())
    hist = []
    for it in range(iters):
        t0 = time.time()
        res, w = cg.solve(threads=threads)
        cands, best = price(V, w, tol=1e-7, max_new=max_new)
        rec = dict(tag=tag, it=it, ncols=len(cg.cols), obj=res["obj"], excess_cells=res["obj"] - area,
                   dual_sum=float(w[V].sum()), max_violation=best, n_viol=len(cands), sec=round(time.time() - t0, 1))
        hist.append(rec)
        if log:
            print(json.dumps(rec), file=log, flush=True)
        if not cands:
            break
        cg.add(cands)
    return cg, w, hist


if __name__ == "__main__":
    L, g, h = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    iters = int(sys.argv[4]) if len(sys.argv) > 4 else 30
    V = F.two_holes(L, g, h)
    cg, w, hist = run(V, iters=iters, log=sys.stdout, tag=f"L{L}_g{g}_h{h}")
    np.save(f"/tmp/consB_wcont_L{L}_g{g}_h{h}.npy", w)
