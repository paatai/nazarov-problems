"""Numerical evidence for constructor_B.md (Problem 2 of the paper, `prob:dioph`).

For a Riesz skeleton Lambda = {sum_j m_j k_j : |m_j| <= A} truncated at level J, and a period c > 0, we compute the
points lambda/c mod 1 (lambda in Lambda_{<=J}) and
  * the largest gap g_J(c) of this finite subset of the circle; Lambda_{<=J} + [-W, W] + cZ = R iff g_J(c) <= 2W/c;
  * the star discrepancy of the (2A+1)^J points (equidistribution, Theorem 1(3)).
Fractional parts frac(k_j/c) are computed in high precision (exact rationals or mpmath) before the float64 sumset,
so the sumset points are accurate to about 1e-13.

Skeletons (W = 1, A = 1):
  R  : k_j = (11/2)^j                       (Theorem 1; positive answer)
  P  : k_j = theta^j, theta = (5+sqrt29)/2  (Proposition 4; Pisot, periodization gap at c = theta)
  I6 : k_j = 6^j                            (integer ratio; lattice, gap at c = 6)
  RND: k_1 = 21, k_{j+1} = rho_j k_j, rho_j iid uniform on [6, 7] (Theorem 3), fixed seed.
Evidence only.
"""
import sys
from fractions import Fraction

import mpmath as mp
import numpy as np

mp.mp.dps = 60
W = 1


