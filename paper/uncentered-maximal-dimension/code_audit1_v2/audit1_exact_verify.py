"""Independent exact verifier of the dual certificates of Theorem C (paper audit 1, version 2).

Written from the statements of the paper only (Definition 5.1, Lemma 5.6 and the paragraph after it);
no code of the three existing checkers is used.

What is checked, for a certificate w = w_int / 2^20 that is constant on the unit cells of a set
V = [0,L]^2 minus open unit holes:

  inside mode   : int_Q w <= |Q| for every closed square Q subset V that meets dV;
  crossing mode : int_Q w <= |Q| for every closed square Q not contained in int V.

Reduction used (paper, Lemma 5.6 and the paragraph after it): it suffices to check, for every lattice
point P, orientation sigma in {+1,-1}^2 and integer m >= 0, the family Q_theta = P + sigma*[0,m+theta]^2:
  * if Q_theta is admissible for theta in (0,1): max_{[0,1]} Phi(Q_theta) <= 0,
  * if Q_0 is admissible: Phi(Q_0) <= 0,  (and, redundantly, if Q_1 is admissible: Phi(Q_1) <= 0),
where Phi(Q_theta) = (Sigma - m^2) + (rho - 2m) theta + (c - 1) theta^2.

Enumeration range (covers the finite set named in the paper with margin):
  P in [-L, 2L]^2, all four sigma, m in [0, L]   (both modes).
The paper's finite set is: inside, P in [0,L]^2 and m <= L; crossing, P in [-L, 2L]^2 and m <= L-1
(sides >= L are settled by int w < L^2; squares missing int V have Phi = -s^2).

Arithmetic: all sums are int64 integers (|values| < 2^40, asserted); every decision is an integer
comparison; interior-vertex values are evaluated with arbitrary-precision integers and exact fractions.  No floating
point is used in any decision.

Admissibility is computed in two independent ways and the two are required to agree everywhere:
  (G) direct geometry: the square's coordinates (scaled by 6, so that theta = 1/6, 1/2, 5/6 are
      integers) are compared with the box and the open/closed holes;
  (R) the cell rule of Lemma 5.6(b): Q_theta is not contained in int V iff one of the closed cells
      it meets (oriented indices -1..m, resp. -1..m+1 at theta = 1) is not a cell of V, and
      Q_theta is contained in V iff none of the open cells it meets (oriented indices 0..m, resp.
      0..m-1 at theta = 0) is a non-V cell.
Admissibility at theta = 1/6, 1/2, 5/6 is required to coincide (constancy on (0,1)).
"""
import json
import random
import sys
import time
from fractions import Fraction

import numpy as np

OFF = 300  # padding of the cell grid on each side


def load_certificate(path):
    header = None
    mask = []
    rows = []
    with open(path) as fh:
        for line in fh:
            s = line.rstrip("\n")
            if s.startswith("#V"):
                mask.append(s[2:].strip())
            elif s.startswith("# {"):
                header = json.loads(s[2:])
            elif s.startswith("#"):
                continue
            elif s.strip():
                rows.append([int(t) for t in s.split()])
    L = len(mask)
    assert L > 0 and all(len(r) == L for r in mask), "mask shape"
    assert len(rows) == L and all(len(r) == L for r in rows), "data shape"
    M = np.array([[1 if ch == "1" else 0 for ch in r] for r in mask], dtype=np.int64)
    assert set("".join(mask)) <= {"0", "1"}
    W = np.array(rows, dtype=np.int64)
    # w = w_int / 2^K / (T / 2^E): require this to be w_int / 2^20 exactly
    scale = Fraction(2 ** header["E"], 2 ** header["K"] * header["T"])
    assert scale == Fraction(1, 2 ** 20), scale
    return header, M, W


