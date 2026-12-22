# Curated by Paata Ivanisvili
# Test, not part of the proof: F'(q), F''(q) by numerical differentiation of the unscaled formula (4.5) (mpmath, 25 digits)
# against the balls of Fixed.F (power series in ball arithmetic).
from mpmath import mp, mpf, quad, sqrt, sin, cos, acos, atan, diff, linspace
from ballfun import *
mp.dps = 25
def params(d):
    n = d - 1; f = lambda h: n*d*quad(lambda a: cos(a)**(n - 1)*(cos(a) - h), [0, acos(h)]) - h**d
    a, c = mpf('0.5'), 1 - mpf(10)**-13
    for _ in range(80):
        m = (a + c)/2
        if f(m) > 0: a = m
        else: c = m
    h = a; return n, h, (mpf(1)/n - h**n*(1 - sqrt(1 - h*h))/d)/(1 - h) - 1
worst = 0; cnt = 0
for d in (3, 4, 10, 40, 1000):
    n, h, rho = params(d); r2 = 1/h**2 - 1; E = d*r2/2; P = Fixed(d)
    def F(q):
        k = E*q; s = k/sqrt(1 + k*k); p0 = acos(s); de = atan(rho*k); a_s = acos(h - s/d); c = sqrt(1 - s*s)
        return n*d*quad(lambda t: (sin(p0 - t)/c)**(n - 1)*(cos(t) - h), linspace(de, a_s, 4)) - (sin(p0 - a_s)/c)**n*c*cos(a_s)
    for q in (mpf('-0.5'), mpf('-0.15'), mpf(0), mpf('0.1'), mpf('0.6')):
        b = P.F(arb(mp.nstr(q, 25)))
        for k in (1, 2):
            v = diff(F, q, k); e = abs(float(b[k].mid()) - float(v)); worst = max(worst, e - float(b[k].rad())); cnt += 1
print('derivatives compared: %d, largest distance from the ball: %.1e' % (cnt, max(worst, 0)))
