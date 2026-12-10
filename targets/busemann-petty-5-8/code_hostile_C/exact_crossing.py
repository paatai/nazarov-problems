"""Hostile audit C: EXACT tests of the crossing lemma (constructor C, Lemma 1.1) and its quadrant version (Lemma 1.2).

For convex polygons with rational vertices and 0 in the interior, both
    h_M - h_N   (support functions, 1-homogeneous)   and   rho_M - rho_N   (radial functions, (-1)-homogeneous)
have, on each cone of the common refinement of the relevant fans, the sign of a LINEAR form in the (unnormalised) direction:
    h:   on a cone where the maximising vertices are v (of M) and w (of N):  sign(<v - w, u>);
    rho: on a cone where the hit edges are e (of M, <n_e,x> = c_e) and f (of N):  sign(c_e <n_f,u> - c_f <n_e,u>).
The cones have opening < pi, so the sign pattern on the closed cone is determined by the two edge values and one interior
value (any positive combination). The cyclic sign sequence [F(b_0), F(b_0+b_1), F(b_1), ...] therefore gives S^-_cyc EXACTLY
(Fractions / Python integers, no tolerance).  Everything is exact, including tangencies, shared edges and shared vertices.

Tests:
 (E1) Lemma 1.1 on random lattice polygons (many coincidences) and on structured degenerate pairs.
 (E2) The mechanism of Step 1 itself: for every exact alternating witness set (u_j) of h_M - h_N, the support points x_j
      (in M for odd j, in N for even j) satisfy x_j not in the other body, rho_M(theta_j) - rho_N(theta_j) has the predicted
      sign, all x_j are pairwise distinct, and theta_j are in strict counterclockwise cyclic order.
 (E3) Quadrant version for pairs of polygons symmetric in both axes (the reflection argument of Lemma 1.2 does not use that
      N is a disc): S^-_Q(h_M - h_N) = S^-_Q(rho_M - rho_N), Q the open first quadrant, and S^-_cyc = 4 S^-_Q.
Run: nice -n 10 python3 exact_crossing.py   (writes exact_crossing.txt)
"""
import random
from fractions import Fraction as Fr
from functools import cmp_to_key

random.seed(20261210)


def cross(a, b):
    return a[0] * b[1] - a[1] * b[0]


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1]


def half(a):
    return 0 if (a[1] > 0 or (a[1] == 0 and a[0] > 0)) else 1


def angle_cmp(a, b):
    ha, hb = half(a), half(b)
    if ha != hb:
        return -1 if ha < hb else 1
    c = cross(a, b)
    return -1 if c > 0 else (1 if c < 0 else 0)


def same_dir(a, b):
    return cross(a, b) == 0 and dot(a, b) > 0


def hull(points):
    """exact convex hull (Andrew), ccw, no collinear points"""
    P = sorted(set(points))
    if len(P) < 3:
        return P
    lo, up = [], []
    for p in P:
        while len(lo) >= 2 and cross((lo[-1][0] - lo[-2][0], lo[-1][1] - lo[-2][1]), (p[0] - lo[-2][0], p[1] - lo[-2][1])) <= 0:
            lo.pop()
        lo.append(p)
    for p in reversed(P):
        while len(up) >= 2 and cross((up[-1][0] - up[-2][0], up[-1][1] - up[-2][1]), (p[0] - up[-2][0], p[1] - up[-2][1])) <= 0:
            up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]


class Poly:
    def __init__(self, V):
        self.V = [(Fr(x), Fr(y)) for x, y in V]
        m = len(self.V)
        self.E = []      # (n, c): <n, x> <= c, outward normal n (unnormalised), c > 0
        for i in range(m):
            a, b = self.V[i], self.V[(i + 1) % m]
            n = (b[1] - a[1], a[0] - b[0])
            c = dot(n, a)
            assert c > 0, "0 must be interior"
            self.E.append((n, c))

    def h(self, u):
        return max(dot(v, u) for v in self.V)

    def rho(self, t):
        best = None
        for n, c in self.E:
            d = dot(n, t)
            if d > 0:
                r = c / d
                best = r if best is None or r < best else best
        return best

    def contains(self, x):
        return all(dot(n, x) <= c for n, c in self.E)

    def support_points(self, u):
        hv = self.h(u)
        return [v for v in self.V if dot(v, u) == hv]


