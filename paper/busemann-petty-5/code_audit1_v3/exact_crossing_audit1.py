"""Paper audit 1 (version 3): independent exact test of the crossing lemma (Lemma 6.2) and of the quadrant version (Lemma 6.4).

Written from scratch for this audit (the hostile audit's exact_crossing.py was not read).

For convex polygons M, N with 0 in their interiors, given by rational vertices:
  h_P(u)      = max_v <v, u>                         (v over the vertices of P),
  1/rho_P(u)  = max_f <a_f, u> / b_f                 (facets <a_f, x> <= b_f, b_f > 0; the gauge of P).
So sgn(h_M - h_N) = sgn(D(V_M, V_N)) and sgn(rho_M - rho_N) = sgn(D(G_N, G_M)), where for finite sets A, B of rational vectors
D(A, B)(u) = max_{a in A} <a,u> - max_{b in B} <b,u>.  D is linear on every cone of the common refinement of the normal fans of
conv A and conv B (all cones have angle < pi), so on the cone spanned by u_a, u_b one has D(alpha u_a + beta u_b) =
alpha D(u_a) + beta D(u_b), and the exact sign pattern on the circle follows from the values at the rays.  Sampling one point of
every constant-sign piece gives S^-_cyc exactly (zeros discarded).  The open quadrant count S^-_Q is obtained in the same way
after adding the axis directions as rays.

Checks:  S_cyc(h_M - h_N) == S_cyc(rho_M - rho_N)                          (Lemma 6.2)
         for pairs symmetric in both axes: S_cyc = 4 S_Q for both differences and S_Q(h) == S_Q(rho)   (Lemma 6.4)
         the first half of the proof (Step 1): for an alternating witness set theta_1 < ... < theta_2p of h_M - h_N, the
         support points x_i (of M if h_M > h_N, of N otherwise; every vertex of the face is tried) lie outside the other body,
         rho_M - rho_N has the sign eps_i at x_i/|x_i|, and the directions are in strict cyclic order (Lemma 6.1).
Families: random lattice pairs; structured degenerate pairs (identical, shared edges, removed/added vertex, vertex of one on an
edge of the other, translates, rotations by Pythagorean angles, homotheties, -M, affine images); doubly symmetric pairs.
Run: python3 -B exact_crossing_audit1.py   (writes exact_crossing_audit1.txt next to this file; about one minute)
"""
import os
import random
from fractions import Fraction as Fr
from functools import cmp_to_key

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "exact_crossing_audit1.txt")


def cross(a, b):
    return a[0] * b[1] - a[1] * b[0]


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1]


def half(v):
    return 0 if (v[1] > 0 or (v[1] == 0 and v[0] > 0)) else 1


def cmp_dir(a, b):
    ha, hb = half(a), half(b)
    if ha != hb:
        return ha - hb
    c = cross(a, b)
    return -1 if c > 0 else (1 if c < 0 else 0)


def same_dir(a, b):
    return cross(a, b) == 0 and dot(a, b) > 0


def hull(points):
    pts = sorted(set((Fr(x), Fr(y)) for x, y in points))
    if len(pts) < 3:
        return pts
    lower, upper = [], []
    for p in pts:
        while len(lower) >= 2 and cross((lower[-1][0] - lower[-2][0], lower[-1][1] - lower[-2][1]),
                                        (p[0] - lower[-2][0], p[1] - lower[-2][1])) <= 0:
            lower.pop()
        lower.append(p)
    for p in reversed(pts):
        while len(upper) >= 2 and cross((upper[-1][0] - upper[-2][0], upper[-1][1] - upper[-2][1]),
                                        (p[0] - upper[-2][0], p[1] - upper[-2][1])) <= 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]          # counterclockwise, no collinear vertices


def interior_has_origin(V):
    m = len(V)
    if m < 3:
        return False
    for i in range(m):
        a, b = V[i], V[(i + 1) % m]
        if cross((b[0] - a[0], b[1] - a[1]), (-a[0], -a[1])) <= 0:
            return False
    return True


def edge_normals(V):
    m = len(V)
    return [(V[(i + 1) % m][1] - V[i][1], -(V[(i + 1) % m][0] - V[i][0])) for i in range(m)]


def gauge_vectors(V):
    """vertices a_f / b_f of the polar polygon (from the facets of V)."""
    out = []
    m = len(V)
    for i, n in enumerate(edge_normals(V)):
        b = dot(n, V[i])
        out.append((n[0] / b, n[1] / b))
    return out


def argmax(A, u):
    best, bi = None, None
    for i, a in enumerate(A):
        val = dot(a, u)
        if best is None or val > best:
            best, bi = val, i
    return bi


