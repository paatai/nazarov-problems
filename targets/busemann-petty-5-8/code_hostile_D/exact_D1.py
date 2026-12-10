"""Exact test of Lemma D1 of constructor D (same-angle crossing lemma) against the unit disc.

Claim: for a planar convex body M with 0 in its interior and every open arc U of directions,
    S^-_U(h_M - 1) >= S^-_U(rho_M - 1) - 2   and   S^-_U(rho_M - 1) >= S^-_U(h_M - 1) - 2.

Method (exact rational arithmetic).  M = convex hull of rational points.  A direction is an unnormalised rational vector u.
  h:   on the normal cone of a vertex v,          h_M(u/|u|) - 1   has the sign of  <v,u>^2 - |u|^2   (<v,u> = h|u| > 0);
  rho: on the cone of directions hitting edge e,  rho_M(u/|u|) - 1 has the sign of  c_e^2|u|^2 - <n_e,u>^2   (<n_e,u> > 0),
with e on the line <n_e,x> = c_e.  The arc U (counterclockwise from d0 to d1, open) is cut at all edge normals (for h), all
vertex directions (for rho) and at the quarter-turns of d0; on a piece u = (1-l) b0 + l b1, l in [0,1], each sign is that of a
rational quadratic in l, whose sign pattern on [0,1] (simple roots, double roots = tangencies, roots at the ends) is exact.
The values exactly at d0 and d1 are dropped (U is open).

Families: (P1) random near-circular polygons, many crossings; (P2) vertices exactly on the unit circle (Pythagorean points);
(P3) edges tangent to the unit circle at rational points (tangencies of both h - 1 and rho - 1), some with a vertex at the
tangency point; (P4) mixtures with collinear (coinciding) edge points and vertices on tangent lines.  Arcs: random rational
endpoints, and endpoints at special directions (tangency points, vertex directions, edge normals, exact zeros).
Run: nice -n 10 python3 exact_D1.py   (writes exact_D1.txt next to this file)
"""
import os
import random
from fractions import Fraction as Fr
from functools import cmp_to_key

random.seed(20261210 + 4)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "exact_D1.txt")
PYTH = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (20, 21, 29), (9, 40, 41), (12, 35, 37), (11, 60, 61),
        (28, 45, 53), (33, 56, 65), (16, 63, 65), (48, 55, 73), (13, 84, 85), (36, 77, 85), (39, 80, 89), (65, 72, 97)]


def cross(a, b):
    return a[0] * b[1] - a[1] * b[0]


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1]


def hull(pts):
    pts = sorted(set(pts))
    if len(pts) <= 2:
        return pts

    def half(points):
        h = []
        for p in points:
            while len(h) >= 2 and cross((h[-1][0] - h[-2][0], h[-1][1] - h[-2][1]), (p[0] - h[-2][0], p[1] - h[-2][1])) <= 0:
                h.pop()
            h.append(p)
        return h
    lo, up = half(pts), half(pts[::-1])
    return lo[:-1] + up[:-1]


def edges(V):
    out = []
    for i in range(len(V)):
        a, b = V[i], V[(i + 1) % len(V)]
        n = (b[1] - a[1], a[0] - b[0])
        c = dot(n, a)
        if c <= 0:
            return None
        out.append((a, b, n, c))
    return out


def rel(d0, u):
    """u rotated by -arg(d0) (times |d0|)."""
    return (dot(d0, u), cross(d0, u))


def ang_cmp_from(d0):
    def half(w):
        return 0 if (w[1] > 0 or (w[1] == 0 and w[0] > 0)) else 1

    def cmp(u, v):
        a, b = rel(d0, u), rel(d0, v)
        ha, hb = half(a), half(b)
        if ha != hb:
            return ha - hb
        c = cross(a, b)
        return -1 if c > 0 else (1 if c < 0 else 0)
    return cmp


def strictly_inside(d0, d1, u):
    """u strictly inside the ccw open arc from d0 to d1."""
    cmp = ang_cmp_from(d0)
    a = rel(d0, u)
    if a[1] == 0 and a[0] > 0:
        return False
    return cmp(u, d1) < 0


def sg(x):
    return (x > 0) - (x < 0)


