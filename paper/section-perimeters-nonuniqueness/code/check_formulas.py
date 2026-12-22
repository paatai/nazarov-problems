# Curated by Paata Ivanisvili
# Direct numerical tests of two formulas (not used in the proofs).
# 1. Lemma 4.1 with j = 4: the first variation -T g of the perimeters against finite differences.
# 2. Lemma 8.2: the two orthogonality relations, for the arcs of circles above the latitude z/rho = v0 on the unit sphere with centre (0,0,c1).
import numpy as np
pi = np.pi; T4 = lambda x: 8*x**4 - 8*x**2 + 1

# 1. Gamma = rho*G(z/rho), g = rho*a(z/rho)*cos(4 chi)
c = 2.3
G = lambda v: np.sqrt(1 + v**2/c**2) + .05*np.exp(-v**2)
G1 = lambda v: v/c**2/np.sqrt(1 + v**2/c**2) - .1*v*np.exp(-v**2)
G2 = lambda v: 1/c**2/(1 + v**2/c**2)**1.5 + (-.1 + .2*v**2)*np.exp(-v**2)
a = lambda v: (1 + .7*v**2)/(1 + v**2)**2.5
def per(P, beta, eps, n=4000):
    """Perimeter of the section by the plane z = P (x1 cos beta + x2 sin beta) for the gauge function Gamma + eps*g."""
    t = np.arange(n)*2*pi/n; l = np.sqrt(1 + P*P)
    e1 = np.array([np.cos(beta), np.sin(beta), P])/l; e2 = np.array([-np.sin(beta), np.cos(beta), 0])
    X = np.outer(np.cos(t), e1) + np.outer(np.sin(t), e2); rho = np.hypot(X[:, 0], X[:, 1]); v = X[:, 2]/rho; chi = np.arctan2(X[:, 1], X[:, 0])
    r = 1/(rho*(G(v) + eps*a(v)*np.cos(4*chi))); rt = np.fft.irfft(1j*np.arange(n//2 + 1)*np.fft.rfft(r), n=n)
    return np.sqrt(r*r + rt*rt).mean()*2*pi
x, w = np.polynomial.legendre.leggauss(200); chi = (x + 1)*pi/4; w = w*pi/4
for P, beta in ((.4, .3), (1.7, 0.), (6., 1.1)):
    v = P*np.cos(chi); r = P*P - v*v; N = G(v) - v*G1(v); k = (N + r*G2(v))/(G(v)**2 + r*(N*N + G1(v)**2))**1.5
    Tg = 4*(1 + P*P)*np.cos(4*beta)*np.sum(w*k*a(v)*T4(v/P))
    print("Lemma 4.1, P=%.1f, beta=%.1f: -Tg = %.8f, finite difference %.8f" % (P, beta, -Tg, (per(P, beta, 1e-4) - per(P, beta, -1e-4))/2e-4))

# 2. weight w_i of (8.6), normal velocity f(z/rho)*cos(4 chi)
c1, v0 = 3.0, 3.3; b = np.sqrt(c1**2 - 1)
def arc(P, f):
    """Integral of (curvature)*(normal velocity in the plane) over the arc z/rho > v0 of the section by the plane z = P x1."""
    l = np.sqrt(1 + P*P); Y = np.sqrt(1 - c1**2/l**2); s = np.linspace(0, pi, 20001)
    x1 = c1*P/l**2 + Y*np.cos(s)/l; z = P*x1; x2 = Y*np.sin(s); v = z/np.hypot(x1, x2); z_ok = v >= v0
    return np.trapezoid(np.where(z_ok, f(v)*np.cos(4*np.arctan2(x2, x1)), 0), s)*2/Y
for name, f in (("v^-4", lambda v: v**-4.), ("(1+sin v) v^-4", lambda v: (1 + np.sin(v))/v**4)):
    y, q = np.polynomial.legendre.leggauss(160); u = (y + 1)/2; X = b/v0*(1 - u**2); jac = b/v0*u*q
    val = np.array([arc(b/X_, f) for X_ in X]); w0 = np.sqrt(1 - X**2)*b*b/(X**2 + b*b)
    print("Lemma 8.2, velocity %s: i=0: %.1e, i=1: %.1e; for comparison i=2 (no relation): %.1e, integral of the absolute value: %.1e"
          % (name, np.sum(jac*w0*val), np.sum(jac*w0*X**2*val), np.sum(jac*w0*X**4*val), np.sum(jac*w0*abs(val))))