def sign(x):
    return (x > 0) - (x < 0)


def sorted_dirs(dirs):
    out = []
    for d in sorted(dirs, key=cmp_to_key(angle_cmp)):
        if not out or not same_dir(out[-1], d):
            out.append(d)
    if len(out) > 1 and same_dir(out[0], out[-1]):
        out.pop()
    return out


def cyc_changes(seq):
    s = [x for x in seq if x != 0]
    if not s:
        return 0
    return sum(1 for i in range(len(s)) if s[i] != s[i - 1])


def lin_changes(seq):
    s = [x for x in seq if x != 0]
    return sum(1 for i in range(1, len(s)) if s[i] != s[i - 1])


def check_fan(b):
    for i in range(len(b)):
        a, c = b[i], b[(i + 1) % len(b)]
        assert cross(a, c) > 0, "fan cone of opening >= pi"


def fan_h(M, N):
    b = sorted_dirs([n for n, _ in M.E] + [n for n, _ in N.E])
    check_fan(b)
    return b


def fan_rho(M, N):
    b = sorted_dirs(list(M.V) + list(N.V))
    check_fan(b)
    return b


def seq_on_fan(F, b):
    """cyclic sign sequence: value at each breakpoint and at one interior point of each cone"""
    out = []
    for i in range(len(b)):
        a, c = b[i], b[(i + 1) % len(b)]
        out.append(sign(F(a)))
        out.append(sign(F((a[0] + c[0], a[1] + c[1]))))
    return out


def S_cyc_h(M, N):
    return cyc_changes(seq_on_fan(lambda u: M.h(u) - N.h(u), fan_h(M, N)))


def S_cyc_rho(M, N):
    return cyc_changes(seq_on_fan(lambda t: M.rho(t) - N.rho(t), fan_rho(M, N)))


def quadrant_seq(F, b):
    """open first quadrant: breakpoints strictly inside, plus the axis directions as cone boundaries (exact)."""
    e1, e2 = (Fr(1), Fr(0)), (Fr(0), Fr(1))
    inner = [d for d in b if d[0] > 0 and d[1] > 0]
    pts = [e1] + inner + [e2]
    out = []
    if F(e1) != 0:
        out.append(sign(F(e1)))           # values just inside Q near e1
    for i in range(len(pts) - 1):
        a, c = pts[i], pts[i + 1]
        if i > 0:
            out.append(sign(F(a)))
        out.append(sign(F((a[0] + c[0], a[1] + c[1]))))
    if F(e2) != 0:
        out.append(sign(F(e2)))
    return out


def S_Q_h(M, N):
    b = fan_h(M, N) + [(Fr(1), Fr(0)), (Fr(0), Fr(1))]
    return lin_changes(quadrant_seq(lambda u: M.h(u) - N.h(u), sorted_dirs(b)))


def S_Q_rho(M, N):
    b = fan_rho(M, N) + [(Fr(1), Fr(0)), (Fr(0), Fr(1))]
    return lin_changes(quadrant_seq(lambda t: M.rho(t) - N.rho(t), sorted_dirs(b)))


# ---------------------------------------------------------------- Step-1 mechanism ----------------------------------------
def witnesses_h(M, N):
    """exact alternating witness set of maximal length for h_M - h_N: one direction per maximal sign run"""
    b = fan_h(M, N)
    cand = []
    for i in range(len(b)):
        a, c = b[i], b[(i + 1) % len(b)]
        cand += [a, (a[0] + c[0], a[1] + c[1])]
    F = lambda u: M.h(u) - N.h(u)
    vals = [(u, sign(F(u))) for u in cand if F(u) != 0]
    if not vals:
        return []
    # rotate so that we start at a sign change
    k = next((i for i in range(len(vals)) if vals[i][1] != vals[i - 1][1]), None)
    if k is None:
        return []
    vals = vals[k:] + vals[:k]
    runs = []
    for u, s in vals:
        if not runs or runs[-1][1] != s:
            runs.append((u, s))
    if len(runs) > 1 and runs[0][1] == runs[-1][1]:
        runs.pop()
    return runs


