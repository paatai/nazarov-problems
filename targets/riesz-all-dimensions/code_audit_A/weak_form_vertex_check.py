# Curated by Paata Ivanisvili
# Hostile audit of Theorem 4: weak form with a test function whose support contains the vertex.
# phi(x)=x_1(1-|x|^2)^2_+ (int phi dnu=0 by symmetry).  A force concentrated at 0 would be visible here:
#   W(s)=1/2 int int K_1(x-y)(phi(x)-phi(y))dnu dnu, prediction 2 c(s) int_0^1 t(1-t^2)^2 t^{s-1}dt, c=own+(N-1)*other.
import numpy as np
from math import gamma, pi
gx, gw = np.polynomial.legendre.leggauss(60)
def quad(f, pts):
    tot = 0.0
    for a, b in zip(pts[:-1], pts[1:]):
        x = 0.5*(b-a)*gx+0.5*(a+b); tot += 0.5*(b-a)*np.dot(gw, f(x))
    return tot
def graded(a, b, n=14, q=0.35):
    m = 0.5*(a+b); h = 0.5*(b-a)
    return [a]+[a+h*q**k for k in range(n, 0, -1)]+[m]+[b-h*q**k for k in range(1, n+1)]+[b]
phi = lambda x: np.where(np.abs(x) < 1, x*(1-x*x)**2, 0.0)
def H(u, s):
    w = lambda x: np.abs(x)**(s-1)
    f = lambda x: (phi(x)-phi(x-u))*w(x)*w(x-u)
    br = sorted(set([-1.0, 0.0, 1.0, u-1, u, u+1])); tot = 0.0
    for a, b in zip(br[:-1], br[1:]):
        if b-a > 1e-13: tot += quad(f, graded(a, b))
    return tot
def same(s):
    m = 1/(2-s)
    near = quad(lambda v: np.array([(vv**m)**(-s)*H(vv**m, s)*m*vv**(m-1) for vv in v]), list(np.linspace(0, 0.25**(1/m), 6)))
    mid = quad(lambda u: np.array([uu**(-s)*H(uu, s) for uu in u]), [0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 2.0, 2.5, 3.0, 5.0, 8.0])
    far = quad(lambda z: np.array([(1/zz)**(-s)*H(1/zz, s)/zz**2 for zz in z]), [1e-4, 1e-3, 1e-2, 0.05, 0.125])
    return near+mid+far+1e4**(-s)*H(1e4, s)*1e4
def cross(s):
    # int over the other line, scaled: int (x^2+y^2)^{-(s+1)/2}|y|^{s-1}dy, computed for x=1 and multiplied by 1/|x|
    g = lambda y: (1+y*y)**(-(s+1)/2)*y**(s-1)
    I = 2*(quad(lambda v: g(v**(1/s))*(1/s)*v**(1/s-1), [0, 0.2, 1.0])+quad(lambda z: g(1/z)/z**2, [0, 0.3, 1.0]))
    return 2*quad(lambda x: phi(x)*x**(s-1)*I, [0, 1e-3, 1e-2, 0.1, 0.5, 1.0])
for s in [1.4250516009192, 1.616510451257, 1.3]:
    e = (s-1)/2
    own = -e*pi*gamma(0.5-e)*gamma(s/2)/(gamma(1-e)*gamma((s+1)/2)); oth = pi*gamma(s/2)/(gamma(0.5)*gamma((s+1)/2))
    mass = quad(lambda t: t*(1-t*t)**2*t**(s-1), [0, 1e-3, 1e-2, 0.1, 0.5, 1.0])
    a, b = same(s), cross(s)
    print('s=%.10f same line %.9f (pred %.9f)  one other line %.9f (pred %.9f)  W(N=2)=%.1e  W(N=3)=%.1e' %
          (s, a, 2*own*mass, b, 2*oth*mass, a+b, a+2*b))
