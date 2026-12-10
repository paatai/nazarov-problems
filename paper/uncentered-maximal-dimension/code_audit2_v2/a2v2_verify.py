"""Independent exact verifier for the two certificates of Theorem C (paper audit 2, version 2).

Written from the statements of Definition 5.1 and Lemma 5.6 of the paper only; no code of the
existing checkers is used.

What is checked.  Let V = V_* (from the mask in the file) and w = w_int * 2^E / (2^K * T)
(from the header; this is w_int / 2^20).  For a closed axis-parallel square Q put
Phi(Q) = int_Q w - |Q|.  The certificate condition is Phi(Q) <= 0 for every Q in A, where
  A = {Q : Q not contained in int V}                          (crossing certificate), or
  A = {Q : Q contained in V and Q meets the boundary of V}     (inside certificate).
By Lemma 5.6 (a), for each side s it suffices to treat squares with a vertex P in Z^2; such a
square is Q_theta(P, sigma, m) = P + sigma-oriented [0, m + theta]^2, theta in [0, 1].  The check
per family (P, sigma, m) is:
  * if Q_theta is in A for theta in (0, 1): max over [0, 1] of Phi(Q_theta) <= 0;
  * if Q_0 is in A (m >= 1): Phi(Q_0) <= 0;  if Q_1 is in A: Phi(Q_1) <= 0.
Range: P in [-130, 258]^2, all four sigma, m in [0, 129]; this contains every family that the
paper's finite reduction needs (inside: P in [0,128]^2, m <= 128; crossing: sides < 128 and
squares meeting int V, so P in (-128, 256)^2, m <= 127; sides >= 128 are settled by
int w < 128^2, which is checked exactly here as well).

How it is computed (organized differently from the paper's Sigma / rho / c bookkeeping).
  * 2-D prefix sums S of w_int; the cumulative function W(x, y) = int_{x' <= x, y' <= y} w_int
    is the bilinear interpolation of S, so 4 W at half-integer points is an integer.
  * For each (sigma, m) all P at once: F(theta) = int_{Q_theta} w_int is obtained in closed form
    from W at the corners for theta = 0, 1/2, 1 (array slices of 4W on the doubled grid), and the
    quadratic F(theta) = alpha + beta theta + gamma theta^2 by exact Lagrange interpolation
    (F is exactly quadratic on [0, 1] because the moving corner stays in one unit cell).
  * Admissibility is decided twice and the two answers are compared: (G) from the explicit
    geometry of V_* in the paper (outer square [0,128]^2, open holes (55,56)x(63,64),
    (72,73)x(63,64)), in coordinates scaled by 4 at theta = 0, 1/4, 1/2, 3/4, 1;
    (M) from the mask in the file, via prefix sums of the non-V indicator over the index ranges
    of the closed and open cells met by the square.
  * All decisive comparisons are integer comparisons (64-bit integer arrays with asserted magnitude
    bounds, and the interior-vertex test re-done in arbitrary-precision integers).  Maxima are
    reported as Fractions.
  * Cross-check: the coefficients are compared, for every family, with the formula of
    Lemma 5.6 (b) (Sigma, rho, c from the cells), computed separately.
"""
import json
import sys
import time
from fractions import Fraction

import numpy as np

L = 128
HOLES = [(55, 63), (72, 63)]          # cell (i, j) = [i, i+1] x [j, j+1]; hole (55,56)x(63,64) etc.
AREA_V = L * L - len(HOLES)
PLO, PHI = -130, 258                  # vertex range (inclusive)
MMAX = 129                            # m in [0, MMAX]


def parse(path):
    header = None
    mask_rows, data_rows = [], []
    with open(path) as fh:
        for line in fh:
            s = line.rstrip("\n")
            if s.startswith("# {"):
                header = json.loads(s[2:])
            elif s.startswith("#V "):
                mask_rows.append([int(ch) for ch in s[3:].strip()])
            elif s.startswith("#"):
                continue
            elif s.strip():
                data_rows.append([int(tok) for tok in s.split()])
    assert header is not None
    mask = np.array(mask_rows, dtype=np.int64)
    wint = np.array(data_rows, dtype=np.int64)
    assert mask.shape == (L, L) and wint.shape == (L, L), (mask.shape, wint.shape)
    scale = Fraction(2 ** header["E"], 2 ** header["K"] * header["T"])
    return header, mask, wint, scale


def expected_mask():
    m = np.ones((L, L), dtype=np.int64)
    for (i, j) in HOLES:
        m[i, j] = 0
    return m