class Grid:
    def __init__(self, M, W):
        self.L = L = M.shape[0]
        G = L + 2 * OFF
        self.Wg = np.zeros((G, G), dtype=np.int64)
        self.Wg[OFF:OFF + L, OFF:OFF + L] = W
        self.Ng = np.ones((G, G), dtype=np.int64)  # 1 on non-V cells (outside the box or a hole)
        self.Ng[OFF:OFF + L, OFF:OFF + L] = 1 - M
        self.Sw = np.zeros((G + 1, G + 1), dtype=np.int64)
        self.Sw[1:, 1:] = self.Wg.cumsum(0).cumsum(1)
        self.Sn = np.zeros((G + 1, G + 1), dtype=np.int64)
        self.Sn[1:, 1:] = self.Ng.cumsum(0).cumsum(1)
        assert int(np.abs(self.Sw).max()) < 2 ** 40
        self.holes = [(int(i), int(j)) for i, j in zip(*np.nonzero(M == 0))]

    def rect(self, S, x0, x1, y0, y1):
        """sum over cells with actual indices x0 <= x < x1, y0 <= y < y1 (broadcasting arrays)."""
        x0 = x0 + OFF
        x1 = x1 + OFF
        y0 = y0 + OFF
        y1 = y1 + OFF
        return S[x1, y1] - S[x0, y1] - S[x1, y0] + S[x0, y0]


def orng(P, sg, a0, a1):
    """actual index range [lo, hi) of the oriented index range [a0, a1) at lattice coordinate P."""
    if sg == 1:
        return P + a0, P + a1
    return P - a1, P - a0


def geom_adm(g, P1, P2, sg1, sg2, s6, mode):
    """direct geometric admissibility of P + sigma*[0, s]^2, s = s6/6, all coordinates scaled by 6."""
    L6 = 6 * g.L
    if sg1 == 1:
        lo1, hi1 = 6 * P1, 6 * P1 + s6
    else:
        lo1, hi1 = 6 * P1 - s6, 6 * P1
    if sg2 == 1:
        lo2, hi2 = 6 * P2, 6 * P2 + s6
    else:
        lo2, hi2 = 6 * P2 - s6, 6 * P2
    # not contained in the open box (0,L)^2
    notint = (lo1 <= 0) | (hi1 >= L6) | (lo2 <= 0) | (hi2 >= L6)
    inbox = (lo1 >= 0) & (hi1 <= L6) & (lo2 >= 0) & (hi2 <= L6)
    subset = inbox
    for (hx, hy) in g.holes:
        x0, x1, y0, y1 = 6 * hx, 6 * hx + 6, 6 * hy, 6 * hy + 6
        meets_closed = (lo1 <= x1) & (hi1 >= x0) & (lo2 <= y1) & (hi2 >= y0)
        misses_open = (hi1 <= x0) | (lo1 >= x1) | (hi2 <= y0) | (lo2 >= y1)
        notint = notint | meets_closed
        subset = subset & misses_open
    if mode == "cross":
        return notint
    return notint & subset


def cell_adm(g, P1, P2, sg1, sg2, m, which, mode):
    """cell rule of Lemma 5.6(b); which in {'open','t0','t1'}."""
    if which == "t1":
        ca0, ca1, oa0, oa1 = -1, m + 2, 0, m + 1
    elif which == "open":
        ca0, ca1, oa0, oa1 = -1, m + 1, 0, m + 1
    else:  # theta = 0
        ca0, ca1, oa0, oa1 = -1, m + 1, 0, m
    x0, x1 = orng(P1, sg1, ca0, ca1)
    y0, y1 = orng(P2, sg2, ca0, ca1)
    notint = g.rect(g.Sn, x0, x1, y0, y1) > 0
    if mode == "cross":
        return notint
    x0, x1 = orng(P1, sg1, oa0, oa1)
    y0, y1 = orng(P2, sg2, oa0, oa1)
    subset = g.rect(g.Sn, x0, x1, y0, y1) == 0
    return notint & subset


