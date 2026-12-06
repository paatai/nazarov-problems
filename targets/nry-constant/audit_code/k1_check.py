"""Hostile audit, K1: independent exact verification of the explicit examples.

Everything is exact rational arithmetic (gmpy2.mpq).  Square roots are enclosed by rational intervals obtained from
integer square roots (math.isqrt), so no floating point and no ball library is involved.

For each example we are given Q (claimed = Omega_0) and an apex p with x_p > 0.  We
  * build Omega = convex hull(Q u {p}) with our own monotone-chain hull (exact),
  * check: Omega has no vertical edge; min x = -1 attained at a single point; max x = omega > 0;
           the chord length l(t) (concave, piecewise linear) attains its maximum at t = 0 (checked at all breakpoints);
           the set of slopes k such that Omega lies between the lines through the endpoints of E_0 with slope k is
           non-empty (parallel support lines);  Omega n {x <= 0} == Q (own clipping);
  * compute A, c_a exactly and certify c_p - c_a - target > 0 via sum_i L_i (x_i - c_a - target) > 0 with
    rational bounds on each edge length L_i.
"""
import math
import mpmath as mp
from gmpy2 import mpq

Q_ = mpq
mp.mp.dps = 45


def mpf_of(q):
    return mp.mpf(int(q.numerator)) / int(q.denominator)


def show(lo, hi):
    return "[%s, %s]" % (mp.nstr(mpf_of(lo), 36), mp.nstr(mpf_of(hi), 36))


def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def hull(points):
    pts = sorted(set(points))
    lower, upper = [], []
    for p in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    for p in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]  # ccw, strictly convex (collinear points removed)


def clip_left(V, x0):
    """Sutherland-Hodgman clip of ccw polygon V to the half plane x <= x0 (exact)."""
    out = []
    n = len(V)
    for i in range(n):
        P, R = V[i], V[(i + 1) % n]
        pin, rin = P[0] <= x0, R[0] <= x0
        if pin:
            out.append(P)
        if pin != rin:
            lam = (x0 - P[0]) / (R[0] - P[0])
            out.append((x0, P[1] + lam * (R[1] - P[1])))
    # remove duplicates / collinear points
    return hull(out)


def chord(V, x):
    ys = []
    n = len(V)
    for i in range(n):
        P, R = V[i], V[(i + 1) % n]
        if P[0] == R[0] == x:
            ys += [P[1], R[1]]
        elif P[0] != R[0] and min(P[0], R[0]) <= x <= max(P[0], R[0]):
            ys.append(P[1] + (x - P[0]) * (R[1] - P[1]) / (R[0] - P[0]))
    return (min(ys), max(ys)) if ys else None


def sqrt_bounds(q, bits=220):
    """Rational lo <= sqrt(q) <= hi for rational q >= 0, hi - lo <= 2^-bits / den."""
    a, b = int(q.numerator), int(q.denominator)
    N = a * b * 4 ** bits
    r = math.isqrt(N)
    lo = mpq(r, 2 ** bits * b)
    hi = mpq(r + (0 if r * r == N else 1), 2 ** bits * b)
    assert lo * lo <= q <= hi * hi
    return lo, hi


def area_centroid(V):
    n = len(V)
    A2 = mpq(0)
    Mx = mpq(0)
    for i in range(n):
        (x0, y0), (x1, y1) = V[i], V[(i + 1) % n]
        cr = x0 * y1 - x1 * y0
        A2 += cr
        Mx += (x0 + x1) * cr
    return A2 / 2, Mx / (3 * A2)


