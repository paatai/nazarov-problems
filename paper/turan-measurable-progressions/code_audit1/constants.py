# Curated by Paata Ivanisvili
# Paper audit 1 of turan-measurable-progressions: the printed constants, recomputed with 40 digits.
from mpmath import mp, mpf, pi, e, log, sqrt, quad, sin, cos, tan, atan, catalan, chebyt, inf, cot
mp.dps = 40
G = catalan
print('4G/pi - log pi =', mp.nstr(4 * G / pi - log(pi), 12))
S50 = sum((-1) ** k / mpf(2 * k + 1) ** 2 for k in range(50))
print('partial sum k<50 of G:', mp.nstr(S50, 10), '> 0.9159:', S50 > mpf('0.9159'), ' 4*0.9159/3.1416 =', mp.nstr(4 * mpf('0.9159') / mpf('3.1416'), 8), ' log 3.1416 =', mp.nstr(log(mpf('3.1416')), 8))
# r(delta) <= delta^2 and positivity
def r(d):
    return 2 / pi * quad(lambda s: log(pi * d * sin(s / 2) ** 2 / sin(pi * d * sin(s / 2) ** 2)), [0, pi / 2])
for d in ['0.01', '0.3', '0.7', '0.999']:
    d = mpf(d); print('r(%s)/delta^2 = %s' % (mp.nstr(d, 4), mp.nstr(r(d) / d ** 2, 8)))
# direct evaluation of the example
def direct(d):
    I = 2 * quad(lambda s: log(sin(pi * d * sin(s / 2) ** 2)) / pi, [0, pi / 2])
    return -log(4 / d) - I
for d in ['0.05', '0.5', '0.95']:
    d = mpf(d); print('example, delta=%s: direct %s, formula %s' % (mp.nstr(d, 3), mp.nstr(direct(d), 12), mp.nstr(4 * G / pi - log(pi) + r(d), 12)))
# Section 6.4
f = lambda z: sqrt(16 / (pi * e)) * sqrt(4 * z / (1 + z)) * (1 - pi ** 2 * z ** 2 / 15)
best = max((f(mpf(k) / 20000), k) for k in range(1, 10001))
print('max of (6.9) =', mp.nstr(best[0], 8), 'at zeta =', best[1] / 20000, ' sqrt(16/(pi e)) =', mp.nstr(sqrt(16 / (pi * e)), 8), ' log 4 =', mp.nstr(log(4), 8))
GG = lambda z: (1 + z) * (1 + mpf('0.65') * z ** 2) ** 2 - 4 * z
print('G(1/2) =', mp.nstr(GG(mpf(1) / 2), 8), " G'(1/2) =", mp.nstr(mp.diff(GG, mpf(1) / 2), 8), ' min G on [0,1/2] =', mp.nstr(min(GG(mpf(k) / 2000) for k in range(1001)), 8))
print('pi^2/15 =', mp.nstr(pi ** 2 / 15, 8), ' pi e =', mp.nstr(pi * e, 8), ' (log 4)^2 =', mp.nstr(log(4) ** 2, 8), ' pi^2/24 =', mp.nstr(pi ** 2 / 24, 8), ' 0.3*pi^2/4 =', mp.nstr(mpf('0.3') * pi ** 2 / 4, 8))
# T_N(1/sin x), T_N(2r-1) <= (4r)^N/2, Remark 4.1
ok = True
for N in range(1, 12):
    for k in range(1, 60):
        x = pi / 2 * k / 60
        a = chebyt(N, 1 / sin(x)); b = (cot(x / 2) ** N + tan(x / 2) ** N) / 2
        ok &= abs(a - b) < mpf(10) ** -20 * b and a <= (2 / sin(x)) ** N / 2 * (1 + mpf(10) ** -30)
        rr = 1 + mpf(k) / 7
        ok &= chebyt(N, 2 * rr - 1) <= (4 * rr) ** N / 2
        ok &= 1 / sin(pi / (2 * rr)) <= 2 * rr - 1 + mpf(10) ** -30
print('Chebyshev identities and comparisons:', ok)
# arcsine potential and Prop. 1.4
for t in ['0', '0.2', '0.5', '1']:
    t = mpf(t); val = quad(lambda s: log(abs(sin(s / 2) ** 2 - t)) / pi, sorted([mpf(0), 2 * mp.asin(sqrt(t)), pi])); print('potential at', mp.nstr(t, 2), mp.nstr(val + log(4), 5), end='; ')
print()
