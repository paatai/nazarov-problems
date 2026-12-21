"""Evaluation of the quotient I_tau of eq. (Itau) in paper/leja-complex/main.tex.

    I_tau(y) = min over switching sequences 0 = n_0 < n_1 < ... < n_m = q of
               tau^{-m} * prod_l prod_{n_l <= j < n_{l+1}} |y_{n_{l+1}} - y_j|
                        / prod_{j=1}^q |y_0 - y_j|.

Three independent evaluators:
  * logI_brute : enumeration of all 2^(q-1) switching sequences (double precision);
  * logI_mp    : dynamic programming over the last switching point (mpmath, 50 digits);
  * I_sq_exact : the same dynamic programming in exact rational arithmetic, for points
                 with rational real and imaginary parts; it returns min_n (tau^{-m} R_n)^2,
                 because squared distances of Gaussian rationals are rational.

The dynamic programming uses F(0) = 1 and
    F(i) = min_{0 <= h < i} F(h) * tau^{-1} * prod_{h <= j < i} |y_i - y_j|,
so that I_tau(y) = F(q) / prod_{j=1}^q |y_0 - y_j|.
"""

import math
from fractions import Fraction

from mpmath import mp, mpf, mpc, expjpi
from mpmath import log as mlog

mp.dps = 50


def s2(k):
    """Number of ones in the binary expansion of k."""
    return bin(k).count("1")


def phi2(k):
    """phi_2(k) = sum_i b_i 2^{-i-1} for k = sum_i b_i 2^i, as an exact fraction."""
    x, i = Fraction(0), 0
    while k:
        if k & 1:
            x += Fraction(1, 2 ** (i + 1))
        k >>= 1
        i += 1
    return x


def v_mp(k):
    """v_k = exp(2 pi i phi_2(k)) in mpmath."""
    f = phi2(k)
    return expjpi(2 * mpf(f.numerator) / f.denominator)


def beta_mp(q):
    """beta^(q) = (0, v_0, ..., v_{q-1})."""
    return [mpc(0)] + [v_mp(j - 1) for j in range(1, q + 1)]


def beta_exact(q):
    """beta^(q) for q <= 4 as Gaussian rationals (v_0..v_3 = 1, -1, i, -i)."""
    base = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    assert q <= 4
    return [(Fraction(0), Fraction(0))] + [
        (Fraction(a), Fraction(b)) for a, b in base[:q]
    ]


def stack(w, L, lam):
    """Y_{L,lam}(w): y_0 = 0, y_{(k-1)N+t} = lam^(k-L) w_t, innermost block first.

    Works for mpmath numbers (lam an mpf) and for Gaussian rationals given as pairs
    of Fractions (lam a Fraction).
    """
    N = len(w) - 1
    exact = isinstance(w[1], tuple)
    Y = [(Fraction(0), Fraction(0))] if exact else [mpc(0)]
    for k in range(1, L + 1):
        r = lam ** (k - L)
        for t in range(1, N + 1):
            if exact:
                Y.append((r * w[t][0], r * w[t][1]))
            else:
                Y.append(r * w[t])
    return Y


def _seq_from_arg(arg, q):
    seq, i = [q], q
    while i:
        i = arg[i]
        seq.append(i)
    return seq[::-1]


def logI_mp(y, tau=1):
    """log I_tau(y) by dynamic programming in mpmath; also one optimal switching sequence."""
    q = len(y) - 1
    lt = -mlog(mpf(tau))
    F = [mpf(0)] + [None] * q
    arg = [None] * (q + 1)
    for i in range(1, q + 1):
        S, best, yi = mpf(0), None, y[i]
        for h in range(i - 1, -1, -1):
            S += mlog(abs(yi - y[h]))
            c = F[h] + S + lt
            if best is None or c < best:
                best, arg[i] = c, h
        F[i] = best
    den = sum((mlog(abs(y[0] - y[j])) for j in range(1, q + 1)), mpf(0))
    return F[q] - den, _seq_from_arg(arg, q)


