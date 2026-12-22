# Curated by Paata Ivanisvili
"""Hostile audit of constructor_A.md: independent verification of condition (H) for (d,k) = (4,3), (5,4), (6,4).

Nothing is imported from code_A.  Differences from certificate.py and verify_ball.py:
 1. The generator is NOT typed in.  It is obtained by enumeration of colours from the description of one exposure: an uncoloured
    vertex w with list L (|L| = c) and a uncoloured neighbours is found through one of its a uncoloured edges, its neighbour has
    just received a uniformly random colour out of [k].  The mean number of further edges that are exposed because w is forced is
    enumerated in the same way; this gives g, h = S(1-g) and B = (sum over exposed vertices of (a-1)) - S.
 2. Arithmetic: outward rounded fixed-point intervals built on Python integers (multiples of 2^-160), written here.
 3. Positivity on a whole step [s, s+w]: the functional phi(z(s+u)) is expanded in powers of u with exact interval coefficients
    phi(M^j z(s))/j!, j <= J, plus a tail bound; its minimum over u in [0,w] is bounded below by
    phi_0 + sum_j min(0, lower(phi_j)) w^j - tail  (no second-derivative estimate, no linear interpolation).
 4. (4,3) again from the closed form: the eigenvector identities are checked exactly in Q(sqrt 17), then S, h, z_32 and B are
    evaluated as sums of exponentials with interval arithmetic on a partition of [0, 9/5].
Also checked, exactly: in every row except the row of the activated type the off-diagonal entries of M are >= 0, and all column
sums of E are <= 0.  With z_T > 0 this gives z(s) >= 0 and sum z(s) <= 1, i.e. the path stays in [0,1]^T, which Proposition
7(b),(c) uses tacitly.  The identity S(M z) = -2 S(z) (every exposed edge removes two uncoloured half-edges) is checked exactly; it
gives S(z(s)) = d exp(-2s), so S > 0 is automatic."""
from fractions import Fraction as Fr
from itertools import combinations
from math import isqrt
import sys

BITS = 160
ONE = 1 << BITS


