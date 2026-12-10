"""Exact test of Lemma 1.2 of constructor C exactly as used in Theorem C1: N = the unit disc, M a doubly symmetric convex polygon
with R = Z = 1 (boundary through (1,0) and (0,1)), Q the open first quadrant of directions.

For a rational polygon M with 0 in the interior and a rational (unnormalised) direction u:
  h:   on the normal cone of a vertex v,             h_M(u/|u|) - 1  has the sign of  <v,u>^2 - |u|^2           (<v,u> > 0);
  rho: on the cone of directions hitting edge e,     rho_M(u/|u|) - 1 has the sign of  c_e^2 |u|^2 - <n_e,u>^2   (<n_e,u> > 0),
where <n_e,x> = c_e is the line of e.  On the segment u = (1-l) b0 + l b1 between consecutive breakpoints these are rational
quadratics in l, so their sign pattern on [0,1] (simple roots, double roots = tangencies, roots at breakpoints) is computed
exactly.  Concatenating over the fan gives S^-_Q(h_M - 1) and S^-_Q(rho_M - 1) exactly.
Families: (D1) random rational points inside / on / outside the circle (on-circle points from Pythagorean triples);
          (D2) polygons with edges tangent to the unit circle at rational points (tangency of h - 1 and of rho - 1);
          (D3) near-circular polygons with many alternations.
Run: nice -n 10 python3 exact_disc.py   (writes exact_disc.txt next to this file)
"""
import os
import random
from fractions import Fraction as Fr

random.seed(20261210)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "exact_disc.txt")
PYTH = [(3, 4, 5), (4, 3, 5), (5, 12, 13), (12, 5, 13), (8, 15, 17), (15, 8, 17), (7, 24, 25), (24, 7, 25), (20, 21, 29),
        (21, 20, 29), (9, 40, 41), (40, 9, 41), (12, 35, 37), (35, 12, 37), (11, 60, 61), (60, 11, 61), (28, 45, 53),
        (45, 28, 53), (33, 56, 65), (56, 33, 65), (16, 63, 65), (63, 16, 65), (48, 55, 73), (55, 48, 73)]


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


def sym_hull(first_quadrant_pts):
    pts = [(Fr(1), Fr(0)), (Fr(0), Fr(1)), (Fr(-1), Fr(0)), (Fr(0), Fr(-1))]
    for (x, y) in first_quadrant_pts:
        pts += [(x, y), (-x, y), (x, -y), (-x, -y)]
    return hull(pts)


def edges(V):
    out = []
    for i in range(len(V)):
        a, b = V[i], V[(i + 1) % len(V)]
        n = (b[1] - a[1], a[0] - b[0])
        c = dot(n, a)
        assert c > 0
        out.append((a, b, n, c))
    return out


def in_Q_open(u):
    return u[0] > 0 and u[1] > 0


def quad_pattern(Acoef, Bcoef, Ccoef):
    """Sign sequence of q(l) = A l^2 + B l + C on [0,1]: [sign q(0), signs on the open sub-intervals..., sign q(1)]."""
    def q(l):
        return Acoef * l * l + Bcoef * l + Ccoef

    def sg(x):
        return (x > 0) - (x < 0)
    if Acoef == 0 and Bcoef == 0:
        return [sg(Ccoef)] * 3
    roots = []
    if Acoef == 0:
        r = Fr(-Ccoef, 1) / Bcoef
        if 0 < r < 1:
            roots.append((r, 1))
    else:
        D = Bcoef * Bcoef - 4 * Acoef * Ccoef
        if D == 0:
            r = -Bcoef / (2 * Acoef)
            if 0 < r < 1:
                roots.append((r, 2))
        elif D > 0:
            q0, q1 = q(Fr(0)), q(Fr(1))
            lv = -Bcoef / (2 * Acoef)
            nin = 0
            if q0 != 0 and q1 != 0:
                if q0 * q1 < 0:
                    nin = 1
                elif 0 < lv < 1 and sg(Acoef) == sg(q0):
                    nin = 2
            else:
                other = -Bcoef / Acoef - (Fr(0) if q0 == 0 else Fr(1))
                if q0 == 0 and q1 == 0:
                    nin = 0
                elif 0 < other < 1:
                    nin = 1
            roots = [(None, 1)] * nin
    seq = [sg(q(Fr(0)))]
    q0 = q(Fr(0))
    if q0 != 0:
        cur = sg(q0)
    else:
        dq0 = Bcoef
        cur = sg(dq0) if dq0 != 0 else sg(Acoef)
    seq.append(cur)
    for (_, mult) in roots:
        if mult % 2 == 1:
            cur = -cur
        seq.append(cur)
    seq.append(sg(q(Fr(1))))
    return seq


