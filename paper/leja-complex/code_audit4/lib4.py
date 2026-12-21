"""Shared helpers for paper audit 4 of paper/leja-complex (Section 8 of main.tex).

I_tau(y_0..y_q) = min over switching sequences 0 = n_0 < ... < n_m = q of
    tau^{-m} * prod_l prod_{n_l <= j < n_{l+1}} |y_{n_{l+1}} - y_j|  /  prod_{j=1}^q |y_0 - y_j|.
The minimum is computed by dynamic programming over the last switching point:
    F[0] = 1,  F[t] = min_{s<t} F[s] * tau^{-1} * prod_{s <= j < t} |y_t - y_j|,  I_tau = F[q] / prod_j |y_0 - y_j|,
which is exact because the cost of a switching sequence is a product of independent block costs.
"""
from fractions import Fraction
from itertools import combinations
import math

import mpmath


def sigma1(k):
    return bin(k).count("1")


def theta_num(k, P):
    """2^P * theta_k as an integer, for 0 <= k < 2^P (bit reversal of the P lowest digits)."""
    assert 0 <= k < 2 ** P
    return sum(((k >> l) & 1) << (P - 1 - l) for l in range(P))


def theta_frac(k):
    """theta_k = sum_l eps_l 2^{-l-1} as an exact Fraction, for any k >= 0."""
    t, l = Fraction(0), 0
    while k >> l:
        if (k >> l) & 1:
            t += Fraction(1, 2 ** (l + 1))
        l += 1
    return t


def v_mp(k):
    t = theta_frac(k)
    return mpmath.expjpi(2 * mpmath.mpf(t.numerator) / t.denominator)


def v_float(k):
    th = float(theta_frac(k))
    return complex(math.cos(2 * math.pi * th), math.sin(2 * math.pi * th))


def block_V(q, kind="mp"):
    """V_q = (0, v_0, ..., v_{q-1})."""
    if kind == "mp":
        return [mpmath.mpc(0)] + [v_mp(j) for j in range(q)]
    return [0j] + [v_float(j) for j in range(q)]


def stack(w, L, b):
    """Y_{L,b}(w): y_0 = 0, y_{(k-1)N+t} = b^{k-L} w_t, 1 <= k <= L, 1 <= t <= N. Works for mp, float, Fraction pairs."""
    N = len(w) - 1
    Y = [w[0] * 0]
    for k in range(1, L + 1):
        r = b ** (k - L)
        for t in range(1, N + 1):
            Y.append(w[t] * r)
    return Y


def log_I_dp(y, log_inv_tau=0.0, kind="mp"):
    """log I_tau(y) by dynamic programming; kind 'mp' (mpmath, current precision) or 'float'."""
    q = len(y) - 1
    lg = (lambda z: mpmath.log(abs(z))) if kind == "mp" else (lambda z: math.log(abs(z)))
    inf = mpmath.inf if kind == "mp" else float("inf")
    F = [inf] * (q + 1)
    F[0] = 0 * log_inv_tau
    for t in range(1, q + 1):
        best = inf
        acc = 0 * log_inv_tau
        for s in range(t - 1, -1, -1):
            acc += lg(y[t] - y[s])
            cand = F[s] + log_inv_tau + acc
            if cand < best:
                best = cand
        F[t] = best
    den = sum(lg(y[0] - y[j]) for j in range(1, q + 1))
    return F[q] - den


def switching_sequences(q):
    """All switching sequences (0, n_1, ..., n_m = q)."""
    inner = list(range(1, q))
    for m1 in range(0, q):
        for c in combinations(inner, m1):
            yield (0,) + c + (q,)


def log_R(y, n, kind="mp"):
    lg = (lambda z: mpmath.log(abs(z))) if kind == "mp" else (lambda z: math.log(abs(z)))
    q = len(y) - 1
    num = 0
    for l in range(len(n) - 1):
        for j in range(n[l], n[l + 1]):
            num += lg(y[n[l + 1]] - y[j])
    den = sum(lg(y[0] - y[j]) for j in range(1, q + 1))
    return num - den


def log_I_brute(y, log_inv_tau=0.0, kind="float"):
    q = len(y) - 1
    best = None
    for n in switching_sequences(q):
        val = (len(n) - 1) * log_inv_tau + log_R(y, n, kind)
        if best is None or val < best:
            best = val
    return best


# ---------- exact arithmetic for squared distances ----------

class Q2:
    """a + b*sqrt(2) with a, b rational; exact ordering."""
    __slots__ = ("a", "b")

    def __init__(self, a, b=0):
        self.a, self.b = Fraction(a), Fraction(b)

    def __add__(self, o):
        o = o if isinstance(o, Q2) else Q2(o)
        return Q2(self.a + o.a, self.b + o.b)

    __radd__ = __add__

    def __sub__(self, o):
        o = o if isinstance(o, Q2) else Q2(o)
        return Q2(self.a - o.a, self.b - o.b)

    def __mul__(self, o):
        o = o if isinstance(o, Q2) else Q2(o)
        return Q2(self.a * o.a + 2 * self.b * o.b, self.a * o.b + self.b * o.a)

    __rmul__ = __mul__

    def sign(self):
        a, b = self.a, self.b
        if a >= 0 and b >= 0:
            return 0 if (a == 0 and b == 0) else 1
        if a <= 0 and b <= 0:
            return -1
        # opposite signs: compare a^2 with 2 b^2
        if a > 0:
            return 1 if a * a > 2 * b * b else (-1 if a * a < 2 * b * b else 0)
        return 1 if 2 * b * b > a * a else (-1 if 2 * b * b < a * a else 0)

    def __lt__(self, o):
        return (self - o).sign() < 0

    def __eq__(self, o):
        o = o if isinstance(o, Q2) else Q2(o)
        return self.a == o.a and self.b == o.b

    def __float__(self):
        return float(self.a) + float(self.b) * math.sqrt(2)

    def __repr__(self):
        return f"({self.a} + {self.b}*sqrt2)"


def exact_I1_squared(sqdist, q):
    """I_1(y)^2 by exact DP, given a function sqdist(i, j) returning |y_i - y_j|^2 in an ordered exact field."""
    F = [None] * (q + 1)
    F[0] = 1
    for t in range(1, q + 1):
        best = None
        acc = 1
        for s in range(t - 1, -1, -1):
            acc = acc * sqdist(t, s)
            cand = F[s] * acc
            if best is None or cand < best:
                best = cand
        F[t] = best
    den = 1
    for j in range(1, q + 1):
        den = den * sqdist(0, j)
    return F[q], den