def check_step1(M, N):
    runs = witnesses_h(M, N)
    if not runs:
        return True, 0
    if runs[0][1] < 0:                 # odd j <-> h_M > h_N
        runs = runs[1:] + runs[:1]
    xs, ths = [], []
    for j, (u, s) in enumerate(runs):
        A, B = (M, N) if s > 0 else (N, M)
        x = A.support_points(u)[0]      # a support point (any)
        assert dot(x, u) == max(M.h(u), N.h(u))
        if B.contains(x):
            return False, "x_j in other body"
        d = M.rho(x) - N.rho(x)        # theta_j = x/|x| (homogeneity: sign of rho_M - rho_N at direction x)
        if sign(d) != s:
            return False, "rho sign"
        if A.rho(x) != 1:               # |x_j| = rho_A(theta_j): rho_A(x) = 1 for x on the boundary of A
            return False, "x_j not on boundary of A"
        xs.append(x)
    if len(set(xs)) != len(xs):
        return False, "repeated support point"
    order = sorted(range(len(xs)), key=cmp_to_key(lambda i, j: angle_cmp(xs[i], xs[j])))
    r = order.index(0)
    order = order[r:] + order[:r]
    if order != list(range(len(xs))):
        return False, "cyclic order"
    return True, len(xs)


# ---------------------------------------------------------------- generators ----------------------------------------------
def lattice_poly(R=4, npts=None):
    while True:
        k = npts or random.randint(3, 9)
        P = [(random.randint(-R, R), random.randint(-R, R)) for _ in range(k)]
        H = hull(P)
        if len(H) < 3:
            continue
        try:
            return Poly(H)
        except AssertionError:
            continue


def sym_poly(R=4):
    while True:
        k = random.randint(1, 4)
        P = [(random.randint(0, R), random.randint(0, R)) for _ in range(k)]
        P += [(random.randint(1, R), 0), (0, random.randint(1, R))]
        Q = P + [(-x, y) for x, y in P] + [(x, -y) for x, y in P] + [(-x, -y) for x, y in P]
        H = hull(Q)
        if len(H) < 3:
            continue
        try:
            return Poly(H)
        except AssertionError:
            continue


def affine(Pl, A, t=(0, 0)):
    V = [(A[0][0] * x + A[0][1] * y + t[0], A[1][0] * x + A[1][1] * y + t[1]) for x, y in Pl.V]
    if A[0][0] * A[1][1] - A[0][1] * A[1][0] < 0:
        V = V[::-1]
    return Poly(hull(V))


out = []


def P_(s):
    out.append(s)
    print(s, flush=True)


# (E1)+(E2) random lattice pairs
hist, bad, bad2, nstep = {}, 0, 0, 0
for trial in range(4000):
    M, N = lattice_poly(R=random.choice([2, 3, 4, 6])), lattice_poly(R=random.choice([2, 3, 4, 6]))
    a, b = S_cyc_h(M, N), S_cyc_rho(M, N)
    hist[b] = hist.get(b, 0) + 1
    if a != b:
        bad += 1
        P_(f"  MISMATCH lattice: S_h={a} S_rho={b} M={M.V} N={N.V}")
    ok, info = check_step1(M, N)
    if not ok:
        bad2 += 1
        P_(f"  STEP-1 FAILURE ({info}) M={M.V} N={N.V}")
    else:
        nstep += info > 0
