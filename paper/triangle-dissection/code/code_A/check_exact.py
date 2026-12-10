"""Independent exact checker for a dissection of an equilateral triangle into n congruent pieces.

Input JSON (as written by sat_model.solution_record): pieces = lists of triangles; every triangle = 3 points given in
lattice coordinates scaled by 6; isometries = (m, lx, ly).  This checker uses only the conversion
    (x, y)  ->  ( (x + y/2)/6 , (sqrt3/2) y / 6 )      (Cartesian, exact in Q(sqrt3))
and the matrices R = [[0,-1],[1,1]], F = [[1,1],[0,-1]] (lattice basis) to build the Cartesian isometries.
Everything else (areas, disjointness, containment, congruence) is recomputed in exact arithmetic in Q(sqrt3).

Checks:
 (1) every triangle is non-degenerate and has its vertices in the closed triangle Delta of side s;
 (2) every piece has area area(Delta)/n and the total area is area(Delta);
 (3) all triangles (of all pieces) have pairwise disjoint interiors (exact separating-axis test);
 (4) for every i, phi_i is an isometry (orthogonal linear part) and phi_i maps the triangles of piece 1 onto the
     triangles of piece i (equality of finite sets of triangles, vertices compared exactly).
(1)-(3) imply that the union of the pieces is exactly Delta (closed sets; complement relatively open of measure 0).
"""
import json
import sys
from fractions import Fraction as Fr
from itertools import combinations


class Q3:
    """a + b*sqrt(3), a, b rational."""
    __slots__ = ("a", "b")

    def __init__(self, a, b=0):
        self.a = Fr(a)
        self.b = Fr(b)

    def __add__(self, o):
        o = o if isinstance(o, Q3) else Q3(o)
        return Q3(self.a + o.a, self.b + o.b)

    __radd__ = __add__

    def __neg__(self):
        return Q3(-self.a, -self.b)

    def __sub__(self, o):
        o = o if isinstance(o, Q3) else Q3(o)
        return Q3(self.a - o.a, self.b - o.b)

    def __rsub__(self, o):
        return Q3(o) - self

    def __mul__(self, o):
        o = o if isinstance(o, Q3) else Q3(o)
        return Q3(self.a * o.a + 3 * self.b * o.b, self.a * o.b + self.b * o.a)

    __rmul__ = __mul__

    def sign(self):
        a, b = self.a, self.b
        if a >= 0 and b >= 0:
            return 0 if (a == 0 and b == 0) else 1
        if a <= 0 and b <= 0:
            return -1
        # opposite signs: compare a^2 and 3 b^2
        if a > 0:   # b < 0
            return 1 if a * a > 3 * b * b else (-1 if a * a < 3 * b * b else 0)
        return 1 if 3 * b * b > a * a else (-1 if 3 * b * b < a * a else 0)

    def __eq__(self, o):
        o = o if isinstance(o, Q3) else Q3(o)
        return self.a == o.a and self.b == o.b

    def __hash__(self):
        return hash((self.a, self.b))

    def __repr__(self):
        return f"{self.a}+{self.b}*sqrt3"


SQ3 = Q3(0, 1)
HALF = Fr(1, 2)


def cart(p):
    x, y = Fr(p[0]), Fr(p[1])
    return (Q3((x + y / 2) / 6), Q3(0, y / 12))


def cross(o, p, q):
    return (p[0] - o[0]) * (q[1] - o[1]) - (p[1] - o[1]) * (q[0] - o[0])


def area2(t):
    return cross(t[0], t[1], t[2])   # twice the signed area


def interiors_disjoint(t1, t2):
    """two non-degenerate triangles have disjoint interiors iff some edge line separates them (closed sides)."""
    for A, B in ((t1, t2), (t2, t1)):
        o = 1 if area2(A).sign() > 0 else -1
        for i in range(3):
            P, Qp = A[i], A[(i + 1) % 3]
            # inner side of edge PQ is where o*cross(P,Q,X) > 0; separating if all vertices of B have o*cross <= 0
            if all((cross(P, Qp, X) * o).sign() <= 0 for X in B):
                return True
    return False


def lattice_mats():
    R = ((0, -1), (1, 1))
    F = ((1, 1), (0, -1))

    def mm(A, B):
        return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
    I = ((1, 0), (0, 1))
    mats = []
    M = I
    for k in range(6):
        mats.append(M)
        M = mm(R, M)
    M = F
    for k in range(6):
        mats.append(M)
        M = mm(R, M)
    return mats