def quad_pattern(A, B, C):
    """Sign sequence of q(l) = A l^2 + B l + C on [0,1]: [q(0), signs on the open pieces between roots..., q(1)]."""
    def q(l):
        return A * l * l + B * l + C
    q0, q1 = q(Fr(0)), q(Fr(1))
    if A == 0 and B == 0:
        return [sg(C)] * 3
    nflip = 0
    if A == 0:
        r = Fr(-C) / B
        nflip = 1 if 0 < r < 1 else 0
    else:
        D = B * B - 4 * A * C
        if D > 0:
            if q0 != 0 and q1 != 0:
                if q0 * q1 < 0:
                    nflip = 1
                elif 0 < Fr(-B) / (2 * A) < 1 and sg(A) == sg(q0):
                    nflip = 2
            elif q0 == 0 and q1 == 0:
                nflip = 0
            else:
                other = Fr(-B) / A - (Fr(0) if q0 == 0 else Fr(1))
                nflip = 1 if 0 < other < 1 else 0
        # D == 0: double root, no sign change; D < 0: no root
    if q0 != 0:
        cur = sg(q0)
    else:
        cur = sg(B) if B != 0 else sg(A)
    seq = [sg(q0), cur]
    for _ in range(nflip):
        cur = -cur
        seq.append(cur)
    seq.append(sg(q1))
    return seq


def count_changes(seq):
    nz = [x for x in seq if x != 0]
    return sum(1 for i in range(1, len(nz)) if nz[i] != nz[i - 1])


def arc_breaks(d0, d1, extra):
    cmp = ang_cmp_from(d0)
    pts = [d0, d1]
    q = d0
    for _ in range(3):
        q = (-q[1], q[0])
        if strictly_inside(d0, d1, q):
            pts.append(q)
    for e in extra:
        if strictly_inside(d0, d1, e):
            pts.append(e)
    inner = sorted([p for p in pts[2:]], key=cmp_to_key(cmp))
    out = [d0]
    for p in inner:
        if cmp(p, out[-1]) != 0:
            out.append(p)
    if cmp(d1, out[-1]) == 0 and len(out) > 1:
        out.pop()
    out.append(d1)
    return out


def S_h(V, E, d0, d1):
    bps = arc_breaks(d0, d1, [n for (_, _, n, _) in E])
    seq = []
    for b0, b1 in zip(bps[:-1], bps[1:]):
        mid = (b0[0] + b1[0], b0[1] + b1[1])
        v = max(V, key=lambda p: dot(p, mid))
        a, b = (b1[0] - b0[0], b1[1] - b0[1]), b0
        seq.append(quad_pattern(dot(v, a) ** 2 - dot(a, a), 2 * dot(v, a) * dot(v, b) - 2 * dot(a, b), dot(v, b) ** 2 - dot(b, b)))
    flat = []
    for i, s in enumerate(seq):
        flat += s
    return count_changes(flat[1:-1])


def S_rho(V, E, d0, d1):
    bps = arc_breaks(d0, d1, list(V))
    seq = []
    for b0, b1 in zip(bps[:-1], bps[1:]):
        mid = (b0[0] + b1[0], b0[1] + b1[1])
        best = None
        for (_, _, n, c) in E:
            t = dot(n, mid)
            if t > 0:
                r = Fr(c) / t
                if best is None or r < best[0]:
                    best = (r, n, c)
        _, n, c = best
        a, b = (b1[0] - b0[0], b1[1] - b0[1]), b0
        seq.append(quad_pattern(c * c * dot(a, a) - dot(n, a) ** 2, 2 * c * c * dot(a, b) - 2 * dot(n, a) * dot(n, b),
                                c * c * dot(b, b) - dot(n, b) ** 2))
    flat = []
    for s in seq:
        flat += s
    return count_changes(flat[1:-1])


def on_circle(rot=None):
    a, b, c = random.choice(PYTH)
    sx, sy = random.choice([1, -1]), random.choice([1, -1])
    if random.random() < 0.5:
        a, b = b, a
    return (Fr(sx * a, c), Fr(sy * b, c))


def gen_P1():
    pts = []
    for _ in range(random.randint(6, 26)):
        p = on_circle()
        lam = 1 + Fr(random.randint(-60, 60), 1000)
        pts.append((p[0] * lam, p[1] * lam))
    return pts


def gen_P2():
    pts = [on_circle() for _ in range(random.randint(3, 10))]
    for _ in range(random.randint(0, 6)):
        p = on_circle()
        lam = random.choice([Fr(101, 100), Fr(99, 100), Fr(21, 20), Fr(19, 20)])
        pts.append((p[0] * lam, p[1] * lam))
    return pts