def run_mode(g, mode, Plo, Phi, mmax, D=2 ** 20, log=print):
    t0 = time.time()
    P = np.arange(Plo, Phi + 1, dtype=np.int64)
    P1 = P[:, None]
    P2 = P[None, :]
    total_sum = int(g.Wg.sum())
    st = dict(families=0, adm_open=0, adm_t0=0, adm_t0_nondeg=0, adm_t1=0, vertex=0, violations=0,
              adm_open_meets_box=0, adm_t0_meets_box=0, adm_t1_meets_box=0,
              m0_open_adm=0, m0_c_le_D_minus_1=0, geom_cell_mismatch=0, open_nonconstant=0,
              closure_fail=0, cat_inside=0, cat_hole=0, cat_leave=0, cat_leave_meets_openbox=0)
    best = None  # (Fraction value, description) over squares of side >= 1 (endpoints and vertices)
    best_vertex = None
    best_by_cat = {}
    vertex_list = []
    for sg1 in (1, -1):
        for sg2 in (1, -1):
            for m in range(0, mmax + 1):
                nfam = P1.size * P2.size
                st["families"] += nfam
                # sums
                x0, x1 = orng(P1, sg1, 0, m)
                y0, y1 = orng(P2, sg2, 0, m)
                Bm = g.rect(g.Sw, x0, x1, y0, y1)
                x0, x1 = orng(P1, sg1, 0, m + 1)
                y0, y1 = orng(P2, sg2, 0, m + 1)
                Bm1 = g.rect(g.Sw, x0, x1, y0, y1)
                cx = (P1 + m) if sg1 == 1 else (P1 - 1 - m)
                cy = (P2 + m) if sg2 == 1 else (P2 - 1 - m)
                c = g.Wg[cx + OFF, cy + OFF]
                A = Bm - m * m * D
                Bc = (Bm1 - Bm - c) - 2 * m * D
                C = c - D
                assert int(np.abs(A).max()) < 2 ** 40 and int(np.abs(Bc).max()) < 2 ** 40
                # admissibility, two ways
                ga = {}
                for key, s6 in (("t0", 6 * m), ("o1", 6 * m + 1), ("o3", 6 * m + 3), ("o5", 6 * m + 5),
                                ("t1", 6 * m + 6)):
                    ga[key] = np.broadcast_to(geom_adm(g, P1, P2, sg1, sg2, s6, mode), A.shape)
                if not (np.array_equal(ga["o1"], ga["o3"]) and np.array_equal(ga["o3"], ga["o5"])):
                    st["open_nonconstant"] += int((ga["o1"] != ga["o3"]).sum() + (ga["o3"] != ga["o5"]).sum())
                adm_open = ga["o3"]
                adm_t0 = ga["t0"]
                adm_t1 = ga["t1"]
                ra_open = np.broadcast_to(cell_adm(g, P1, P2, sg1, sg2, m, "open", mode), A.shape)
                ra_t1 = np.broadcast_to(cell_adm(g, P1, P2, sg1, sg2, m, "t1", mode), A.shape)
                mism = int((ra_open != adm_open).sum() + (ra_t1 != adm_t1).sum())
                if m >= 1:  # theta = 0, m = 0 is the degenerate point
                    ra_t0 = np.broadcast_to(cell_adm(g, P1, P2, sg1, sg2, m, "t0", mode), A.shape)
                    mism += int((ra_t0 != adm_t0).sum())
                st["geom_cell_mismatch"] += mism
                # closure: open-admissible implies both endpoints admissible
                st["closure_fail"] += int((adm_open & ~adm_t1).sum())
                if m >= 1:
                    st["closure_fail"] += int((adm_open & ~adm_t0).sum())
                st["adm_open"] += int(adm_open.sum())
                st["adm_t0"] += int(adm_t0.sum())
                if m >= 1:
                    st["adm_t0_nondeg"] += int(adm_t0.sum())
                st["adm_t1"] += int(adm_t1.sum())
                # squares meeting the closed box [0,L]^2 (for comparison with the stored counts)
                for key, nm in (("o3", "adm_open_meets_box"), ("t0", "adm_t0_meets_box"),
                                ("t1", "adm_t1_meets_box")):
                    s6 = {"o3": 6 * m + 3, "t0": 6 * m, "t1": 6 * m + 6}[key]
                    L6 = 6 * g.L
                    lo1 = 6 * P1 if sg1 == 1 else 6 * P1 - s6
                    lo2 = 6 * P2 if sg2 == 1 else 6 * P2 - s6
                    hi1, hi2 = lo1 + s6, lo2 + s6
                    meets = (lo1 <= L6) & (hi1 >= 0) & (lo2 <= L6) & (hi2 >= 0)
                    st[nm] += int((ga[key] & meets).sum())
                # categories of open-admissible families (crossing mode), at theta = 1/2
                if mode == "cross":
                    s6 = 6 * m + 3
                    L6 = 6 * g.L
                    lo1 = 6 * P1 if sg1 == 1 else 6 * P1 - s6
                    lo2 = 6 * P2 if sg2 == 1 else 6 * P2 - s6
                    hi1, hi2 = lo1 + s6, lo2 + s6
                    inbox = (lo1 >= 0) & (hi1 <= L6) & (lo2 >= 0) & (hi2 <= L6)
                    meets_openbox = (lo1 < L6) & (hi1 > 0) & (lo2 < L6) & (hi2 > 0)
                    ins = np.broadcast_to(geom_adm(g, P1, P2, sg1, sg2, s6, "inside"), A.shape)
                    cat_inside = adm_open & ins
                    cat_hole = adm_open & np.broadcast_to(inbox, A.shape) & ~ins
                    cat_leave = adm_open & np.broadcast_to(~inbox, A.shape)
                    st["cat_inside"] += int(cat_inside.sum())
                    st["cat_hole"] += int(cat_hole.sum())
                    st["cat_leave"] += int(cat_leave.sum())
                    st["cat_leave_meets_openbox"] += int((cat_leave & np.broadcast_to(meets_openbox, A.shape)).sum())
                # ---- the checks ----
                v0 = adm_t0 & (A > 0)
                v1 = adm_t1 & ((A + Bc + C) > 0)
                vo = adm_open & ((A > 0) | ((A + Bc + C) > 0))
                nviol = int(v0.sum() + v1.sum() + vo.sum())
                vert = adm_open & (C < 0) & (Bc > 0) & (Bc < -2 * C)
                idx = np.argwhere(vert)
                st["vertex"] += len(idx)
                for (ii, jj) in idx:
                    a_ = int(A[ii, jj]); b_ = int(Bc[ii, jj]); c_ = int(C[ii, jj])
                    num = 4 * (-c_) * a_ + b_ * b_          # Phi(theta*) <= 0  iff  num <= 0
                    val = Fraction(num, 4 * (-c_) * D)      # Phi(theta*) in real units
                    th = Fraction(b_, 2 * (-c_))
                    assert 0 < th < 1
                    desc = dict(P=(int(P[ii]), int(P[jj])), sigma=(sg1, sg2), m=m, theta=str(th))
                    vertex_list.append((val, desc))
                    if num > 0:
                        nviol += 1
                    if m >= 1 and (best_vertex is None or val > best_vertex[0]):
                        best_vertex = (val, desc)
                st["violations"] += nviol
                # largest endpoint values over non-degenerate admissible squares
                cand = []
                if m >= 1:
                    msk = adm_t0
                    if msk.any():
                        k = np.argmax(np.where(msk, A, np.iinfo(np.int64).min))
                        ii, jj = np.unravel_index(k, A.shape)
                        cand.append((Fraction(int(A[ii, jj]), D), dict(P=(int(P[ii]), int(P[jj])),
                                    sigma=(sg1, sg2), m=m, theta="0")))
                msk = adm_t1
                if msk.any():
                    E1 = A + Bc + C
                    k = np.argmax(np.where(msk, E1, np.iinfo(np.int64).min))
                    ii, jj = np.unravel_index(k, A.shape)
                    cand.append((Fraction(int(E1[ii, jj]), D), dict(P=(int(P[ii]), int(P[jj])),
                                sigma=(sg1, sg2), m=m, theta="1")))
                for cv in cand:
                    if best is None or cv[0] > best[0]:
                        best = cv
                # side < 1: m = 0, open-admissible, Phi = C theta^2
                if m == 0:
                    st["m0_open_adm"] += int(adm_open.sum())
                    st["m0_c_le_D_minus_1"] += int((adm_open & (C <= -1)).sum())
    if best_vertex is not None and best_vertex[0] > best[0]:
        best = best_vertex
    st["time_s"] = round(time.time() - t0, 1)
    st["total_sum_w_int"] = total_sum
    return st, best, best_vertex, vertex_list