class I:
    """closed interval [lo, hi] * 2^-BITS with integer end points, outward rounding"""
    __slots__ = ("lo", "hi")

    def __init__(s, lo, hi):
        s.lo, s.hi = lo, hi

    @staticmethod
    def of(x):
        x = Fr(x); n = x.numerator << BITS; q = x.denominator
        return I(n // q, -((-n) // q))

    def __add__(a, b): return I(a.lo + b.lo, a.hi + b.hi)
    def __sub__(a, b): return I(a.lo - b.hi, a.hi - b.lo)
    def __neg__(a): return I(-a.hi, -a.lo)

    def __mul__(a, b):
        p = (a.lo * b.lo, a.lo * b.hi, a.hi * b.lo, a.hi * b.hi)
        return I(min(p) >> BITS, -((-max(p)) >> BITS))

    def low(a): return Fr(a.lo, ONE)
    def high(a): return Fr(a.hi, ONE)
    def mag(a): return max(abs(a.lo), abs(a.hi))


ZERO = I(0, 0)


def exposure(k, a, c):
    """one exposure of a vertex of type (a,c): dictionary {new type or 'coloured': probability}, and the mean number of newly
    exposed edges.  By enumeration over all lists of size c and all colours of the neighbour."""
    out = {}; new_edges = Fr(0); lists = list(combinations(range(k), c)); w = Fr(1, len(lists) * k)
    for L in lists:
        for col in range(k):
            L2 = [x for x in L if x != col]
            if len(L2) >= 2:
                key = (a - 1, len(L2))
            else:                                   # forced: gets the last colour, its a-1 other uncoloured edges are exposed next
                key = "coloured"; new_edges += w * (a - 1)
            out[key] = out.get(key, Fr(0)) + w
    return out, new_edges


def model(d, k):
    types = [(a, c) for a in range(d + 1) for c in range(2, k + 1)]
    ix = {t: i for i, t in enumerate(types)}; n = len(types)
    E = [[Fr(0)] * n for _ in range(n)]; S = [Fr(0)] * n; h = [Fr(0)] * n; B = [Fr(0)] * n
    for (a, c), j in ix.items():
        S[j] = Fr(a)
        if a == 0:
            continue
        out, new = exposure(k, a, c)
        E[j][j] -= a                                 # a directed uncoloured edge points to this vertex a times
        for t, p in out.items():
            if t != "coloured":
                E[ix[t]][j] += a * p
        h[j] = a - a * new                           # S - S g:  S g = sum_j z_j a_j (new edges)
        B[j] = Fr(a * (a - 1) - a)                   # S (mean offspring - 1)
    return types, ix, E, S, h, B


PHASES = {
    (4, 3): [((4, 3), Fr(1, 100)), ((3, 2), Fr(9, 5))],
    (5, 4): [((5, 4), Fr(1, 100)), ((4, 3), Fr(21, 20)), ((3, 2), Fr(19, 50))],
    (6, 4): [((6, 4), Fr(1, 100)), ((5, 3), Fr(107, 100)), ((4, 2), Fr(33, 100)), ((3, 2), Fr(21, 50))],
}


def compare_with_text(d, k):
    """the matrix obtained by enumeration against formula (E z) of Section 7 and the functionals S, h, B of Section 8"""
    types, ix, E, S, h, B = model(d, k)
    for (a, c), i in ix.items():
        row = [Fr(0)] * len(types); row[i] -= a
        if (a + 1, c + 1) in ix: row[ix[(a + 1, c + 1)]] += Fr(c + 1, k) * (a + 1)
        if (a + 1, c) in ix: row[ix[(a + 1, c)]] += Fr(k - c, k) * (a + 1)
        assert row == E[i], (d, k, a, c)
        assert S[i] == a and B[i] == a * (a - 2) and h[i] == a - (Fr(2 * a * (a - 1), k) if c == 2 else 0)


def certify(d, k, w=Fr(1, 200), J=24):
    types, ix, E, S, h, B = model(d, k); n = len(types)
    z = [ZERO] * n; z[ix[(d, k)]] = I.of(1)
    rep = []
    for T0, length in PHASES[(d, k)]:
        i0 = ix[T0]
        M = [[E[i][j] - (h[j] / T0[0] if i == i0 else 0) for j in range(n)] for i in range(n)]
        nz = [[(j, I.of(M[i][j])) for j in range(n) if M[i][j]] for i in range(n)]
        norm = max(sum(abs(M[i][j]) for i in range(n)) for j in range(n))
        x = norm * w; assert x < Fr(1, 2)
        steps = length / w; assert steps.denominator == 1
        W = [I.of(w ** j) for j in range(J + 2)]
        # tail: sum_{j>J} (norm w)^j / j! * ||z||_1 <= 2 x^(J+1)/(J+1)! ||z||_1
        fact = 1
        for j in range(1, J + 2): fact *= j
        tail_c = 2 * x ** (J + 1) / fact
        fun = {"S": S, "h": h, "z_T": [Fr(int(i == i0)) for i in range(n)]}
        low = {f: None for f in fun}
        assert all(M[i][j] >= 0 for i in range(n) for j in range(n) if i != j and i != i0)     # quasi-positivity
        assert all(sum(E[i][j] for i in range(n)) <= 0 for j in range(n))                      # the mass does not increase
        # conservation law (check of signs and weights): every exposed edge removes two half-edges, so S' = -2 S, S = d e^(-2s)
        assert all(sum(S[i] * M[i][j] for i in range(n)) == -2 * S[j] for j in range(n))
        for _ in range(int(steps)):
            size = Fr(sum(v.mag() for v in z), ONE)
            tail = tail_c * size
            terms = [z]
            for j in range(1, J + 1):
                prev = terms[-1]; inv = I.of(Fr(1, j)); cur = []
                for i in range(n):
                    acc = ZERO
                    for (jj, m) in nz[i]: acc = acc + m * prev[jj]
                    cur.append(acc * inv)
                terms.append(cur)
            def lower(c):
                cc = [(i, I.of(c[i])) for i in range(n) if c[i]]
                cmax = max(abs(v) for v in c); tot = None
                for j, t in enumerate(terms):
                    acc = ZERO
                    for i, m in cc: acc = acc + m * t[i]
                    if j == 0: tot = acc.low()
                    elif acc.lo < 0: tot += acc.low() * w ** j
                return tot - cmax * tail
            for f, c in fun.items():
                lb = lower(c); low[f] = lb if low[f] is None else min(low[f], lb)
            tI = I.of(tail); tI = I(-tI.hi, tI.hi); new = []
            for i in range(n):
                acc = tI
                for j, t in enumerate(terms): acc = acc + t[i] * W[j]
                new.append(acc)
            z = new
        for f in fun: assert low[f] > 0, (d, k, T0, f, float(low[f]))
        rep.append((T0, length, {f: float(v) for f, v in low.items()}))
    b = ZERO
    for i in range(n):
        if B[i]: b = b + I.of(B[i]) * z[i]
    assert b.high() < 0
    width = max(v.hi - v.lo for v in z) / ONE
    print(f"(d,k) = ({d},{k}): (H) CONFIRMED.  B(end) in [{float(b.low()):.9f}, {float(b.high()):.9f}], widest component {width:.1e}")
    for T0, L, lo in rep:
        print(f"   activate {T0}, length {str(L):7s}: S >= {lo['S']:.5f}, h >= {lo['h']:.5f}, z_T >= {lo['z_T']:.5f}")
    s = sum((I.of(S[i]) * z[i] for i in range(n)), ZERO)
    print(f"   mean offspring of the uncoloured components at the end: {1 + float(b.high()) / float(s.low()):.5f}")
    return z, types


# ---------- closed form for (4,3) ----------
class Q17:
    """a + b sqrt(17), a, b rational"""
    def __init__(s, a, b=0): s.a, s.b = Fr(a), Fr(b)
    def __add__(x, y): y = q(y); return Q17(x.a + y.a, x.b + y.b)
    __radd__ = __add__
    def __sub__(x, y): y = q(y); return Q17(x.a - y.a, x.b - y.b)
    def __mul__(x, y): y = q(y); return Q17(x.a * y.a + 17 * x.b * y.b, x.a * y.b + x.b * y.a)
    __rmul__ = __mul__
    def inv(x): n = x.a ** 2 - 17 * x.b ** 2; return Q17(x.a / n, -x.b / n)
    def __truediv__(x, y): return x * q(y).inv()
    def __eq__(x, y): y = q(y); return x.a == y.a and x.b == y.b
    def iv(x):
        r = isqrt(17 << (2 * BITS)); return I.of(x.a) + I.of(x.b) * I(r, r + 1)


def q(x): return x if isinstance(x, Q17) else Q17(x)


def iexp(x):
    """interval exponential of an interval x with |x| <= 16: exp(x) = exp(x/64)^64, Taylor with remainder"""
    y = I(x.lo >> 6, -((-x.hi) >> 6)); t = I.of(1); s = I.of(1)
    for j in range(1, 40):
        t = t * y * I.of(Fr(1, j)); s = s + t
    r = 2 * t.mag() + 1; s = I(s.lo - r, s.hi + r)
    for _ in range(6): s = s * s
    return s


def closed_form():
    types, ix, E, S, h, B = model(4, 3); n = len(types); i0 = ix[(3, 2)]
    M = [[E[i][j] - (h[j] / 3 if i == i0 else 0) for j in range(n)] for i in range(n)]
    act = [(4, 3), (3, 2), (2, 2), (1, 2), (0, 2)]; id5 = [ix[t] for t in act]
    for j in id5:                                    # the span of the reachable types is invariant
        for i in range(n):
            assert i in id5 or M[i][j] == 0
    M5 = [[M[i][j] for j in id5] for i in id5]
    lp, lm = Q17(Fr(-11, 6), Fr(1, 6)), Q17(Fr(-11, 6), Fr(-1, 6))
    vec = {}
    vec[-4] = [q(1), q(Fr(-36, 19)), q(Fr(18, 19)), q(Fr(-4, 19))]
    vec[-2] = [q(0), q(0), q(1), q(Fr(-2, 3))]
    for nm, l in (("p", lp), ("m", lm)): vec[nm] = [q(0), l + 2, q(1), q(Fr(2, 3)) / (l + 1)]
    lam = {-4: q(-4), -2: q(-2), "p": lp, "m": lm}
    for key, v in vec.items():                       # eigenvector identities, exactly, on the first four coordinates
        for i in range(4):
            assert sum((v[j] * M5[i][j] for j in range(4)), q(0)) == lam[key] * v[i], key
        assert all(M5[i][4] == 0 for i in range(5))
    # coefficients: z(0) = e_43 = v_{-4} + c1 v_{-2} + cp v_p + cm v_m; solve the 3x3 system by Cramer's rule in Q(sqrt 17)
    A = [[vec[-2][i], vec["p"][i], vec["m"][i]] for i in (1, 2, 3)]; rhs = [q(0) - vec[-4][i] for i in (1, 2, 3)]
    det = lambda m: m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0]) + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0])
    D = det(A); c = []
    for col in range(3):
        m = [[rhs[i] if j == col else A[i][j] for j in range(3)] for i in range(3)]; c.append(det(m) / D)
    coef = {-4: q(1), -2: c[0], "p": c[1], "m": c[2]}
    for i in range(4): assert sum((coef[key] * vec[key][i] for key in vec), q(0)) == (1 if i == 0 else 0)
    fun = {"S": S, "h": h, "z_32": [Fr(int(t == (3, 2))) for t in types], "B": B}
    amp = {f: {key: sum((coef[key] * vec[key][i] * fun[f][id5[i]] for i in range(4)), q(0)) for key in vec} for f in fun}
    def ev(f, s):                                    # s an interval
        tot = ZERO
        for key in vec: tot = tot + amp[f][key].iv() * iexp(lam[key].iv() * s)
        return tot
    N = 3600; end = Fr(9, 5); lowest = {f: None for f in ("S", "h", "z_32")}
    for m in range(N):
        s = I(I.of(end * m / N).lo, I.of(end * (m + 1) / N).hi)
        for f in lowest:
            v = ev(f, s).low()
            if f == "z_32" and m < 40:               # z_32(0) = 0: use the derivative (8/3) z_43 - (8/3) z_32 - ... > 0 near 0
                dv = ZERO
                for key in vec: dv = dv + (amp[f][key] * lam[key]).iv() * iexp(lam[key].iv() * s)
                assert dv.lo > 0
            else:
                assert v > 0, (f, m, float(v))
                lowest[f] = v if lowest[f] is None else min(lowest[f], v)
    b = ev("B", I.of(end)); assert b.high() < 0
    gmax = max(1 - float(ev("h", I.of(end * m / 400)).low() / ev("S", I.of(end * m / 400)).high()) for m in range(1, 401))
    print("closed form (4,3), started directly with type (3,2): S >= %.5f, h >= %.5f on [0,9/5], z_32 > 0 on (0,9/5]; B(9/5) in [%.9f, %.9f]; max g = %.5f"
          % (float(lowest["S"]), float(lowest["h"]), float(b.low()), float(b.high()), gmax))


if __name__ == "__main__":
    for d, k in PHASES:
        compare_with_text(d, k)
    print("generator, S, h, B: enumeration of one exposure agrees with the formulas of Sections 7 and 8")
    for d, k in PHASES: certify(d, k)
    closed_form()
    for k, d in ((2, 3), (3, 6), (4, 10), (5, 15)):
        lhs, rhs = k ** 2 * (k - 1) ** d, k ** d
        assert lhs < rhs and k ** 2 * (k - 1) ** (d - 1) >= k ** (d - 1)
        print(f"k = {k}: k(1-1/k)^(d/2) < 1 at d = {d} (value^2 = {lhs / rhs:.4f}), but >= 1 at d = {d - 1} (value^2 = {k ** 2 * (k - 1) ** (d - 1) / k ** (d - 1):.4f})")