def gen_P3():
    pts = []
    for _ in range(random.randint(2, 6)):
        p = on_circle()
        perp = (-p[1], p[0])
        t1, t2 = Fr(random.randint(0, 40), 100), Fr(random.randint(0, 40), 100)
        if random.random() < 0.2:
            t1 = Fr(0)
        pts.append((p[0] + t1 * perp[0], p[1] + t1 * perp[1]))
        pts.append((p[0] - t2 * perp[0], p[1] - t2 * perp[1]))
        if random.random() < 0.4:
            pts.append(p)
    for _ in range(random.randint(0, 5)):
        p = on_circle()
        lam = random.choice([Fr(1), Fr(97, 100), Fr(103, 100), Fr(11, 10)])
        pts.append((p[0] * lam, p[1] * lam))
    return pts


def gen_P4():
    pts = gen_P3() + gen_P2()
    extra = []
    for (x, y) in pts[:4]:
        for (x2, y2) in pts[4:8]:
            t = Fr(random.randint(1, 9), 10)
            extra.append((x + t * (x2 - x), y + t * (y2 - y)))
    return pts + extra


def special_dirs(V, E):
    s = []
    for (_, _, n, c) in E:
        s.append(n)
        if n[0] * n[0] + n[1] * n[1] == c * c:
            s.append(n)
    for v in V:
        s.append(v)
    s += [(Fr(1), Fr(0)), (Fr(0), Fr(1)), (Fr(-1), Fr(0)), (Fr(0), Fr(-1))]
    return s


def rand_dir():
    while True:
        u = (Fr(random.randint(-50, 50), 7), Fr(random.randint(-50, 50), 7))
        if u != (0, 0):
            return u


def float_counts(V, E, d0, d1, K=40000, tol=1e-10):
    import math
    a0 = math.atan2(float(d0[1]), float(d0[0]))
    a1 = math.atan2(float(d1[1]), float(d1[0]))
    span = (a1 - a0) % (2 * math.pi)
    if span == 0:
        span = 2 * math.pi
    Vf = [(float(x), float(y)) for (x, y) in V]
    Ef = [(float(n[0]), float(n[1]), float(c)) for (_, _, n, c) in E]
    sh, sr = [], []
    for i in range(1, K):
        th = a0 + span * i / K
        u = (math.cos(th), math.sin(th))
        hv = max(p[0] * u[0] + p[1] * u[1] for p in Vf) - 1.0
        rv = min(c / (nx * u[0] + ny * u[1]) for (nx, ny, c) in Ef if nx * u[0] + ny * u[1] > 0) - 1.0
        sh.append(0 if abs(hv) < tol else (1 if hv > 0 else -1))
        sr.append(0 if abs(rv) < tol else (1 if rv > 0 else -1))
    return count_changes(sh), count_changes(sr)


def validate(lines, ntest=60):
    agree = 0
    for _ in range(ntest):
        V = hull(gen_P1())
        E = edges(V) if len(V) >= 3 else None
        d0, d1 = rand_dir(), rand_dir()
        if E is None or cross(d0, d1) == 0:
            ntest -= 1
            continue
        fh, fr = float_counts(V, E, d0, d1)
        agree += int(fh == S_h(V, E, d0, d1) and fr == S_rho(V, E, d0, d1))
    lines.append(f"(validation) exact arc counts vs float sampling (40000 directions per arc), generic polygons/arcs: "
                 f"{agree}/{ntest} agree (both h and rho)")
    print(lines[-1], flush=True)