def count_changes(seq):
    nz = [x for x in seq if x != 0]
    return sum(1 for i in range(1, len(nz)) if nz[i] != nz[i - 1])


def SQ_h(V):
    E = edges(V)
    normals = [n for (_, _, n, _) in E if in_Q_open(n)]
    normals.sort(key=lambda n: Fr(n[0] * n[0], n[0] * n[0] + n[1] * n[1]))
    bps = [(Fr(0), Fr(1))] + normals + [(Fr(1), Fr(0))]
    seq = []
    for b0, b1 in zip(bps[:-1], bps[1:]):
        mid = (b0[0] + b1[0], b0[1] + b1[1])
        v = max(V, key=lambda p: dot(p, mid))
        a, b = (b1[0] - b0[0], b1[1] - b0[1]), b0
        Acoef = dot(v, a) ** 2 - dot(a, a)
        Bcoef = 2 * dot(v, a) * dot(v, b) - 2 * dot(a, b)
        Ccoef = dot(v, b) ** 2 - dot(b, b)
        seq += quad_pattern(Acoef, Bcoef, Ccoef)
    return count_changes(seq)


def SQ_rho(V):
    E = edges(V)
    dirs = [p for p in V if in_Q_open(p)]
    dirs.sort(key=lambda p: Fr(p[0] * p[0], p[0] * p[0] + p[1] * p[1]))
    bps = [(Fr(0), Fr(1))] + dirs + [(Fr(1), Fr(0))]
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
        Acoef = c * c * dot(a, a) - dot(n, a) ** 2
        Bcoef = 2 * c * c * dot(a, b) - 2 * dot(n, a) * dot(n, b)
        Ccoef = c * c * dot(b, b) - dot(n, b) ** 2
        seq += quad_pattern(Acoef, Bcoef, Ccoef)
    return count_changes(seq)


def on_circle():
    a, b, c = random.choice(PYTH)
    return (Fr(a, c), Fr(b, c))


def gen_D1():
    pts = []
    for _ in range(random.randint(1, 7)):
        p = on_circle()
        lam = random.choice([Fr(1), Fr(1), Fr(9, 10), Fr(19, 20), Fr(21, 20), Fr(11, 10), Fr(99, 100), Fr(101, 100)])
        q = (p[0] * lam, p[1] * lam)
        if q[0] <= 1 and q[1] <= 1:
            pts.append(q)
    return sym_hull(pts)


def gen_D2():
    pts = []
    for _ in range(random.randint(1, 4)):
        p = on_circle()
        perp = (-p[1], p[0])
        tau = Fr(random.randint(1, 30), 100)
        for sgn in (1, -1):
            q = (p[0] + sgn * tau * perp[0], p[1] + sgn * tau * perp[1])
            if 0 < q[0] <= 1 and 0 < q[1] <= 1:
                pts.append(q)
    for _ in range(random.randint(0, 3)):
        p = on_circle()
        lam = random.choice([Fr(1), Fr(97, 100), Fr(103, 100)])
        q = (p[0] * lam, p[1] * lam)
        if q[0] <= 1 and q[1] <= 1:
            pts.append(q)
    return sym_hull(pts)


