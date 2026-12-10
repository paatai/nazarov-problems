"""R1 check on convex polygons in exact rational arithmetic.

For convex polygons M, N with integer vertices and 0 in both interiors we compute the exact cyclic sign patterns of
h_M - h_N and rho_M - rho_N on S^1 and compare the numbers of cyclic sign changes.

Exactness.  On an open arc of directions containing no edge normal of M or N, h_M(u) = <a,u>, h_N(u) = <b,u> for fixed
vertices a, b, so h_M - h_N = <a-b,u> vanishes only at u = +-(a-b)^perp.  On an open arc containing no vertex direction of M or
N, rho_M(u) = h_i/<n_i,u> and rho_N(u) = h'_j/<n'_j,u> for fixed edges, and rho_M - rho_N has the sign of
<h_i n'_j - h'_j n_i, u>, which vanishes only at +-(h_i n'_j - h'_j n_i)^perp.  We take the union of all these directions over
all pairs (a superset of the true breakpoints), add the 8 directions k*pi/4, sort exactly by angle, and evaluate the sign at
one direction strictly inside each gap (d_i + d_{i+1}; all gaps are < pi).  Both functions are positively homogeneous of
some degree, so signs at non-unit vectors are the signs at the unit vectors.  The function has no zero inside a gap, so the
list of signs at the gap representatives is the full cyclic sign pattern (zeros at isolated directions are discarded by
definition, and a gap where the function vanishes identically gives 0, also discarded).
"""
from fractions import Fraction as Fr
from functools import cmp_to_key
import math
import random
import sys


def cross(a, b):
    return a[0] * b[1] - a[1] * b[0]


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1]


def half(v):
    return 0 if (v[1] > 0 or (v[1] == 0 and v[0] > 0)) else 1


def angle_cmp(a, b):
    ha, hb = half(a), half(b)
    if ha != hb:
        return ha - hb
    c = cross(a, b)
    return -1 if c > 0 else (1 if c < 0 else 0)