def rays_of(A):
    """outer normals of the edges of conv(A); A is in convex position (counterclockwise)."""
    return edge_normals(A)


def merged_rays(*ray_lists):
    rays = [r for L in ray_lists for r in L]
    rays.sort(key=cmp_to_key(cmp_dir))
    out = []
    for r in rays:
        if out and same_dir(out[-1], r):
            continue
        out.append(r)
    if len(out) > 1 and same_dir(out[0], out[-1]):
        out.pop()
    return out


def sgn(x):
    return (x > 0) - (x < 0)


def sample_signs(A, B, rays):
    """list of (ray_index, kind, sign): kind 'ray' at the ray, 'in' for interior samples of the cone after the ray."""
    samples = []
    m = len(rays)
    for i in range(m):
        ua, ub = rays[i], rays[(i + 1) % m]
        um = (ua[0] + ub[0], ua[1] + ub[1])
        assert cross(ua, ub) > 0                       # angle < pi
        a, b = A[argmax(A, um)], B[argmax(B, um)]
        d = (a[0] - b[0], a[1] - b[1])
        sa, sb = sgn(dot(d, ua)), sgn(dot(d, ub))
        samples.append((i, "ray", sa))
        if sa == 0 and sb == 0:
            samples.append((i, "in", 0))
        elif sa * sb < 0:
            samples.append((i, "in", sa))
            samples.append((i, "in", sb))
        else:
            samples.append((i, "in", sa if sa != 0 else sb))
    return samples


def count_changes(signs, cyclic):
    s = [x for x in signs if x != 0]
    if not s:
        return 0
    c = sum(1 for i in range(len(s) - 1) if s[i] != s[i + 1])
    if cyclic and s[-1] != s[0]:
        c += 1
    return c


def S_cyc(A, B):
    rays = merged_rays(rays_of(A), rays_of(B))
    return count_changes([x[2] for x in sample_signs(A, B, rays)], True)


def S_Q(A, B):
    rays = merged_rays(rays_of(A), rays_of(B), [(Fr(1), Fr(0)), (Fr(0), Fr(1))])
    i0 = next(i for i, r in enumerate(rays) if same_dir(r, (1, 0)))
    i1 = next(i for i, r in enumerate(rays) if same_dir(r, (0, 1)))
    assert i0 == 0
    seq = []
    for (i, kind, s) in sample_signs(A, B, rays):
        if i0 <= i < i1:
            if kind == "ray" and i == i0:
                continue
            seq.append(s)
    return count_changes(seq, False)


def h(V, u):
    return max(dot(v, u) for v in V)


def inv_rho(V, u):
    return max(dot(g, u) for g in gauge_vectors(V))


def step1_check(VM, VN):
    """first half of the proof of Lemma 6.2 on an explicit alternating witness set of h_M - h_N."""
    rays = merged_rays(rays_of(VM), rays_of(VN))
    pts = []
    for i, kind, s in sample_signs(VM, VN, rays):
        if s == 0:
            continue
        ua, ub = rays[i], rays[(i + 1) % len(rays)]
        if kind == "ray":
            u = ua
        else:
            # interior sample with the right sign: alpha u_a + beta u_b, choose a point near u_a or near u_b
            a, b = VM[argmax(VM, (ua[0] + ub[0], ua[1] + ub[1]))], VN[argmax(VN, (ua[0] + ub[0], ua[1] + ub[1]))]
            d = (a[0] - b[0], a[1] - b[1])
            u = None
            for (al, be) in ((1, Fr(1, 1000)), (Fr(1, 1000), 1), (1, 1)):
                cand = (al * ua[0] + be * ub[0], al * ua[1] + be * ub[1])
                if sgn(dot(d, cand)) == s:
                    u = cand
                    break
            assert u is not None
        pts.append((u, s))
    # keep one point per maximal block of equal signs (cyclic): alternating witness set
    if not pts:
        return 0, 0
    wit = [pts[0]]
    for p in pts[1:]:
        if p[1] != wit[-1][1]:
            wit.append(p)
    if len(wit) > 1 and wit[-1][1] == wit[0][1]:
        wit.pop()
    if len(wit) < 2:
        return 0, 0
    fails = 0
    GM, GN = gauge_vectors(VM), gauge_vectors(VN)
    # try every choice of support point (all vertices of the face) for every witness
    choices = []
    for u, s in wit:
        P, Q = (VM, VN) if s > 0 else (VN, VM)
        hu = h(P, u)
        face = [v for v in P if dot(v, u) == hu]
        choices.append((u, s, face, Q))
    for trial in range(4):
        dirs = []
        for (u, s, face, Q) in choices:
            x = face[trial % len(face)] if trial < 2 else face[-1 - (trial % len(face))]
            # x outside the other body: <x, u> > h_Q(u), so x not in Q
            if not dot(x, u) > h(Q, u):
                fails += 1
            # sign of rho_M - rho_N at the direction of x equals s  (compare gauges: rho_M > rho_N iff 1/rho_M < 1/rho_N)
            gm, gn = max(dot(g, x) for g in GM), max(dot(g, x) for g in GN)
            if sgn(gn - gm) != s:
                fails += 1
            dirs.append(x)
        # strict cyclic order of the directions x_i / |x_i| (same order as the witnesses, which are sorted by angle)
        order_ok = True
        q = len(dirs)
        for i in range(q):
            a, b = dirs[i], dirs[(i + 1) % q]
            if same_dir(a, b):
                order_ok = False
        # total winding: the directions, in the given order, must turn exactly once around the origin counterclockwise
        turns = 0
        for i in range(q):
            a, b = dirs[i], dirs[(i + 1) % q]
            if cmp_dir(b, a) < 0:
                turns += 1
        if not (order_ok and turns == 1):
            fails += 1
    return len(wit), fails


