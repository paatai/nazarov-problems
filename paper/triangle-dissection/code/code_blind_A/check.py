#!/usr/bin/env python3
"""Exact checker for a claimed member of F_bary(s,n) or F_unit(s,n).

Input JSON: {"s":..,"kind":"bary"|"unit","pieces":[[tri,...],...],"isos":[[M,t],...]} where every triangle is a list
of 3 vertices in lattice coordinates multiplied by 6 (integers), and iso i is x -> M x + t (lattice coordinates,
t integer) claimed to map piece 0 onto piece i.
Everything is converted to Cartesian coordinates in Q(sqrt3) and checked exactly:
  (a) the reference units of Delta_s (built independently from the definition) lie in Delta_s, have the right
      area, are pairwise interior-disjoint, and their areas add up to area(Delta_s)  => they tile Delta_s;
  (b) the pieces use only reference units and partition the set of units, all pieces of equal size;
  (c) every iso is an isometry (A^T A = I), maps the lattice onto itself, and maps piece 0 onto piece i.
"""
import sys, json
from fractions import Fraction as Fr


class Q3:
    """a + b*sqrt(3), a, b rational."""
    __slots__ = ("a", "b")

    def __init__(self, a, b=0):
        self.a = Fr(a)
        self.b = Fr(b)

    def __add__(s, o):
        o = o if isinstance(o, Q3) else Q3(o)
        return Q3(s.a + o.a, s.b + o.b)

    __radd__ = __add__

    def __sub__(s, o):
        o = o if isinstance(o, Q3) else Q3(o)
        return Q3(s.a - o.a, s.b - o.b)

    def __neg__(s):
        return Q3(-s.a, -s.b)

    def __mul__(s, o):
        o = o if isinstance(o, Q3) else Q3(o)
        return Q3(s.a * o.a + 3 * s.b * o.b, s.a * o.b + s.b * o.a)

    __rmul__ = __mul__

    def __eq__(s, o):
        o = o if isinstance(o, Q3) else Q3(o)
        return s.a == o.a and s.b == o.b

    def __hash__(s):
        return hash((s.a, s.b))

    def sign(s):
        a, b = s.a, s.b
        if a >= 0 and b >= 0:
            return 0 if (a == 0 and b == 0) else 1
        if a <= 0 and b <= 0:
            return -1
        # opposite signs: compare a^2 with 3 b^2
        d = a * a - 3 * b * b
        if a > 0:
            return 1 if d > 0 else -1
        return -1 if d > 0 else 1

    def __repr__(s):
        return "(%s+%s*r3)" % (s.a, s.b)


R3H = Q3(0, Fr(1, 2))  # sqrt3/2


def cart(p6):
    """lattice coords*6 (integers) -> exact Cartesian point."""
    a, b = Fr(p6[0], 6), Fr(p6[1], 6)
    return (Q3(a + b / 2), Q3(0, b / 2))


def cross(o, p, q):
    return (p[0] - o[0]) * (q[1] - o[1]) - (p[1] - o[1]) * (q[0] - o[0])


def area2(T):
    return cross(T[0], T[1], T[2])


def ccw(T):
    return T if area2(T).sign() > 0 else (T[0], T[2], T[1])


def interiors_disjoint(T1, T2):
    """Two nondegenerate triangles have disjoint interiors iff some edge line separates them (weakly)."""
    for A, B in ((ccw(T1), ccw(T2)), (ccw(T2), ccw(T1))):
        for i in range(3):
            o, p = A[i], A[(i + 1) % 3]
            if all(cross(o, p, q).sign() <= 0 for q in B):
                return True
    return False


def reference_units(s, kind):
    """Units of Delta_s built directly in Cartesian coordinates."""
    e1 = (Q3(1), Q3(0))
    e2 = (Q3(Fr(1, 2)), R3H)

    def P(a, b):
        return (e1[0] * a + e2[0] * b, e1[1] * a + e2[1] * b)

    tris = []
    for j in range(s):            # row j: up cells i=0..s-1-j, down cells i=0..s-2-j
        for i in range(s - j):
            tris.append((P(i, j), P(i + 1, j), P(i, j + 1)))
        for i in range(s - 1 - j):
            tris.append((P(i + 1, j), P(i, j + 1), P(i + 1, j + 1)))
    if kind == "unit":
        return tris
    out = []
    third = Fr(1, 3)
    for V in tris:
        C = ((V[0][0] + V[1][0] + V[2][0]) * third, (V[0][1] + V[1][1] + V[2][1]) * third)
        for a in range(3):
            for b in range(3):
                if a != b:
                    E = ((V[a][0] + V[b][0]) * Fr(1, 2), (V[a][1] + V[b][1]) * Fr(1, 2))
                    out.append((V[a], E, C))
    return out


def in_triangle_s(p, s):
    # Delta_s: y >= 0, sqrt3 x - y >= 0, sqrt3 (s - x) - y >= 0
    x, y = p
    r3 = Q3(0, 1)
    return y.sign() >= 0 and (r3 * x - y).sign() >= 0 and (r3 * (Q3(s) - x) - y).sign() >= 0


