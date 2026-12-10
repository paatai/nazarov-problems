#!/usr/bin/env python3
"""Exact test of R1 (same-arc crossing lemma) on random convex polygons with rational vertices.

Directions: u(m) = ((1-m^2)/(1+m^2), 2m/(1+m^2)), m rational, angle 2*arctan(m) in (-pi, pi); arcs U are
m-intervals (m_lo, m_hi).  For a convex polygon P with rational vertices and 0 in its interior,
    h_P(u) = max_i <v_i,u>,      rho_P(u) = min_{e: <n_e,u> > 0} c_e / <n_e,u>
are rational at rational u.  Zeros of h-1 (rho-1) lie among the roots of the quadratics
    <v,u(m)> = 1   <=>  (-v_x-1) m^2 + 2 v_y m + (v_x-1) = 0            (every vertex v)
    <n,u(m)> = c   <=>  (-n_x-c) m^2 + 2 n_y m + (n_x-c) = 0            (every edge (n,c))
and the active vertex (edge) changes only at edge-normal (vertex) directions.  All these breakpoints are
located with 60-digit arithmetic; one rational sample is taken strictly inside each gap between consecutive
breakpoints, and the signs there are evaluated EXACTLY with Fractions.  As h-1 and rho-1 are continuous
with no zero strictly inside a gap, this gives the exact sign pattern, hence the exact S^-_U.
Checked: S^-_U(h-1) >= S^-_U(rho-1) - 2 and S^-_U(rho-1) >= S^-_U(h-1) - 2.
Usage: nice -n 10 python3 test_r1_polygons.py [n_polygons] [seed]
"""
import sys
import random
from fractions import Fraction as Fr
import mpmath as mp

mp.mp.dps = 60


def u_of(m):
    d = 1 + m * m
    return ((1 - m * m) / d, 2 * m / d)


def rat_circle_point(m):
    return u_of(Fr(m))


def convex_hull(pts):
    pts = sorted(set(pts))
    if len(pts) <= 2:
        return pts

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

    lower, upper = [], []
    for p in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    for p in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]          # counterclockwise, no collinear points


def edges_of(V):
    E = []
    for i in range(len(V)):
        a, b = V[i], V[(i + 1) % len(V)]
        n = (b[1] - a[1], -(b[0] - a[0]))   # outward normal for ccw order
        c = n[0] * a[0] + n[1] * a[1]
        E.append((n, c))
    return E


def contains_origin_strictly(E):
    return all(c > 0 for (_, c) in E)


def quad_roots(a, b, c):
    """real roots (as mpf) of a m^2 + b m + c = 0, a,b,c Fractions"""
    out = []
    if a == 0:
        if b != 0:
            out.append(mp.mpf(-c.numerator * b.denominator) / (c.denominator * b.numerator))
        return out
    disc = b * b - 4 * a * c
    if disc < 0:
        return out
    A = mp.mpf(a.numerator) / a.denominator
    B = mp.mpf(b.numerator) / b.denominator
    if disc == 0:
        out.append(-B / (2 * A))
        return out
    D = mp.sqrt(mp.mpf(disc.numerator) / disc.denominator)
    out += [(-B + D) / (2 * A), (-B - D) / (2 * A)]
    return out


def dir_m(x, y):
    """m with u(m) parallel to (x,y) (None if the direction is (-1,0))"""
    X = mp.mpf(x.numerator) / x.denominator
    Y = mp.mpf(y.numerator) / y.denominator
    r = mp.sqrt(X * X + Y * Y)
    if r + X == 0:
        return None
    return Y / (r + X)


def h_val(V, u):
    return max(v[0] * u[0] + v[1] * u[1] for v in V)


def rho_val(E, u):
    best = None
    for (n, c) in E:
        d = n[0] * u[0] + n[1] * u[1]
        if d > 0:
            q = c / d
            if best is None or q < best:
                best = q
    return best


def sgn(x):
    return (x > 0) - (x < 0)


def rational_between(lo, hi):
    mid = (lo + hi) / 2
    man, exp = mid.man_exp                           # |mid| = man * 2^exp (sign kept separately)
    q = Fr(int(man)) * (Fr(2) ** int(exp))
    if mid < 0:
        q = -q
    qm = mp.mpf(q.numerator) / q.denominator
    if not (lo < qm < hi):
        raise RuntimeError("gap too small: %s" % mp.nstr(hi - lo, 5))
    return q


def sign_pattern(V, E, M_LO, M_HI):
    """global gaps (lo_i, hi_i) of breakpoints in (M_LO, M_HI) and exact signs of h-1, rho-1 in each gap"""
    bps = []
    for v in V:
        bps += quad_roots(-v[0] - 1, 2 * v[1], v[0] - 1)
        m = dir_m(v[0], v[1])
        if m is not None:
            bps.append(m)
    for (n, c) in E:
        bps += quad_roots(-n[0] - c, 2 * n[1], n[0] - c)
        m = dir_m(n[0], n[1])
        if m is not None:
            bps.append(m)
    lo = mp.mpf(M_LO.numerator) / M_LO.denominator
    hi = mp.mpf(M_HI.numerator) / M_HI.denominator
    bps = sorted(b for b in bps if lo < b < hi)
    ded = []
    for b in bps:
        if not ded or b - ded[-1] > mp.mpf(10) ** (-45):
            ded.append(b)
    pts = [lo] + ded + [hi]
    gaps, sh, sr = [], [], []
    mingap = min((pts[i + 1] - pts[i] for i in range(len(pts) - 1)), default=hi - lo)
    for i in range(len(pts) - 1):
        q = rational_between(pts[i], pts[i + 1])
        u = u_of(q)
        gaps.append((pts[i], pts[i + 1]))
        sh.append(sgn(h_val(V, u) - 1))
        sr.append(sgn(rho_val(E, u) - 1))
    return gaps, sh, sr, ded, mingap