def main():
    lines = []
    validate(lines)
    tot, viol, hist, maxdiff = 0, 0, {}, 0
    bad = []
    ext = {}
    for name, gen, npoly in (("P1 near-circular", gen_P1, 250), ("P2 vertices on circle", gen_P2, 250),
                             ("P3 tangent edges", gen_P3, 250), ("P4 mixed/collinear", gen_P4, 150)):
        t0, v0 = tot, viol
        h0 = {}
        for _ in range(npoly):
            V = hull(gen())
            if len(V) < 3:
                continue
            E = edges(V)
            if E is None:
                continue
            sp = special_dirs(V, E)
            for j in range(24):
                if j < 8:
                    d0, d1 = rand_dir(), rand_dir()
                elif j < 20:
                    d0, d1 = random.choice(sp), random.choice(sp)
                else:
                    d0 = random.choice(sp)
                    d1 = (-d0[0], -d0[1]) if j == 20 else ((d0[1], -d0[0]) if j == 21 else rand_dir())
                if cross(d0, d1) == 0 and dot(d0, d1) > 0:
                    continue
                sh, sr = S_h(V, E, d0, d1), S_rho(V, E, d0, d1)
                d = sh - sr
                tot += 1
                hist[d] = hist.get(d, 0) + 1
                h0[d] = h0.get(d, 0) + 1
                maxdiff = max(maxdiff, abs(d))
                if abs(d) > 2:
                    viol += 1
                    bad.append((name, sh, sr, [(str(x), str(y)) for (x, y) in V], str(d0), str(d1)))
                key = (sh, sr)
                if abs(d) == 2 and name not in ext:
                    ext[name] = (sh, sr, [(str(x), str(y)) for (x, y) in V], (str(d0[0]), str(d0[1])),
                                 (str(d1[0]), str(d1[1])))
        lines.append(f"({name}) arcs tested {tot - t0}, violations of |S_U(h-1)-S_U(rho-1)|<=2: {viol - v0}; "
                     f"histogram of S_U(h-1)-S_U(rho-1): {dict(sorted(h0.items()))}")
        print(lines[-1], flush=True)
    # full circle (cyclic) sanity: crossing lemma of C says the cyclic counts agree; on an arc from d0 back to d0
    # minus a point the two counts differ by at most 1 (one possible lost change at d0) -- check
    cyc_bad = 0
    for _ in range(200):
        V = hull(gen_P1())
        E = edges(V) if len(V) >= 3 else None
        if E is None:
            continue
        d0 = rand_dir()
        d1 = (d0[0] * Fr(1), d0[1] * Fr(1))
        # arc of angle just below 2*pi: from d0 to d0 rotated by -tiny is awkward; use two half arcs instead
        dm = (-d0[0], -d0[1])
        a1, b1 = S_h(V, E, d0, dm), S_rho(V, E, d0, dm)
        a2, b2 = S_h(V, E, dm, d0), S_rho(V, E, dm, d0)
        if abs((a1 + a2) - (b1 + b2)) > 4:
            cyc_bad += 1
    lines.append(f"(sanity) two complementary half-circle arcs, 200 polygons: |sum S(h-1) - sum S(rho-1)| > 4 in {cyc_bad} cases")
    # hand cases
    sq = hull([(Fr(x), Fr(y)) for x in (-1, 1) for y in (-1, 1)])
    E = edges(sq)
    lines.append(f"hand: square [-1,1]^2, U=(0,pi/2): S(h-1)={S_h(sq, E, (Fr(1), Fr(0)), (Fr(0), Fr(1)))}, "
                 f"S(rho-1)={S_rho(sq, E, (Fr(1), Fr(0)), (Fr(0), Fr(1)))}")
    tri = hull([(Fr(2), Fr(0)), (Fr(-1), Fr(2)), (Fr(-1), Fr(-2))])
    E = edges(tri)
    lines.append(f"hand: triangle (2,0),(-1,+-2), U = full minus (1,0) via halves: "
                 f"S(h-1) halves {S_h(tri, E, (Fr(1), Fr(0)), (Fr(-1), Fr(0)))},{S_h(tri, E, (Fr(-1), Fr(0)), (Fr(1), Fr(0)))}; "
                 f"S(rho-1) halves {S_rho(tri, E, (Fr(1), Fr(0)), (Fr(-1), Fr(0)))},{S_rho(tri, E, (Fr(-1), Fr(0)), (Fr(1), Fr(0)))}")
    lines.append(f"TOTAL arcs {tot}; violations {viol}; max |diff| {maxdiff}; histogram {dict(sorted(hist.items()))}")
    for name, e in ext.items():
        lines.append(f"  example with |diff|=2 ({name}): S(h-1)={e[0]}, S(rho-1)={e[1]}, arc {e[3]} -> {e[4]}, vertices {e[2]}")
    for b in bad[:5]:
        lines.append(f"  VIOLATION {b}")
    open(OUT, "w").write("\n".join(lines) + "\n")
    print("\n".join(lines[-6:]))


if __name__ == "__main__":
    main()