def cart_isometry(g):
    """Cartesian (Q, t) with x -> Q x + t, from lattice data g = (m, lx, ly)."""
    m, lx, ly = g
    M = lattice_mats()[m]
    # B = [[1, 1/2],[0, sqrt3/2]],  B^{-1} = [[1, -sqrt3/3],[0, 2 sqrt3/3]]
    B = ((Q3(1), Q3(HALF)), (Q3(0), Q3(0, HALF)))
    Bi = ((Q3(1), Q3(0, Fr(-1, 3))), (Q3(0), Q3(0, Fr(2, 3))))

    def mm(A, C):
        return tuple(tuple(A[i][0] * C[0][j] + A[i][1] * C[1][j] for j in range(2)) for i in range(2))
    Mq = tuple(tuple(Q3(M[i][j]) for j in range(2)) for i in range(2))
    Qm = mm(mm(B, Mq), Bi)
    t = cart((lx, ly))
    return Qm, t


def apply_iso(Qm, t, p):
    return (Qm[0][0] * p[0] + Qm[0][1] * p[1] + t[0], Qm[1][0] * p[0] + Qm[1][1] * p[1] + t[1])


def check(rec, verbose=True):
    s, n = rec["s"], rec["n"]
    pieces = [[tuple(cart(p) for p in tri) for tri in piece] for piece in rec["pieces"]]
    assert len(pieces) == n, "wrong number of pieces"
    A_delta2 = Q3(0, Fr(s * s, 2))          # twice the area of Delta = sqrt3/2 * s^2
    Dv = (cart((0, 0)), cart((6 * s, 0)), cart((0, 6 * s)))
    # (1)
    for piece in pieces:
        for t in piece:
            assert area2(t).sign() != 0, "degenerate triangle"
            for X in t:
                for i in range(3):
                    assert cross(Dv[i], Dv[(i + 1) % 3], X).sign() >= 0, "vertex outside Delta"
    # (2)
    tot = Q3(0)
    for piece in pieces:
        a = Q3(0)
        for t in piece:
            v = area2(t)
            a = a + (v if v.sign() > 0 else -v)
        assert a * n == A_delta2, f"piece area wrong: {a}"
        tot = tot + a
    assert tot == A_delta2
    # (3)
    tris = [t for piece in pieces for t in piece]

    def fbox(t):
        xs = [float(p[0].a) + float(p[0].b) * 3 ** 0.5 for p in t]
        ys = [float(p[1].a) + float(p[1].b) * 3 ** 0.5 for p in t]
        return min(xs), max(xs), min(ys), max(ys)
    boxes = [fbox(t) for t in tris]
    eps = 1e-9
    npairs = 0
    for i, j in combinations(range(len(tris)), 2):
        bi, bj = boxes[i], boxes[j]
        if bi[1] < bj[0] - eps or bj[1] < bi[0] - eps or bi[3] < bj[2] - eps or bj[3] < bi[2] - eps:
            continue   # boxes separated by a positive float margin -> interiors certainly disjoint
        npairs += 1
        assert interiors_disjoint(tris[i], tris[j]), f"overlap between triangles {i},{j}"
    # (4)
    def tri_key(t):
        return frozenset((p[0].a, p[0].b, p[1].a, p[1].b) for p in t)
    base = set(tri_key(t) for t in pieces[0])
    assert len(base) == len(pieces[0])
    assert len(rec["isometries"]) == n, "wrong number of isometries"
    for i, g in enumerate(rec["isometries"]):
        Qm, t = cart_isometry(g)
        # orthogonality
        for a in range(2):
            for b in range(2):
                dot = Qm[0][a] * Qm[0][b] + Qm[1][a] * Qm[1][b]
                assert dot == Q3(1 if a == b else 0), "not orthogonal"
        img = set(tri_key(tuple(apply_iso(Qm, t, p) for p in tri)) for tri in pieces[0])
        tgt = set(tri_key(tri) for tri in pieces[i])
        assert img == tgt, f"phi_{i}(P_1) != P_{i}"
    if verbose:
        print(f"VALID: s={s}, n={n}, {len(tris)} triangles, {npairs} close pairs tested exactly; "
              f"areas exact; union = Delta; all pieces congruent to piece 1 via explicit isometries")
    return True


if __name__ == "__main__":
    rec = json.load(open(sys.argv[1]))
    check(rec)
