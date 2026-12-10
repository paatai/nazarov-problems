"""Exact verification of a dual certificate for (R_V) (constructor B).

Input: voxel set V (bool W x H) and a float density w on its cells.  We set w_int = floor(2^K max(w,0)) on V
(0 off V) and search the smallest integer T such that, with w' = w_int / 2^K / (T / 2^E),

        int_Q w'  <=  |Q|     for EVERY closed square Q (real corner, real side) with Q in V, Q meeting dV.

By the breakpoint argument (module fpl_continuum_cg) it suffices to check squares with a lattice corner, four
orientations, side s = m + theta, theta in [0,1]:  2^E int_Q w_int - T 2^K s^2 = A + B theta + C theta^2 with
int64 A, B, C (exact).  max over [0,1] <= 0  iff  A <= 0, A+B+C <= 0 and, when C < 0 and 0 < -B < -2C,
B^2 <= 4 A C (checked in float with a relative margin, ties re-checked with Python integers).
(The vertex -B/(2C) lies in (0,1) iff C < 0 and 0 < B < -2C.)
Output: certified lower bound  LB = sum(w') <= val(R_V) <= tau_in(V) |V|  (exact rational, printed as float and
as a fraction), and the margin LB - |V|.
"""
import sys, json
from fractions import Fraction
import numpy as np
import fpl_diff_lp as F
from fpl_continuum_cg import orient_arrays


def prefix_int(A):
    P = np.zeros((A.shape[0] + 1, A.shape[1] + 1), dtype=np.int64)
    P[1:, 1:] = np.cumsum(np.cumsum(A.astype(np.int64), axis=0), axis=1)
    return P


