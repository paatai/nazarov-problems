"""Exact random-square test of the finite reduction (Lemma 5.6 (a)) for both certificates.

For random squares Q with rational corners and non-integer side s = m + theta (common denominator q <= 1024):
  * admissibility of Q is decided exactly from the geometry of V_* (Fractions);
  * N(Q) = q^2 * (int_Q w_int - 2^20 s^2) is computed exactly from the cell overlaps (int64, bounded);
  * the lattice-vertex maximum M(s) = max over (P, sigma) with Q_theta(P, sigma, m) admissible of
    q^2 * Phi(Q_theta) * 2^20 is computed from the quadratic coefficients of all families;
  * the test is N(Q) <= M(s) (the reduction) and N(Q) <= 0 (no violation).
"""
import json
import random
import sys
from fractions import Fraction as Fr

import numpy as np

from a2v2_verify import parse, build_tables, corners, geom_adm, L, HOLES, PLO, PHI

D = 2 ** 20


def exact_adm(x0, x1, y0, y1, mode):
    outside = x0 <= 0 or x1 >= L or y0 <= 0 or y1 >= L
    in_box = x0 >= 0 and x1 <= L and y0 >= 0 and y1 <= L
    closed_hole = any(x0 <= i + 1 and x1 >= i and y0 <= j + 1 and y1 >= j for (i, j) in HOLES)
    open_hole = any(x0 < i + 1 and x1 > i and y0 < j + 1 and y1 > j for (i, j) in HOLES)
    crossing = outside or closed_hole
    if mode == "cross":
        return crossing
    return in_box and not open_hole and crossing


