# Curated by Paata Ivanisvili
"""Independent check of the finite part of Corollary 1.3 and of the numbers after it.

All sign decisions are made in interval arithmetic (mpmath.iv).  The digamma
function is enclosed by our own routine: recurrence up to x >= 40 and then the
Stirling series, whose error is at most the first omitted term (alternating,
enveloping series for real x > 0).
"""
from mpmath import iv, mp
from fractions import Fraction as F

iv.dps = 25
mp.dps = 40
BERN = [F(1, 6), F(-1, 30), F(1, 42), F(-1, 30), F(5, 66), F(-691, 2730), F(7, 6), F(-3617, 510)]


def q(x):
    return iv.mpf(x.numerator) / iv.mpf(x.denominator)


def psi(x):
    """Enclosure of digamma at the positive rational or interval x."""
    x = q(x) if isinstance(x, F) else x
    s = iv.mpf(0)
    while x.a < 12:
        s -= 1 / x
        x = x + 1
    s += iv.log(x) - 1 / (2 * x)
    for k, b in enumerate(BERN[:-1], start=1):
        s -= q(b) / (2 * k * x ** (2 * k))
    k = len(BERN)
    e = abs(q(BERN[-1])) / (2 * k * x ** (2 * k))
    return s + iv.mpf([-e.b, e.b])


def D(s, d):
    return psi(s / 2) + psi((d - s) / 2) - psi(F(3, 2)) - psi((F(d) + 1) / 2)


def sign(i):
    if i.b < 0:
        return -1
    if i.a > 0:
        return 1
    return 0


print('digamma routine against mpmath:',
      max(abs(mp.digamma(mp.mpf(k) / 4) - mp.mpf(psi(F(k, 4)).mid)) for k in range(1, 200)))

# (b): D_d(d/2) < 0 for d <= 11 ; D_12(6) > 0
for d in range(2, 17):
    v = D(F(d, 2), F(d))
    print('d = %2d   D_d(d/2) in [%s, %s]  sign %+d' % (d, mp.nstr(mp.mpf(v.a), 12), mp.nstr(mp.mpf(v.b), 12), sign(v)))

cl = 4 * iv.log(2) - iv.pi + q(F(199, 420))
print('closed form -D_11(11/2) = 4 log 2 - pi + 199/420 :', cl, ' and from the routine:', -D(F(11, 2), F(11)))
cl = 1 + 4 * iv.log(2) - q(F(13016, 3465))
print('closed form D_12(6) = 1 + 4 log 2 - 13016/3465   :', cl, ' and from the routine:', D(F(6), F(12)))

# integer pairs, d <= 60: compare with the list in Corollary 1.3
bad = []
for d in range(3, 61):
    for n in range(2, d):
        m = min(n, d - n)
        if n > d - n:
            continue
        good = sign(D(F(n), F(d)))
        assert good != 0, (n, d)
        claim = d <= 11 or m <= 3 or (m == 4 and d <= 15) or (m == 5 and d == 12)
        if (good < 0) != claim:
            bad.append((n, d))
print('integer pairs with d <= 60 where the list of Corollary 1.3 and D_d(n) <= 0 disagree:', bad)

# the zeros s_d
prev = None
for d in range(12, 21):
    lo, hi = F(3), F(d, 2)
    for _ in range(24):
        m = (lo + hi) / 2
        m = F(int(m * 2 ** 30), 2 ** 30)
        if sign(D(m, F(d))) < 0:
            lo = m
        else:
            hi = m
    assert sign(D(lo, F(d))) < 0 < sign(D(hi, F(d)))
    if d <= 17 or d in (20, 30, 40):
        print('s_%d in (%.9f, %.9f)' % (d, float(lo), float(hi)))
    assert prev is None or hi < prev
    prev = lo
print('s_d strictly decreasing for 12 <= d <= 20: yes')
for d in (15, 16):
    print('n = 4, d = %d: psi((d+1)/2) - psi((d-4)/2) =' % d, float((psi(F(d + 1, 2)) - psi(F(d - 4, 2))).mid), ' 2 log 2 - 1 =', float((2 * iv.log(2) - 1).mid))
for d in (12, 13):
    print('n = 5, d = %d: psi((d+1)/2) - psi((d-5)/2) =' % d, float((psi(F(d + 1, 2)) - psi(F(d - 5, 2))).mid), ' 2/3 =', 2 / 3)
