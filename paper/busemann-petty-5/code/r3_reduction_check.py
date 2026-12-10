"""Checks for the R^4 body-of-revolution reduction of (BP5).

(1) Archimedes formula A(theta) = (4 pi / (3 s)) int_0^s g(z) dz, s = sin(angle(theta, e4)), g(z) = rho(arccos z)^3,
    against an independent quadrature over the great 2-sphere S^3 cap theta^perp (random orthonormal frame, Fibonacci grid).
(2) For the ellipsoid (R,R,R,Z): G(s) H(s) = Z R^3 s, with H(s) = h(arcsin s) computed by brute-force maximisation.
(3) For a non-ellipsoidal convex body of revolution: the forced endpoint relation H'(1-) = R - Z^2/R fails (so it is a genuine
    constraint), while H'(1-) = R - r_e (r_e = curvature radius of the meridian at the equator) holds.
"""
import numpy as np
from scipy.integrate import quad

rng = np.random.default_rng(1)


def fib_sphere(m):
    i = np.arange(m) + 0.5
    zc = 1 - 2 * i / m
    r = np.sqrt(1 - zc ** 2)
    ph = np.pi * (1 + 5 ** 0.5) * i
    return np.stack([r * np.cos(ph), r * np.sin(ph), zc], axis=1)


def section_direct(rho_of_psi, alpha, m=200000):
    th = np.array([np.sin(alpha), 0, 0, np.cos(alpha)])
    Q, _ = np.linalg.qr(np.column_stack([th, rng.standard_normal((4, 3))]))
    basis = Q[:, 1:4]                      # orthonormal basis of theta^perp
    pts = fib_sphere(m) @ basis.T           # points of S^3 cap theta^perp
    z = np.clip(pts[:, 3], -1, 1)
    vals = rho_of_psi(np.arccos(z)) ** 3 / 3.0
    return vals.mean() * 4 * np.pi


def section_formula(rho_of_psi, alpha):
    s = np.sin(alpha)
    g = lambda z: rho_of_psi(np.arccos(z)) ** 3
    if s < 1e-14:
        return 4 * np.pi / 3 * g(0.0)
    return 4 * np.pi / (3 * s) * quad(g, 0, s, epsabs=1e-13, epsrel=1e-13)[0]


def rho_test(psi):  # arbitrary positive even function (convexity irrelevant for (1))
    c = np.cos(psi)
    return 1.0 / (1.0 + 0.3 * c ** 2 + 0.2 * c ** 4)


print("(1) Archimedes reduction of the section function in R^4")
for al in [0.0, 0.3, 0.8, 1.2, np.pi / 2]:
    print(f"   alpha={al:5.3f}  direct={section_direct(rho_test, al):.7f}  formula={section_formula(rho_test, al):.7f}")

# (2) ellipsoid
R, Z = 1.3, 0.7
rho_ell = lambda psi: 1.0 / np.sqrt(np.sin(psi) ** 2 / R ** 2 + np.cos(psi) ** 2 / Z ** 2)
tt = np.linspace(0, 2 * np.pi, 400001)
mer = np.stack([R * np.cos(tt), Z * np.sin(tt)], 1)


def H_num(s, curve):
    al = np.arcsin(s)
    return np.max(curve @ np.array([np.sin(al), np.cos(al)]))


print("(2) ellipsoid R=%.2f Z=%.2f: G(s)H(s)/(Z R^3 s) should be 1" % (R, Z))
g_ell = lambda z: rho_ell(np.arccos(z)) ** 3
for s in [0.1, 0.4, 0.7, 0.95, 1.0]:
    G = quad(g_ell, 0, s, epsabs=1e-13)[0]
    print(f"   s={s:4.2f}  ratio={G * H_num(s, mer) / (Z * R ** 3 * s):.9f}")

# (3) superellipse-like convex meridian |x/R|^p + |y/Z|^p = 1, p = 2.5 (C^2 at the equator? p>2: curvature radius
#     at the equator is infinite -> use instead a smooth convex perturbation of the ellipse)
# meridian in polar form: rho(psi) = rho_ell(psi) * (1 + eps*cos(4 psi)) is convex for small eps
eps = 0.03
rho_pert = lambda psi: rho_ell(psi) * (1 + eps * np.cos(4 * psi))
pp = np.linspace(0, 2 * np.pi, 800001)
curve = np.stack([rho_pert(pp) * np.sin(pp), rho_pert(pp) * np.cos(pp)], 1)   # psi measured from the y (=e4) axis
Rp, Zp = rho_pert(np.pi / 2), rho_pert(0.0)
# curvature radius at the equator point (psi = pi/2) of the polar curve r(psi): (r^2 + r'^2)^{3/2} / |r^2 + 2 r'^2 - r r''|
h_ = 1e-4
r0 = rho_pert(np.pi / 2)
r1 = (rho_pert(np.pi / 2 + h_) - rho_pert(np.pi / 2 - h_)) / (2 * h_)
r2 = (rho_pert(np.pi / 2 + h_) - 2 * r0 + rho_pert(np.pi / 2 - h_)) / h_ ** 2
re = (r0 ** 2 + r1 ** 2) ** 1.5 / abs(r0 ** 2 + 2 * r1 ** 2 - r0 * r2)
ds = 1e-5
Hp = (H_num(1.0, curve) - H_num(1 - ds, curve)) / ds
print("(3) perturbed meridian: R=%.6f Z=%.6f r_e=%.6f" % (Rp, Zp, re))
print("   numerical H'(1-) = %.5f ;  R - r_e = %.5f ;  R - Z^2/R (forced by BP5) = %.5f" % (Hp, Rp - re, Rp - Zp ** 2 / Rp))