P_(f"(E1) random lattice polygon pairs (coordinates in [-R,R], R in {{2,3,4,6}}): 4000 pairs, {bad} mismatches of "
   f"S_cyc(h_M-h_N) vs S_cyc(rho_M-rho_N); histogram {dict(sorted(hist.items()))}")
P_(f"(E2) Step-1 mechanism (support points outside the other body, predicted rho signs, distinct points, strict cyclic order): "
   f"{bad2} failures; {nstep} pairs with a nonempty witness set")

# structured degenerate pairs
cases = 0
bad = 0
bad2 = 0
for trial in range(1500):
    M = lattice_poly(R=random.choice([3, 4, 6]))
    kind = trial % 6
    try:
        if kind == 0:      # N = M with one extra lattice point (shared edges / collinear extensions)
            V = [(int(x), int(y)) for x, y in M.V] + [(random.randint(-6, 6), random.randint(-6, 6))]
            N = Poly(hull(V))
        elif kind == 1:    # N = M cut by a half-plane through a vertex or along an edge line, plus scaling
            V = [(int(x), int(y)) for x, y in M.V]
            i = random.randrange(len(V))
            V2 = V[:i] + V[i + 1:]
            N = Poly(hull(V2 + [(0, 1), (1, 0), (-1, 0), (0, -1)]))
        elif kind == 2:    # N = affine image of M fixing 0 (shared vertices possible)
            A = [[random.choice([1, 2, Fr(1, 2), Fr(3, 2)]), random.choice([0, 0, 1, -1, Fr(1, 2)])],
                 [random.choice([0, 0, 1, -1]), random.choice([1, 2, Fr(1, 2), Fr(2, 3)])]]
            N = affine(M, A)
        elif kind == 3:    # N = small translate of M (0 stays interior)
            t = (Fr(random.randint(-2, 2), 4), Fr(random.randint(-2, 2), 4))
            N = affine(M, [[1, 0], [0, 1]], t)
        elif kind == 4:    # N = rotation by 90 degrees of M (lattice-exact)
            N = affine(M, [[0, -1], [1, 0]])
        else:              # N = M itself, or M with some vertices pushed out radially (shared vertices, tangencies)
            if random.random() < 0.25:
                N = affine(M, [[1, 0], [0, 1]])
            else:
                V = [(int(x), int(y)) for x, y in M.V]
                N = Poly(hull([(f * x, f * y) for (x, y), f in zip(V, [random.choice([1, 1, 2, 3]) for _ in V])]))
    except AssertionError:
        continue
    cases += 1
    a, b = S_cyc_h(M, N), S_cyc_rho(M, N)
    if a != b:
        bad += 1
        P_(f"  MISMATCH structured kind {kind}: S_h={a} S_rho={b} M={M.V} N={N.V}")
    ok, info = check_step1(M, N)
    bad2 += not ok
P_(f"(E1') structured degenerate pairs (extra vertex / removed vertex / affine image / translate / rotation / identical): "
   f"{cases} pairs, {bad} mismatches, {bad2} Step-1 failures")

# (E3) doubly symmetric pairs, quadrant version
histq, bad, bad4 = {}, 0, 0
for trial in range(3000):
    M, N = sym_poly(R=random.choice([2, 3, 4, 5])), sym_poly(R=random.choice([2, 3, 4, 5]))
    qh, qr = S_Q_h(M, N), S_Q_rho(M, N)
    ch, cr = S_cyc_h(M, N), S_cyc_rho(M, N)
    histq[qr] = histq.get(qr, 0) + 1
    if qh != qr:
        bad += 1
        P_(f"  QUADRANT MISMATCH S_Q(h)={qh} S_Q(rho)={qr} M={M.V} N={N.V}")
    if ch != 4 * qh or cr != 4 * qr:
        bad4 += 1
        P_(f"  CYC != 4 QUADRANT: cyc h {ch}, rho {cr}; quadrant h {qh}, rho {qr}; M={M.V} N={N.V}")
