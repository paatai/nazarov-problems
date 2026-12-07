"""Sanity checks for the blind reconstruction of C1, C4, C5 (evidence only, not proofs).

Single-threaded; runs in a few seconds:  python3 check_blind.py
"""
import random

import mpmath as mp
import sympy as sp

mp.mp.dps = 50


def c5():
    """m = 1, V = 1 + |x| on R, delta = 1/2, b = -2."""
    s, t, x = sp.symbols("s t x", positive=True)
    Z = 2 * sp.integrate(sp.exp(-s * (1 + x)), (x, 0, sp.oo))          # Z(s) = 2 e^{-s}/s
    w = sp.simplify(s * Z)
    pi_density = sp.simplify(w / sp.integrate(w, (s, 0, sp.oo)))          # e^{-s}
    G_s = 1 - sp.Rational(1, 2) * sp.exp(-2 * s)                           # nu_s((-2, oo))
    G = sp.integrate(G_s * pi_density, (s, 0, sp.oo))                      # 5/6
    G_direct = 1 - sp.Rational(1, 2) * sp.integrate((1 + x) ** -2, (x, 2, sp.oo))
    phi = sp.nsimplify((sp.Rational(1, 2) * G ** -1 + sp.Rational(1, 2)) ** -1)
    # t = e^{-s} turns the s-integral into int_0^1 sqrt(1 - t^2/2) dt
    lhs_exact = sp.simplify(sp.integrate(sp.sqrt(1 - t ** 2 / 2), (t, 0, 1)))
    lhs_num = mp.quad(lambda u: mp.sqrt(1 - mp.e ** (-2 * u) / 2) * mp.e ** (-u), [0, mp.inf])
    target = mp.sqrt(2) * (mp.pi + 2) / 8
    print("C5: pi(ds) =", pi_density, "ds;  G(b) =", G, "(direct:", G_direct, ")")
    print("C5: phi_kappa(G(b)) =", phi)
    print("C5: lhs exact (sympy) =", lhs_exact, "; equals sqrt2(pi+2)/8:",
          sp.simplify(lhs_exact - sp.sqrt(2) * (sp.pi + 2) / 8) == 0)
    print("C5: lhs numeric =", mp.nstr(lhs_num, 30), "; |lhs - sqrt2(pi+2)/8| =",
          mp.nstr(abs(lhs_num - target), 5))
    print("C5: 10/11 - lhs =", mp.nstr(mp.mpf(10) / 11 - target, 20))


def c4():
    s, a, m, d, xi = sp.symbols("s a m delta xi", positive=True)
    pi_density = s ** (m - 1) * sp.exp(-s) / sp.gamma(m)
    out = sp.simplify(sp.integrate(sp.exp(-s * a / m) * pi_density, (s, 0, sp.oo), conds="none"))
    target = (1 + a / m) ** (-m)
    print("C4: int nu_s(A_delta)^delta dpi =", out, "; equals (1+a/m)^(-m):",
          sp.simplify(out - target) == 0)
    phi = (d * ((1 + a / (d * m)) ** (-m)) ** (-1 / m) + 1 - d) ** (-m)
    for mv, av, dv in [(1, 0.7, 0.3), (2.5, 3.0, 0.8), (0.4, 0.2, 0.5)]:
        sub = {m: mv, a: av, d: dv}
        lap = mp.quad(lambda u: u ** mv * mp.e ** (-u * (1 + av / mv)), [0, mp.inf]) / mp.gamma(mv + 1)
        Z = mp.quad(lambda z: mp.e ** (-(1 + z / mv)) ** 1, [0, mp.inf])  # Z(1) = m e^{-1}
        print(f"C4: m={mv}, a={av}, delta={dv}: phi(nu(A_delta)) = {float(phi.subs(sub)):.15f}, "
              f"nu(A) = {float(target.subs(sub)):.15f}, Laplace check {float(lap - (1 + av / mv) ** (-(mv + 1))):.1e}, "
              f"Z(1) - m/e = {float(Z - mv / mp.e):.1e}")


def mes_union_on_segment(intervals, lo, hi):
    """Lebesgue measure of (union of closed intervals) intersected with [lo, hi]."""
    return sum(max(0.0, min(hi, r) - max(lo, l)) for l, r in intervals)


