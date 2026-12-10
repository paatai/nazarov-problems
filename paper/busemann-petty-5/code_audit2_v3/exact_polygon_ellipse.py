#!/usr/bin/env python3
"""Exact test of Lemma 6.2 (crossing lemma) and Lemma 6.4 (quadrant version) of Paper 95 v3,
for a convex polygon M with rational vertices against an ellipse N = {x : x^T A x <= 1}, A rational
positive definite.  Paper audit 2 of version 3; independent of the scripts of the third pass.

Exactness.  For a direction u (any nonzero rational vector), with h 1-homogeneous and rho (-1)-homogeneous,
  sign(h_M(u) - h_N(u))     = sign(h_M(u)^2 - u^T A^{-1} u)       (both sides positive),
  sign(rho_M(u) - rho_N(u)) = sign(u^T A u - ||u||_M^2)            (||u||_M = 1/rho_M(u) the gauge).
On a cone of the normal fan of M (between consecutive outer edge normals) h_M(u) = <v,u> for one vertex v,
and on a cone between consecutive vertex directions ||u||_M = <n,u>/c for one edge {<n,x> = c}.  With
u(t) = (1-t) a + t b on such a cone, both differences become quadratic polynomials p(t) on [0,1].  Splitting
[0,1] at the vertex of the parabola (and at the axis directions, for the quadrant count) gives pieces on
which p is monotone, so the signs at the rational split points determine the sign sequence on the whole
cone exactly (a root inside a monotone piece shows up as different signs at its ends; zeros are deleted).
Everything is done with fractions.Fraction; no floating point enters a count.
"""
import random
from fractions import Fraction as Fr

random.seed(20261210)


def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def hull(pts):
    pts = sorted(set(pts))
    if len(pts) <= 2:
        return pts
    lo, up = [], []
    for p in pts:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], p) <= 0:
            lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up) >= 2 and cross(up[-2], up[-1], p) <= 0:
            up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]          # counterclockwise, no collinear vertices


def contains_origin_strictly(P):
    m = len(P)
    return all(cross(P[i], P[(i + 1) % m], (0, 0)) > 0 for i in range(m))


def quad(Q, u):
    return Q[0][0] * u[0] * u[0] + 2 * Q[0][1] * u[0] * u[1] + Q[1][1] * u[1] * u[1]


def inv2(A):
    d = A[0][0] * A[1][1] - A[0][1] * A[1][0]
    return [[A[1][1] / d, -A[0][1] / d], [-A[1][0] / d, A[0][0] / d]]


def sgn(x):
    return (x > 0) - (x < 0)


def lin(a, b, t):
    return (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1]))


def poly_coeffs(f, a, b):
    """Coefficients (c0,c1,c2) of the quadratic t -> f(lin(a,b,t)), from three exact evaluations."""
    f0, fh, f1 = f(lin(a, b, Fr(0))), f(lin(a, b, Fr(1, 2))), f(lin(a, b, Fr(1)))
    c0 = f0
    c2 = 2 * (f1 - 2 * fh + f0)
    c1 = f1 - f0 - c2
    return c0, c1, c2


def cone_samples(f, a, b, quadrant):
    """Sample parameters in [0,1) for the cone from a to b (the end t=1 is the next cone's start)."""
    c0, c1, c2 = poly_coeffs(f, a, b)
    ts = {Fr(0)}
    if c2 != 0:
        tv = -c1 / (2 * c2)
        if 0 < tv < 1:
            ts.add(tv)
    if quadrant:   # split at axis directions inside the cone
        for k in (0, 1):
            d = b[k] - a[k]
            if d != 0:
                t = -a[k] / d
                if 0 < t < 1:
                    ts.add(t)
    out = []
    for t in sorted(ts):
        u = lin(a, b, t)
        out.append((u, sgn(c0 + c1 * t + c2 * t * t)))
    return out


def count_cyclic(signs):
    s = [x for x in signs if x != 0]
    if not s:
        return 0
    return sum(1 for i in range(len(s)) if s[i] != s[i - 1])


def count_linear(signs):
    s = [x for x in signs if x != 0]
    return sum(1 for i in range(1, len(s)) if s[i] != s[i - 1])


