# Curated by Paata Ivanisvili
# Independent exact check of the computations in Sections 7.2, 7.3 (Lemma 7.2) and 8.4 (Lemma 8.5), and of all parametrisations
# in Sections 6-8.  Own arithmetic: K = Q(2cos20) (basis 1,c,c^2, c^3 = 3c+1), K = Q(sqrt2,sqrt3), L = Q(zeta_8).
import itertools
from fractions import Fraction as Fr
from math import gcd
import mpmath as mp


class Alg:                                             # element of a commutative algebra given by structure constants
    __slots__ = ("v", "T")

    def __init__(s, v, T):
        s.v, s.T = tuple(Fr(x) for x in v), T

    def _c(s, o):
        return o if isinstance(o, Alg) else Alg([o] + [0] * (len(s.v) - 1), s.T)

    def __add__(s, o):
        o = s._c(o)
        return Alg([a + b for a, b in zip(s.v, o.v)], s.T)
    __radd__ = __add__

    def __neg__(s):
        return Alg([-a for a in s.v], s.T)

    def __sub__(s, o):
        return s + (-s._c(o))

    def __rsub__(s, o):
        return s._c(o) - s

    def __mul__(s, o):
        o = s._c(o)
        r = [Fr(0)] * len(s.v)
        for i, a in enumerate(s.v):
            if a:
                for j, b in enumerate(o.v):
                    if b:
                        for k, t in s.T[i][j]:
                            r[k] += a * b * t
        return Alg(r, s.T)
    __rmul__ = __mul__

    def zero(s):
        return not any(s.v)

    def matrix(s):
        n = len(s.v)
        cols = [(s * Alg([int(i == j) for i in range(n)], s.T)).v for j in range(n)]
        return [[cols[j][i] for j in range(n)] for i in range(n)]

    def norm(s):
        return det(s.matrix())

    def inv(s):
        n = len(s.v)
        M = [r + [Fr(int(i == 0))] for i, r in enumerate(s.matrix())]
        for c in range(n):
            p = next(i for i in range(c, n) if M[i][c] != 0)
            M[c], M[p] = M[p], M[c]
            M[c] = [x / M[c][c] for x in M[c]]
            for i in range(n):
                if i != c and M[i][c]:
                    f = M[i][c]
                    M[i] = [x - f * y for x, y in zip(M[i], M[c])]
        return Alg([r[-1] for r in M], s.T)


def det(M):
    M = [list(r) for r in M]
    n, d = len(M), Fr(1)
    for c in range(n):
        p = next((i for i in range(c, n) if M[i][c] != 0), None)
        if p is None:
            return Fr(0)
        if p != c:
            M[c], M[p] = M[p], M[c]
            d = -d
        d *= M[c][c]
        for i in range(c + 1, n):
            f = M[i][c] / M[c][c]
            M[i] = [x - f * y for x, y in zip(M[i], M[c])]
    return d


T3 = [[None] * 3 for _ in range(3)]                    # powers of c = 2cos20: c^3 = 3c+1, c^4 = 3c^2+c
P3 = {0: [(0, 1)], 1: [(1, 1)], 2: [(2, 1)], 3: [(0, 1), (1, 3)], 4: [(1, 1), (2, 3)]}
for i in range(3):
    for j in range(3):
        T3[i][j] = P3[i + j]