def max_violation_int(V, w_int, T, K, E, collect=False, inside=True):
    """Return (ok, worst) where ok is True iff all constraints hold exactly; worst = max float of (scaled F)/2^(K+E).
    inside=True: squares Q in V touching dV.  inside=False: all squares Q not inside int V (crossing allowed); then V
    must carry a non-V margin at least as wide as V itself (larger squares have int_Q w <= sum w < |Q|)."""
    V = np.asarray(V, bool)
    W, H = V.shape
    worst = -np.inf
    bad = []
    two_E = np.int64(1) << np.int64(E)
    TK = np.int64(T) << np.int64(K)
    for sx in (1, -1):
        for sy in (1, -1):
            Vo, wo = orient_arrays(V, w_int, sx, sy)
            Pw = prefix_int(wo)
            PV = F.prefix2(Vo)
            Vp = np.zeros((W + 2, H + 2), bool); Vp[1:-1, 1:-1] = Vo
            PVp = F.prefix2(Vp)
            for m in range(0, min(W, H)):
                n0, n1 = W - m, H - m
                if n0 <= 0 or n1 <= 0:
                    break
                p0 = np.arange(n0)[:, None]; q0 = np.arange(n1)[None, :]
                if inside:
                    inn = (PV[p0 + m + 1, q0 + m + 1] - PV[p0, q0 + m + 1] - PV[p0 + m + 1, q0] + PV[p0, q0]) == (m + 1) ** 2
                    if not inn.any():
                        break
                else:
                    inn = np.ones((n0, n1), bool)
                ring = (PVp[p0 + m + 2, q0 + m + 2] - PVp[p0, q0 + m + 2] - PVp[p0 + m + 2, q0] + PVp[p0, q0]) < (m + 2) ** 2
                # touching at s = m+1 exactly: ring block of size m+3 (cells p-1 .. p+m+1)
                ring1 = (PVp[p0 + m + 3, q0 + m + 3] - PVp[p0, q0 + m + 3] - PVp[p0 + m + 3, q0] + PVp[p0, q0]) < (m + 3) ** 2
                adm = inn & ring
                adm1 = inn & ring1
                if not adm1.any():
                    continue
                S = Pw[p0 + m, q0 + m] - Pw[p0, q0 + m] - Pw[p0 + m, q0] + Pw[p0, q0]
                col = Pw[p0 + m + 1, q0 + m] - Pw[p0 + m, q0 + m] - Pw[p0 + m + 1, q0] + Pw[p0 + m, q0]
                row = Pw[p0 + m, q0 + m + 1] - Pw[p0, q0 + m + 1] - Pw[p0 + m, q0 + m] + Pw[p0, q0 + m]
                cor = wo[p0 + m, q0 + m].astype(np.int64)
                A = two_E * S - TK * (m * m)
                B = two_E * (col + row) - TK * (2 * m)
                C = two_E * cor - TK
                f0 = A; f1 = A + B + C
                viol = (adm & (f0 > 0)) | (adm1 & (f1 > 0))
                vert = adm & (C < 0) & (B > 0) & (B < -2 * C) & (f0 <= 0) & (f1 <= 0)
                if vert.any():
                    Af = A[vert].astype(float); Bf = B[vert].astype(float); Cf = C[vert].astype(float)
                    lhs = Bf * Bf; rhs = 4.0 * Af * Cf
                    clear_ok = rhs - lhs > 1e-9 * np.maximum(np.abs(lhs), np.abs(rhs)) + 1.0
                    clear_bad = lhs - rhs > 1e-9 * np.maximum(np.abs(lhs), np.abs(rhs)) + 1.0
                    vb = np.zeros_like(vert)
                    idx = np.argwhere(vert)
                    unsure = ~(clear_ok | clear_bad)
                    for t in np.nonzero(unsure)[0]:
                        i, j = idx[t]
                        a_, b_, c_ = int(A[i, j]), int(B[i, j]), int(C[i, j])
                        if b_ * b_ > 4 * a_ * c_:
                            clear_bad[t] = True
                    vb[idx[clear_bad, 0], idx[clear_bad, 1]] = True
                    viol = viol | vb
                    fv = Af - Bf * Bf / (4 * Cf)
                    worst = max(worst, float(fv.max()) / 2.0 ** (K + E))
                fm = np.maximum(np.where(adm, np.maximum(f0, f1), np.iinfo(np.int64).min),
                                np.where(adm1, f1, np.iinfo(np.int64).min))
                worst = max(worst, float(fm.max()) / 2.0 ** (K + E))
                if viol.any():
                    if not collect:
                        return False, worst
                    for (i, j) in np.argwhere(viol)[:20]:
                        bad.append((sx, sy, int(i), int(j), m))
    return (len(bad) == 0), worst if not collect else (worst, bad)


def certify(V, w, K=20, E=20, inside=True):
    """inside=True: certificate for tau_in (squares in V touching dV).  inside=False: crossing certificate (all
    squares not inside int V); V and w are padded internally by a non-V margin of width max(W,H)+2."""
    V = np.asarray(V, bool)
    w_int = np.floor(np.maximum(w, 0.0) * 2.0 ** K).astype(np.int64)
    w_int[~V] = 0
    area = int(V.sum())
    tot = int(w_int.sum())
    Vc, wc = V, w_int
    if not inside:
        k = max(V.shape) + 2
        Vc = np.zeros((V.shape[0] + 2 * k, V.shape[1] + 2 * k), bool); Vc[k:-k, k:-k] = V
        wc = np.zeros(Vc.shape, np.int64); wc[k:-k, k:-k] = w_int
    chk = lambda T: max_violation_int(Vc, wc, T, K, E, inside=inside)
    lo_T = 1 << E                     # T = 2^E means no scaling
    ok, worst = chk(lo_T)
    if ok:
        T = lo_T
    else:
        hi_T = lo_T + (1 << (E - 4))
        if not chk(hi_T)[0]:
            return dict(ok=False, msg="even 1/16 scaling insufficient"), w_int
        a_, b_ = lo_T, hi_T
        while b_ - a_ > 1:
            mid = (a_ + b_) // 2
            if chk(mid)[0]:
                b_ = mid
            else:
                a_ = mid
        T = b_
    ok_final, worst_final = chk(T)
    LB = Fraction(tot, 1 << K) / Fraction(T, 1 << E)
    return dict(ok=bool(ok_final), inside=inside, T=T, K=K, E=E, scale=float(Fraction(T, 1 << E)),
                worst_unscaled=worst, worst_at_T=worst_final, sum_w_int=tot,
                LB=float(LB), LB_fraction=f"{LB.numerator}/{LB.denominator}", area=area,
                margin_cells=float(LB - area), relative_margin=float((LB - area) / area),
                certified=bool(ok_final and LB > area)), w_int


