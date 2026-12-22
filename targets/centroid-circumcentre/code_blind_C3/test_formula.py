# Curated by Paata Ivanisvili
# Test, not part of the proof: E(s) from (4.5) by 30-digit quadrature with mpmath (own root finder for h, no scaling),
# divided by (1-s^2)^((n-1)/2), must lie in the balls returned by Fixed.F and Box.F.
import random
from mpmath import mp, mpf, quad, sqrt, sin, cos, acos, atan, linspace
from verify import *
mp.dps = 30
random.seed(3)
def root(d):
    n = d - 1; f = lambda h: n*d*quad(lambda a: cos(a)**(n - 1)*(cos(a) - h), [0, acos(h)]) - h**d
    a, c = mpf('0.5'), 1 - mpf(10)**-14
    for _ in range(95):
        m = (a + c)/2
        if f(m) > 0: a = m
        else: c = m
    return a
def inball(ball, x):
    return bool(abs(ball - arb(mp.nstr(x, 28))) < arb(10)**-24 or ball.contains(arb(mp.nstr(x, 28), 1e-24)))
bad_ = cnt = 0; w = 0
for d in (3, 4, 5, 8, 17, 60, 125, 300, 1000, 5000, 10**6):
    n = d - 1; h = root(d); r = sqrt(1/h**2 - 1); rho = (mpf(1)/n - h**n*(1 - sqrt(1 - h*h))/d)/(1 - h) - 1; eps = d*(1 - h); sp = r/sqrt(r*r + rho*rho); E = d*r*r/2
    objs = []
    if d <= 1000: objs.append(Fixed(d))
    if d >= 125: mu = d**(-1/3.); objs.append(make_box(mu*(1 - 1e-9), mu*(1 + 1e-9)))
    for _ in range(12):
        s = random.uniform(-0.999, 0.999); s = mpf(s)*(eps if s < 0 else sp)
        p0 = acos(s); de = atan(rho*s/sqrt(1 - s*s)); a_s = acos(h - s/d); lo_ = max(de, -acos(h))
        N = (1 - s*s)**(mpf(n - 1)/2)
        val = n*d*quad(lambda t: (sin(p0 - t)/sqrt(1 - s*s))**(n - 1)*(cos(t) - h), linspace(lo_, a_s, 5)) - (sin(p0 - a_s)/sqrt(1 - s*s))**n*sqrt(1 - s*s)*cos(a_s)
        q = s/sqrt(1 - s*s)/E; qb = arb(mp.nstr(q, 28), 1e-20)
        for P in objs:
            kw = {'x0const': arb(-1)} if d == 3 and q*rho*E/r < -1 else {}
            b0 = P.F(qb, 0, **kw)[0]; cnt += 1; ok = inball(b0, val); bad_ += not ok; w = max(w, float(b0.rad()))
            if not ok: print('MISMATCH', d, type(P).__name__, float(q), b0, val)
print('compared %d values, mismatches %d, largest ball radius %.1e' % (cnt, bad_, w))