sq = [1, 2, 3, 6]
T4 = [[None] * 4 for _ in range(4)]                    # sqrt(a)sqrt(b) = g sqrt(ab/g^2)
for i, a in enumerate(sq):
    for j, b in enumerate(sq):
        g = gcd(a, b)
        T4[i][j] = [(sq.index(a * b // (g * g)), g)]
T8 = [[[((i + j) % 4, 1 if i + j < 4 else -1)] for j in range(4)] for i in range(4)]
T16 = [[[(4 * k1 + k2, t1 * t2) for k1, t1 in T4[i // 4][j // 4] for k2, t2 in T8[i % 4][j % 4]] for j in range(16)] for i in range(16)]

c20 = Alg([0, 1, 0], T3)                               # 2cos20


def cos20(m):                                          # cos(20m)
    a, b = Alg([2, 0, 0], T3), c20
    for _ in range(abs(m)):
        a, b = b, c20 * b - a
    return a * Fr(1, 2)


s20 = (1 + 2 * cos20(2)).inv()                         # sin20/sin60 = 1/(1+2cos40)


def sin20(m):                                          # sin(20m)/sin60
    sg, m = (1, m) if m >= 0 else (-1, -m)
    a, b = Alg([0, 0, 0], T3), s20
    for _ in range(m):
        a, b = b, c20 * b - a
    return a * sg


R2, R3, R6 = Alg([0, 1, 0, 0], T4), Alg([0, 0, 1, 0], T4), Alg([0, 0, 0, 1], T4)
one4 = Alg([1, 0, 0, 0], T4)
C15 = {0: one4, 1: (R6 + R2) * Fr(1, 4), 2: R3 * Fr(1, 2), 3: R2 * Fr(1, 2), 4: one4 * Fr(1, 2), 5: (R6 - R2) * Fr(1, 4), 6: one4 * 0}


def cos15(m):
    m %= 24
    if m > 12:
        m = 24 - m
    return C15[m] if m <= 6 else -C15[12 - m]


def sin15(m):                                          # sin(15m)/sin60
    return cos15(6 - m) * R3 * Fr(2, 3)


mp.mp.dps = 40
for m in range(-20, 20):                               # self-test of the tables
    cv, rt = 2 * mp.cos(mp.pi / 9), [1, mp.sqrt(2), mp.sqrt(3), mp.sqrt(6)]
    e3 = lambda x: sum(mp.mpf(a.numerator) / a.denominator * cv ** i for i, a in enumerate(x.v))
    e4 = lambda x: sum(mp.mpf(a.numerator) / a.denominator * r for r, a in zip(rt, x.v))
    d = mp.pi / 180
    assert abs(e3(cos20(m)) - mp.cos(20 * m * d)) < 1e-30 and abs(e3(sin20(m)) - mp.sin(20 * m * d) / mp.sin(60 * d)) < 1e-30
    assert abs(e4(cos15(m)) - mp.cos(15 * m * d)) < 1e-30 and abs(e4(sin15(m)) - mp.sin(15 * m * d) / mp.sin(60 * d)) < 1e-30


def only23(q):
    q = Fr(q)
    if q == 0:
        return False
    for x in (abs(q.numerator), q.denominator):
        for p in (2, 3):
            while x % p == 0:
                x //= p
        if x != 1:
            return False
    return True


def polygon(angles, unit):                             # directions (multiples of unit), closing equations over K, area form
    k, dirs = len(angles), [0]
    for a in angles[1:]:
        dirs.append(dirs[-1] + 180 // unit - a // unit)
    co, si = (cos20, sin20) if unit == 20 else (cos15, sin15)
    eq = [[co(d) for d in dirs], [si(d) for d in dirs]]

    def A(v, w):                                       # symmetric bilinear form with A(v,v) = area/(sqrt3/4)
        r = eq[0][0] * 0
        for i in range(k):
            for j in range(i + 1, k):
                r = r + (v[i] * w[j] + w[i] * v[j]) * si(dirs[j] - dirs[i]) * Fr(1, 2)
        return r
    return dirs, eq, A


def kernel(eqs):                                       # basis of the kernel; also the norms of the pivots
    n = len(eqs[0])
    M, piv, r, pn = [list(e) for e in eqs], [], 0, []
    for c in range(n):
        p = next((i for i in range(r, len(M)) if not M[i][c].zero()), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        pn.append(M[r][c].norm())
        iv = M[r][c].inv()
        M[r] = [x * iv for x in M[r]]
        for i in range(len(M)):
            if i != r and not M[i][c].zero():
                f = M[i][c]
                M[i] = [x - f * y for x, y in zip(M[i], M[r])]
        piv.append(c)
        r += 1
    z = eqs[0][0] * 0
    B = []
    for f in (c for c in range(n) if c not in piv):
        v = [z] * n
        v[f] = z + 1
        for i, c in enumerate(piv):
            v[c] = -M[i][f]
        B.append(v)
    return B, pn


def orders(S):
    first, rest = S[0], S[1:]
    seen, out = set(), []
    for p in itertools.permutations(rest):
        o = (first,) + p
        r = (first,) + p[::-1]
        if r not in seen and o not in seen:
            seen.add(o)
            out.append(o)
    return out


if __name__ == "__main__":
    print("--- 7.2: angles that are multiples of 20, character m -> (-1)^m")
    for o in orders((20, 80, 120, 140)) + [(60, 40, 160, 100)]:
        dirs, eq, A = polygon(o, 20)
        B, pn = kernel(eq)
        eta = [1]
        for a in o[1:]:
            eta.append(-eta[-1] * (-1) ** (a // 20))
        l = [sum((v[j] * eta[j] for j in range(1, 4)), v[0] * eta[0]) for v in B]
        v0 = [l[1] * x - l[0] * y for x, y in zip(B[0], B[1])]
        nm = A(v0, v0).norm()
        print(o, "eta", eta, "norm of A(v0) =", nm, " only primes 2,3:", only23(nm), " pivots ok:", all(map(only23, pn)))

    print("--- 7.3, Lemma 7.2: multiples of 15, character e^{i15m} -> zeta_8^m")
    for S in ((15, 90, 120, 135), (30, 45, 120, 165)):
        for o in orders(S):
            dirs, eq, A = polygon(o, 15)
            B, pn = kernel(eq)
            ex = [0]                                   # eta_j = zeta_8^{ex_j}, eta_{j+1} = -eta_j c^{-1}, -1 = zeta_8^4
            for a in o[1:]:
                ex.append((ex[-1] + 4 - a // 15) % 8)
            z8 = lambda e: Alg([0] * (e % 4) + [1 if e % 8 < 4 else -1] + [0] * (3 - e % 4), T8)
            up = lambda x, y: Alg([a * b for a in x.v for b in y.v], T16)
            one8 = z8(0)

            def ell(v, sg):
                r = Alg([0] * 16, T16)
                for j in range(4):
                    r = r + up(v[j], z8(sg * ex[j]))
                return r
            Q = [[up(x, one8) for x in b] for b in B]
            V = [[ell(B[1], sg) * x - ell(B[0], sg) * y for x, y in zip(Q[0], Q[1])] for sg in (1, -1)]
            sig = lambda i, j: up((sin15(dirs[j] - dirs[i])), one8)

            def A16(v, w):
                r = Alg([0] * 16, T16)
                for i in range(4):
                    for j in range(i + 1, 4):
                        r = r + (v[i] * w[j] + w[i] * v[j]) * sig(i, j) * Fr(1, 2)
                return r
            g = [A16(V[0], V[0]), 2 * A16(V[0], V[1]), A16(V[1], V[1])]
            forms = [[Alg(x.v[4 * i:4 * i + 4], T8) for x in g] for i in range(4)]
            res = []
            for (a1, b1, c1), (a2, b2, c2) in itertools.combinations(forms, 2):
                r = (a1 * c2 - a2 * c1) * (a1 * c2 - a2 * c1) - (a1 * b2 - a2 * b1) * (b1 * c2 - b2 * c1)
                res.append(r.norm())
            print(o, "eta exponents", ex, " some resultant norm is +-2^a3^b:", any(map(only23, res)), " (", sum(map(only23, res)), "of 6 ) pivots ok:", all(map(only23, pn)))

    print("--- 8.4, Lemma 8.5 (i)")
    names = dict(a=30, b=90, c=120, d=135, e=165)
    for od in ("abdec", "abedc"):
        ang = tuple(names[x] for x in od)
        dirs, eq, A = polygon(ang, 15)
        side = {od[i] + od[(i + 1) % 5]: i for i in range(5)}
        de = side.get("de", side.get("ed"))
        bx = side.get("bd", side.get("be"))
        for kap in (1, 2):
            rel = [one4 * 0] * 5
            rel[de], rel[bx] = one4, one4 * (-kap)
            B, pn = kernel(eq + [rel])
            assert len(B) == 2
            ab, ca = side["ab"], side["ca"]
            V = [[B[1][i] * x - B[0][i] * y for x, y in zip(B[0], B[1])] for i in (ab, ca)]
            g = [A(V[0], V[0]), 2 * A(V[0], V[1]), A(V[1], V[1])]
            forms = [[x.v[i] for x in g] for i in range(4)]
            res = [(a1 * c2 - a2 * c1) ** 2 - (a1 * b2 - a2 * b1) * (b1 * c2 - b2 * c1) for (a1, b1, c1), (a2, b2, c2) in itertools.combinations(forms, 2)]
            G = 0
            for r in res:
                G = gcd(G, abs(r.numerator))
            den = all(only23(Fr(1, r.denominator)) for r in res) and all(only23(Fr(1, x.denominator)) for f in forms for x in f)
            print(od, "kappa", kap, " gcd of numerators of the resultants:", G, " only 2,3:", G == 1 or only23(G), " denominators ok:", den, " pivots ok:", all(map(only23, pn)))
    print("--- 8.4, Lemma 8.5 (ii)")
    small = [v for v in itertools.product(range(3), repeat=4) if sum(v) <= 2]
    D = {tuple(x - y for x, y in zip(u, v)) for u in small for v in small} - {(0,) * 4}
    for od in ("abecd", "abdce"):
        ang = tuple(names[x] for x in od)
        dirs, eq, A = polygon(ang, 15)
        rel = [one4] + [one4 * 0] * 4                  # |ab| = 0
        B, pn = kernel([rel] + eq)
        assert len(B) == 2
        bad = []
        for dl in D:
            l = [sum((v[j + 1] * dl[j] for j in range(4)), one4 * 0) for v in B]
            v0 = [l[1] * x - l[0] * y for x, y in zip(B[0], B[1])]
            G = A(v0, v0)
            g = 0
            for x in G.v:
                g = gcd(g, abs(x.numerator))
            if G.zero() or not (g == 1 or only23(g)) or not all(only23(Fr(1, x.denominator)) for x in G.v):
                bad.append((dl, G.v))
        print(od, " differences:", len(D), " bad:", bad, " pivots ok:", all(map(only23, pn)))