def save_certificate(path, V, w_int, info):
    """Plain-text certificate: header (JSON) + one line per row of the cell grid (x index), integers w_int."""
    with open(path, "w") as fh:
        fh.write("# certificate w = w_int / 2^K / (T / 2^E) on cells [i,i+1]x[j,j+1]; row i, column j\n")
        fh.write("# " + json.dumps(info) + "\n")
        fh.write("# V (1 = cell of V):\n")
        for row in np.asarray(V, int):
            fh.write("#V " + "".join(str(v) for v in row) + "\n")
        for row in w_int:
            fh.write(" ".join(str(int(v)) for v in row) + "\n")


def brute_check(V, w, nsamp=200000, seed=0):
    """Random admissible continuum squares (an edge on the outer boundary or on the boundary of a non-V cell,
    real tangential offset and real side): max of int_Q w - s^2.  Independent sanity check of the pricing."""
    rng = np.random.default_rng(seed)
    V = np.asarray(V, bool); W, H = V.shape
    holes = np.argwhere(~V)
    best = -np.inf; arg = None; n_adm = 0
    for _ in range(nsamp):
        s = rng.uniform(0.05, min(W, H)) if rng.random() < 0.5 else rng.uniform(0.05, 8)
        side = rng.integers(4)
        if rng.random() < 0.3 or len(holes) == 0:      # outer boundary contact
            t = rng.uniform(0, max(W - s, 0))
            a, b = [(0.0, t), (W - s, t), (t, 0.0), (t, H - s)][side]
        else:                                         # contact with the closed non-V cell (i, j)
            i, j = holes[rng.integers(len(holes))]
            t = rng.uniform(-s, 1.0)
            a, b = [(i - s, j + t), (i + 1.0, j + t), (i + t, j - s), (i + t, j + 1.0)][side]
        if a < 0 or b < 0 or a + s > W or b + s > H:
            continue
        i0, i1 = int(np.floor(a)), int(np.ceil(a + s)); j0, j1 = int(np.floor(b)), int(np.ceil(b + s))
        if not V[i0:i1, j0:j1].all():
            continue
        n_adm += 1
        xs = np.clip(np.minimum(np.arange(i0, i1) + 1, a + s) - np.maximum(np.arange(i0, i1), a), 0, None)
        ys = np.clip(np.minimum(np.arange(j0, j1) + 1, b + s) - np.maximum(np.arange(j0, j1), b), 0, None)
        val = xs @ w[i0:i1, j0:j1] @ ys - s * s
        if val > best:
            best, arg = float(val), (float(a), float(b), float(s))
    return best, arg, n_adm


if __name__ == "__main__":
    # usage: certify_dual.py w.npy L g h mode(inside|cross) [out.txt]
    path = sys.argv[1]
    L, g, h = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    mode = sys.argv[5] if len(sys.argv) > 5 else "inside"
    V = F.two_holes(L, g, h)
    w = np.load(path)
    out, w_int = certify(V, w, inside=(mode == "inside"))
    out.update(dict(L=L, g=g, h=h, mode=mode))
    print(json.dumps(out), flush=True)
    if len(sys.argv) > 6 and out.get("certified"):
        save_certificate(sys.argv[6], V, w_int, out)