def cp_minus_ca_bounds(V, bits=220):
    """Rational enclosure [lo, hi] of c_p - c_a (polygon V, boundary = all edges)."""
    A, ca = area_centroid(V)
    n = len(V)
    num_lo = num_hi = den_lo = den_hi = mpq(0)
    for i in range(n):
        (x0, y0), (x1, y1) = V[i], V[(i + 1) % n]
        lo, hi = sqrt_bounds((x1 - x0) ** 2 + (y1 - y0) ** 2, bits)
        xm = (x0 + x1) / 2
        den_lo += lo
        den_hi += hi
        if xm >= 0:
            num_lo += lo * xm
            num_hi += hi * xm
        else:
            num_lo += hi * xm
            num_hi += lo * xm
    cands = [a / b for a in (num_lo, num_hi) for b in (den_lo, den_hi)]
    return min(cands) - ca, max(cands) - ca, A, ca


def certify_gt(V, target, bits=220):
    """Exact certificate of c_p - c_a > target: sum_i L_i (x_i - c_a - target) > 0."""
    A, ca = area_centroid(V)
    n = len(V)
    S = mpq(0)
    for i in range(n):
        (x0, y0), (x1, y1) = V[i], V[(i + 1) % n]
        lo, hi = sqrt_bounds((x1 - x0) ** 2 + (y1 - y0) ** 2, bits)
        coef = (x0 + x1) / 2 - ca - target
        S += (lo if coef >= 0 else hi) * coef
    return S > 0, S


def check_admissible(name, Q, apex, verbose=True):
    Q = [tuple(map(mpq, v)) for v in Q]
    apex = tuple(map(mpq, apex))
    HQ = hull(Q)
    assert sorted(HQ) == sorted(set(Q)), "%s: Q is not strictly convex (some listed vertex not extreme)" % name
    Om = hull(Q + [apex])
    n = len(Om)
    xs = [v[0] for v in Om]
    vert = [i for i in range(n) if Om[i][0] == Om[(i + 1) % n][0]]
    xmin, xmax = min(xs), max(xs)
    nleft = sum(1 for v in Om if v[0] == xmin)
    E0 = chord(Om, mpq(0))
    ell = E0[1] - E0[0]
    # chord length at every breakpoint (chord length is concave piecewise linear in t)
    lens = {x: chord(Om, x)[1] - chord(Om, x)[0] for x in sorted(set(xs) | {mpq(0)})}
    maxlen = max(lens.values())
    # feasible slopes k of two parallel lines through the endpoints of E0 enclosing Omega
    klo, khi = None, None
    for (x, y) in Om:
        if x == 0:
            continue
        # y <= E0[1] + k x  and  y >= E0[0] + k x
        b1 = (y - E0[1]) / x  # x<0: k <= b1 ; x>0: k >= b1
        b2 = (y - E0[0]) / x  # x<0: k >= b2 ; x>0: k <= b2
        if x < 0:
            khi = b1 if khi is None else min(khi, b1)
            klo = b2 if klo is None else max(klo, b2)
        else:
            klo = b1 if klo is None else max(klo, b1)
            khi = b2 if khi is None else min(khi, b2)
    clipped = clip_left(Om, mpq(0))
    res = dict(
        omega_vertices=len(Om), no_vertical_side=(len(vert) == 0), xmin=xmin, xmax=xmax, single_left_point=(nleft == 1),
        E0=E0, ell=ell, max_chord_at_0=(maxlen == ell and all(v <= ell for v in lens.values())),
        unique_max=(sum(1 for v in lens.values() if v == ell) == 1), slope_range=(klo, khi),
        parallel_support=(klo is not None and klo <= khi), Omega0_equals_Q=(sorted(clipped) == sorted(HQ)))
    ok = (res['no_vertical_side'] and xmin == -1 and xmax > 0 and res['single_left_point'] and res['max_chord_at_0']
          and res['parallel_support'] and res['Omega0_equals_Q'])
    if verbose:
        print("=" * 100)
        print(name)
        print("  Omega vertices:", [(str(x), str(y)) for x, y in Om])
        for k, v in res.items():
            if k == 'slope_range':
                print("   ", k, "= [%s, %s]" % (v[0], v[1]))
            elif k == 'E0':
                print("    E0 = {0} x [%s, %s]" % (v[0], v[1]))
            else:
                print("   ", k, "=", v)
        print("  ADMISSIBLE (paper's setting):", ok)
    return ok, HQ