def build_tables(wint, mask):
    """Prefix sums.  S[I, J] = sum_{i < I, j < J} wint[i, j] for 0 <= I, J <= L.
    W4 on the doubled grid u, v in [ULO, UHI]: W4[u, v] = 4 * W(u/2, v/2), W the bilinear
    interpolation of S with indices clamped to [0, L] (w = 0 outside [0, L]^2)."""
    S = np.zeros((L + 1, L + 1), dtype=np.int64)
    S[1:, 1:] = np.cumsum(np.cumsum(wint, axis=0), axis=1)
    ULO = 2 * (PLO - MMAX - 2)
    UHI = 2 * (PHI + MMAX + 2)
    u = np.arange(ULO, UHI + 1)
    lo = np.clip(np.floor_divide(u, 2), 0, L)        # floor(u/2)
    hi = np.clip(-np.floor_divide(-u, 2), 0, L)      # ceil(u/2)
    # 4 W = sum over the 2x2 stencil (lo, hi) x (lo, hi); for even u, lo = hi and weights double.
    W4 = (S[np.ix_(lo, lo)] + S[np.ix_(lo, hi)] + S[np.ix_(hi, lo)] + S[np.ix_(hi, hi)])
    # non-V indicator on a padded cell grid: cells c in [CLO, CHI]
    CLO, CHI = PLO - MMAX - 3, PHI + MMAX + 3
    n = CHI - CLO + 1
    N = np.ones((n, n), dtype=np.int64)
    N[-CLO:-CLO + L, -CLO:-CLO + L] = 1 - mask
    NS = np.zeros((n + 1, n + 1), dtype=np.int64)
    NS[1:, 1:] = np.cumsum(np.cumsum(N, axis=0), axis=1)
    return S, W4, ULO, NS, CLO


def corners(P, sig, m, t4):
    """Endpoints of the oriented interval, in coordinates scaled by 4: side = m + t4/4."""
    a = 4 * P
    if sig == 1:
        return a, a + 4 * m + t4
    return a - 4 * m - t4, a


def geom_adm(X0, X1, Y0, Y1):
    """Admissibility from the geometry of V_*; coordinates scaled by 4, X0 < X1, Y0 < Y1.
    Returns (crossing, inside) boolean arrays."""
    F = 4
    outside = (X0 <= 0) | (X1 >= F * L) | (Y0 <= 0) | (Y1 >= F * L)
    in_box = (X0 >= 0) & (X1 <= F * L) & (Y0 >= 0) & (Y1 <= F * L)
    meets_closed_hole = np.zeros(X0.shape, dtype=bool)
    meets_open_hole = np.zeros(X0.shape, dtype=bool)
    for (i, j) in HOLES:
        meets_closed_hole |= (X0 <= F * (i + 1)) & (X1 >= F * i) & (Y0 <= F * (j + 1)) & (Y1 >= F * j)
        meets_open_hole |= (X0 < F * (i + 1)) & (X1 > F * i) & (Y0 < F * (j + 1)) & (Y1 > F * j)
    crossing = outside | meets_closed_hole
    inside = in_box & ~meets_open_hole & crossing
    return crossing, inside


def rect_count(NS, CLO, i0, i1, j0, j1):
    """Number of non-V cells with i0 <= i <= i1, j0 <= j <= j1 (arrays)."""
    a0, a1, b0, b1 = i0 - CLO, i1 - CLO + 1, j0 - CLO, j1 - CLO + 1
    return NS[a1, b1] - NS[a0, b1] - NS[a1, b0] + NS[a0, b0]


def mask_adm(NS, CLO, X0, X1, Y0, Y1):
    """Admissibility from the mask; coordinates scaled by 4, X0 < X1, Y0 < Y1."""
    def fl(X):
        return np.floor_divide(X, 4)

    def ce(X):
        return -np.floor_divide(-X, 4)
    # closed cells [i,i+1] met by [x0,x1]: ceil(x0)-1 <= i <= floor(x1)
    nc = rect_count(NS, CLO, ce(X0) - 1, fl(X1), ce(Y0) - 1, fl(Y1))
    # open cells (i,i+1) met by [x0,x1] (x0 < x1): floor(x0) <= i <= ceil(x1)-1
    no = rect_count(NS, CLO, fl(X0), ce(X1) - 1, fl(Y0), ce(Y1) - 1)
    crossing = nc > 0
    inside = (no == 0) & crossing
    return crossing, inside