P_(f"(E3) doubly symmetric lattice polygon pairs: 3000 pairs, {bad} mismatches S_Q(h_M-h_N) vs S_Q(rho_M-rho_N), "
   f"{bad4} violations of S_cyc = 4 S_Q; histogram of S_Q {dict(sorted(histq.items()))}")


# (E1b)/(E3b) richer crossing patterns: near-circular lattice polygons of large radius
def round_poly(R, k, sym=False):
    import math
    while True:
        P = []
        for _ in range(k):
            t = random.uniform(0, math.pi / 2 if sym else 2 * math.pi)
            r = R * random.uniform(0.85, 1.15)
            P.append((round(r * math.cos(t)), round(r * math.sin(t))))
        if sym:
            P += [(round(R * random.uniform(0.9, 1.1)), 0), (0, round(R * random.uniform(0.9, 1.1)))]
            P = P + [(-x, y) for x, y in P] + [(x, -y) for x, y in P] + [(-x, -y) for x, y in P]
        H = hull(P)
        if len(H) >= 3:
            try:
                return Poly(H)
            except AssertionError:
                pass


histb, bad, bad2 = {}, 0, 0
for trial in range(1500):
    R = random.choice([20, 50, 200])
    M, N = round_poly(R, random.randint(6, 25)), round_poly(R, random.randint(6, 25))
    a, b = S_cyc_h(M, N), S_cyc_rho(M, N)
    histb[b] = histb.get(b, 0) + 1
    bad += a != b
    ok, info = check_step1(M, N)
    bad2 += not ok
P_(f"(E1b) near-circular lattice polygons (radius 20-200, 6-25 random vertices): 1500 pairs, {bad} mismatches, {bad2} Step-1 "
   f"failures; histogram {dict(sorted(histb.items()))}")
histq, bad, bad4 = {}, 0, 0
for trial in range(1500):
    R = random.choice([20, 50, 200])
    M, N = round_poly(R, random.randint(2, 8), sym=True), round_poly(R, random.randint(2, 8), sym=True)
    qh, qr = S_Q_h(M, N), S_Q_rho(M, N)
    ch, cr = S_cyc_h(M, N), S_cyc_rho(M, N)
    histq[qr] = histq.get(qr, 0) + 1
    bad += qh != qr
    bad4 += (ch != 4 * qh) or (cr != 4 * qr)
P_(f"(E3b) near-circular doubly symmetric lattice polygons: 1500 pairs, {bad} quadrant mismatches, {bad4} violations of "
   f"S_cyc = 4 S_Q; histogram of S_Q {dict(sorted(histq.items()))}")

# hand-made worst cases
hand = {
    "square vs rotated square (8 crossings)": (Poly([(1, -1), (1, 1), (-1, 1), (-1, -1)]),
                                               Poly([(Fr(13, 10), 0), (0, Fr(13, 10)), (Fr(-13, 10), 0), (0, Fr(-13, 10))])),
    "square vs diamond touching at vertices": (Poly([(1, -1), (1, 1), (-1, 1), (-1, -1)]),
                                               Poly([(2, 0), (0, 2), (-2, 0), (0, -2)])),
    "square vs square sharing two edges": (Poly([(1, -1), (1, 1), (-1, 1), (-1, -1)]),
                                           Poly([(1, -1), (1, 1), (-2, 1), (-2, -1)])),
    "hexagon vs triangle (vertex on edge)": (Poly([(2, 0), (1, 2), (-1, 2), (-2, 0), (-1, -2), (1, -2)]),
                                             Poly([(3, -2), (0, 4), (-3, -2)])),
    "triangle vs -triangle": (Poly(hull([(2, -1), (0, 2), (-2, -1)])), Poly(hull([(-2, 1), (2, 1), (0, -2)]))),
}
for name, (M, N) in hand.items():
    P_(f"  hand case '{name}': S_cyc(h diff)={S_cyc_h(M, N)}, S_cyc(rho diff)={S_cyc_rho(M, N)}, "
       f"Step-1 check {check_step1(M, N)}")
open("exact_crossing.txt", "w").write("\n".join(out) + "\n")
