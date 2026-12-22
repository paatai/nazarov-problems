# Curated by Paata Ivanisvili
# Checks, for d = 3, 5, 6, 7, of the formulas used in constructor_A.md:
#  (a) D_H A_H(x,tau)[G] = 2 m kappa x^{(3-d)/2} int N^{m-1} p q G dy          (finite differences)
#  (b) T_eps(z) = z + eps X_0(z) + O(eps^2),  X_0 = -2(1-z^2) delta(z),  delta = A - mean A, A = a'
#  (c) nu_eps(z) = 1 + eps n_0(z) + O(eps^2), n_0 = -2(1-z^2) ( m A'(z) + delta(z)/z )
#  (d) sign of (mean beta_*)'(1) for the profiles delta_*  (exact rational arithmetic)
#  (e) P-condition: ( p^{d-2} q )_even depends only on (p^{d-1})_even
import numpy as np
from fractions import Fraction as F
from numpy.polynomial import polynomial as Po
from scipy.special import roots_jacobi, beta as Beta, gamma
from scipy.optimize import brentq

def cj(j, d):
    r = F(1)
    for i in range(j): r *= F(2*i+1, 2*i+d-1)
    return r

def profile(d):
    # delta_* as list of coefficients in w (degree 4), then beta_* and mean beta_*
    if d == 3:
        th = F(4, 5); dl = [F(0), -th, 1+2*th, -(2+th), F(1)]
    else:
        dl = [F(0), F(0), F(1), F(-2), F(1)]
    be = [F(0)]+[dl[j]/(1-cj(j, d)) for j in range(1, 5)]
    bb = [F(0)]+[be[j]*cj(j, d) for j in range(1, 5)]
    return dl, be, bb

class Geo:
    def __init__(s, d, H):
        s.d, s.m, s.H = d, (d-2)/2, H
        s.H1 = Po.polyder(H); s.H2 = Po.polyder(s.H1)
        s.v, s.w = roots_jacobi(120, s.m-1, s.m-1)
        s.kap = np.pi**((d-2)/2)/gamma((d-2)/2+1)
    def pqX(s, y):
        H, h1, h2 = (Po.polyval(y, c) for c in (s.H, s.H1, s.H2))
        p = H-y*h1
        return p, p+(1-y*y)*h2, y*H+(1-y*y)*h1
    def N(s, x, t, y):
        p, q, X = s.pqX(y)
        return x*(1-y*y)*p**2-(1-x)*(t-X)**2
    def ends(s, x, t):
        r = np.sqrt(x); f = lambda y: s.N(x, t, y)
        return -brentq(f, -1.05, -0.5*r, xtol=1e-15), brentq(f, 0.5*r, 1.05, xtol=1e-15)
    def nodes(s, x, t):
        ym, yp = s.ends(x, t); c = (yp-ym)/2; h = (yp+ym)/2
        y = c+h*s.v; R = s.N(x, t, y)/(h*h*(1-s.v**2))
        return y, h, R
    def a(s, x, t):
        y, h, R = s.nodes(x, t); p, q, X = s.pqX(y)
        return h**(2*s.m-1)*np.sum(s.w*R**(s.m-1)*(t-X)*q)
    def A(s, x, t):
        y, h, R = s.nodes(x, t); p, q, X = s.pqX(y)
        return s.kap*x**((1-s.d)/2)*h**(2*s.m+1)*np.sum(s.w*(1-s.v**2)*R**s.m*q)
    def DA(s, x, t, G):
        y, h, R = s.nodes(x, t); p, q, X = s.pqX(y)
        return 2*s.m*s.kap*x**((3-s.d)/2)*h**(2*s.m-1)*np.sum(s.w*R**(s.m-1)*p*q*Po.polyval(y, G))
    def tau(s, x):
        return brentq(lambda t: s.a(x, t), -0.2, 0.2, xtol=1e-15)
    def dN(s, x, t, y):
        # d/dy N = -2 x y p q + 2 (1-x)(t-X) q
        p, q, X = s.pqX(y)
        return -2*x*y*p*q+2*(1-x)*(t-X)*q
    def Tnu(s, z):
        # x with y_-(x)=z, then T=y_+(x), nu=k_-/k_+
        def g(x): return s.ends(x, s.tau(x))[0]-z
        x = brentq(g, max(0.1, z*z-0.05), min(1.0, z*z+0.05), xtol=1e-15)
        t = s.tau(x); ym, yp = s.ends(x, t)
        k = lambda y, sg: abs(s.dN(x, t, sg*y))**(s.m-1)*s.pqX(sg*y)[1]/(y*s.pqX(sg*y)[0]**(s.d-3))
        return yp, k(ym, -1)/k(yp, 1)

for d in (3, 5, 6, 7):
    m = (d-2)/2; dl, be, bb = profile(d)
    s1 = sum(j*bb[j] for j in range(1, 5))
    print("d=%d: (mean beta_*)'(1) = %s = %.6f" % (d, s1, float(s1)))
    y0 = 0.7
    a = np.zeros(10)
    for j in range(1, 5): a[2*j+1] = -float(be[j])/((2*j+1)*y0**(2*j))
    A = lambda z: -sum(float(be[j])*(z/y0)**(2*j) for j in range(1, 5))
    Ap = lambda z: -sum(2*j*float(be[j])*z**(2*j-1)/y0**(2*j) for j in range(1, 5))
    dA = lambda z: -sum(float(dl[j])*(z/y0)**(2*j) for j in range(1, 5))
    X0 = lambda z: -2*(1-z*z)*dA(z)
    n0 = lambda z: -2*(1-z*z)*(m*Ap(z)+dA(z)/z)
    e = 2e-4
    g1 = Geo(d, np.concatenate([[1.0], e*a[1:]])); g2 = Geo(d, np.concatenate([[1.0], -e*a[1:]]))
    for z in (0.5, 0.7, 0.85, 0.97):
        T1, n1 = g1.Tnu(z); T2, n2 = g2.Tnu(z)
        print("   z=%.2f  X: %.6f (formula %.6f)   n: %.6f (formula %.6f)" % (z, (T1-T2)/(2*e), X0(z), (n1-n2)/(2*e), n0(z)))
    # (a)
    G = np.array([0.1, 0.3, -0.2, 0.5, 0.1, -0.3]); H = np.zeros(10); H[0] = 1; H[1:] = 0.02*a[1:]
    HG = lambda t: H+t*np.concatenate([G, np.zeros(4)])
    t0 = 0.03; h = 1e-5
    for x in (0.4, 0.8, 0.99):
        fd = (Geo(d, HG(h)).A(x, t0)-Geo(d, HG(-h)).A(x, t0))/(2*h)
        print("   x=%.2f  D_H A: finite difference %.9f, formula %.9f" % (x, fd, Geo(d, H).DA(x, t0, G)))
    # (e)
    yy = np.linspace(0.05, 0.95, 7); p, q, _ = Geo(d, H).pqX(yy); pm, qm, _ = Geo(d, H).pqX(-yy)
    Th = lambda y: Geo(d, H).pqX(y)[0]**(d-1)
    st = 1e-5
    lhs = p**(d-2)*q+pm**(d-2)*qm
    S = lambda y: Th(y)+Th(-y)
    rhs = S(yy)-(1-yy**2)*(S(yy+st)-S(yy-st))/(2*st)/((d-1)*yy)
    print("   even part of curvature function: max error %.1e" % abs(lhs-rhs).max())