# ---------------- exact rational evaluation for random tests ----------------

def parts(a, s):
    """decompose [a, a+s] (Fractions) into (lo_idx, hi_idx, weight) cell blocks."""
    i_first = a.numerator // a.denominator
    e = a + s
    i_last = -((-e.numerator) // e.denominator) - 1  # ceil(e) - 1
    if i_last < i_first:
        i_last = i_first
    if i_first == i_last:
        return [(i_first, i_first + 1, s)]
    out = [(i_first, i_first + 1, Fraction(i_first + 1) - a)]
    if i_last > i_first + 1:
        out.append((i_first + 1, i_last, Fraction(1)))
    out.append((i_last, i_last + 1, e - i_last))
    return out


def exact_integral(g, a, b, s):
    tot = Fraction(0)
    for (x0, x1, wx) in parts(a, s):
        for (y0, y1, wy) in parts(b, s):
            if wx == 0 or wy == 0:
                continue
            tot += wx * wy * int(g.rect(g.Sw, np.int64(x0), np.int64(x1), np.int64(y0), np.int64(y1)))
    return tot / (2 ** 20)


def exact_adm(g, a, b, s, mode):
    L = g.L
    lo1, hi1, lo2, hi2 = a, a + s, b, b + s
    notint = lo1 <= 0 or hi1 >= L or lo2 <= 0 or hi2 >= L
    subset = lo1 >= 0 and hi1 <= L and lo2 >= 0 and hi2 <= L
    for (hx, hy) in g.holes:
        if lo1 <= hx + 1 and hi1 >= hx and lo2 <= hy + 1 and hi2 >= hy:
            notint = True
        if not (hi1 <= hx or lo1 >= hx + 1 or hi2 <= hy or lo2 >= hy + 1):
            subset = False
    if mode == "cross":
        return notint
    return notint and subset


def floor_frac(x):
    return Fraction(x.numerator // x.denominator)


def face_coords(t, s):
    """smallest closed interval [t0, t1] of the arrangement Z u (Z - s) containing t."""
    pts = []
    for base in (Fraction(0), -s):
        # breakpoints of the form k + base
        k = floor_frac(t - base)
        pts.extend([k + base, k + 1 + base])
    lo = max(p for p in pts if p <= t)
    hi = min(p for p in pts if p >= t)
    return lo, hi


def random_tests(g, mode, n_quad, n_off, seed, log=print):
    rng = random.Random(seed)
    D = 2 ** 20
    L = g.L
    # (i) quadratic formula against direct exact integration
    bad_quad = 0
    for _ in range(n_quad):
        sg1, sg2 = rng.choice((1, -1)), rng.choice((1, -1))
        P1, P2 = rng.randint(-3, L + 3), rng.randint(-3, L + 3)
        m = rng.randint(0, min(L, 40))
        th = Fraction(rng.randint(0, 997), 997)
        s = m + th
        a = Fraction(P1) if sg1 == 1 else P1 - s
        b = Fraction(P2) if sg2 == 1 else P2 - s
        direct = exact_integral(g, a, b, s) - s * s
        x0, x1 = orng(P1, sg1, 0, m); y0, y1 = orng(P2, sg2, 0, m)
        Bm = int(g.rect(g.Sw, np.int64(x0), np.int64(x1), np.int64(y0), np.int64(y1)))
        x0, x1 = orng(P1, sg1, 0, m + 1); y0, y1 = orng(P2, sg2, 0, m + 1)
        Bm1 = int(g.rect(g.Sw, np.int64(x0), np.int64(x1), np.int64(y0), np.int64(y1)))
        cx = P1 + m if sg1 == 1 else P1 - 1 - m
        cy = P2 + m if sg2 == 1 else P2 - 1 - m
        c = int(g.Wg[cx + OFF, cy + OFF])
        A = Bm - m * m * D; B = (Bm1 - Bm - c) - 2 * m * D; C = c - D
        quad = (A + B * th + C * th * th) / D
        if quad != direct:
            bad_quad += 1
    # (ii) off-lattice admissible squares and (iii) face test of Lemma 5.6(a)
    n_adm = n_pos = n_face_bad = n_face_vertex_inadm = n_offlattice = 0
    best = None
    holes = g.holes
    for _ in range(n_off):
        den = rng.choice((7, 11, 13, 64, 97, 1000, 1024))
        s = Fraction(rng.randint(1, den * rng.choice((1, 2, 4, 16, 64, 130))), den)
        if s <= 0:
            continue
        kind = rng.random()
        if kind < 0.45 and holes:  # touch a hole (edge or corner contact)
            hx, hy = rng.choice(holes)
            px = Fraction(hx) + Fraction(rng.randint(0, den), den)
            py = Fraction(hy) + Fraction(rng.randint(0, den), den)
            if rng.random() < 0.5:
                px = Fraction(hx + rng.randint(0, 1))
            else:
                py = Fraction(hy + rng.randint(0, 1))
        elif kind < 0.9:  # touch the outer boundary
            t = Fraction(rng.randint(0, L * den), den)
            side = rng.randint(0, 3)
            px, py = [(Fraction(0), t), (Fraction(L), t), (t, Fraction(0)), (t, Fraction(L))][side]
        else:
            px = Fraction(rng.randint(-den * 2, (L + 2) * den), den)
            py = Fraction(rng.randint(-den * 2, (L + 2) * den), den)
        # place the square so that it contains (px, py)
        a = px - s * Fraction(rng.randint(0, den), den)
        b = py - s * Fraction(rng.randint(0, den), den)
        if not exact_adm(g, a, b, s, mode):
            continue
        n_adm += 1
        if a.denominator != 1 and (a + s).denominator != 1 and b.denominator != 1 and (b + s).denominator != 1:
            n_offlattice += 1
        phi = exact_integral(g, a, b, s) - s * s
        if phi > 0:
            n_pos += 1
        if best is None or phi > best[0]:
            best = (phi, (str(a), str(b), str(s)))
        # face of the arrangement containing (a, b)
        a0, a1 = face_coords(a, s)
        b0, b1 = face_coords(b, s)
        vals = {}
        for aa in {a0, a1}:
            for bb in {b0, b1}:
                if not exact_adm(g, aa, bb, s, mode):
                    n_face_vertex_inadm += 1
                vals[(aa, bb)] = exact_integral(g, aa, bb, s) - s * s
        # bilinear interpolation must reproduce phi exactly
        if a1 > a0:
            ta = (a - a0) / (a1 - a0)
        else:
            ta = Fraction(0)
        if b1 > b0:
            tb = (b - b0) / (b1 - b0)
        else:
            tb = Fraction(0)
        interp = ((1 - ta) * (1 - tb) * vals[(a0, b0)] + ta * (1 - tb) * vals[(a1, b0)]
                  + (1 - ta) * tb * vals[(a0, b1)] + ta * tb * vals[(a1, b1)])
        if interp != phi:
            n_face_bad += 1
    return dict(quad_samples=n_quad, quad_mismatch=bad_quad, off_samples=n_off, off_admissible=n_adm,
                off_admissible_no_lattice_vertex=n_offlattice, off_positive=n_pos,
                off_best=(float(best[0]) if best else None, str(best[0]) if best else None,
                          best[1] if best else None),
                face_bilinear_mismatch=n_face_bad, face_vertex_inadmissible=n_face_vertex_inadm)


def describe(header, M, W, log):
    L = M.shape[0]
    tot = int(W.sum())
    area = int(M.sum())
    log(f"  L = {L}, |V| = {area}, non-V cells inside the box: {[(int(i), int(j)) for i, j in zip(*np.nonzero(M == 0))]}")
    log(f"  min w_int = {int(W.min())}, w_int on non-V cells: {[int(W[i, j]) for i, j in zip(*np.nonzero(M == 0))]}")
    I = Fraction(tot, 2 ** 20)
    ex = I - area
    log(f"  sum w_int = {tot}; int w = {I} = {float(I):.12f}")
    log(f"  excess = int w - |V| = {ex} = {float(ex):.12f}; relative excess = {float(ex / area):.6e}")
    log(f"  header: sum_w_int = {header.get('sum_w_int')}, LB_fraction = {header.get('LB_fraction')}, area = {header.get('area')}")
    mx = int(W.max())
    log(f"  max w = {Fraction(mx, 2 ** 20)} = {mx / 2 ** 20:.6f}")
    return tot, area, I, ex


def main():
    out = []

    def log(*a):
        s = " ".join(str(x) for x in a)
        print(s, flush=True)
        out.append(s)

    base = sys.argv[1] if len(sys.argv) > 1 else "."
    outpath = sys.argv[2] if len(sys.argv) > 2 else None
    jobs = [
        ("cert_inside_L128_g16_h1.txt", "inside"),
        ("cert_cross_L128_g16_h1.txt", "cross"),
        ("cert_cross_L128_g16_h1.txt", "inside"),
        ("cert_inside_L96_g12_h1.txt", "inside"),
    ]
    T0 = time.time()
    for fname, mode in jobs:
        path = f"{base}/{fname}"
        log("=" * 100)
        log(f"{fname}  mode = {mode}")
        header, M, W = load_certificate(path)
        tot, area, I, ex = describe(header, M, W, log)
        g = Grid(M, W)
        L = g.L
        st, best, best_vertex, vlist = run_mode(g, mode, -L, 2 * L, L, log=log)
        log(f"  enumeration: P in [{-L},{2 * L}]^2, sigma in {{+-1}}^2, m in [0,{L}]: {st['families']} families, {st['time_s']} s")
        for k in ("adm_open", "adm_t0", "adm_t0_nondeg", "adm_t1", "adm_open_meets_box", "adm_t0_meets_box",
                  "adm_t1_meets_box", "vertex", "violations", "geom_cell_mismatch", "open_nonconstant",
                  "closure_fail", "m0_open_adm", "m0_c_le_D_minus_1"):
            log(f"  {k:28s} = {st[k]}")
        if mode == "cross":
            for k in ("cat_inside", "cat_hole", "cat_leave", "cat_leave_meets_openbox"):
                log(f"  {k:28s} = {st[k]}")
        log(f"  largest Phi over admissible squares of side >= 1 (endpoints and interior vertices): "
            f"{best[0]} = {float(best[0]):.6e} at {best[1]}")
        if best_vertex is not None:
            log(f"  largest Phi at an interior vertex (m >= 1): {best_vertex[0]} = {float(best_vertex[0]):.6e} at {best_vertex[1]}")
        if mode == "cross":
            log(f"  sides >= {L}: int w = {I} < {L * L} = L^2 : {I < L * L}")
        ok = (st["violations"] == 0 and st["geom_cell_mismatch"] == 0 and st["open_nonconstant"] == 0
              and st["closure_fail"] == 0)
        log(f"  RESULT: {'VALID' if ok else 'INVALID'} {mode} certificate (exact)")
        if fname.startswith("cert_inside_L128") or (fname.startswith("cert_cross") and mode == "cross"):
            rt = random_tests(g, mode, n_quad=3000, n_off=6000, seed=20261210 + (mode == 'cross'))
            log(f"  random exact tests: {rt}")
    log("=" * 100)
    log(f"total time {time.time() - T0:.1f} s")
    if outpath:
        with open(outpath, "w") as fh:
            fh.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