def check_reference(s, kind):
    ref = reference_units(s, kind)
    unit_area2 = Q3(0, Fr(1, 2)) if kind == "unit" else Q3(0, Fr(1, 12))   # twice the area
    for T in ref:
        assert all(in_triangle_s(p, s) for p in T)
        a2 = area2(T)
        a2 = a2 if a2.sign() > 0 else -a2
        assert a2 == unit_area2, (T, a2)
    total2 = unit_area2 * len(ref)
    assert total2 == Q3(0, Fr(s * s, 2)), "areas do not add up"
    # pairwise interior-disjointness. Prefilter: every unit lies within distance 1 of its centroid, so units whose
    # centroids are more than 2 apart are disjoint; the float error (~1e-15) is far below the margin 0.5 used.
    def fl(q):
        return float(q.a) + float(q.b) * 3 ** 0.5
    cen = [(sum(fl(p[0]) for p in T) / 3, sum(fl(p[1]) for p in T) / 3) for T in ref]
    m = len(ref)
    exact_pairs = 0
    for i in range(m):
        for j in range(i + 1, m):
            if (cen[i][0] - cen[j][0]) ** 2 + (cen[i][1] - cen[j][1]) ** 2 > 2.5 ** 2:
                continue
            exact_pairs += 1
            if not interiors_disjoint(ref[i], ref[j]):
                raise AssertionError("overlap %d %d" % (i, j))
    return ref


def key(T):
    return frozenset(T)


def lattice_to_cart_iso(M, t):
    """x -> M x + t in lattice coords  ==>  X -> A X + b in Cartesian coordinates, exactly."""
    # B = [e1 e2] = [[1, 1/2],[0, sqrt3/2]];  A = B M B^{-1}
    B = [[Q3(1), Q3(Fr(1, 2))], [Q3(0), R3H]]
    Binv = [[Q3(1), Q3(0, Fr(-1, 3))], [Q3(0), Q3(0, Fr(2, 3))]]  # inverse of B
    I2 = [[sum((B[i][k] * Binv[k][j] for k in range(2)), Q3(0)) for j in range(2)] for i in range(2)]
    assert I2 == [[Q3(1), Q3(0)], [Q3(0), Q3(1)]]
    BM = [[sum((B[i][k] * M[k][j] for k in range(2)), Q3(0)) for j in range(2)] for i in range(2)]
    A = [[sum((BM[i][k] * Binv[k][j] for k in range(2)), Q3(0)) for j in range(2)] for i in range(2)]
    b = (B[0][0] * t[0] + B[0][1] * t[1], B[1][0] * t[0] + B[1][1] * t[1])
    return A, b


def in_lattice(p):
    # p = a e1 + b e2 with a, b integers  <=>  y = b sqrt3/2, x = a + b/2
    x, y = p
    if x.b != 0 or y.a != 0:
        return False
    b = y.b * 2
    a = x.a - b / 2
    return b.denominator == 1 and a.denominator == 1


def apply(A, b, p):
    return (A[0][0] * p[0] + A[0][1] * p[1] + b[0], A[1][0] * p[0] + A[1][1] * p[1] + b[1])


def check(data, ref=None):
    s, kind = data["s"], data["kind"]
    if ref is None:
        ref = check_reference(s, kind)
    refset = {key(T) for T in ref}
    pieces = [[tuple(cart(p) for p in tri) for tri in piece] for piece in data["pieces"]]
    n = len(pieces)
    sizes = {len(P) for P in pieces}
    assert len(sizes) == 1, "pieces of different sizes"
    seen = set()
    for P in pieces:
        for T in P:
            kT = key(T)
            assert kT in refset, "not a unit of Delta_s"
            assert kT not in seen, "unit used twice"
            seen.add(kT)
    assert seen == refset, "pieces do not cover Delta_s"
    P0 = [key(T) for T in pieces[0]]
    for i, (M, t) in enumerate(data["isos"]):
        A, b = lattice_to_cart_iso(M, t)
        AtA = [[sum((A[k][r] * A[k][c] for k in range(2)), Q3(0)) for c in range(2)] for r in range(2)]
        assert AtA == [[Q3(1), Q3(0)], [Q3(0), Q3(1)]], "not an isometry"
        assert in_lattice(b) and in_lattice(apply(A, (Q3(0), Q3(0)), (Q3(1), Q3(0)))) and \
            in_lattice(apply(A, (Q3(0), Q3(0)), (Q3(Fr(1, 2)), R3H))), "not in G"
        img = {frozenset(apply(A, b, p) for p in T) for T in P0}
        assert img == {key(T) for T in pieces[i]}, "iso %d does not map piece 0 onto piece %d" % (i, i)
    return dict(s=s, kind=kind, n=n, units_per_piece=sizes.pop(), units=len(refset), ok=True)


if __name__ == "__main__":
    for path in sys.argv[1:]:
        with open(path) as f:
            data = json.load(f)
        print(path, check(data))