def edge_data(P):
    m = len(P)
    E = []
    for i in range(m):
        p, q = P[i], P[(i + 1) % m]
        n = (q[1] - p[1], -(q[0] - p[0]))          # outer normal for counterclockwise P
        c = n[0] * p[0] + n[1] * p[1]
        E.append((n, c))
    return E


def counts(P, A, quadrant=False):
    """Exact (cyclic h-count, cyclic rho-count) and, if quadrant, the counts on the closed first quadrant."""
    Ainv = inv2(A)
    m = len(P)
    E = edge_data(P)
    # h: cones of the normal fan; between normals of edges i-1 and i the support point is vertex P[i]
    hs = []
    for i in range(m):
        a, b = E[i - 1][0], E[i][0]
        v = P[i]
        f = (lambda v: (lambda u: (v[0] * u[0] + v[1] * u[1]) ** 2 - quad(Ainv, u)))(v)
        hs += cone_samples(f, a, b, quadrant)
    # rho: cones between vertex directions P[i], P[i+1]; boundary there is edge i
    rs = []
    for i in range(m):
        a, b = P[i], P[(i + 1) % m]
        n, c = E[i]
        f = (lambda n, c: (lambda u: quad(A, u) - ((n[0] * u[0] + n[1] * u[1]) / c) ** 2))(n, c)
        rs += cone_samples(f, a, b, quadrant)
    res = {"h_cyc": count_cyclic([s for _, s in hs]), "rho_cyc": count_cyclic([s for _, s in rs])}
    if quadrant:
        def q_count(samples):
            # closed first quadrant, ordered by angle (cross-product comparator on the half-plane x>=0,y>=0)
            pts = [(u, s) for u, s in samples if u[0] >= 0 and u[1] >= 0]
            import functools
            pts.sort(key=functools.cmp_to_key(lambda p, q: -sgn(p[0][0] * q[0][1] - p[0][1] * q[0][0])))
            return count_linear([s for _, s in pts])
        res["h_Q"] = q_count(hs)
        res["rho_Q"] = q_count(rs)
    return res


def rat_rot(s):
    s = Fr(s)
    return (1 - s * s) / (1 + s * s), 2 * s / (1 + s * s)


def ellipse_matrix(a, b, s):
    """A = R diag(1/a^2, 1/b^2) R^T, R the rational rotation with parameter s."""
    c, si = rat_rot(s)
    d1, d2 = 1 / Fr(a) ** 2, 1 / Fr(b) ** 2
    return [[c * c * d1 + si * si * d2, c * si * (d1 - d2)], [c * si * (d1 - d2), si * si * d1 + c * c * d2]]


def rand_rat(lo, hi, den=60):
    return Fr(random.randint(int(lo * den), int(hi * den)), den)


def random_polygon(nv, rmin, rmax):
    while True:
        pts = []
        for _ in range(nv):
            c, s = rat_rot(rand_rat(-3, 3, 40))
            r = rand_rat(rmin, rmax)
            pts.append((r * c, r * s))
        P = hull(pts)
        if len(P) >= 3 and contains_origin_strictly(P):
            return P


def random_doubly_symmetric(nv, rmin, rmax, axis_points=None):
    while True:
        pts = []
        for _ in range(nv):
            c, s = rat_rot(rand_rat(0, 1, 40))      # first quadrant directions
            r = rand_rat(rmin, rmax)
            pts.append((r * c, r * s))
        if axis_points is not None:
            pts += [(axis_points[0], Fr(0)), (Fr(0), axis_points[1])]
        full = []
        for x, y in pts:
            full += [(x, y), (-x, y), (x, -y), (-x, -y)]
        P = hull(full)
        if len(P) >= 4 and contains_origin_strictly(P):
            return P


