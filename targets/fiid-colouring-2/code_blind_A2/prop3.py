# Curated by Paata Ivanisvili
"""Rigorous numbers for Proposition 3.  g_d(p) = eta(p) + (d/2) eta(1-2p) - (d-1) eta(1-p), eta(x) = -x log x, is strictly concave on [0,1/2] with g_d(0) = 0,
so g_d(beta_d) < 0 implies g_d < 0 on [beta_d,1/2].  Checked: g_d(beta_d) < 0 with ball arithmetic (Arb, 80 bits) and with mpmath intervals (60 bits), and
d(1-2 beta_d)/(1-beta_d) > D_d with fractions.  Also printed: an enclosure of the zero of g_d."""
from fractions import Fraction as Fr
from flint import arb, ctx, fmpq
from mpmath import iv
ctx.prec = 80; iv.prec = 60
beta = {5: '0.38869', 7: '0.33944', 8: '0.32002', 9: '0.30310', 10: '0.28821', 11: '0.27497', 12: '0.26311', 13: '0.25241'}
Dd = {5: '1.820', 7: '3.402', 8: '4.234', 9: '5.085', 10: '5.950', 11: '6.828', 12: '7.715', 13: '8.610'}
def g_arb(d, p):
    p = arb(fmpq(p.numerator, p.denominator)); e = lambda x: -x * x.log(); return e(p) + arb(d) / 2 * e(1 - 2 * p) - (d - 1) * e(1 - p)
def g_iv(d, p):
    p = iv.mpf(p.numerator) / p.denominator; e = lambda x: -x * iv.log(x); return e(p) + iv.mpf(d) / 2 * e(1 - 2 * p) - (d - 1) * e(1 - p)
ok = True
for d in beta:
    b = Fr(beta[d]); D = Fr(Dd[d]); a1, a2 = g_arb(d, b), g_iv(d, b); q = d * (1 - 2 * b) / (1 - b); lo, hi = Fr(1, 10), Fr(1, 2) - Fr(1, 1000)
    assert g_arb(d, lo) > 0 and g_arb(d, hi) < 0
    for _ in range(40):
        c = (lo + hi) / 2; v = g_arb(d, c)
        if v > 0: lo = c
        elif v < 0: hi = c
        else: break
    r = bool(a1 < 0) and bool(a2.b < 0) and q > D; ok &= r
    print('d = %2d: beta = %s, g_d(beta) in [%.6e, %.6e]; zero of g_d in (%.9f, %.9f); d(1-2beta)/(1-beta) = %s = %.6f > %s: %s' % (d, beta[d], float(a2.a), float(a2.b), float(lo), float(hi), q, float(q), Dd[d], r))
print('all rigorous checks passed:', ok)
