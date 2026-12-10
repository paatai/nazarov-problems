"""Reproduce the family counts quoted in Section 5.5 of the paper on the enumeration ranges of the
two stored checkers, with the geometry of audit1_exact_verify.py (no code of those checkers is used).

  hostile crossing range : m = 0..127, P_k in [-m-1, 128] (sigma_k = +1), P_k in [0, 129+m] (sigma_k = -1)
  blind crossing range   : P in [-130, 258]^2, m = 0..128, families admissible for theta in (0,1)
"""
import sys
import time

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from audit1_exact_verify import Grid, geom_adm, load_certificate  # noqa: E402


def hostile_cross_counts(g):
    L = g.L
    P = np.arange(-L, 2 * L + 1, dtype=np.int64)
    P1, P2 = P[:, None], P[None, :]
    fam = n_open = n_t1 = n_t0 = n_t0_not_open = 0
    for sg1 in (1, -1):
        for sg2 in (1, -1):
            for m in range(0, L):
                r1 = ((P1 >= -m - 1) & (P1 <= L)) if sg1 == 1 else ((P1 >= 0) & (P1 <= L + m + 1))
                r2 = ((P2 >= -m - 1) & (P2 <= L)) if sg2 == 1 else ((P2 >= 0) & (P2 <= L + m + 1))
                rng = r1 & r2
                fam += int(rng.sum())
                ao = geom_adm(g, P1, P2, sg1, sg2, 6 * m + 3, "cross") & rng
                a1 = geom_adm(g, P1, P2, sg1, sg2, 6 * m + 6, "cross") & rng
                a0 = geom_adm(g, P1, P2, sg1, sg2, 6 * m, "cross") & rng
                n_open += int(ao.sum())
                n_t1 += int(a1.sum())
                if m >= 1:
                    n_t0 += int(a0.sum())
                    n_t0_not_open += int((a0 & ~ao).sum())
    return dict(families=fam, adm_open=n_open, adm_t1=n_t1, adm_t0_m_ge_1=n_t0, adm_t0_not_open=n_t0_not_open)


def blind_cross_categories(g, Plo=-130, Phi=258, mmax=128):
    L = g.L
    L6 = 6 * L
    P = np.arange(Plo, Phi + 1, dtype=np.int64)
    P1, P2 = P[:, None], P[None, :]
    out = dict(families=0, open_adm=0, inside=0, hole=0, leave=0, leave_meets_closed_box=0,
               leave_meets_open_box=0, open_adm_meets_closed_box=0, open_adm_meets_open_box=0)
    for sg1 in (1, -1):
        for sg2 in (1, -1):
            for m in range(0, mmax + 1):
                s6 = 6 * m + 3
                out["families"] += P1.size * P2.size
                ao = np.broadcast_to(geom_adm(g, P1, P2, sg1, sg2, s6, "cross"), (P1.size, P2.size))
                ins = np.broadcast_to(geom_adm(g, P1, P2, sg1, sg2, s6, "inside"), ao.shape)
                lo1 = 6 * P1 if sg1 == 1 else 6 * P1 - s6
                lo2 = 6 * P2 if sg2 == 1 else 6 * P2 - s6
                hi1, hi2 = lo1 + s6, lo2 + s6
                inbox = np.broadcast_to((lo1 >= 0) & (hi1 <= L6) & (lo2 >= 0) & (hi2 <= L6), ao.shape)
                mc = np.broadcast_to((lo1 <= L6) & (hi1 >= 0) & (lo2 <= L6) & (hi2 >= 0), ao.shape)
                mo = np.broadcast_to((lo1 < L6) & (hi1 > 0) & (lo2 < L6) & (hi2 > 0), ao.shape)
                out["open_adm"] += int(ao.sum())
                out["inside"] += int((ao & ins).sum())
                out["hole"] += int((ao & inbox & ~ins).sum())
                lv = ao & ~inbox
                out["leave"] += int(lv.sum())
                out["leave_meets_closed_box"] += int((lv & mc).sum())
                out["leave_meets_open_box"] += int((lv & mo).sum())
                out["open_adm_meets_closed_box"] += int((ao & mc).sum())
                out["open_adm_meets_open_box"] += int((ao & mo).sum())
    return out


def main():
    base = sys.argv[1] if len(sys.argv) > 1 else "."
    t0 = time.time()
    header, M, W = load_certificate(f"{base}/cert_cross_L128_g16_h1.txt")
    g = Grid(M, W)
    print("hostile crossing range:", hostile_cross_counts(g), flush=True)
    print("blind crossing range  :", blind_cross_categories(g), flush=True)
    print(f"time {time.time() - t0:.1f} s")


if __name__ == "__main__":
    main()


