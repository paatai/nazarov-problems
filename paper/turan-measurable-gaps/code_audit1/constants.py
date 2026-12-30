# Curated by Paata Ivanisvili
# Constants of turan-measurable-gaps in 40 digits (paper audit 1).
from mpmath import mp, mpf, log, cos, acos, exp, pi, sqrt, atanh, quad, e
mp.dps = 40
def show(t, v, b, up=True): print('%-52s %s  %s %s  %s' % (t, mp.nstr(v, 12), '<=' if up else '>=', b, (v <= mpf(b)) if up else (v >= mpf(b))))
show('-2 log cos 1.095', -2*log(cos(mpf('1.095'))), '1.562'); show('1.562 < pi/2', mpf('1.562'), mp.nstr(pi/2, 15)); print('2 arccos(e^(-pi/4)) =', mp.nstr(2*acos(exp(-pi/4)), 12))
l = lambda a: (1 + 1/a)*log(1 + a); a = mpf(3)/2; s = exp(l(a))*(1/a - log(1 + a)/a**2)
show('Lemma 5.1: slope', s, '1.1947'); show('Lemma 5.1: intercept', exp(l(a)) - a*s, '2.8131')
# with rounded numbers the line must stay above e^l for all a > 0: e^l is concave, slope at infinity is 1, value at 0 is e
print('min over a of 2.8131 + 1.1947 a - e^l(a):', mp.nstr(min(mpf('2.8131') + mpf('1.1947')*x - exp(l(x)) for x in [mpf(k)/1000 for k in range(1, 20000)]), 8))
K = log(4*e); show('grad Y', 2/pi*(5*log(2) - 3), '0.2966'); show('G(0), Jensen', K/2 + log(4 + 4*sqrt(3)/pi), '3.0186')
print('   G(0) exact', mp.nstr(K/2 + quad(lambda t: log(4 + 2*sqrt(3)*cos(t/2)), [0, pi])/pi, 12)); show('oscillation of G', K + log((1 + sqrt(3))**2/4), '3.0102'); show('3/(4 pi) 3.0102', 3/(4*pi)*mpf('3.0102'), '0.7187')
show('coefficient of m in |g|', mpf('0.5') + mpf('0.7187') + mpf('1.5')*mpf('3.0186'), '5.75'); show('coefficient of S in |g|', mpf('0.5') + 3/(2*pi) + mpf('0.1483') + 9/(2*pi), '2.56')
m, S = mpf('5.6262') + mpf('1.1947')*mpf('5.75'), mpf('5.6262')*3/pi + mpf('1.1947')*mpf('2.56'); show('12.496', m, '12.496'); show('8.4311', S, '8.4311'); show('final constant', sqrt(mpf('12.496')**2 + 4*mpf('8.4311')**2), '21')
from mpmath import legendre
bad = [(n, r) for n in range(1, 41) for r in [1 + mpf(k)/20 for k in range(0, 400)] if sum((2*k + 1)*legendre(k, 2*r - 1)**2 for k in range(n)) > min((n*(2*r - 1 + 2*sqrt(r*r - r))**(n - 1))**2, (4*r)**(2*(n - 1)))*(1 + mpf(10)**-25)] if False else None
def cn2(n, r):
    x = 2*r - 1; p0, p1 = mpf(1), x; t = mpf(1)
    for k in range(1, n):
        t += (2*k + 1)*p1**2; p0, p1 = p1, ((2*k + 1)*x*p1 - k*p0)/(k + 1)
    return t
worst = [0, 0]
for n in range(1, 61):
    for r in [1 + mpf(k)/50 for k in range(0, 300)] + [mpf(10)**k for k in range(1, 7)]:
        c = cn2(n, r); worst[0] = max(worst[0], c/(n*(2*r - 1 + 2*sqrt(r*r - r))**(n - 1))**2); worst[1] = max(worst[1], c/(4*r)**(2*(n - 1)))
print('c_n(r)^2 / (n rho^(n-1))^2: max', mp.nstr(worst[0], 10), '  c_n(r)^2/(4r)^(2n-2): max', mp.nstr(worst[1], 10), ' (n <= 60)')