if __name__ == "__main__":
    # ---------------- Example 1 (the K1 claim) ----------------
    Q1 = [(-1, 10), (Q_(-99, 100), 0), (Q_(-1, 5), 0), (0, 20), (0, 120), (Q_(-99, 100), 21)]
    ok, HQ1 = check_admissible("Example 1: Q_1 with apex (1,170)", Q1, (1, 170))
    assert ok
    A, ca = area_centroid(HQ1)
    print("  A =", A, " c_a =", ca, "(claimed 679/10 and -79301/203700):", A == Q_(679, 10) and ca == Q_(-79301, 203700))
    lo, hi, _, _ = cp_minus_ca_bounds(HQ1)
    print("  c_p - c_a in", show(lo, hi), " width %.1e" % float(hi - lo))
    claimed = mp.mpf('0.08874714844903868091496727')
    print("  claimed 0.08874714844903868091496727 agrees to 26 digits:", abs(mpf_of(lo) - claimed) < mp.mpf('1e-26'))
    good, S = certify_gt(HQ1, Q_(1, 12))
    print("  exact certificate c_p - c_a > 1/12:", good, " (sum L_i (x_i - c_a - 1/12) >= %.6e)" % float(S))
    good2, S2 = certify_gt(HQ1, Q_(1, 12) + Q_(54, 10000))
    print("  exact certificate c_p - c_a > 1/12 + 0.0054:", good2)
    # the constructor's 'hand check' bound
    cpl = Q_(-289490439009, 963183833396)
    print("  hand-check claim c_p >= -289490439009/963183833396 consistent with enclosure:", cpl - ca <= lo)

    # ---------------- Example 1' ----------------
    Q1b = [(-1, 10), (Q_(-99, 100), 0), (Q_(-1, 5), Q_(1, 10)), (0, 20), (0, 120), (Q_(-99, 100), 21)]
    ok, HQ1b = check_admissible("Example 1': unique longest chord", Q1b, (1, 170))
    assert ok
    lo, hi, A, ca = cp_minus_ca_bounds(HQ1b)
    print("  c_p - c_a in %s; > 1/12 certified: %s" % (show(lo, hi), certify_gt(HQ1b, Q_(1, 12))[0]))

    # ---------------- Example 2 ----------------
    s, t, ell, dl = Q_(21, 20), Q_(11, 50), Q_(1000), Q_(1, 1000)
    a = 1 - s * (1 - t)
    Q2 = [(-1, a * ell / 2), (-1 + dl, 0), (-t, 0), (0, s * ell * t), (0, s * ell * t + ell), (-1 + dl, a * ell + s * ell * dl)]
    apex2 = (1, s * ell * t + ell / 2 + s * ell)
    ok, HQ2 = check_admissible("Example 2", Q2, apex2)
    assert ok
    lo, hi, A, ca = cp_minus_ca_bounds(HQ2)
    print("  c_p - c_a in", show(lo, hi))
    # compare with (2 - sqrt 3)/3 exactly: c_p - c_a > (2-sqrt3)/3  <=  lo > (2 - sqrt3_lo)/3
    r3lo, r3hi = sqrt_bounds(mpq(3))
    print("  c_p - c_a > (2-sqrt3)/3 certified:", lo > (2 - r3lo) / 3)

    # ---------------- Example 3 (vertical left side: in the closed class, not the paper's polygon class) ----------
    Q3 = [(-1, 0), (Q_(-2, 9), 0), (0, Q_(700, 3)), (0, Q_(3700, 3)), (-1, Q_(550, 3))]
    lo, hi, A, ca = cp_minus_ca_bounds([tuple(map(mpq, v)) for v in Q3])
    print("=" * 100)
    print("Example 3 (vertical left side) c_p - c_a in", show(lo, hi))
