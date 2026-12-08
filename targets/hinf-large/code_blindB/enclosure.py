"""Enclosures of the constants of blind_reconstruction_B.md (interval arithmetic with mpmath.iv).

h(y) = y * atan(sqrt(y))^2 is increasing, so h(lo) < target < h(hi) gives  lo < Yhat < hi.
"""
from mpmath import iv, mp

iv.dps = 40
mp.dps = 40


def h(y):
    y = iv.mpf(y)
    return y * iv.atan2(iv.sqrt(y), iv.mpf(1)) ** 2


def enclose(rho, lo, hi):
    target = iv.pi ** 2 * iv.mpf(rho) ** 2 / 2
    hl, hh = h(lo), h(hi)
    ok = (hl.b < target.a) and (hh.a > target.b)
    return ok, hl, target, hh


for rho, lo, hi in [('0.5', '1.5456', '1.5457'), ('1', '4.0189', '4.0190')]:
    ok, hl, t, hh = enclose(rho, lo, hi)
    print('rho=%s: h(%s)=%s  target=%s  h(%s)=%s  enclosure valid: %s' % (rho, lo, hl, t, hi, hh, ok))

Yhi = iv.mpf('1.5457')
Lam = 2 * (1 + 2 * Yhi)
K = iv.pi / 2 * Lam
print('Lambda = 2(1+2Yhat(1/2)) <', Lam.b)
print('K = (pi/2) Lambda <', K.b, '   K/2 <', (K / 2).b)
Y1 = iv.mpf('4.0190')
print('K(1) = (pi/2)(1+2Yhat(1)) <', (iv.pi / 2 * (1 + 2 * Y1)).b)