def frac_parts(ks, c):
    """frac(k_j / c) as floats, computed with mpmath at 60 digits (ks, c are mpf/Fraction/float)."""
    out = []
    for k in ks:
        if isinstance(k, Fraction) and isinstance(c, Fraction):
            q = k / c
            out.append(float(q - (q.numerator // q.denominator)))
        else:
            q = mp.mpf(k.numerator) / k.denominator if isinstance(k, Fraction) else mp.mpf(k)
            cc = mp.mpf(c.numerator) / c.denominator if isinstance(c, Fraction) else mp.mpf(c)
            x = q / cc
            out.append(float(x - mp.floor(x)))
    return out


def sumset_mod1(fr, A=1, start=0):
    pts = np.zeros(1)
    for f in fr[start:]:
        pts = np.concatenate([(pts + m * f) % 1.0 for m in range(-A, A + 1)])
    return pts


def max_gap(pts):
    s = np.sort(pts)
    gaps = np.diff(s)
    wrap = 1.0 - s[-1] + s[0]
    return max(gaps.max() if gaps.size else 0.0, wrap)


def star_disc(pts):
    s = np.sort(pts)
    n = s.size
    i = np.arange(1, n + 1)
    return max((i / n - s).max(), (s - (i - 1) / n).max())


def skeleton(name, J):
    if name == "R":
        return [Fraction(11, 2) ** j for j in range(1, J + 1)]
    if name == "P":
        th = (5 + mp.sqrt(29)) / 2
        return [th ** j for j in range(1, J + 1)]
    if name == "I6":
        return [Fraction(6) ** j for j in range(1, J + 1)]
    if name == "RND":
        rng = np.random.default_rng(20261209)
        ks = [mp.mpf(21)]
        for _ in range(J - 1):
            ks.append(ks[-1] * mp.mpf(float(rng.uniform(6.0, 7.0))))
        return ks
    raise ValueError(name)


def check_S1_S2(ks, A=1):
    ok = True
    r = 0
    worst = 0.0
    for J, k in enumerate(ks, start=1):
        kk = mp.mpf(k.numerator) / k.denominator if isinstance(k, Fraction) else mp.mpf(k)
        ratio = 4 * (r + W) / kk
        worst = max(worst, float(ratio))
        ok = ok and ratio < 1
        r = r + A * kk
    c2 = [float(mp.mpf(3) ** (J - 1) / (mp.mpf(k.numerator) / k.denominator if isinstance(k, Fraction) else mp.mpf(k)))
          for J, k in enumerate(ks, start=1)]
    return ok, worst, c2


def coverage_table(name, Jmax, cs):
    ks = skeleton(name, Jmax)
    rows = []
    for c in cs:
        fr = frac_parts(ks, c)
        need = None
        pts = np.zeros(1)
        for J in range(1, Jmax + 1):
            pts = np.concatenate([(pts + m * fr[J - 1]) % 1.0 for m in (-1, 0, 1)])
            g = max_gap(pts)
            if g <= 2 * W / float(c):
                need = J
                break
        rows.append((float(c), need, g))
    return rows


def main():
    out = []
    p = out.append
    p("# dioph_numerics.py output (evidence only)")
    for name in ("R", "P", "I6", "RND"):
        ks = skeleton(name, 14)
        ok, worst, c2 = check_S1_S2(ks)
        p(f"[{name}] (S1) holds for J<=14: {ok}; max_J 4(r_J+W)/k_J = {worst:.4f}; C_J/k_J at J=1,7,14: "
          f"{c2[0]:.3e}, {c2[6]:.3e}, {c2[13]:.3e}")

    # 1. coverage over a log grid of periods c in (2W, 1e5], plus special periods
    Jmax = 14
    grid = [Fraction(x).limit_denominator(10**9) for x in np.geomspace(2.05, 1.0e5, 160)]
    special_R = [Fraction(11, 2), Fraction(11), Fraction(11, 4), Fraction(22), Fraction(121, 4), Fraction(3), Fraction(4),
                 Fraction(6), Fraction(8), Fraction(1331, 8), Fraction(176)]
    for name, extra in (("R", special_R), ("RND", []), ("P", []), ("I6", [Fraction(6), Fraction(36)])):
        cs = grid + extra
        if name == "P":
            th = (5 + mp.sqrt(29)) / 2
            cs = grid + [th, th ** 2 / 5]
        rows = coverage_table(name, Jmax, cs)
        fails = [r for r in rows if r[1] is None]
        p(f"\n[{name}] coverage of Lambda_<=J + [-W,W] + cZ = R for J <= {Jmax}: {len(rows) - len(fails)} of {len(rows)} "
          f"periods c covered")
        worst = max((r for r in rows if r[1] is not None), key=lambda r: r[1] - np.log(r[0]) / np.log(3), default=None)
        if worst:
            p(f"  largest excess of needed level over log_3(c): c = {worst[0]:.4f}, J_needed = {worst[1]}, "
              f"log_3 c = {np.log(worst[0]) / np.log(3):.2f}")
        for r in fails[:8]:
            p(f"  NOT covered by level {Jmax}: c = {r[0]:.6f}, max gap = {r[2]:.6f} > 2W/c = {2 * W / r[0]:.6f}")
        if name == "R":
            for r in rows[len(grid):]:
                p(f"  special c = {r[0]:.6f}: covered at level J = {r[1]} (max gap {r[2]:.3e}, 2W/c = {2 * W / r[0]:.3e})")

    # 2. Pisot example: max ||lambda/c|| for c = theta and the gap around 1/2
    th = (5 + mp.sqrt(29)) / 2
    ks = skeleton("P", 14)
    fr = frac_parts(ks, th)
    pts = sumset_mod1(fr)
    dist = np.minimum(pts, 1 - pts)
    p(f"\n[P] c = theta: max ||lambda/c|| over Lambda_<=14 = {dist.max():.6f} (bound 0.2386); W/c = {1 / float(th):.6f}; "
      f"so Lambda+[-W,W] mod c misses an arc of length >= {1 - 2 * (dist.max() + 1 / float(th)):.6f} (fraction of c)")

    # 3. tails Lambda_[N, J]
    for name in ("R", "RND"):
        ks = skeleton(name, 15)
        for N in (4, 7):
            for c in (Fraction(3), Fraction(11), Fraction(1000)):
                fr = frac_parts(ks, c)
                pts = sumset_mod1(fr, start=N - 1)
                g = max_gap(pts)
                p(f"[{name}] tail Lambda_[{N},15], c = {float(c)}: max gap of lambda/c mod 1 = {g:.3e}; "
                  f"#points = {pts.size}; 3^(15-N+1) = {3 ** (15 - N + 1)}")

    # 4. equidistribution (star discrepancy) as J grows
    p("\nstar discrepancy of Lambda_<=J / c mod 1 (equidistribution, Theorem 1(3)):")
    for name, cs in (("R", [Fraction(11, 2), Fraction(11), Fraction(3), Fraction(1000)]), ("RND", [Fraction(3), Fraction(1000)]),
                     ("P", [None]), ("I6", [Fraction(6)])):
        Jmax2 = 14
        ks = skeleton(name, Jmax2)
        for c in cs:
            if name == "P":
                c = th
            fr = frac_parts(ks, c)
            pts = np.zeros(1)
            ds = []
            for J in range(1, Jmax2 + 1):
                pts = np.concatenate([(pts + m * fr[J - 1]) % 1.0 for m in (-1, 0, 1)])
                if J in (4, 6, 8, 10, 12, 14):
                    ds.append((J, star_disc(pts)))
            cf = float(c) if not isinstance(c, mp.mpf) else float(c)
            p(f"  [{name}] c = {cf:.4f}: " + ", ".join(f"J={J}: {d:.4f}" for J, d in ds))

    print("\n".join(out))


if __name__ == "__main__":
    sys.exit(main())
