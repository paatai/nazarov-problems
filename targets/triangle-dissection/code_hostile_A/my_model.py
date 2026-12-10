"""Hostile audit A: an encoding of F_unit(s,n) / F_bary(s,n) written from scratch (shares no code with code_A/).

Geometry: integer coordinates (u, v) with Euclidean point (u/12, v*sqrt3/12); lattice point a e1 + b e2 -> (12a+6b, 6b).
Delta_s = triangle (0,0), (12s,0), (6s,6s); its cells are found by scanning a window of grid cells and keeping those
with all three vertices in the closed triangle.  No D6 matrices are used: the candidate isometries are the affine maps
sending the ordered frame (vertex, midpoint, centre) of one tile of Delta_s onto that of another (bary mode), or one
cell of Delta_s onto another under each of the 6 vertex bijections (unit mode).  Such a map sends a triangle onto a
congruent triangle with corresponding vertices, so it is an isometry (checked exactly: Gram matrix), and it lies in p6m.
Maps are deduplicated by their exact matrix and translation.

Encoding: x_a (unit a in S), u_g (g(S) is a piece), z_{g,a} <-> u_g & x_a; u_g & x_a -> g(a) in Delta; every unit is
covered exactly once (clause + recursive 2-product at-most-one); |S| = N/n and sum u_g = n by a hand-written totalizer;
u_id = 1; symmetry breaking x_{a1} = 1 for a unit a1 at the corner (12s, 0) (code_A uses the corner 0).
usage: python3 my_model.py s n mode out.cnf
"""
import sys
import time
from fractions import Fraction as Fr


def lat(a, b):
    return (12 * a + 6 * b, 6 * b)


def inside(p, s):
    u, v = p
    return v >= 0 and v <= u and u + v <= 12 * s


def cells(s):
    out = []
    for a in range(-2, s + 2):
        for b in range(-2, s + 2):
            up = (lat(a, b), lat(a + 1, b), lat(a, b + 1))
            dn = (lat(a + 1, b), lat(a, b + 1), lat(a + 1, b + 1))
            for c in (up, dn):
                if all(inside(p, s) for p in c):
                    out.append(c)
    return out