def run(path, mode, D=2 ** 20, verbose=True):
    t0 = time.time()
    header, mask, wint, scale = parse(path)
    assert scale == Fraction(1, D), scale
    report = {"file": path, "mode": mode, "header_mode": header.get("mode")}
    report["mask_equals_V_star"] = bool((mask == expected_mask()).all())
    assert report["mask_equals_V_star"]
    assert (wint >= 0).all()
    assert (wint[mask == 0] == 0).all()
    total = int(wint.sum())
    report["sum_w_int"] = total
    integral = Fraction(total, D)
    excess = integral - AREA_V
    report["integral"] = f"{integral.numerator}/{integral.denominator}"
    report["excess"] = f"{excess.numerator}/{excess.denominator}"
    report["excess_decimal"] = f"{float(excess):.12f}"
    report["relative_excess"] = f"{float(excess / AREA_V):.10e}"
    report["sides_ge_128_trivial"] = bool(total < (128 * 128) * D)   # int w < 128^2 <= s^2
    assert report["sides_ge_128_trivial"] or mode == "inside"
    S, W4, ULO, NS, CLO = build_tables(wint, mask)
    assert int(np.abs(W4).max()) < 2 ** 40

    P = np.arange(PLO, PHI + 1)
    P1, P2 = np.meshgrid(P, P, indexing="ij")
    nP = len(P)

    def W4slice(Xd, Yd):
        # Xd, Yd: doubled coordinates of the form 2*P + const (const scalar) -> slice of W4
        cx = int(Xd[0, 0] - 2 * PLO)
        cy = int(Yd[0, 0] - 2 * PLO)
        ux0 = 2 * PLO + cx - ULO
        uy0 = 2 * PLO + cy - ULO
        return W4[ux0:ux0 + 2 * nP:2, uy0:uy0 + 2 * nP:2]

    cnt = {"families": 0, "open": 0, "theta1": 0, "theta0_m_ge1": 0, "open_and_vertex": 0,
           "violations": 0, "adm_G_vs_M_mismatch": 0, "open_not_constant": 0,
           "closedness_failures": 0, "lemma56_coeff_mismatch": 0}
    cnt_m_le_127 = {"open": 0, "theta1": 0, "theta0_m_ge1": 0, "open_and_vertex": 0}
    cnt_m_le_128 = {"open": 0, "open_inside": 0, "open_hole": 0, "open_leaving_box": 0}
    best_end = None          # (value as Fraction, description) over endpoint squares of side >= 1
    vertex_records = []      # (A, B, C, P1, P2, sig, m) for all interior vertices
    m0_max_C = None          # max of C over m = 0 families admissible on (0,1)
    viol_list = []

    # padded cell weights for the Lemma 5.6(b) cross-check
    CPLO = PLO - MMAX - 3
    CPHI = PHI + MMAX + 3
    nc = CPHI - CPLO + 1
    WP = np.zeros((nc, nc), dtype=np.int64)
    WP[-CPLO:-CPLO + L, -CPLO:-CPLO + L] = wint
    WPS = np.zeros((nc + 1, nc + 1), dtype=np.int64)
    WPS[1:, 1:] = np.cumsum(np.cumsum(WP, axis=0), axis=1)

    def cellsum(i0, i1, j0, j1):
        # sum of w_int over cells i0..i1, j0..j1 (inclusive; empty if i1 < i0)
        a0, a1, b0, b1 = i0 - CPLO, i1 - CPLO + 1, j0 - CPLO, j1 - CPLO + 1
        r = WPS[a1, b1] - WPS[a0, b1] - WPS[a1, b0] + WPS[a0, b0]
        return np.where((i1 < i0) | (j1 < j0), 0, r)

    def cellval(i, j):
        return WP[i - CPLO, j - CPLO]

    for sig1 in (1, -1):
        for sig2 in (1, -1):
            for m in range(0, MMAX + 1):
                # --- closed-form integrals at theta = 0, 1/2, 1 (doubled coordinates) ---
                F4 = {}
                for th2 in (0, 1, 2):
                    if sig1 == 1:
                        X0, X1 = 2 * P1, 2 * P1 + 2 * m + th2
                    else:
                        X0, X1 = 2 * P1 - 2 * m - th2, 2 * P1
                    if sig2 == 1:
                        Y0, Y1 = 2 * P2, 2 * P2 + 2 * m + th2
                    else:
                        Y0, Y1 = 2 * P2 - 2 * m - th2, 2 * P2
                    F4[th2] = W4slice(X1, Y1) - W4slice(X0, Y1) - W4slice(X1, Y0) + W4slice(X0, Y0)
                assert (F4[0] % 4 == 0).all() and (F4[2] % 4 == 0).all()
                f0, f1, f4h = F4[0] // 4, F4[2] // 4, F4[1]
                alpha = f0
                beta = f4h - 3 * f0 - f1
                gamma = 2 * f1 + 2 * f0 - f4h
                A = alpha - D * m * m
                B = beta - 2 * D * m
                C = gamma - D
                assert int(np.abs(A).max()) < 2 ** 40 and int(np.abs(B).max()) < 2 ** 40
                assert int(np.abs(C).max()) < 2 ** 30

                # --- cross-check with Lemma 5.6(b): Sigma, rho, c from the cells ---
                if sig1 == 1:
                    xi0, xi1, xm = P1, P1 + m - 1, P1 + m
                else:
                    xi0, xi1, xm = P1 - m, P1 - 1, P1 - m - 1
                if sig2 == 1:
                    yj0, yj1, ym = P2, P2 + m - 1, P2 + m
                else:
                    yj0, yj1, ym = P2 - m, P2 - 1, P2 - m - 1
                Sig = cellsum(xi0, xi1, yj0, yj1)
                rho = cellsum(xi0, xi1, ym, ym) + cellsum(xm, xm, yj0, yj1)
                cc = cellval(xm, ym)
                mism = int(((Sig != alpha) | (rho != beta) | (cc != gamma)).sum())
                cnt["lemma56_coeff_mismatch"] += mism

                # --- admissibility at theta = 0, 1/4, 1/2, 3/4, 1 (coordinates scaled by 4) ---
                adm = {}
                for t4 in (0, 1, 2, 3, 4):
                    if m == 0 and t4 == 0:
                        continue                       # degenerate square (a point)
                    X0, X1 = corners(P1, sig1, m, t4)
                    Y0, Y1 = corners(P2, sig2, m, t4)
                    cg, ig = geom_adm(X0, X1, Y0, Y1)
                    cm, im = mask_adm(NS, CLO, X0, X1, Y0, Y1)
                    cnt["adm_G_vs_M_mismatch"] += int((cg != cm).sum() + (ig != im).sum())
                    adm[t4] = cg if mode == "cross" else ig
                cnt["open_not_constant"] += int(((adm[1] != adm[2]) | (adm[3] != adm[2])).sum())
                op = adm[2]
                a1 = adm[4]
                a0 = adm[0] if m >= 1 else np.zeros_like(op)
                cnt["closedness_failures"] += int((op & ~a1).sum())
                if m >= 1:
                    cnt["closedness_failures"] += int((op & ~a0).sum())

                cnt["families"] += op.size
                cnt["open"] += int(op.sum())
                cnt["theta1"] += int(a1.sum())
                cnt["theta0_m_ge1"] += int(a0.sum())

                # --- exact checks ---
                end0 = A                     # Phi(Q_0) * D
                end1 = A + B + C             # Phi(Q_1) * D
                has_vertex = op & (C < 0) & (B > 0) & (B < -2 * C)
                # decisive vertex test in int64 (bounded: |C| <= D, 0 < B < 2D on this set)
                if has_vertex.any():
                    Av, Bv, Cv = A[has_vertex], B[has_vertex], C[has_vertex]
                    assert int(np.abs(Cv).max()) <= D and int(Bv.max()) < 2 * D + 1
                    assert int(np.abs(Av).max()) < 2 ** 36
                    vt = 4 * Av * Cv - Bv * Bv       # vertex value <= 0  iff  4AC - B^2 >= 0
                    bad = vt < 0
                    for k in np.nonzero(bad)[0]:
                        viol_list.append(("vertex", int(P1[has_vertex][k]), int(P2[has_vertex][k]), sig1, sig2, m))
                    cnt["violations"] += int(bad.sum())
                    idx = np.nonzero(has_vertex)
                    for k in range(len(idx[0])):
                        a_, b_ = idx[0][k], idx[1][k]
                        vertex_records.append((int(A[a_, b_]), int(B[a_, b_]), int(C[a_, b_]),
                                               int(P1[a_, b_]), int(P2[a_, b_]), sig1, sig2, m))
                cnt["open_and_vertex"] += int(has_vertex.sum())
                bad0 = (op | a0) & (end0 > 0)
                bad1 = (op | a1) & (end1 > 0)
                if m == 0:
                    bad0 = np.zeros_like(bad0)       # Phi = 0 at the degenerate square
                for k in zip(*np.nonzero(bad0)):
                    viol_list.append(("theta0", int(P1[k]), int(P2[k]), sig1, sig2, m))
                for k in zip(*np.nonzero(bad1)):
                    viol_list.append(("theta1", int(P1[k]), int(P2[k]), sig1, sig2, m))
                cnt["violations"] += int(bad0.sum() + bad1.sum())

                if m <= 127:
                    cnt_m_le_127["open"] += int(op.sum())
                    cnt_m_le_127["theta1"] += int(a1.sum())
                    cnt_m_le_127["theta0_m_ge1"] += int(a0.sum())
                    cnt_m_le_127["open_and_vertex"] += int(has_vertex.sum())
                if m <= 128:
                    # categories at theta = 1/2 (scaled by 4: t4 = 2)
                    X0, X1 = corners(P1, sig1, m, 2)
                    Y0, Y1 = corners(P2, sig2, m, 2)
                    in_box = (X0 >= 0) & (X1 <= 4 * L) & (Y0 >= 0) & (Y1 <= 4 * L)
                    _, ins = geom_adm(X0, X1, Y0, Y1)
                    cnt_m_le_128["open"] += int(op.sum())
                    cnt_m_le_128["open_inside"] += int((op & ins).sum())
                    cnt_m_le_128["open_hole"] += int((op & in_box & ~ins).sum())
                    cnt_m_le_128["open_leaving_box"] += int((op & ~in_box).sum())

                # --- maxima (exact) over squares of side >= 1 at the endpoints ---
                cand = []
                if m >= 1:
                    sel = op | a0
                    if sel.any():
                        k = np.argmax(np.where(sel, end0, np.iinfo(np.int64).min))
                        k = np.unravel_index(k, sel.shape)
                        cand.append((Fraction(int(end0[k]), D), f"theta=0 P=({P1[k]},{P2[k]}) sigma=({sig1},{sig2}) m={m}"))
                sel = op | a1
                if sel.any():
                    k = np.argmax(np.where(sel, end1, np.iinfo(np.int64).min))
                    k = np.unravel_index(k, sel.shape)
                    cand.append((Fraction(int(end1[k]), D), f"theta=1 P=({P1[k]},{P2[k]}) sigma=({sig1},{sig2}) m={m}"))
                for c_ in cand:
                    if best_end is None or c_[0] > best_end[0]:
                        best_end = c_
                if m == 0 and op.any():
                    mc = int(C[op].max())
                    m0_max_C = mc if m0_max_C is None else max(m0_max_C, mc)

    # exact vertex maxima in arbitrary-precision integers
    best_vertex = None
    n_vertex_exact_bad = 0
    for (A_, B_, C_, p1, p2, s1, s2, m) in vertex_records:
        assert C_ < 0 and 0 < B_ < -2 * C_
        if 4 * A_ * C_ - B_ * B_ < 0:
            n_vertex_exact_bad += 1
        val = Fraction(4 * A_ * C_ - B_ * B_, 4 * C_ * D)       # Phi at theta* = -B/(2C)
        th = Fraction(-B_, 2 * C_)
        if best_vertex is None or val > best_vertex[0]:
            best_vertex = (val, f"vertex P=({p1},{p2}) sigma=({s1},{s2}) m={m} theta*={th.numerator}/{th.denominator}")
    report["counts"] = cnt
    report["counts_m_le_127"] = cnt_m_le_127
    report["counts_m_le_128_open_categories"] = cnt_m_le_128
    report["vertex_records"] = len(vertex_records)
    report["vertex_violations_exact_int"] = n_vertex_exact_bad
    report["violations_listed"] = viol_list[:20]
    overall = max([x for x in (best_end, best_vertex) if x is not None], key=lambda z: z[0])
    report["max_Phi_side_ge_1"] = {"value": f"{overall[0].numerator}/{overall[0].denominator}",
                                   "decimal": f"{float(overall[0]):.6e}", "at": overall[1]}
    report["max_Phi_endpoints_side_ge_1"] = {"value": f"{best_end[0].numerator}/{best_end[0].denominator}",
                                             "decimal": f"{float(best_end[0]):.6e}", "at": best_end[1]}
    if best_vertex is not None:
        report["max_Phi_interior_vertices"] = {"value": f"{best_vertex[0].numerator}/{best_vertex[0].denominator}",
                                               "decimal": f"{float(best_vertex[0]):.6e}", "at": best_vertex[1]}
    report["side_lt_1_max_cell_value_minus_1"] = (f"{Fraction(m0_max_C, D)}" if m0_max_C is not None else None)
    report["valid"] = (cnt["violations"] == 0 and n_vertex_exact_bad == 0 and cnt["adm_G_vs_M_mismatch"] == 0
                       and cnt["open_not_constant"] == 0 and cnt["closedness_failures"] == 0
                       and cnt["lemma56_coeff_mismatch"] == 0)
    report["seconds"] = round(time.time() - t0, 2)
    return report


if __name__ == "__main__":
    path, mode = sys.argv[1], sys.argv[2]
    rep = run(path, mode)
    print(json.dumps(rep, indent=1))
