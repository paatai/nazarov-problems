"""Shared routines for paper audit 3 of paper/leja-complex (Section 8, revision 2).

Conventions (main.tex, Section 2.2 and (8.1)):
  y = (y_0, ..., y_q); a switching sequence is 0 = n_0 < n_1 < ... < n_m = q;
  nu(j) = smallest n_l > j, X_j = y_{nu(j)};
  R_n(y) = prod_{j<q} |X_j - y_j| / prod_{1<=i<=q} |y_0 - y_i|;
  I_tau(y) = min_n tau^{-m(n)} R_n(y).

All routines work with SQUARED distances, so that configurations with Gaussian-rational
coordinates (Fractions) or coordinates in Q(sqrt 2) (class Q2) are handled exactly.
The dynamic programme is
  F(0) = 1,  F(s) = min_{s' < s} F(s') * tau^{-2} * prod_{s' <= j < s} |y_s - y_j|^2,
  I_tau(y)^2 = F(q) / prod_{i=1}^q |y_0 - y_i|^2,
and is cross-checked against brute-force enumeration of all 2^{q-1} switching sequences.
"""
from fractions import Fraction as Fr
from itertools import combinations
import math


# ----------------------------------------------------------------------------- Q(sqrt 2)
class Q2:
    """Exact numbers a + b*sqrt(2), a, b rational, with exact order."""
    __slots__ = ("a", "b")

    def __init__(self, a, b=0):
        self.a = Fr(a)
        self.b = Fr(b)

    @staticmethod
    def _c(o):
        return o if isinstance(o, Q2) else Q2(o)

    def __add__(self, o):
        o = Q2._c(o)
        return Q2(self.a + o.a, self.b + o.b)

    __radd__ = __add__

    def __sub__(self, o):
        o = Q2._c(o)
        return Q2(self.a - o.a, self.b - o.b)

    def __rsub__(self, o):
        return Q2._c(o) - self

    def __neg__(self):
        return Q2(-self.a, -self.b)

    def __mul__(self, o):
        o = Q2._c(o)
        return Q2(self.a * o.a + 2 * self.b * o.b, self.a * o.b + self.b * o.a)

    __rmul__ = __mul__

    def __truediv__(self, o):
        o = Q2._c(o)
        n = o.a * o.a - 2 * o.b * o.b  # nonzero unless o == 0 (sqrt 2 irrational)
        return self * Q2(o.a / n, -o.b / n)

    def sign(self):
        a, b = self.a, self.b
        if b == 0:
            return (a > 0) - (a < 0)
        if a == 0:
            return (b > 0) - (b < 0)
        if a > 0 and b > 0:
            return 1
        if a < 0 and b < 0:
            return -1
        # opposite signs: a + b sqrt2 has the sign of the term with the larger square
        if a * a > 2 * b * b:
            return 1 if a > 0 else -1
        return 1 if b > 0 else -1  # a^2 == 2 b^2 is impossible for rational a, b != 0

    def __lt__(self, o):
        return (self - Q2._c(o)).sign() < 0

    def __le__(self, o):
        return (self - Q2._c(o)).sign() <= 0

    def __gt__(self, o):
        return (self - Q2._c(o)).sign() > 0

    def __ge__(self, o):
        return (self - Q2._c(o)).sign() >= 0

    def __eq__(self, o):
        o = Q2._c(o)
        return self.a == o.a and self.b == o.b

    def __hash__(self):
        return hash((self.a, self.b))

    def __float__(self):
        return float(self.a) + float(self.b) * math.sqrt(2)

    def __repr__(self):
        return f"({self.a}) + ({self.b})*sqrt2"


SQ2H = Q2(0, Fr(1, 2))  # sqrt(2)/2
# cos and sin of 2*pi*j/8, exactly
COS8 = [Q2(1), SQ2H, Q2(0), -SQ2H, Q2(-1), -SQ2H, Q2(0), SQ2H]
SIN8 = [Q2(0), SQ2H, Q2(1), SQ2H, Q2(0), -SQ2H, Q2(-1), -SQ2H]