def core_1d(intervals, K, x, delta, grid):
    """x in A_delta (A = union of intervals inside K = [K0, K1]) via endpoint segments [x, y]."""
    if not any(l <= x <= r for l, r in intervals):
        return False
    for y in grid:
        lo, hi = min(x, y), max(x, y)
        if hi - lo > 0 and mes_union_on_segment(intervals, lo, hi) < (1 - delta) * (hi - lo) - 1e-12:
            return False
    return True


def c1(trials=400, seed=1):
    """Triangle T = conv{(0,0),(2,0),(1,1)}, P(x,y) = x, K = [0,2], A a union of two intervals.
    Brute-force core of the lift: random segments through p inside T (p as an endpoint or as an
    interior point; at the apex only endpoint segments exist) plus the segments [p,(y,0)], with the
    length of (lift of A) along each 2D segment computed by a midpoint Riemann sum in R^2.
    Compared with the 1D core of A computed in K at P(p).  Points within 0.01 of the 1D core
    boundary are reported separately (Riemann-sum resolution)."""
    rng = random.Random(seed)
    A = [(0.0, 1.1), (1.3, 2.0)]
    delta = 0.6
    K = (0.0, 2.0)
    grid = [K[0] + (K[1] - K[0]) * i / 400 for i in range(401)] + [l for l, _ in A] + [r for _, r in A]
    n = 2000

    def in_T(p):
        x, y = p
        return y >= -1e-12 and y <= x + 1e-12 and y <= 2 - x + 1e-12

    def in_lift(p):
        return in_T(p) and any(l <= p[0] <= r for l, r in A)

    def rand_T():
        while True:
            p = (2 * rng.random(), rng.random())
            if in_T(p):
                return p

    def frac(p, q):
        return sum(in_lift((p[0] + (q[0] - p[0]) * (k + 0.5) / n, p[1] + (q[1] - p[1]) * (k + 0.5) / n))
                   for k in range(n)) / n

    def extent(p, v):
        """largest t >= 0 with p + t v in T (bisection on [0, 3])."""
        lo, hi = 0.0, 3.0
        for _ in range(50):
            mid = (lo + hi) / 2
            if in_T((p[0] + mid * v[0], p[1] + mid * v[1])):
                lo = mid
            else:
                hi = mid
        return lo

    # exact 1D core: B = (1.1, 1.3), B^delta = (1.1 - 0.2(1-delta)/delta, 1.3 + 0.2(1-delta)/delta)
    r = 0.2 * (1 - delta) / delta
    edges = [1.1 - r, 1.3 + r]
    counts = {"brute_in_lift_out": [], "brute_out_lift_in": []}
    agree = 0
    for i in range(trials):
        p = (1.0, 1.0) if i % 10 == 0 else rand_T()
        lifted = core_1d(A, K, p[0], delta, grid)
        brute = in_lift(p)
        segs = [(p, (y, 0.0)) for y in grid[::8] + [l for l, _ in A] + [r_ for _, r_ in A]]
        for _ in range(40):
            v = rand_T()
            v = (v[0] - p[0], v[1] - p[1])
            tp, tm = extent(p, v), extent(p, (-v[0], -v[1]))
            a, b = rng.random() * tp, rng.random() * tm
            segs.append(((p[0] + a * v[0], p[1] + a * v[1]), (p[0] - b * v[0], p[1] - b * v[1])))
        for q1, q2 in segs:
            if not brute:
                break
            if (q1[0] - q2[0]) ** 2 + (q1[1] - q2[1]) ** 2 < 1e-18:
                continue
            if frac(q1, q2) < 1 - delta - 1e-9:
                brute = False
        dist = min(abs(p[0] - e) for e in edges)
        if brute == lifted:
            agree += 1
        elif brute:
            counts["brute_in_lift_out"].append(round(dist, 5))
        else:
            counts["brute_out_lift_in"].append(round(dist, 5))
    print(f"C1: {trials} points of the triangle (every 10th is the apex); exact 1D core of A = "
          f"[0,{edges[0]:.5f}] U [{edges[1]:.5f},2]")
    print(f"C1:   agree = {agree}; brute-in/lifted-out at distances {sorted(counts['brute_in_lift_out'])}; "
          f"brute-out/lifted-in at distances {sorted(counts['brute_out_lift_in'])}")


if __name__ == "__main__":
    c5()
    c4()
    c1()