def overlap_numerators(a0, a1, q):
    """For the interval [a0/q, a1/q], the numerators (over q) of its overlap with the cells
    [i, i+1], i = 0..L-1 (zero outside)."""
    out = np.zeros(L, dtype=np.int64)
    for i in range(max(a0 // q, 0), min(-(-a1 // q), L)):
        lo, hi = max(a0, i * q), min(a1, (i + 1) * q)
        if hi > lo:
            out[i] = hi - lo
    return out


def main(mode, n_samples, seed):
    hdr, mask, wint, scale = parse(f"../code/cert_{'inside' if mode == 'inside' else 'cross'}_L128_g16_h1.txt")
    S, W4, ULO, NS, CLO = build_tables(wint, mask)
    P = np.arange(PLO, PHI + 1)
    P1, P2 = np.meshgrid(P, P, indexing="ij")
    nP = len(P)
    cache = {}

    def fam(m):
        if m in cache:
            return cache[m]
        res = []
        for s1 in (1, -1):
            for s2 in (1, -1):
                F4 = {}
                for th2 in (0, 1, 2):
                    X0, X1 = (2 * P1, 2 * P1 + 2 * m + th2) if s1 == 1 else (2 * P1 - 2 * m - th2, 2 * P1)
                    Y0, Y1 = (2 * P2, 2 * P2 + 2 * m + th2) if s2 == 1 else (2 * P2 - 2 * m - th2, 2 * P2)

                    def sl(Xd, Yd):
                        ux0, uy0 = int(Xd[0, 0]) - ULO, int(Yd[0, 0]) - ULO
                        return W4[ux0:ux0 + 2 * nP:2, uy0:uy0 + 2 * nP:2]
                    F4[th2] = sl(X1, Y1) - sl(X0, Y1) - sl(X1, Y0) + sl(X0, Y0)
                f0, f1, fh = F4[0] // 4, F4[2] // 4, F4[1]
                A = f0 - D * m * m
                B = (fh - 3 * f0 - f1) - 2 * D * m
                C = (2 * f1 + 2 * f0 - fh) - D
                X0, X1 = corners(P1, s1, m, 2)
                Y0, Y1 = corners(P2, s2, m, 2)
                cr, ins = geom_adm(X0, X1, Y0, Y1)
                res.append((A, B, C, cr if mode == "cross" else ins))
        cache[m] = res
        return res

    rng = random.Random(seed)
    stats = dict(samples=0, admissible=0, violations=0, reduction_failures=0, off_lattice=0)
    best = None          # max Phi(Q) over admissible samples (Fraction)
    best_rel = None      # max Phi(Q)/|Q|
    best_ge1 = None
    gap_min = None       # min of (M(s) - N(Q)) / (q^2 D) over admissible samples of side >= 1
    while stats["samples"] < n_samples:
        q = rng.choice([8, 37, 64, 101, 256, 997, 1024])
        r = rng.random()
        if r < 0.45:
            b = rng.randrange(1, 3 * q)                   # side in (0, 3)
        elif r < 0.8:
            b = rng.randrange(3 * q, 20 * q)
        else:
            b = rng.randrange(20 * q, 129 * q)
        if b % q == 0:
            continue
        kind = rng.randrange(6)
        (hi, hj) = rng.choice(HOLES)
        if kind == 0:      # edge contact with a hole (one of four sides), random offset along the edge
            side = rng.randrange(4)
            t = rng.randrange(-b + 1, q)                  # offset so that the overlap with the hole edge is open
            if side == 0:
                x0, y0 = hi * q + t, hj * q - b           # below the hole
            elif side == 1:
                x0, y0 = hi * q + t, (hj + 1) * q         # above
            elif side == 2:
                x0, y0 = hi * q - b, hj * q + t           # left
            else:
                x0, y0 = (hi + 1) * q, hj * q + t         # right
        elif kind == 1:    # corner contact with a hole corner
            cx, cy = rng.choice([(hi, hj), (hi + 1, hj), (hi, hj + 1), (hi + 1, hj + 1)])
            sx, sy = rng.choice([(0, 0), (-1, 0), (0, -1), (-1, -1)])
            x0, y0 = cx * q + sx * b, cy * q + sy * b
        elif kind == 2:    # contact with the outer boundary
            side = rng.randrange(4)
            t = rng.randrange(0, max(1, L * q - b))
            x0, y0 = [(0, t), (L * q - b, t), (t, 0), (t, L * q - b)][side]
            if mode == "cross":
                x0 += rng.randrange(-b, b + 1) if side < 2 else 0
                y0 += rng.randrange(-b, b + 1) if side >= 2 else 0
        elif kind == 3:    # through a hole (crossing) or near it
            x0 = hi * q + rng.randrange(-b, q)
            y0 = hj * q + rng.randrange(-b, q)
        else:              # arbitrary position
            x0 = rng.randrange(-b, L * q)
            y0 = rng.randrange(-b, L * q)
        x1, y1 = x0 + b, y0 + b
        stats["samples"] += 1
        if not exact_adm(Fr(x0, q), Fr(x1, q), Fr(y0, q), Fr(y1, q), mode):
            continue
        stats["admissible"] += 1
        if not ((x0 % q == 0 or x1 % q == 0) and (y0 % q == 0 or y1 % q == 0)):
            stats["off_lattice"] += 1                     # no vertex of Q in Z^2
        ox = overlap_numerators(x0, x1, q)
        oy = overlap_numerators(y0, y1, q)
        assert int(wint.max()) * q * q * L * L < 2 ** 62
        integ = int(ox @ wint @ oy)                       # q^2 * int_Q w_int
        N = integ - D * b * b                             # q^2 * D * Phi(Q)
        m, p = b // q, b % q
        Mx = None
        for (A, B, C, adm) in fam(m):
            if adm.any():
                val = q * q * A + p * q * B + p * p * C
                v = int(val[adm].max())
                Mx = v if Mx is None else max(Mx, v)
        if Mx is None or N > Mx:
            stats["reduction_failures"] += 1
        if N > 0:
            stats["violations"] += 1
        phi = Fr(N, q * q * D)
        rel = phi / Fr(b * b, q * q)
        if best is None or phi > best[0]:
            best = (phi, (x0, y0, b, q))
        if best_rel is None or rel > best_rel[0]:
            best_rel = (rel, (x0, y0, b, q))
        if b >= q:
            if best_ge1 is None or phi > best_ge1[0]:
                best_ge1 = (phi, (x0, y0, b, q))
            g = Fr(Mx - N, q * q * D)
            gap_min = g if gap_min is None else min(gap_min, g)
    out = dict(mode=mode, seed=seed, **stats,
               max_Phi=f"{float(best[0]):.4e}", argmax_corner_side_den=best[1],
               max_Phi_over_area=f"{float(best_rel[0]):.6e}", max_Phi_over_area_in_units_2m20=float(best_rel[0] * D),
               argmax_over_area_corner_side_den=best_rel[1],
               max_Phi_side_ge_1=f"{float(best_ge1[0]):.4e}" if best_ge1 else None,
               min_gap_to_lattice_max_side_ge_1=f"{float(gap_min):.4e}" if gap_min is not None else None)
    print(json.dumps(out))


if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]))
