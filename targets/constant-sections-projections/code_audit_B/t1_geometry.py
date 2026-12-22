"""Lemmas 1.1-1.5: section volumes against a direct computation in R^3 (polar coordinates in the plane), against closed forms, d=3..7,
first variation formula, projections."""
import numpy as np
from scipy.optimize import brentq, minimize_scalar
from body import *
rng = np.random.default_rng(3)


def direct_area3(b, u_s, t, n=400):
    """area of K cut with <v,u>=t, d=3, u=(sqrt(1-s^2),0,s), e=(0,0,1): radial function in the plane by root finding in space.
    K = {(rho,X): rho <= R(X)}, R(X(y)) = sqrt(1-y^2) p(y)."""
    s = u_s; c = np.sqrt(1-s*s)
    u = np.array([c, 0, s]); e1 = np.array([0, 1.0, 0]); e2 = np.cross(u, e1)
    Xmin, Xmax = pqX(b, -1.0)[2], pqX(b, 1.0)[2]

    def R(X):
        if X <= Xmin or X >= Xmax: return 0.0
        y = brentq(lambda y: pqX(b, y)[2]-X, -1, 1, xtol=1e-15)
        return np.sqrt(1-y*y)*pqX(b, y)[0]
    tot = 0
    for k in range(n):
        th = 2*np.pi*(k+.5)/n
        dirn = np.cos(th)*e1+np.sin(th)*e2

        def g(r):
            pt = t*u+r*dirn
            return np.hypot(pt[0], pt[1])-R(pt[2])
        r = brentq(g, 0, 3, xtol=1e-14)
        tot += .5*r*r
    return tot*2*np.pi/n


cf = np.array([1, 0.05, 0.03, -0.11, 0.02, 0.06, 0, -0.01])      # a non-symmetric convex body
b = PolyH(cf)
yy = np.linspace(-1, 1, 2001); p, q, X = pqX(b, yy)
print('test body: min p, q = %.3f %.3f' % (p.min(), q.min()))
S = Section(b, 3, 80)
print('d=3: area by Lemma 1.3 against direct integration in the plane, and maximal sections')
for s in (0.0, 0.2, 0.5, 0.8, 0.9):
    x = 1-s*s
    for tau in (0.03, -0.1):
        a, dd = S.A(x, tau), direct_area3(b, s, s*tau)
        print('  s=%.1f tau=%+.2f  %.12f  %.12f  diff %.1e' % (s, tau, a, dd, a-dd))
    if s > 0:
        tm = S.tau(x)
        r = minimize_scalar(lambda t: -direct_area3(b, s, t, 120), bounds=(-.4, .4), method='bounded', options={'xatol': 1e-8})
        print('      maximal section: %.10f at t=%.6f; direct maximization %.10f at t=%.6f' % (S.M(x), s*tm, -r.fun, r.x))
print('other dimensions: ball with H = 1+0.1y (translate of the unit ball): M = vol of the unit (d-1)-ball')
for d in (3, 4, 5, 6, 7):
    S = Section(PolyH([1, .1]), d, 60); v = np.pi**((d-1)/2)/gamma((d-1)/2+1)
    print('  d=%d' % d, ' '.join('%.1e' % (S.M(x)/v-1) for x in (.2, .5, .9, .999)))
print('first variation (Lemma 1.5): symmetric difference quotient against the formula')
G = np.array([.3, -.2, .5, .7, -.4, .2, .1])
for d in (3, 4, 5, 6, 7):
    m = (d-2)/2
    for x, tau in ((.3, .02), (.7, -.05), (.95, .1)):
        e = 1e-4
        c1 = P.polyadd(cf, e*G); c2 = P.polyadd(cf, -e*G)
        num = (Section(PolyH(c1), d, 80).A(x, tau)-Section(PolyH(c2), d, 80).A(x, tau))/(2*e)
        S = Section(b, d, 80)
        th = 2*m*kappa(d)*x**((3-d)/2)*S.weighted(x, tau, lambda y: pqX(b, y)[0]*pqX(b, y)[1]*P.polyval(y, G))
        print('  d=%d x=%.2f tau=%+.2f  %.9f %.9f  rel %.1e' % (d, x, tau, num, th, num/th-1))
print('projections (Lemma 1.2): for u orthogonal to e the section A_H(1,.) equals the projection; P from the curvature density')
from scipy.integrate import quad


def proj3(b, s, n=200):
    """P(u) = 1/2 int |<u,v>| f(v) dv, d=3, f=p*q, v=(sqrt(1-y^2)cos a, sqrt(1-y^2) sin a, y)"""
    c = np.sqrt(1-s*s)

    def inner(y):
        A, B = s*y, c*np.sqrt(max(0, 1-y*y))
        if abs(A) >= B: return 2*np.pi*abs(A)
        a0 = np.arccos(-A/B)
        return 2*(A*a0+B*np.sin(a0))-2*(A*(np.pi-a0)-B*np.sin(a0))
    f = lambda y: inner(y)*np.prod(pqX(b, y)[:2])
    pts = sorted({-c, 0.0, c})
    v = sum(quad(f, l, r, epsabs=1e-13, epsrel=1e-13, limit=200)[0] for l, r in zip([-1]+pts, pts+[1]) if r > l)
    return .5*v


S = Section(b, 3, 80)
print('  P(u), u orth e: %.12f, A(1,.) = %.12f' % (proj3(b, 0.0), S.A(1.0, .05)))
