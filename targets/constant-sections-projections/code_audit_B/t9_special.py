"""Special cases.  (1) d=4: T'(y0) = nu(y0) exactly at every crossing y_+=y_-, so a double zero of T(z)-z forces nu(y0)=1 (no flat kernel);
other d for comparison.  (2) centrally symmetric K_1: T=id, nu=1, L1+L2=0 and D M(0)=0.
(3) d=3, the paper's K_1 (y0=.8, eps=.4): P(u)-M(u) with P = (1/2) int |<v,u>| p q dv."""
import numpy as np
from lin import *
from pair import Ends
from scipy.optimize import brentq
H = np.array([1, 0, 0, .06, 0, -.17, 0, .11]); Hs = np.array([1, 0, .08, 0, -.05, 0, .02])
print('(1) crossing points of y_+ and y_- for H = 1+.06y^3-.17y^5+.11y^7')
for d in (3, 4, 5, 6, 7):
    E = Ends(PolyH(H), d, 80); g = lambda x: (lambda r: r[1]-r[2])(E.at_x(x)); xs = np.linspace(.15, .98, 60); v = [g(x) for x in xs]
    for a, b, va, vb in zip(xs, xs[1:], v, v[1:]):
        if va*vb < 0:
            x0 = brentq(g, a, b, xtol=1e-14); h = 1e-3; f = lambda x: np.array(E.at_x(x)[1:]); dy = (8*(f(x0+h)-f(x0-h))-(f(x0+2*h)-f(x0-2*h)))/(12*h)
            t, yp, ym = E.at_x(x0); print("   d=%d y0=%.6f  T'(y0)-1 = %+.8f   nu(y0)-1 = %+.8f" % (d, ym, dy[0]/dy[1]-1, E.kend(x0, t, -1, ym)/E.kend(x0, t, 1, yp)-1))
print('(2) even H = 1+.08y^2-.05y^4+.02y^6 (origin-symmetric body)')
for d in (3, 5):
    L = Lin(Hs, d)
    for z in (.7, .9): D = L.data(z, .5); t = np.linspace(.5, z, 9); print('   d=%d z=%.1f: T-z = %.1e, nu-1 = %.1e, max|L1+L2| = %.1e' % (d, z, D['T']-z, D['nu']-1, np.max(np.abs(D['L1'](t)+D['L2'](t)))))
from t7_explicit import contact
b = contact(3, [0, -.8, 2.6, -2.8, 1], .8, .4)[0].b; S3 = Section(b, 3, 90); gx, gw = np.polynomial.legendre.leggauss(400)


def Pr(b, x):
    s, r = np.sqrt(1-x), np.sqrt(x); br = np.array([-1, -r, r, 1.0]); tot = 0        # |<v,u>| changes its form at y=+-sqrt(x)
    for lo, hi in zip(br, br[1:]):
        if hi-lo < 1e-14: continue
        th = np.pi/2*gx; y = (lo+hi)/2+(hi-lo)/2*np.sin(th); w = gw*np.pi/2*np.cos(th)*(hi-lo)/2
        A, B = s*y, r*np.sqrt(np.maximum(1-y*y, 0)); f = np.arccos(np.clip(-A/np.maximum(B, 1e-300), -1, 1))
        J = np.where(np.abs(A) >= B, 2*np.pi*np.abs(A), 2*(2*A*f-np.pi*A+2*B*np.sin(f))); p, q, X = pqX(b, y); tot += np.sum(w*p*q*J)/2
    return tot


print("(3) d=3, K_1 of the paper; test of P on the unit ball: %.1e" % max(abs(Pr(PolyH([1.0]), x)-np.pi) for x in (.1, .5, .9, 1.)))
xs = np.array([.05, .1, .2, .3, .4, .5, .6, .7, .8, .9, .95, .99, 1.0]); v = np.array([Pr(b, x)-(S3.M(x) if x < 1 else S3.A(1.0, 0.0)) for x in xs])
print('   x=1-<u,e>^2:', ' '.join('%8.2f' % x for x in xs)); print('   P-M        :', ' '.join('%8.1e' % t for t in v)); print('   P-M > 0 for all tested x<1: %s' % bool(np.all(v[:-1] > 1e-10)))