def tiles_of(c):
    out = []
    C = (sum(p[0] for p in c) // 3, sum(p[1] for p in c) // 3)
    for i in range(3):
        for j in range(3):
            if i != j:
                V, W = c[i], c[j]
                out.append((V, ((V[0] + W[0]) // 2, (V[1] + W[1]) // 2), C))
    return out


def inv_frame(src):
    p0, p1, p2 = src
    a11, a21 = Fr(p1[0] - p0[0]), Fr(p1[1] - p0[1])
    a12, a22 = Fr(p2[0] - p0[0]), Fr(p2[1] - p0[1])
    det = a11 * a22 - a12 * a21
    return p0, (a22 / det, -a12 / det, -a21 / det, a11 / det)


def affine_from(fr, dst):
    """exact affine map with src[k] -> dst[k]; fr = inv_frame(src). Returned as integers (2L, t)."""
    p0, (i11, i12, i21, i22) = fr
    q0, q1, q2 = dst
    b11, b21 = q1[0] - q0[0], q1[1] - q0[1]
    b12, b22 = q2[0] - q0[0], q2[1] - q0[1]
    L = (b11 * i11 + b12 * i21, b11 * i12 + b12 * i22, b21 * i11 + b22 * i21, b21 * i12 + b22 * i22)
    t = (q0[0] - L[0] * p0[0] - L[1] * p0[1], q0[1] - L[2] * p0[0] - L[3] * p0[1])
    L2 = tuple(2 * e for e in L)
    assert all(e.denominator == 1 for e in L2) and all(e.denominator == 1 for e in t)
    return tuple(int(e) for e in L2) + tuple(int(e) for e in t)


def app(g, p):
    a = g[0] * p[0] + g[1] * p[1]
    b = g[2] * p[0] + g[3] * p[1]
    assert a % 2 == 0 and b % 2 == 0
    return (a // 2 + g[4], b // 2 + g[5])


def is_isometry(g):
    # Euclidean X = u/12, Y = v sqrt3/12; L = g[:4]/2 must satisfy L^T diag(1,3) L = diag(1,3)
    l11, l12, l21, l22 = g[:4]
    return (l11 * l11 + 3 * l21 * l21 == 4 and l12 * l12 + 3 * l22 * l22 == 12 and l11 * l12 + 3 * l21 * l22 == 0)


IDENT = (2, 0, 0, 2, 0, 0)


class Inst:
    def __init__(self, s, n, mode):
        self.s, self.n, self.mode = s, n, mode
        cl = cells(s)
        assert len(cl) == s * s
        units = [t for c in cl for t in tiles_of(c)] if mode == "bary" else cl
        if mode == "bary":
            assert len(units) == 6 * s * s
        self.units = units
        key = {frozenset(t): i for i, t in enumerate(units)}
        assert len(key) == len(units)
        G = {}
        if mode == "bary":
            for ti in units:
                fr = inv_frame(ti)
                for tj in units:
                    G[affine_from(fr, tj)] = 1
        else:
            perms = [(0, 1, 2), (1, 2, 0), (2, 0, 1), (0, 2, 1), (2, 1, 0), (1, 0, 2)]
            for ci in units:
                fr = inv_frame(ci)
                for cj in units:
                    for pm in perms:
                        G[affine_from(fr, tuple(cj[k] for k in pm))] = 1
        self.G = list(G)
        assert all(is_isometry(g) for g in self.G)
        assert IDENT in G
        self.img = []
        for g in self.G:
            self.img.append([key.get(frozenset(app(g, p) for p in t)) for t in units])
        N = len(units)
        self.N = N
        assert N % n == 0
        self.size = N // n
        corner = (12 * s, 0)
        if mode == "bary":
            self.a1 = next(i for i, t in enumerate(units) if t[0] == corner and t[1][1] == 0)
        else:
            self.a1 = next(i for i, c in enumerate(units) if corner in c)


class CNFW:
    def __init__(self):
        self.nv = 0
        self.cl = []

    def new(self):
        self.nv += 1
        return self.nv

    def add(self, c):
        self.cl.append(c)

    def amo(self, lits):
        m = len(lits)
        if m <= 1:
            return
        if m <= 5:
            for i in range(m):
                for j in range(i + 1, m):
                    self.add([-lits[i], -lits[j]])
            return
        p = 1
        while p * p < m:
            p += 1
        q = (m + p - 1) // p
        r = [self.new() for _ in range((m + q - 1) // q)]
        c = [self.new() for _ in range(q)]
        for k, l in enumerate(lits):
            self.add([-l, r[k // q]])
            self.add([-l, c[k % q]])
        self.amo(r)
        self.amo(c)

    def totalizer(self, lits, k):
        """unary outputs o (o[i-1] <-> sum >= i), len(o) = min(len(lits), k+1)."""
        cap = k + 1

        def build(ls):
            if len(ls) == 1:
                return [ls[0]], 1
            h = len(ls) // 2
            A, na = build(ls[:h])
            B, nb = build(ls[h:])
            m = min(na + nb, cap)
            R = [self.new() for _ in range(m)]
            p, q = len(A), len(B)
            for i in range(p + 1):
                for j in range(q + 1):
                    if i + j == 0:
                        continue
                    c = [R[min(i + j, m) - 1]]
                    if i:
                        c.append(-A[i - 1])
                    if j:
                        c.append(-B[j - 1])
                    self.add(c)
            for i in range(p + 1):
                for j in range(q + 1):
                    t = i + j + 1
                    if t > m:
                        continue
                    if (i == p and na > p) or (j == q and nb > q):
                        continue
                    c = [-R[t - 1]]
                    if i < p:
                        c.append(A[i])
                    if j < q:
                        c.append(B[j])
                    self.add(c)
            return R, na + nb
        o, _ = build(list(lits))
        return o

    def equals(self, lits, k):
        assert 0 <= k <= len(lits)
        o = self.totalizer(lits, k)
        if k >= 1:
            self.add([o[k - 1]])
        if k + 1 <= len(o):
            self.add([-o[k]])

    def write(self, path):
        with open(path, "w") as f:
            f.write(f"p cnf {self.nv} {len(self.cl)}\n")
            for c in self.cl:
                f.write(" ".join(map(str, c)) + " 0\n")


def encode(I, corner=True):
    W = CNFW()
    x = [W.new() for _ in range(I.N)]
    u = [W.new() for _ in range(len(I.G))]
    cover = [[] for _ in range(I.N)]
    for gi, g in enumerate(I.G):
        row = I.img[gi]
        for a in range(I.N):
            b = row[a]
            if b is None:
                W.add([-u[gi], -x[a]])
            elif g == IDENT:
                cover[b].append(x[a])
            else:
                z = W.new()
                W.add([-z, u[gi]])
                W.add([-z, x[a]])
                W.add([z, -u[gi], -x[a]])
                cover[b].append(z)
    for b in range(I.N):
        W.add(list(cover[b]))
        W.amo(cover[b])
    W.equals(x, I.size)
    W.equals(u, I.n)
    W.add([u[I.G.index(IDENT)]])
    if corner:
        W.add([x[I.a1]])
    return W, x, u


def decode_and_check(I, x, u, model):
    """verify a SAT witness directly: the pieces g(S) are inside Delta and partition its units."""
    S = [a for a in range(I.N) if model.get(x[a], False)]
    F = [gi for gi in range(len(I.G)) if model.get(u[gi], False)]
    assert len(F) == I.n and len(S) == I.size
    seen = [0] * I.N
    for gi in F:
        for a in S:
            b = I.img[gi][a]
            assert b is not None
            seen[b] += 1
    assert all(c == 1 for c in seen)
    return S, F


if __name__ == "__main__":
    s, n, mode, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4]
    t0 = time.time()
    I = Inst(s, n, mode)
    W, x, u = encode(I)
    W.write(out)
    print(f"[mine] s={s} n={n} mode={mode} units={I.N} |G'|={len(I.G)} vars={W.nv} clauses={len(W.cl)} "
          f"({time.time()-t0:.1f}s) -> {out}", flush=True)