def prefix_logF_mp(y, tau=1):
    """F(i) of the dynamic programming for all prefixes (y_0..y_i), in log scale."""
    q = len(y) - 1
    lt = -mlog(mpf(tau))
    F = [mpf(0)] + [None] * q
    for i in range(1, q + 1):
        S, best, yi = mpf(0), None, y[i]
        for h in range(i - 1, -1, -1):
            S += mlog(abs(yi - y[h]))
            c = F[h] + S + lt
            if best is None or c < best:
                best = c
        F[i] = best
    return F


def logI_brute(y, tau=1.0):
    """log I_tau(y) by enumerating all switching sequences (double precision)."""
    yc = [complex(z) if not isinstance(z, tuple) else complex(float(z[0]), float(z[1])) for z in y]
    q = len(yc) - 1
    lt = -math.log(tau)
    lg = [[math.log(abs(yc[i] - yc[j])) if i != j else 0.0 for j in range(q + 1)]
          for i in range(q + 1)]
    seg = [[0.0] * (q + 1) for _ in range(q + 1)]
    for b in range(1, q + 1):
        s = 0.0
        for a in range(b - 1, -1, -1):
            s += lg[b][a]
            seg[a][b] = s
    den = sum(lg[0][j] for j in range(1, q + 1))
    best, bestseq = math.inf, None
    for mask in range(1 << (q - 1)):
        pts = [0] + [i for i in range(1, q) if (mask >> (i - 1)) & 1] + [q]
        val = (len(pts) - 1) * lt + sum(seg[a][b] for a, b in zip(pts, pts[1:]))
        if val < best:
            best, bestseq = val, pts
    return best - den, bestseq


def d2(a, b):
    """Exact squared distance of two Gaussian rationals given as pairs of Fractions."""
    return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2


def I_sq_exact(y, tau=Fraction(1)):
    """Exact min over switching sequences of (tau^{-m} R_n(y))^2, and one minimizer."""
    q = len(y) - 1
    t2 = 1 / (Fraction(tau) ** 2)
    F = [Fraction(1)] + [None] * q
    arg = [None] * (q + 1)
    for i in range(1, q + 1):
        P, best = Fraction(1), None
        for h in range(i - 1, -1, -1):
            P *= d2(y[i], y[h])
            c = F[h] * P * t2
            if best is None or c < best:
                best, arg[i] = c, h
        F[i] = best
    den = Fraction(1)
    for j in range(1, q + 1):
        den *= d2(y[0], y[j])
    return F[q] / den, _seq_from_arg(arg, q)


def R_sq_exact(y, seq):
    """Exact R_n(y)^2 for a given switching sequence (tau = 1)."""
    num = Fraction(1)
    for a, b in zip(seq, seq[1:]):
        for j in range(a, b):
            num *= d2(y[b], y[j])
    den = Fraction(1)
    for j in range(1, len(y)):
        den *= d2(y[0], y[j])
    return num / den


def pythagorean_points(max_m=6):
    """Rational points of the unit circle (a/c, b/c) with a^2 + b^2 = c^2."""
    pts = {(Fraction(1), Fraction(0)), (Fraction(-1), Fraction(0)),
           (Fraction(0), Fraction(1)), (Fraction(0), Fraction(-1))}
    for m in range(2, max_m + 1):
        for n in range(1, m):
            a, b, c = m * m - n * n, 2 * m * n, m * m + n * n
            for x, y in ((a, b), (b, a)):
                for sx in (1, -1):
                    for sy in (1, -1):
                        pts.add((Fraction(sx * x, c), Fraction(sy * y, c)))
    return sorted(pts)


def min_sep(y, upto=None):
    """min |y_i - y_j| over 0 <= i < j <= upto (default: all points)."""
    n = len(y) if upto is None else upto + 1
    return min(abs(y[i] - y[j]) for i in range(n) for j in range(i + 1, n))
