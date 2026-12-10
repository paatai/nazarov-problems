"""Crossing version of the continuum relaxation (constructor B): squares Q with Q not inside int V (they may cross dV,
e.g. pass through a hole or stick out of the outer square), full cost |Q|, cell-averaged coverage >= 1 on cells of V.
Its dual  max sum_V w  s.t.  w >= 0 on V, w = 0 off V,  int_Q w <= |Q| for every closed square Q not inside int V
is exactly a function f = w with  {Mf > 1} inside V  and  int f > |V|, hence (Lemma B9)  int_{Mf>1} f > |{Mf>1}|:
an explicit counterexample to the level-set inequality LSA_1 for the uncentered square maximal function.
The lattice-corner reduction of fpl_continuum_cg applies verbatim (the admissible set is a closed union of closed
breakpoint faces); admissibility of Q_s, s in [m, m+1): the (m+2)^2 ring block around the corner contains a non-V cell.
"""
import sys, json, time
import numpy as np
import scipy.sparse as sp
import fpl_diff_lp as F
import fpl_continuum_cg as C


def pad(V, k):
    W, H = V.shape
    out = np.zeros((W + 2 * k, H + 2 * k), bool)
    out[k:k + W, k:k + H] = V
    return out


def price_cross(V, w, tol=1e-9, max_new=4000, mmax=None):
    """Like fpl_continuum_cg.price but admissibility = 'Q meets a closed non-V cell' (no inside condition).
    V must already contain enough non-V margin; squares are restricted to the array."""
    V = np.asarray(V, bool)
    W, H = V.shape
    out = []
    best = -np.inf
    mmax = min(W, H) if mmax is None else mmax
    for sx in (1, -1):
        for sy in (1, -1):
            Vo, wo = C.orient_arrays(V, w, sx, sy)
            Pw = C.prefix2f(wo)
            Vp = np.zeros((W + 2, H + 2), bool); Vp[1:-1, 1:-1] = Vo
            PVp = F.prefix2(Vp)
            for m in range(0, mmax):
                n0, n1 = W - m, H - m
                if n0 <= 0 or n1 <= 0:
                    break
                p0 = np.arange(n0)[:, None]; q0 = np.arange(n1)[None, :]
                ring = (PVp[p0 + m + 2, q0 + m + 2] - PVp[p0, q0 + m + 2] - PVp[p0 + m + 2, q0] + PVp[p0, q0]) < (m + 2) ** 2
                ring1 = (PVp[p0 + m + 3, q0 + m + 3] - PVp[p0, q0 + m + 3] - PVp[p0 + m + 3, q0] + PVp[p0, q0]) < (m + 3) ** 2
                S = Pw[p0 + m, q0 + m] - Pw[p0, q0 + m] - Pw[p0 + m, q0] + Pw[p0, q0]
                col = Pw[p0 + m + 1, q0 + m] - Pw[p0 + m, q0 + m] - Pw[p0 + m + 1, q0] + Pw[p0 + m, q0]
                row = Pw[p0 + m, q0 + m + 1] - Pw[p0, q0 + m + 1] - Pw[p0 + m, q0 + m] + Pw[p0, q0 + m]
                cor = wo[p0 + m, q0 + m]
                A0 = S - m * m; B0 = col + row - 2 * m; C0 = cor - 1.0
                f0 = A0; f1 = A0 + B0 + C0
                th = np.where(f1 > f0, 1.0, 0.0); fm = np.maximum(f0, f1)
                with np.errstate(divide="ignore", invalid="ignore"):
                    tv = np.where(C0 < 0, -B0 / (2 * C0), -1.0)
                inside = (tv > 0) & (tv < 1)
                fv = np.where(inside, A0 + B0 * tv + C0 * tv * tv, -np.inf)
                better = fv > fm
                th = np.where(better, tv, th); fm = np.where(better, fv, fm)
                fm = np.where(ring, fm, -np.inf)
                only1 = ring1 & ~ring
                th = np.where(only1, 1.0, th); fm = np.where(only1, f1, fm)
                if np.isfinite(fm).any():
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


class CrossCG(C.CG):
    def __init__(self, V, padk=8):
        self.V0 = np.asarray(V, bool)
        self.padk = padk
        self.V = pad(self.V0, padk)
        self.W, self.H = self.V.shape
        a, b, s = F.inside_touching_squares(self.V0)
        self.cols = []
        for ai, bi, si in zip(a + padk, b + padk, s):
            ux = {ai: 1.0, ai + si: -1.0}; uy = {bi: 1.0, bi + si: -1.0}
            self.cols.append((ux, uy, float(si * si), ("lat", int(ai), int(bi), int(si))))
        self.n_lat = len(self.cols)

    def build(self):
        A, cost, lo, hi = C.CG.build(self)
        nq = len(self.cols)
        Vr = self.V.ravel()
        hi = hi.copy()
        hi[nq:][~Vr] = np.inf          # coverage of non-V cells is free (crossing squares may cover them)
        return A, cost, lo, hi


def run_cross(V, iters=30, padk=8, max_new=3000, log=None, tag=""):
    cg = CrossCG(V, padk)
    area = int(V.sum())
    hist = []
    for it in range(iters):
        t0 = time.time()
        res, w = cg.solve(threads=1)
        cands, best = price_cross(cg.V, w, tol=1e-7, max_new=max_new)
        rec = dict(tag=tag, it=it, ncols=len(cg.cols), obj=res["obj"], excess_cells=res["obj"] - area,
                   dual_sum=float(w[cg.V].sum()), max_violation=best, n_viol=len(cands), sec=round(time.time() - t0, 1))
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
    padk = int(sys.argv[5]) if len(sys.argv) > 5 else 8
    V = F.two_holes(L, g, h)
    cg, w, hist = run_cross(V, iters=iters, padk=padk, log=sys.stdout, tag=f"cross_L{L}_g{g}_h{h}_pad{padk}")
    np.save(f"/tmp/consB_wcross_L{L}_g{g}_h{h}.npy", w[padk:-padk, padk:-padk])