def gen_D3():
    pts = []
    for (a, b, c) in random.sample(PYTH, random.randint(4, 14)):
        lam = 1 + Fr(random.randint(-30, 30), 1000)
        q = (Fr(a, c) * lam, Fr(b, c) * lam)
        if q[0] <= 1 and q[1] <= 1:
            pts.append(q)
    return sym_hull(pts)


def float_counts(V, K=20000, tol=1e-9):
    import math
    Vf = [(float(x), float(y)) for (x, y) in V]
    Ef = [(float(n[0]), float(n[1]), float(c)) for (_, _, n, c) in edges(V)]
    sh, sr = [], []
    for i in range(1, K):
        th = 0.5 * math.pi * i / K
        u = (math.cos(th), math.sin(th))
        hv = max(p[0] * u[0] + p[1] * u[1] for p in Vf) - 1.0
        rv = min(c / (nx * u[0] + ny * u[1]) for (nx, ny, c) in Ef if nx * u[0] + ny * u[1] > 0) - 1.0
        sh.append(0 if abs(hv) < tol else (1 if hv > 0 else -1))
        sr.append(0 if abs(rv) < tol else (1 if rv > 0 else -1))
    return count_changes(sh), count_changes(sr)


def main():
    lines = []
    total = 0
    agree, checked = 0, 0
    for _ in range(150):
        V = random.choice([gen_D1, gen_D3])()
        fh, fr = float_counts(V)
        checked += 1
        agree += int(fh == SQ_h(V) and fr == SQ_rho(V))
    lines.append(f"(validation) exact counts vs float sampling (20000 directions in Q): {agree}/{checked} polygons agree "
                 f"(both h and rho)")
    print(lines[-1], flush=True)
    for name, gen, ntr in (("D1 random in/on/out", gen_D1, 1500), ("D2 tangent edges", gen_D2, 1500),
                           ("D3 near-circular", gen_D3, 1500)):
        mism, hist, ex = 0, {}, []
        for _ in range(ntr):
            V = gen()
            sh, sr = SQ_h(V), SQ_rho(V)
            hist[sh] = hist.get(sh, 0) + 1
            if sh != sr:
                mism += 1
                ex.append((sh, sr, [(str(x), str(y)) for (x, y) in V]))
        total += mism
        lines.append(f"({name}) {ntr} doubly symmetric polygons with R=Z=1: {mism} mismatches of S_Q(h-1) vs S_Q(rho-1); "
                     f"histogram of S_Q(h-1) {dict(sorted(hist.items()))}")
        for e in ex[:3]:
            lines.append(f"    MISMATCH example {e}")
        print(lines[-1], flush=True)
    sq = sym_hull([(Fr(1), Fr(1))])
    lines.append(f"hand case unit square [-1,1]^2: S_Q(h-1)={SQ_h(sq)}, S_Q(rho-1)={SQ_rho(sq)}")
    dia = sym_hull([])
    lines.append(f"hand case diamond |x|+|y|<=1: S_Q(h-1)={SQ_h(dia)}, S_Q(rho-1)={SQ_rho(dia)}")
    oc = sym_hull([(Fr(3, 5), Fr(4, 5)), (Fr(4, 5), Fr(3, 5))])
    lines.append(f"hand case inscribed (vertices on the circle): S_Q(h-1)={SQ_h(oc)}, S_Q(rho-1)={SQ_rho(oc)}")
    mx = sym_hull([(Fr(3, 5) * Fr(11, 10), Fr(4, 5) * Fr(11, 10)), (Fr(4, 5) * Fr(9, 10), Fr(3, 5) * Fr(9, 10))])
    lines.append(f"hand case one vertex out, one in: S_Q(h-1)={SQ_h(mx)}, S_Q(rho-1)={SQ_rho(mx)}")
    lines.append(f"TOTAL mismatches: {total}")
    open(OUT, "w").write("\n".join(lines) + "\n")
    print("\n".join(lines[-5:]))


if __name__ == "__main__":
    main()