def float_check(P, A, nsamp=4000):
    """Floating-point lower bounds for the two cyclic counts (sanity check of the exact code)."""
    import math
    Ainv = inv2(A)
    E = edge_data(P)
    Pf = [(float(x), float(y)) for x, y in P]
    Ef = [((float(n[0]), float(n[1])), float(c)) for n, c in E]
    Af = [[float(A[i][j]) for j in range(2)] for i in range(2)]
    Aif = [[float(Ainv[i][j]) for j in range(2)] for i in range(2)]
    hsg, rsg = [], []
    for j in range(nsamp):
        th = 2 * math.pi * (j + 0.5) / nsamp
        u = (math.cos(th), math.sin(th))
        hM = max(x * u[0] + y * u[1] for x, y in Pf)
        hN = math.sqrt(Aif[0][0] * u[0] ** 2 + 2 * Aif[0][1] * u[0] * u[1] + Aif[1][1] * u[1] ** 2)
        gM = max((n[0] * u[0] + n[1] * u[1]) / c for n, c in Ef)
        gN = math.sqrt(Af[0][0] * u[0] ** 2 + 2 * Af[0][1] * u[0] * u[1] + Af[1][1] * u[1] ** 2)
        dh, dr = hM - hN, gN - gM
        hsg.append(0 if abs(dh) < 1e-12 else sgn(dh))
        rsg.append(0 if abs(dr) < 1e-12 else sgn(dr))
    return count_cyclic(hsg), count_cyclic(rsg)