def count_changes(signs):
    s = [x for x in signs if x != 0]
    return sum(1 for i in range(len(s) - 1) if s[i] != s[i + 1])


def arc_count(gaps, signs, a, b):
    sub = [signs[i] for i, (lo, hi) in enumerate(gaps) if hi > a and lo < b]
    return count_changes(sub)


def random_polygon(rng, kind):
    pts = []
    if kind == "near":            # vertices near the unit circle
        N = rng.randint(5, 18)
        for _ in range(N):
            m = Fr(rng.randint(-400, 400), rng.randint(1, 97))
            r = 1 + Fr(rng.randint(-60, 60), 400)
            x, y = u_of(m)
            pts.append((r * x, r * y))
    elif kind == "degenerate":    # vertices on the circle and edges tangent to it
        N = rng.randint(3, 8)
        for _ in range(N):
            p = rat_circle_point(Fr(rng.randint(-300, 300), rng.randint(1, 60)))
            t = rng.random()
            if t < 0.4:
                pts.append(p)                                  # vertex exactly on the circle
            elif t < 0.8:
                s1 = Fr(rng.randint(1, 40), 200)
                s2 = Fr(rng.randint(1, 40), 200)
                perp = (-p[1], p[0])
                pts.append((p[0] + s1 * perp[0], p[1] + s1 * perp[1]))
                pts.append((p[0] - s2 * perp[0], p[1] - s2 * perp[1]))   # edge tangent at p
            else:
                r = 1 + Fr(rng.randint(-40, 40), 300)
                pts.append((r * p[0], r * p[1]))
    elif kind == "eccentric":     # far from the circle: support points far from normals
        N = rng.randint(4, 14)
        ax = Fr(rng.randint(2, 40), 10)
        ay = Fr(rng.randint(2, 40), 10)
        for _ in range(N):
            x, y = u_of(Fr(rng.randint(-300, 300), rng.randint(1, 50)))
            r = 1 + Fr(rng.randint(-30, 30), 200)
            pts.append((ax * r * x, ay * r * y))
        sh = (Fr(rng.randint(-20, 20), 40), Fr(rng.randint(-20, 20), 40))
        pts = [(p[0] + sh[0], p[1] + sh[1]) for p in pts]
    else:                          # doubly symmetric, through (+-1,0),(0,+-1)  (meridian-like, R = Z = 1)
        N = rng.randint(1, 5)
        base = [(Fr(1), Fr(0)), (Fr(0), Fr(1))]
        for _ in range(N):
            x, y = u_of(Fr(rng.randint(1, 200), rng.randint(1, 200)))
            r = 1 + Fr(rng.randint(-30, 50), 300)
            base.append((abs(r * x), abs(r * y)))
        for (x, y) in base:
            pts += [(x, y), (-x, y), (x, -y), (-x, -y)]
    V = convex_hull(pts)
    if len(V) < 3:
        return None
    E = edges_of(V)
    if not contains_origin_strictly(E):
        return None
    if kind == "sym":
        # require R = Z = 1: (1,0) and (0,1) on the boundary
        if rho_val(E, (Fr(1), Fr(0))) != 1 or rho_val(E, (Fr(0), Fr(1))) != 1:
            return None
    return V, E


def main():
    npoly = int(sys.argv[1]) if len(sys.argv) > 1 else 400
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    rng = random.Random(seed)
    kinds = ["near", "degenerate", "eccentric", "sym"]
    M_LO, M_HI = Fr(-60), Fr(60)
    hist = {}
    viol = 0
    narcs = 0
    tested = {k: 0 for k in kinds}
    ex2 = []
    mingap_all = mp.mpf(1)
    maxS = 0
    for it in range(npoly):
        kind = kinds[it % 4]
        P = None
        while P is None:
            P = random_polygon(rng, kind)
        V, E = P
        gaps, sh, sr, bps, mingap = sign_pattern(V, E, M_LO, M_HI)
        mingap_all = min(mingap_all, mingap)
        tested[kind] += 1
        arcs = [(mp.mpf(-60), mp.mpf(60))]
        for _ in range(8):
            a = mp.mpf(rng.uniform(-8, 8))
            b = a + mp.mpf(rng.choice([0.05, 0.2, 0.6, 2.0, 6.0]) * rng.random())
            arcs.append((a, b))
        for _ in range(4):                       # arcs ending exactly at breakpoints
            if len(bps) >= 2:
                i = rng.randrange(len(bps))
                j = rng.randrange(len(bps))
                a, b = min(bps[i], bps[j]), max(bps[i], bps[j])
                if b > a:
                    arcs.append((a, b))
        for (a, b) in arcs:
            Sh = arc_count(gaps, sh, a, b)
            Sr = arc_count(gaps, sr, a, b)
            narcs += 1
            maxS = max(maxS, Sh, Sr)
            d = Sh - Sr
            hist[d] = hist.get(d, 0) + 1
            if abs(d) > 2:
                viol += 1
                print("VIOLATION", kind, V, float(a), float(b), Sh, Sr)
            if abs(d) == 2 and len(ex2) < 3:
                ex2.append((kind, [(str(x), str(y)) for (x, y) in V], float(a), float(b), Sh, Sr))
    print("polygons tested:", tested)
    print("arcs tested:", narcs, " max count seen:", maxS)
    print("histogram of S_U(h-1) - S_U(rho-1):", dict(sorted(hist.items())))
    print("violations of |difference| <= 2:", viol)
    print("smallest gap between distinct breakpoints:", mp.nstr(mingap_all, 5))
    for e in ex2:
        print("example with |difference| = 2:", e)


if __name__ == "__main__":
    main()