# ----------------------------------------------------------------------------- binary sequence
def sigma1(k):
    return bin(k).count("1")


def theta(k):
    """theta_k = sum_l eps_l 2^{-l-1} for k = sum_l eps_l 2^l (exact)."""
    t = Fr(0)
    l = 0
    while k:
        if k & 1:
            t += Fr(1, 2 ** (l + 1))
        k >>= 1
        l += 1
    return t


def v_exact_q2(k):
    """v_k = exp(2 pi i theta_k) as an exact pair (x, y) in Q(sqrt2); requires k < 8."""
    t = theta(k) * 8
    assert t.denominator == 1, "exact Q(sqrt2) points only for k < 8"
    j = int(t) % 8
    return (COS8[j], SIN8[j])


# ----------------------------------------------------------------------------- DP and brute force
def dp_min_sq(q, d2, tau2inv=1, one=1, track=False):
    """min over switching sequences of tau^{-2m} prod_j |X_j - y_j|^2 (numerator only).

    d2(i, j) = |y_i - y_j|^2 in an ordered ring.  If track, also return the optimal
    switching points (n_1, ..., n_m)."""
    F = [None] * (q + 1)
    par = [None] * (q + 1)
    F[0] = one
    for s in range(1, q + 1):
        best = None
        bp = None
        prod = one
        for sp in range(s - 1, -1, -1):
            prod = prod * d2(s, sp)
            cand = F[sp] * prod * tau2inv
            if best is None or cand < best:
                best, bp = cand, sp
        F[s], par[s] = best, bp
    if not track:
        return F[q]
    pts = []
    s = q
    while s > 0:
        pts.append(s)
        s = par[s]
    return F[q], tuple(reversed(pts))


def numerator_sq(q, d2, pts, tau2inv=1, one=1):
    """tau^{-2m} prod_j |X_j - y_j|^2 for the switching points pts = (n_1, ..., n_m = q)."""
    val = one
    prev = 0
    for s in pts:
        for j in range(prev, s):
            val = val * d2(s, j)
        val = val * tau2inv
        prev = s
    return val


def all_switching(q):
    for r in range(0, q):
        for S in combinations(range(1, q), r):
            yield tuple(S) + (q,)


def brute_min_sq(q, d2, tau2inv=1, one=1):
    best = None
    arg = None
    for pts in all_switching(q):
        val = numerator_sq(q, d2, pts, tau2inv, one)
        if best is None or val < best:
            best, arg = val, pts
    return best, arg


def denominator_sq(q, d2, one=1):
    val = one
    for i in range(1, q + 1):
        val = val * d2(0, i)
    return val


def nu_of(q, pts):
    """nu(j) for 0 <= j < q, given switching points pts = (n_1, ..., n_m = q)."""
    nu = []
    it = iter(pts)
    cur = next(it)
    for j in range(q):
        while cur <= j:
            cur = next(it)
        nu.append(cur)
    return nu


# ----------------------------------------------------------------------------- configurations
def d2_pairs(points):
    """points: list of (x, y) with exact coordinates; returns d2(i, j)."""
    def d2(i, j):
        dx = points[i][0] - points[j][0]
        dy = points[i][1] - points[j][1]
        return dx * dx + dy * dy
    return d2


def stack_exact(w, b, L):
    """Y_{L,b}(w) with r_k = b^{k-L}; w = [(x, y), ...] exact, w[0] = (0, 0)."""
    N = len(w) - 1
    Y = [w[0]]
    for k in range(1, L + 1):
        r = Fr(b) ** (k - L)
        for t in range(1, N + 1):
            Y.append((w[t][0] * r, w[t][1] * r))
    return Y


def pythagorean_point(t):
    """exact point of the unit circle ((1-t^2) + 2t i)/(1+t^2), t rational."""
    t = Fr(t)
    den = 1 + t * t
    return ((1 - t * t) / den, 2 * t / den)