def primitive(v):
    """Canonical primitive integer vector in the direction of the rational vector v != 0."""
    x, y = Fr(v[0]), Fr(v[1])
    den = x.denominator * y.denominator // math.gcd(x.denominator, y.denominator)
    xi, yi = int(x * den), int(y * den)
    g = math.gcd(abs(xi), abs(yi))
    return (xi // g, yi // g)


def hull(points):
    """Strict convex hull (no collinear vertices), counterclockwise, Andrew's monotone chain."""
    pts = sorted(set(points))
    if len(pts) < 3:
        return pts

    def build(seq):
        out = []
        for p in seq:
            while len(out) >= 2 and cross((out[-1][0] - out[-2][0], out[-1][1] - out[-2][1]),
                                          (p[0] - out[-2][0], p[1] - out[-2][1])) <= 0:
                out.pop()
            out.append(p)
        return out

    lower = build(pts)
    upper = build(reversed(pts))
    return lower[:-1] + upper[:-1]


class Polygon:
    def __init__(self, verts):
        self.v = verts
        m = len(verts)
        self.n, self.h = [], []
        for i in range(m):
            a, b = verts[i], verts[(i + 1) % m]
            e = (b[0] - a[0], b[1] - a[1])
            nrm = (e[1], -e[0])  # outer normal for a ccw polygon
            self.n.append(nrm)
            self.h.append(dot(nrm, a))
        self.ok = len(verts) >= 3 and all(hh > 0 for hh in self.h)  # 0 in the interior

    def supp(self, u):
        return max(dot(p, u) for p in self.v)

    def rad(self, u):
        best = None
        for nrm, hh in zip(self.n, self.h):
            d = dot(nrm, u)
            if d > 0:
                val = Fr(hh, 1) / d
                if best is None or val < best:
                    best = val
        return best


def sign(x):
    return (x > 0) - (x < 0)


def cyclic_changes(signs):
    s = [x for x in signs if x != 0]
    if len(s) < 2:
        return 0
    return sum(1 for i in range(len(s)) if s[i] != s[(i + 1) % len(s)])


def sorted_dirs(dirs):
    base = [(1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (-1, -1), (0, -1), (1, -1)]
    uniq = {primitive(d) for d in list(dirs) + base if d[0] != 0 or d[1] != 0}
    return sorted(uniq, key=cmp_to_key(angle_cmp))


def gap_reps(ds):
    reps = []
    for i in range(len(ds)):
        a, b = ds[i], ds[(i + 1) % len(ds)]
        # scale to comparable lengths so that a+b is safely inside the cone (any positive combination is)
        reps.append((a[0] + b[0], a[1] + b[1]))
    return reps


def counts(M, N):
    # support function difference
    dirs_h = list(M.n) + list(N.n)
    for a in M.v:
        for b in N.v:
            c = (a[0] - b[0], a[1] - b[1])
            if c != (0, 0):
                dirs_h += [(-c[1], c[0]), (c[1], -c[0])]
    ds = sorted_dirs(dirs_h)
    sh = [sign(M.supp(u) - N.supp(u)) for u in gap_reps(ds)]
    # radial function difference
    dirs_r = list(M.v) + list(N.v)
    for ni, hi in zip(M.n, M.h):
        for nj, hj in zip(N.n, N.h):
            c = (hi * nj[0] - hj * ni[0], hi * nj[1] - hj * ni[1])
            if c != (0, 0):
                dirs_r += [(-c[1], c[0]), (c[1], -c[0])]
    ds = sorted_dirs(dirs_r)
    sr = [sign(M.rad(u) - N.rad(u)) for u in gap_reps(ds)]
    return cyclic_changes(sh), cyclic_changes(sr)


def rand_poly(rng, box, npts):
    while True:
        pts = [(rng.randint(-box, box), rng.randint(-box, box)) for _ in range(npts)]
        P = Polygon(hull(pts))
        if P.ok:
            return P


def circle_poly(rng, r, m, jitter):
    pts = []
    for i in range(m):
        t = 2 * math.pi * i / m + rng.uniform(-0.3, 0.3) / m
        rr = r + rng.uniform(-jitter, jitter)
        pts.append((round(rr * math.cos(t)), round(rr * math.sin(t))))
    return Polygon(hull(pts))


def perturb(rng, P, k, amp):
    v = list(P.v)
    for _ in range(k):
        i = rng.randrange(len(v))
        v[i] = (v[i][0] + rng.randint(-amp, amp), v[i][1] + rng.randint(-amp, amp))
    return Polygon(hull(v))


def share(rng, P, extra, box):
    v = [p for p in P.v if rng.random() < 0.6]
    v += [(rng.randint(-box, box), rng.randint(-box, box)) for _ in range(extra)]
    return Polygon(hull(v))


def main(ntests=4000, seed=12345):
    rng = random.Random(seed)
    hist = {}
    fails = []
    kinds = ["random", "circles", "perturb", "shared", "nested", "scaled", "symmetric"]
    per_kind = {k: 0 for k in kinds}
    for t in range(ntests):
        kind = kinds[t % len(kinds)]
        if kind == "random":
            M, N = rand_poly(rng, 12, rng.randint(3, 14)), rand_poly(rng, 12, rng.randint(3, 14))
        elif kind == "circles":
            r1 = rng.uniform(20, 60)
            M = circle_poly(rng, r1, rng.randint(6, 30), 3)
            N = circle_poly(rng, r1 * rng.uniform(0.9, 1.1), rng.randint(6, 30), 3)
        elif kind == "perturb":
            M = rand_poly(rng, 15, rng.randint(5, 16))
            N = perturb(rng, M, rng.randint(1, 4), 3)
        elif kind == "shared":
            M = rand_poly(rng, 15, rng.randint(5, 16))
            N = share(rng, M, rng.randint(0, 4), 15)
        elif kind == "nested":
            M = rand_poly(rng, 15, rng.randint(5, 16))
            N = Polygon(hull(list(M.v) + [(rng.randint(-20, 20), rng.randint(-20, 20)) for _ in range(rng.randint(1, 3))]))
        elif kind == "scaled":
            M = rand_poly(rng, 8, rng.randint(4, 12))
            s = rng.choice([2, 3])
            N = Polygon(hull([(s * p[0] + rng.randint(-2, 2), s * p[1] + rng.randint(-2, 2)) for p in M.v]))
            M = Polygon(hull([(s * p[0], s * p[1]) for p in M.v]))
        else:  # symmetric in both axes, compared with an axis-symmetric polygon
            q = [(rng.randint(1, 20), rng.randint(1, 20)) for _ in range(rng.randint(2, 6))] + [(rng.randint(1, 20), 0), (0, rng.randint(1, 20))]
            M = Polygon(hull([(sx * a, sy * b) for a, b in q for sx in (1, -1) for sy in (1, -1)]))
            q = [(rng.randint(1, 20), rng.randint(1, 20)) for _ in range(rng.randint(2, 6))] + [(rng.randint(1, 20), 0), (0, rng.randint(1, 20))]
            N = Polygon(hull([(sx * a, sy * b) for a, b in q for sx in (1, -1) for sy in (1, -1)]))
        if not (M.ok and N.ok):
            continue
        ch, cr = counts(M, N)
        per_kind[kind] += 1
        hist[(ch, cr)] = hist.get((ch, cr), 0) + 1
        if ch != cr:
            fails.append((kind, M.v, N.v, ch, cr))
    print("tests per kind:", per_kind)
    print("histogram {(S-(h_M-h_N), S-(rho_M-rho_N)): count}:")
    for key in sorted(hist):
        print("  ", key, hist[key])
    print("failures:", len(fails))
    for f in fails[:5]:
        print(f)
    return len(fails)


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 4000
    sys.exit(1 if main(n) else 0)
