"""Exact and numerical checks of single formulas (no part of the proof).
1. One-point data of the plane wave: covariance of (g, grad g, a, b).
2. Critical points above a level: c = (l/2) d(l) against the closed form known for spherical harmonics.
3. The two-point determinant: det >= c * eps * (eps + |z|^2)^2.
4. I(unit disc) = 8/3 and Var int (g^2-1) / R^3 -> 4 I for a disc.
"""
import numpy as np, sympy as sp
from scipy.special import j0, j1, jv
from scipy.integrate import quad

print("1. one-point covariances (spectral averages over the circle)")
ph = sp.symbols('ph', real=True)
c, s = sp.cos(ph), sp.sin(ph)
av = lambda e: sp.simplify(sp.integrate(sp.expand(e), (ph, 0, 2*sp.pi)) / (2*sp.pi))
# symbols: g -> 1, g_j -> i th_j, a -> -(c^2-s^2)/2, b -> -c s
real = {'g': sp.Integer(1), 'a': -(c**2 - s**2)/2, 'b': -c*s}
for p in real:
    print("   ", p, [av(real[p]*real[q]) for q in real])
print("    grad:", av(c*c), av(s*s), av(c*s))

print("2. critical points above level t: (t^2/3) pi_c(t)^2 against (int_t^oo p1)^2")
t = sp.symbols('t', real=True)
pi_c = sp.sqrt(3)/sp.sqrt(8*sp.pi)*(2*sp.exp(-t**2) + t**2 - 1)*sp.exp(-t**2/2)
p1 = sp.exp(-sp.Rational(3, 2)*t**2)*(2 - 6*t**2 - sp.exp(t**2)*(1 - 4*t**2 + t**4))/sp.sqrt(8*sp.pi)
print("    d/dt [ t pi_c / sqrt 3 ] - p1 =", sp.simplify(sp.diff(t*pi_c/sp.sqrt(3), t) - p1))
e = sp.symbols('e', positive=True); L = sp.symbols('L', positive=True)
dens = sp.exp(-L/2)/(sp.pi*sp.sqrt(2*sp.pi))*sp.Rational(1, 4)*(
    sp.integrate((L-e)*sp.exp(-e), (e, 0, L)) + sp.integrate((e-L)*sp.exp(-e), (e, L, sp.oo)))
print("    density of critical points at level t, t^2=L:", sp.simplify(dens))
print("    minus pi_c/(2 pi sqrt 3):", sp.simplify(dens - pi_c.subs(t, sp.sqrt(L))/(2*sp.pi*sp.sqrt(3))))

print("3. two-point determinant")
def B(z):
    r = np.hypot(*z)
    k = j0(r)
    if r < 1e-9:
        return np.diag([1., .5, .5])
    kp = -j1(r); kpp = -j0(r) + j1(r)/r
    u = np.array(z)/r
    gr = kp*u
    hs = kpp*np.outer(u, u) + kp/r*(np.eye(2) - np.outer(u, u))
    M = np.zeros((3, 3))
    M[0, 0] = k; M[0, 1:] = gr; M[1:, 0] = -gr; M[1:, 1:] = -hs
    return M   # E[(g,grad g)(0)^T (g,grad g)(z)]
A = np.diag([1., .5, .5]); worst = np.inf
for eps in np.logspace(-8, 0, 60):
    tau2 = 1 - eps
    for r in np.logspace(-4, np.log10(2*np.sqrt(2)), 80):
        for al in (0., .3, .785):
            b = B((r*np.cos(al), r*np.sin(al)))
            d = np.linalg.det(A - tau2*b.T@np.linalg.inv(A)@b)
            worst = min(worst, d/(eps*(eps + r*r)**2))
print("    min det/(eps (eps+|z|^2)^2) over the grid: %.4f" % worst)

print("4. energy")
chord = lambda r: 2*np.arccos(r/2) - r/2*np.sqrt(4 - r*r)      # |D cap (D+z)|, |z|=r, unit disc
print("    I(disc) =", quad(lambda r: chord(r), 0, 2)[0], " 8/3 =", 8/3)
for R in (25, 100, 400):
    f = lambda r: 2*j0(r)**2*R*R*chord(r/R)*2*np.pi*r
    v = sum(quad(f, a, min(a+5, 2*R), limit=200)[0] for a in np.arange(0, 2*R, 5))
    print("    R=%4d  Var int(g^2-1)/R^3 = %.4f   (4 I = %.4f)" % (R, v/R**3, 32/3))
