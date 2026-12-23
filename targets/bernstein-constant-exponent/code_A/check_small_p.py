# Curated by Paata Ivanisvili
"""EVIDENCE ONLY (floating point).  Theorem 1: the explicit lower bound (3.3) with a^2 = 2p and the explicit approximant F of 3.2.
 - checks formula (3.4) against the series that defines F,
 - prints  lower bound (3.3)  <=  mu(p)  <=  sup |x^p - F|  and the two sides of (3.1).
Usage: python3 check_small_p.py p1 p2 ...
"""
import sys
from mpmath import mp, mpf, sin, cos, tan, sinh, pi, sqrt, log, quad, e as E1, inf, nstr, nsum
from distance import R
from mpmath import gamma

mp.dps = 25


def integ(p, x):
    """int_0^inf t^p dt/((x^2+t^2) sinh t), with t = s^{1/p} near 0"""
    f = lambda t: t ** p / ((x * x + t * t) * sinh(t))
    g = lambda s: f(s ** (1 / p)) * s ** (1 / p - 1) / p if s > 0 else mpf(0)
    c = min(x, mpf(1))
    pts = [mpf(0), (c / 1000) ** p, (c / 10) ** p, c ** p]
    return quad(g, pts) + quad(f, [c, 2 * c, 10 * c, 10 * c + 2, 60])


for a in sys.argv[1:]:
    p = mpf(a)
    l = log(E1 / (2 * p)) / 2
    cp = 2 / pi * sin(pi * p / 2)
    e0 = mpf(1) / 2 - p * l / 2
    b = 2 * e0
    A = sqrt(2 * p)
    lower = cp * A ** 2 * integ(p, A) / (2 + A * tan(A / 2))
    D = lambda x: e0 * cos(x) + sin(x) * (cp * x * integ(p, x) - b / x)          # = (3.4)
    # series for F at a test point
    x = mpf('1.7')
    ser = b * sin(x) / x - e0 * cos(x) + sum((-1) ** k * (pi * k) ** p * 2 * x * sin(x) / (x * x - (pi * k) ** 2) for k in range(1, 4001))
    tail = (pi * 4001) ** p * 2 * x * sin(x) / (x * x - (pi * 4001) ** 2) * (-1) ** 4001 / 2
    chk = x ** p - (ser + tail) - D(x)
    grid = [A * mpf(k) / 20 for k in range(1, 61)] + [mpf(k) / 40 for k in range(4, 1000)]
    sup = max(abs(D(x)) for x in grid)
    mu = R(p, 14)[0] * gamma(p) * sin(pi * p / 2) / pi
    print(f"p={a}: series minus (3.4) at x=1.7: {nstr(chk, 3)};  (3.3) = {nstr(lower, 12)} <= mu = {nstr(mu, 12)} <= sup|D| = {nstr(max(sup, e0), 12)};"
          f"  (3.1): {nstr(-1.25*p**2*l, 3)} <= {nstr(mu - e0, 5)} <= {nstr(46*p**2*l**2, 3)};  (sup|D|-e_0)/(p l)^2 = {nstr((sup-e0)/(p*l)**2, 4)}", flush=True)