def rand_poly(rng, R, k):
    while True:
        P = hull([(rng.randint(-R, R), rng.randint(-R, R)) for _ in range(k)])
        if interior_has_origin(P):
            return P


def rand_sym_poly(rng, R, k):
    while True:
        q = [(rng.randint(1, R), rng.randint(0, R)) for _ in range(k)] + [(rng.randint(1, R), 0), (0, rng.randint(1, R))]
        pts = []
        for x, y in q:
            pts += [(x, y), (-x, y), (x, -y), (-x, -y)]
        P = hull(pts)
        if interior_has_origin(P):
            return P


def rotate(P, c, s):
    return hull([(c * x - s * y, s * x + c * y) for x, y in P])


def main():
    rng = random.Random(910)
    lines = []
    total_mismatch = 0
    total_step1_fail = 0
    hist = {}

    def test_pair(VM, VN, tag, stats):
        nonlocal total_mismatch, total_step1_fail
        sh = S_cyc(VM, VN)
        sr = S_cyc(gauge_vectors(VN), gauge_vectors(VM))
        stats["n"] += 1
        hist[sh] = hist.get(sh, 0) + 1
        if sh != sr:
            stats["mis"] += 1
            total_mismatch += 1
            if len(stats["ex"]) < 3:
                stats["ex"].append((tag, VM, VN, sh, sr))
        w, f = step1_check(VM, VN)
        if w != sh:
            stats["wit"] += 1
        stats["f1"] += f
        total_step1_fail += f
        return sh, sr

    # (A) random lattice pairs
    st = dict(n=0, mis=0, f1=0, wit=0, ex=[])
    for _ in range(3000):
        R = rng.choice([2, 3, 5, 8, 13])
        test_pair(rand_poly(rng, R, rng.randint(3, 12)), rand_poly(rng, R, rng.randint(3, 12)), "A", st)
    lines.append(f"(A) random lattice pairs: {st['n']} pairs, mismatches S_cyc(h_M-h_N) vs S_cyc(rho_M-rho_N): {st['mis']}, "
                 f"Step-1 failures: {st['f1']}, witness-count discrepancies: {st['wit']}")

    # (B) structured degenerate pairs
    st = dict(n=0, mis=0, f1=0, wit=0, ex=[])
    kinds = {}
    for _ in range(600):
        M = rand_poly(rng, rng.choice([3, 5, 8]), rng.randint(4, 10))
        m = len(M)
        cands = []
        cands.append(("identical", M))
        # remove a vertex (shares all other edges), if 0 stays inside
        for i in range(m):
            N = hull([M[j] for j in range(m) if j != i])
            if interior_has_origin(N):
                cands.append(("removed vertex", N))
                break
        # add a vertex just outside an edge
        i = rng.randrange(m)
        a, b = M[i], M[(i + 1) % m]
        n = (b[1] - a[1], -(b[0] - a[0]))
        mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        cands.append(("added vertex", hull(M + [(mid[0] + n[0] / 7, mid[1] + n[1] / 7)])))
        # vertex of N on an edge of M: inscribed polygon through edge midpoints, then a vertex of M kept
        ins = [((M[j][0] + M[(j + 1) % m][0]) / 2, (M[j][1] + M[(j + 1) % m][1]) / 2) for j in range(m)]
        cands.append(("edge midpoints", hull(ins)))
        cands.append(("midpoints + one vertex", hull(ins + [M[0]])))
        # shared edge, crossing elsewhere
        cands.append(("shared edge + random", hull([a, b] + [(rng.randint(-6, 6), rng.randint(-6, 6)) for _ in range(5)])))
        # translates, homotheties, -M, rotations by Pythagorean angles, affine images
        t = (Fr(rng.randint(-3, 3), 11), Fr(rng.randint(-3, 3), 11))
        cands.append(("translate", hull([(x + t[0], y + t[1]) for x, y in M])))
        lam = Fr(rng.randint(5, 15), 10)
        cands.append(("homothety", hull([(lam * x, lam * y) for x, y in M])))
        cands.append(("-M", hull([(-x, -y) for x, y in M])))
        c, s = rng.choice([(Fr(3, 5), Fr(4, 5)), (Fr(4, 5), Fr(3, 5)), (Fr(5, 13), Fr(12, 13)), (Fr(12, 13), Fr(5, 13)),
                           (Fr(20, 29), Fr(21, 29)), (Fr(119, 169), Fr(120, 169))])
        cands.append(("rotation", rotate(M, c, s)))
        A = ((1 + Fr(rng.randint(-3, 3), 10), Fr(rng.randint(-3, 3), 10)), (Fr(rng.randint(-3, 3), 10), 1 + Fr(rng.randint(-3, 3), 10)))
        cands.append(("affine", hull([(A[0][0] * x + A[0][1] * y, A[1][0] * x + A[1][1] * y) for x, y in M])))
        for kind, N in cands:
            if len(N) >= 3 and interior_has_origin(N):
                sh, sr = test_pair(M, N, kind, st)
                kinds[kind] = kinds.get(kind, 0) + 1
    lines.append(f"(B) structured degenerate pairs: {st['n']} pairs, mismatches: {st['mis']}, Step-1 failures: {st['f1']}, "
                 f"witness-count discrepancies: {st['wit']}; kinds {dict(sorted(kinds.items()))}")

    # (C) doubly symmetric pairs: quadrant version
    st = dict(n=0, mis=0, f1=0, wit=0, ex=[])
    qmis = q4 = 0
    hq = {}
    for _ in range(1500):
        R = rng.choice([3, 5, 9, 17])
        VM, VN = rand_sym_poly(rng, R, rng.randint(1, 5)), rand_sym_poly(rng, R, rng.randint(1, 5))
        sh, sr = test_pair(VM, VN, "C", st)
        qh = S_Q(VM, VN)
        qr = S_Q(gauge_vectors(VN), gauge_vectors(VM))
        hq[qh] = hq.get(qh, 0) + 1
        if qh != qr:
            qmis += 1
        if sh != 4 * qh or sr != 4 * qr:
            q4 += 1
    total_mismatch += qmis + q4
    lines.append(f"(C) doubly symmetric pairs: {st['n']} pairs, cyclic mismatches: {st['mis']}, quadrant mismatches "
                 f"S_Q(h_M-h_N) vs S_Q(rho_M-rho_N): {qmis}, violations of S_cyc = 4 S_Q: {q4}, Step-1 failures: {st['f1']}; "
                 f"histogram of S_Q: {dict(sorted(hq.items()))}")

    # (D) hand cases
    sq = hull([(1, 1), (-1, 1), (-1, -1), (1, -1)])
    hand = [("square vs rotated square (3,4,5)", sq, rotate(sq, Fr(3, 5), Fr(4, 5))),
            ("square vs diamond with vertices on the square's edges", sq, hull([(1, 0), (0, 1), (-1, 0), (0, -1)])),
            ("square vs diamond |x|+|y|<=2 (touching at vertices of the square)", sq, hull([(2, 0), (0, 2), (-2, 0), (0, -2)])),
            ("square vs rectangle sharing two edges", sq, hull([(2, 1), (-2, 1), (-2, -1), (2, -1)])),
            ("triangle vs -triangle", hull([(2, -1), (-1, 2), (-1, -1)]), hull([(-2, 1), (1, -2), (1, 1)])),
            ("identical", sq, sq)]
    for name, VM, VN in hand:
        sh = S_cyc(VM, VN)
        sr = S_cyc(gauge_vectors(VN), gauge_vectors(VM))
        if sh != sr:
            total_mismatch += 1
        lines.append(f"  hand case '{name}': S_cyc(h diff) = {sh}, S_cyc(rho diff) = {sr}")

    lines.insert(0, f"histogram of S_cyc over (A)-(C): {dict(sorted(hist.items()))}")
    lines.append(f"TOTAL mismatches: {total_mismatch}; TOTAL Step-1 failures: {total_step1_fail}")
    open(OUT, "w").write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
