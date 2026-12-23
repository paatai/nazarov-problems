"""R4 checks for bodies of revolution rho(theta) = g(theta_3), g even on [-1,1].

(a) reduction: per(s) (s = sin(angle(u,e3))) = 4 int_0^{pi/2} sqrt(g(s sin t)^2 + s^2 cos^2 t g'(s sin t)^2) dt,
    compared with the direct 3D great-circle integral.
(b) Abel identity (any g, any constant c):
      int_0^y s (per(s)-2 pi c)/4 / sqrt(y^2-s^2) ds = (pi/2) int_0^y (g-c) dz + int_0^y Q(y,z) dz,
      Q(y,z) = (lam g'^2/2) int_0^1 sqrt(v/(1-v)) dv/(g + sqrt(g^2+g'^2 lam v)),  lam = y^2 - z^2.
(c) differentiated identity:
      d/dy LHS = (pi/2)(g(y)-c) + (y/2) int_0^y g'(z)^2 Theta(y,z) dz,
      Theta = int_0^1 sqrt(v/(1-v)) dv / sqrt(g^2 + g'^2 (y^2-z^2) v).
"""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import roots_jacobi

xj, wj = roots_jacobi(40, -0.5, 0.5)
VJ = (xj + 1) / 2; WJ = wj / 2          # int_0^1 sqrt(v/(1-v)) f(v) dv ~ sum WJ f(VJ)
assert abs(WJ.sum() - np.pi / 2) < 1e-12
xl, wl = leggauss(200)

def gl(a, b, f):
    x = (b - a) / 2 * xl + (a + b) / 2
    return (b - a) / 2 * np.sum(wl * f(x))

rng = np.random.default_rng(3)
cf = rng.normal(size=4) * np.array([0.08, 0.05, 0.03, 0.02])
def g(z):
    return 1.0 + cf[0] * z ** 2 + cf[1] * z ** 4 + cf[2] * np.cos(3 * z ** 2) + cf[3] * z ** 6
def gp(z):
    return 2 * cf[0] * z + 4 * cf[1] * z ** 3 - 6 * z * cf[2] * np.sin(3 * z ** 2) + 6 * cf[3] * z ** 5

def per_formula(s):
    return 4 * gl(0, np.pi / 2, lambda t: np.sqrt(g(s * np.sin(t)) ** 2 + (s * np.cos(t) * gp(s * np.sin(t))) ** 2))

def per_3d(s):
    al = np.arcsin(s)
    u = np.array([np.sin(al), 0, np.cos(al)])
    th = np.array([0, 1.0, 0]); ta = np.cross(u, th)
    def integrand(t):
        gam = np.cos(t)[:, None] * th + np.sin(t)[:, None] * ta
        dg = -np.sin(t)[:, None] * th + np.cos(t)[:, None] * ta
        z = gam[:, 2]
        return np.sqrt(g(z) ** 2 + (gp(z) * dg[:, 2]) ** 2)
    return gl(0, 2 * np.pi, integrand)

print("(a) max |per_formula - per_3d| over s in [0,1]:",
      max(abs(per_formula(s) - per_3d(s)) for s in np.linspace(0, 1, 21)))

c = g(0.0)
def Q(y, z):
    lam = y * y - z * z
    G, Gp = g(z), gp(z)
    return lam * Gp ** 2 / 2 * np.sum(WJ / (G + np.sqrt(G ** 2 + Gp ** 2 * lam * VJ)))

def Theta(y, z):
    G, Gp = g(z), gp(z)
    return np.sum(WJ / np.sqrt(G ** 2 + Gp ** 2 * (y * y - z * z) * VJ))

def lhs(y):
    # s = y sin(phi)
    return gl(0, np.pi / 2, lambda ph: np.array([y * np.sin(p) * (per_formula(y * np.sin(p)) - 2 * np.pi * c) / 4 for p in ph]))

def rhs(y):
    return np.pi / 2 * gl(0, y, lambda z: g(z) - c) + gl(0, y, lambda z: np.array([Q(y, zz) for zz in z]))

print("(b) Abel identity:")
for y in (0.3, 0.6, 0.9, 1.0):
    L, R = lhs(y), rhs(y)
    print("    y=%.2f  LHS=%.12f  RHS=%.12f  diff=%.2e" % (y, L, R, L - R))
print("(c) differentiated identity (central difference of LHS):")
for y in (0.3, 0.6, 0.9):
    hh = 1e-4
    dL = (lhs(y + hh) - lhs(y - hh)) / (2 * hh)
    R = np.pi / 2 * (g(y) - c) + y / 2 * gl(0, y, lambda z: np.array([gp(zz) ** 2 * Theta(y, zz) for zz in z]))
    print("    y=%.2f  dLHS/dy=%.10f  formula=%.10f  diff=%.2e" % (y, dL, R, dL - R))
