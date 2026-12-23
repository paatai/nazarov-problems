# Curated by Paata Ivanisvili
# Paper audit 1, Proposition 5.2: test at random points, own code from the printed text (Sections 2.3 and 5.5), floating point.  Every point (c,v,w) must be impossible for a normalized solution
# or belong to an element of C_n with c_1 <= c <= c_2, r <= r_0, R >= R_0.  At a single point (E2) is used in its optimal form: max E rho^(n+2) for given E rho^(n-1) = 1, E rho^n = v, 0 <= rho <= R_0
# is attained for a distribution on {xi, R_0}.   Usage: python3 covering_random.py DIRECTORY_WITH_THE_CERTIFICATES
import sys, numpy as np
from math import lgamma, exp, pi, log
D = sys.argv[1]; rng = np.random.default_rng(11); kap = lambda m: exp(m/2*log(pi) - lgamma(m/2 + 1))
def lists(fn):
    t = [w for l in open(fn) if not l.startswith('#') for w in l.split()]; p = 0; out = []
    while p < len(t): n, k, e, I, J, M = map(int, t[p:p+6]); out.append([float(x) for x in t[p+6:p+10]] + [e]); p += 6 + 4 + 4 + 32 + 8 + 6 + 3*I + 2*J + 3*M
    return np.array(out)
def Vflat(I, n): a = (n*I - 1)/(n - 1); u = 1 - a; return (a**3/3 + u*(a*a/n + 2*a*u/(n*(n + 1)) + 2*u*u/(n*(n + 1)*(n + 2))))/I
def Vsharp(I, n):                               # g = 1 - s t, by Gauss quadrature, s by bisection
    x, w = np.polynomial.legendre.leggauss(24); x, w = (x + 1)/2, w/2; lo, hi = np.zeros_like(I), np.ones_like(I)
    for _ in range(60): s = (lo + hi)/2; J = ((1 - s[:, None]*x)**(n - 1))@w; lo, hi = np.where(J > I, s, lo), np.where(J > I, hi, s)
    s = (lo + hi)/2; g = (1 - s[:, None]*x)**(n - 1); return (g@(w*x*x))/(g@w)
for n in range(5, 13):
    C = lists('%s/certs_n%d.txt' % (D, n)); grid = np.linspace(1/n, 1, 4001); cb = np.sqrt(Vsharp(grid, n)/Vflat(grid, n)).max(); tot = left = bad = 0; mr = mR = 9.; used = np.zeros(len(C), bool)
    for part in range(8):
        m = 250000; c = 1 + (cb - 1)*rng.uniform(size=m)**rng.choice([1., 2.], size=m); v = 1 + (np.sqrt((n + 2)/3) - 1)*rng.uniform(size=m)**2; w = ((n + 2)/3/v**2 - 1)*rng.uniform(size=m)**2; tot += m
        I = kap(n)*v/(2*kap(n - 1)*c); ok = (I >= 1/n) & (I <= 1) & (v <= c**n) & (w >= 0); c, v, w, I = c[ok], v[ok], w[ok], I[ok]; r0 = np.sqrt((1 + w)*v*v/((n + 2)*Vsharp(I, n))); R0 = np.sqrt((1 + w)*v*v/((n + 2)*Vflat(I, n)))
        ok = (r0 <= 1) & (R0 >= c) & (v <= R0); c, v, w, r0, R0 = c[ok], v[ok], w[ok], r0[ok], R0[ok]; lo, hi = np.zeros_like(c), np.ones_like(c)
        for _ in range(60): xi = (lo + hi)/2; p = (1 - xi**(n - 1))/(R0**(n - 1) - xi**(n - 1)); vv = xi**n + p*(R0**n - xi**n); lo, hi = np.where(vv > v, xi, lo), np.where(vv > v, hi, xi)
        ok = (1 + w)*v**3 <= p*R0**(n + 2) + (1 - p)*xi**(n + 2); c, r0, R0 = c[ok], r0[ok], R0[ok]; left += len(c)
        good = (C[None, :, 0] <= c[:, None]) & (c[:, None] <= C[None, :, 1]) & (C[None, :, 2] <= r0[:, None]) & (R0[:, None] <= C[None, :, 3]); bad += (~good.any(1)).sum(); used |= good.any(0)
    print('n = %2d: c <= %.4f, %d random points, %d not excluded by the a priori bounds and (E2), %d of them without a certificate; elements of C_n that occur: %d of %d' % (n, cb, tot, left, bad, used.sum(), len(C)))
