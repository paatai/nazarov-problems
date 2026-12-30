# Curated by Paata Ivanisvili
# Hostile audit of Theorem 4: weak form of the equation for k=1 (N lines), computed as an absolutely convergent
# double integral near the diagonal (no principal value is used):
#   W(s) = 1/2 int int K_1(x-y)(phi(x)-phi(y)) dnu dnu,   nu=|x|^{s-1} sum H^1|L_i,
#   phi(x)=psi(|x-p|/rho)-psi(|x+p|/rho), p=1.5 e_1, rho=0.5, psi(t)=(1-t^2)^2_+   (so int phi dnu=0).
# Prediction of the paper: W(s)=2 c(s) int psi dnu with c=own+(N-1)*other, so W=0 exactly at the root s(1,N).
import numpy as np
from math import gamma, pi, sqrt
gx, gw = np.polynomial.legendre.leggauss(60)
def quad(f, pts):
    tot = 0.0
    for a, b in zip(pts[:-1], pts[1:]):
        x = 0.5*(b-a)*gx+0.5*(a+b); tot += 0.5*(b-a)*np.dot(gw, f(x))
    return tot
psi = lambda t: np.where(np.abs(t) < 1, (1-t*t)**2, 0.0)
p, rho = 1.5, 0.5
phi = lambda x: psi((x-p)/rho)-psi((x+p)/rho)
def graded(a, b, n=12, q=0.35, left=True, right=True):
    # geometric mesh towards both ends (algebraic end point singularities)
    m = 0.5*(a+b); h = 0.5*(b-a)
    L = [a+h*q**k for k in range(n, 0, -1)] if left else []
    R = [b-h*q**k for k in range(1, n+1)] if right else []
    return [a]+L+[m]+R+[b]
def H(u, s):
    w = lambda x: np.abs(x)**(s-1)
    f = lambda x: (phi(x)-phi(x-u))*w(x)*w(x-u)
    br = sorted(set([0.0, u, p-rho, p+rho, -p-rho, -p+rho, p-rho+u, p+rho+u, -p-rho+u, -p+rho+u]))
    tot = 0.0
    for a, b in zip(br[:-1], br[1:]):
        if b-a > 1e-14: tot += quad(f, graded(a, b))
    return tot
def same(s):
    m = 1/(2-s)
    near = quad(lambda v: np.array([ (vv**m)**(-s)*H(vv**m, s)*m*vv**(m-1) for vv in v]), list(np.linspace(0, 0.25**(1/m), 4)))
    brk = [0.25, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 5.0, 8.0]
    mid = quad(lambda u: np.array([uu**(-s)*H(uu, s) for uu in u]), brk)
    far = quad(lambda z: np.array([(1/zz)**(-s)*H(1/zz, s)/zz**2 for zz in z]), [1e-4, 1e-3, 1e-2, 0.05, 0.125])
    # tail u>10^4: u^{-s}H(u) = c u^{-2}(1+O(u^{-2}))
    u0 = 1e4; tail = u0**(-s)*H(u0, s)*u0
    return near+mid+far+tail
def cross(s):
    f = lambda y, x: (x*x+y*y)**(-(s+1)/2)*np.abs(y)**(s-1)
    def inner(x):
        a = quad(lambda v: f(v**(1/s), x)*(1/s)*v**(1/s-1), [0, 0.2, 1.0])
        b = quad(lambda z: f(1/z, x)/z**2, [0, 0.3, 1.0])
        return 2*(a+b)
    g = lambda x: np.array([phi(xx)*abs(xx)**(s-1)*xx*inner(xx) for xx in x])
    return quad(g, [-p-rho, -p, -p+rho])+quad(g, [p-rho, p, p+rho])
def closed(s):
    e = (s-1)/2
    own = -e*pi*gamma(0.5-e)*gamma(s/2)/(gamma(1-e)*gamma((s+1)/2))
    oth = pi*gamma(s/2)/(gamma(0.5)*gamma((s+1)/2))
    return own, oth
for s in [1.4250516009192, 1.616510451257, 1.3, 1.55]:
    mass = quad(lambda x: psi((x-p)/rho)*np.abs(x)**(s-1), [p-rho, p, p+rho])
    a, b = same(s), cross(s); own, oth = closed(s)
    print('s=%.10f same line %.10f (pred %.10f)  one other line %.10f (pred %.10f)  W(N=2)=%.2e  W(N=3)=%.2e' %
          (s, a, 2*own*mass, b, 2*oth*mass, a+b, a+2*b))