def main():
    out = []
    stats = {}

    def record(fam, res, extra_ok=True):
        st = stats.setdefault(fam, {"n": 0, "mismatch": 0, "hist": {}, "fail_extra": 0})
        st["n"] += 1
        if res["h_cyc"] != res["rho_cyc"]:
            st["mismatch"] += 1
        if not extra_ok:
            st["fail_extra"] += 1
        st["hist"][res["h_cyc"]] = st["hist"].get(res["h_cyc"], 0) + 1

    # (G) general convex polygons against general (rotated) ellipses
    float_disagree_below = 0
    float_equal = 0
    for trial in range(1500):
        P = random_polygon(random.randint(3, 14), Fr(6, 10), Fr(14, 10))
        A = ellipse_matrix(rand_rat(0.6, 1.4), rand_rat(0.6, 1.4), rand_rat(-2, 2, 30))
        res = counts(P, A)
        record("G polygon vs rotated ellipse", res)
        if trial < 150:   # floating-point sanity check: dense sampling never exceeds the exact count
            fh, fr = float_check(P, A)
            if fh > res["h_cyc"] or fr > res["rho_cyc"]:
                float_disagree_below += 1
            if fh == res["h_cyc"] and fr == res["rho_cyc"]:
                float_equal += 1

    # (D) doubly symmetric polygons against axis-parallel ellipses (Lemma 6.4 for general N, hostile F8)
    for trial in range(1500):
        P = random_doubly_symmetric(random.randint(1, 7), Fr(6, 10), Fr(14, 10))
        A = ellipse_matrix(rand_rat(0.6, 1.4), rand_rat(0.6, 1.4), 0)
        res = counts(P, A, quadrant=True)
        ok = (res["h_cyc"] == 4 * res["h_Q"]) and (res["rho_cyc"] == 4 * res["rho_Q"]) and (res["h_Q"] == res["rho_Q"])
        record("D doubly symmetric vs axis ellipse", res, ok)

    # (B) the setting of Theorem 6.7: doubly symmetric, R = Z = 1 (vertices (+-1,0),(0,+-1)), against the unit disc,
    #     with vertices on the circle (rational points) and edges tangent to it (Pythagorean tangent points)
    I2 = [[Fr(1), Fr(0)], [Fr(0), Fr(1)]]
    for trial in range(1500):
        mode = trial % 3
        pts = []
        if mode == 0:     # random points, some exactly on the circle
            for _ in range(random.randint(1, 6)):
                c, s = rat_rot(rand_rat(0, 1, 40))
                r = Fr(1) if random.random() < 0.4 else rand_rat(0.7, 1.3)
                pts.append((r * c, r * s))
        elif mode == 1:   # vertices of a polygon circumscribed about part of the circle: intersections of tangents
            ts = sorted({rand_rat(Fr(1, 20), Fr(19, 20), 40) for _ in range(random.randint(1, 4))})
            tang = [rat_rot(t) for t in ts]       # tangent points (c,s) in the open first quadrant
            lines = [((Fr(1), Fr(0)), Fr(1))] + [((c, s), Fr(1)) for c, s in tang] + [((Fr(0), Fr(1)), Fr(1))]
            for (n1, c1), (n2, c2) in zip(lines, lines[1:]):
                d = n1[0] * n2[1] - n1[1] * n2[0]
                x = (c1 * n2[1] - c2 * n1[1]) / d
                y = (n1[0] * c2 - n2[0] * c1) / d
                if x > 0 and y > 0 and x * x + y * y < 4:
                    pts.append((x, y))
            # pull some vertices inwards so that the tangent edges become secants or stay tangent
            pts = [(x * (Fr(1) if random.random() < 0.6 else rand_rat(0.8, 1, 50)),
                    y * (Fr(1) if random.random() < 0.6 else rand_rat(0.8, 1, 50))) for x, y in pts]
        else:             # near-circular: many points close to the circle
            for _ in range(random.randint(4, 10)):
                c, s = rat_rot(rand_rat(0, 1, 200))
                r = Fr(1) + Fr(random.randint(-12, 12), 400)
                pts.append((r * c, r * s))
        pts += [(Fr(1), Fr(0)), (Fr(0), Fr(1))]
        full = []
        for x, y in pts:
            full += [(x, y), (-x, y), (x, -y), (-x, -y)]
        P = hull(full)
        # keep only bodies with R = Z = 1 exactly: h_M(e1) = h_M(e2) = 1 and rho_M(e1) = rho_M(e2) = 1
        if not contains_origin_strictly(P):
            continue
        if max(x for x, _ in P) != 1 or max(y for _, y in P) != 1:
            continue
        res = counts(P, I2, quadrant=True)
        ok = (res["h_cyc"] == 4 * res["h_Q"]) and (res["rho_cyc"] == 4 * res["rho_Q"]) and (res["h_Q"] == res["rho_Q"])
        record("B R=Z=1 vs unit disc (Theorem 6.7 setting)", res, ok)

    # (H) hand cases
    sq = [(Fr(1), Fr(1)), (Fr(-1), Fr(1)), (Fr(-1), Fr(-1)), (Fr(1), Fr(-1))]
    dia = [(Fr(1), Fr(0)), (Fr(0), Fr(1)), (Fr(-1), Fr(0)), (Fr(0), Fr(-1))]
    hand = [
        ("square [-1,1]^2 vs unit disc (circumscribed, 4 tangencies)", sq, I2, 0),
        ("diamond |x|+|y|<=1 vs unit disc (inscribed, 4 common points)", dia, I2, 0),
        ("square scaled 0.8 vs unit disc", [(Fr(4, 5) * x, Fr(4, 5) * y) for x, y in sq], I2, 8),
        ("square vs ellipse a=1.3,b=0.9", sq, ellipse_matrix(Fr(13, 10), Fr(9, 10), 0), 4),
    ]
    hand_lines = []
    for name, P, A, expect in hand:
        res = counts(hull(P), A, quadrant=True)
        hand_lines.append(f"  {name}: h_cyc={res['h_cyc']} rho_cyc={res['rho_cyc']} h_Q={res['h_Q']} rho_Q={res['rho_Q']}"
                          f" (expected cyclic {expect}) {'OK' if res['h_cyc'] == res['rho_cyc'] == expect else 'FAIL'}")

    out.append("Exact test of Lemmas 6.2 and 6.4 (Paper 95 v3): convex polygons with rational vertices against ellipses")
    out.append("All counts exact (fractions.Fraction); zeros deleted; cyclic counts on S^1, quadrant counts on the closed first quadrant.")
    for fam, st in stats.items():
        hist = ", ".join(f"{k}:{v}" for k, v in sorted(st["hist"].items()))
        line = f"{fam}: {st['n']} pairs, {st['mismatch']} mismatches of S_cyc(h_M-h_N) vs S_cyc(rho_M-rho_N)"
        if fam[0] in "DB":
            line += f", {st['fail_extra']} failures of S_cyc = 4 S_Q (both) and S_Q(h) = S_Q(rho)"
        out.append(line)
        out.append(f"    histogram of S_cyc: {{{hist}}}")
    out.append(f"floating-point sanity check (first 150 pairs of family G, 4000 directions): "
               f"{float_disagree_below} cases with a sampled count above the exact count, "
               f"{float_equal} of 150 with both sampled counts equal to the exact ones")
    out.append("hand cases:")
    out += hand_lines
    text = "\n".join(out)
    print(text)
    with open("exact_polygon_ellipse.txt", "w") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