def blind_range_counts(g, mmax=128):
    """the blind checker's corner range (padding 130, block of m+2 cells inside the padded array):
    sigma_k = +1: P_k in [-129, 256-m];  sigma_k = -1: P_k in [m-128, 257]."""
    L = g.L
    L6 = 6 * L
    P = np.arange(-140, 270, dtype=np.int64)
    P1, P2 = P[:, None], P[None, :]
    out = dict(families=0, inside=0, hole=0, leave=0, vertexless=None)
    for sg1 in (1, -1):
        for sg2 in (1, -1):
            for m in range(0, mmax + 1):
                r1 = ((P1 >= -129) & (P1 <= 256 - m)) if sg1 == 1 else ((P1 >= m - 128) & (P1 <= 257))
                r2 = ((P2 >= -129) & (P2 <= 256 - m)) if sg2 == 1 else ((P2 >= m - 128) & (P2 <= 257))
                rng = r1 & r2
                s6 = 6 * m + 3
                ao = geom_adm(g, P1, P2, sg1, sg2, s6, "cross") & rng
                ins = geom_adm(g, P1, P2, sg1, sg2, s6, "inside") & rng
                lo1 = 6 * P1 if sg1 == 1 else 6 * P1 - s6
                lo2 = 6 * P2 if sg2 == 1 else 6 * P2 - s6
                inbox = (lo1 >= 0) & (lo1 + s6 <= L6) & (lo2 >= 0) & (lo2 + s6 <= L6)
                out["families"] += int(ao.sum())
                out["inside"] += int((ao & ins).sum())
                out["hole"] += int((ao & inbox & ~ins).sum())
                out["leave"] += int((ao & ~inbox).sum())
    return out


if __name__ == "__main__":
    header, M, W = load_certificate(f"{sys.argv[1] if len(sys.argv) > 1 else '.'}/cert_cross_L128_g16_h1.txt")
    print("blind checker's own range:", blind_range_counts(Grid(M, W)))


def category_maxima(g, D=2 ** 20):
    """crossing certificate: largest Phi over open-admissible families of each category (theta = 1/2),
    over squares of side >= 1 (theta -> 0 endpoint only for m >= 1), endpoints and interior vertices."""
    from fractions import Fraction
    from audit1_exact_verify import orng, OFF
    L = g.L
    L6 = 6 * L
    P = np.arange(-L, 2 * L + 1, dtype=np.int64)
    P1, P2 = P[:, None], P[None, :]
    best = {"inside": None, "hole": None, "leave": None}
    for sg1 in (1, -1):
        for sg2 in (1, -1):
            for m in range(0, L + 1):
                x0, x1 = orng(P1, sg1, 0, m); y0, y1 = orng(P2, sg2, 0, m)
                Bm = g.rect(g.Sw, x0, x1, y0, y1)
                x0, x1 = orng(P1, sg1, 0, m + 1); y0, y1 = orng(P2, sg2, 0, m + 1)
                Bm1 = g.rect(g.Sw, x0, x1, y0, y1)
                cx = (P1 + m) if sg1 == 1 else (P1 - 1 - m)
                cy = (P2 + m) if sg2 == 1 else (P2 - 1 - m)
                c = g.Wg[cx + OFF, cy + OFF]
                A = Bm - m * m * D; B = (Bm1 - Bm - c) - 2 * m * D; C = c - D
                s6 = 6 * m + 3
                ao = np.broadcast_to(geom_adm(g, P1, P2, sg1, sg2, s6, "cross"), A.shape)
                ins = np.broadcast_to(geom_adm(g, P1, P2, sg1, sg2, s6, "inside"), A.shape)
                lo1 = 6 * P1 if sg1 == 1 else 6 * P1 - s6
                lo2 = 6 * P2 if sg2 == 1 else 6 * P2 - s6
                inbox = np.broadcast_to((lo1 >= 0) & (lo1 + s6 <= L6) & (lo2 >= 0) & (lo2 + s6 <= L6), A.shape)
                cats = {"inside": ao & ins, "hole": ao & inbox & ~ins, "leave": ao & ~inbox}
                for name, msk in cats.items():
                    if not msk.any():
                        continue
                    vals = []
                    E1 = np.where(msk, A + B + C, np.iinfo(np.int64).min)
                    vals.append(Fraction(int(E1.max()), D))
                    if m >= 1:
                        E0 = np.where(msk, A, np.iinfo(np.int64).min)
                        vals.append(Fraction(int(E0.max()), D))
                    vert = msk & (C < 0) & (B > 0) & (B < -2 * C)
                    for (ii, jj) in np.argwhere(vert):
                        a_, b_, c_ = int(A[ii, jj]), int(B[ii, jj]), int(C[ii, jj])
                        vals.append(Fraction(4 * (-c_) * a_ + b_ * b_, 4 * (-c_) * D))
                    v = max(vals)
                    if best[name] is None or v > best[name]:
                        best[name] = v
    return {k: (str(v), float(v)) for k, v in best.items()}


if __name__ == "__main__":
    header, M, W = load_certificate(f"{sys.argv[1] if len(sys.argv) > 1 else '.'}/cert_cross_L128_g16_h1.txt")
    print("category maxima (side >= 1):", category_maxima(Grid(M, W)))
