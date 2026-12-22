# Curated by Paata Ivanisvili
"""N121, blind reconstruction A2: controls of verify_small_d.py.
1  negative control: with a wrong value of h (h minus a small number) the cells of step 3 must fail
2  the enclosures of G are compared with an independent evaluation (mpmath, the original formula: two triangles and a sector), 40 random (d,a)
3  the enclosures of H are compared with difference quotients of G"""
import random
from mpmath import mp, mpf, quad, acos, asin, cos, sin, pi
from verify_small_d import Dim, A, mid, arb
mp.dps = 25; random.seed(121)
for d, e in ((3, '0.01'), (3, '0.005'), (10, '0.002'), (60, '0.0001')):
    X = Dim(d); X.h = X.h - A(e); X.g = A(d) * X.h / (d + 1); X.amax = d * (1 - X.h)
    try:
        X.far(mid(X.amax * A('0.2'))); print('d = %d, h - %s: verification passed (unexpected)' % (d, e))
    except AssertionError:
        print('d = %d, h - %s: verification fails, as it must' % (d, e))


def G(d, h, a):
    psi = asin(a); t0 = pi / 2 - psi; a2 = acos(h + a / d); a1 = min(acos(h - a / d), t0); g = d * h / (d + 1)
    t1, t2 = t0 - a1, t0 + a2
    T1 = sin(t1) ** (d - 1) * (a + (d - 1) * cos(t1 - t0) - (d + 1) * g); T2 = sin(t2) ** (d - 1) * (-a + (d - 1) * cos(t2 - t0) - (d + 1) * g)
    return T1 + T2 + (d - 1) * quad(lambda s: sin(s) ** (d - 2) * (d * cos(s - t0) - (d + 1) * g), [t1, t0, t2])


worst = 0
for _ in range(40):
    d = random.choice([3, 3, 3, 4, 5, 9, 17, 40, 99]); X = Dim(d); a = mid(X.amax * A(random.uniform(.03, .995))); psi = a.asin(); h = mpf(X.h.str(25, radius=False)); am = mpf(a.str(25, radius=False))
    low = X.M(-a, -psi) if a < X.g else X.M(-a, -psi, arb.pi() / 2 - psi); val = (X.M(a, psi) - low) * d * (d + 1) / a
    worst = max(worst, abs(G(d, h, am) - mpf(val.str(20, radius=False))))
    if a < X.g:
        s = mpf('1e-7'); p = asin(am); H = -(G(d, h, sin(p + s)) - G(d, h, sin(p - s))) / (2 * s) / ((d - 1) * am)
        F = lambda x: (lambda al, q: (al + q).cos() ** (d - 1) * (q.cos() - al.sin()))((X.h - x / d).acos(), x.asin())
        assert abs(H - mpf(((F(a) - F(-a)) / a + d * X.I(a)).str(20, radius=False))) < 1e-6
print('largest difference between the two evaluations of G: %s;  H agrees with the difference quotients' % mp.nstr(worst, 3))
