"""Check the closed-form gauge-angle formula against a direct 3D computation.

Coordinates on S^2: z = omega_3, r = sqrt(1-z^2), phi = azimuth, x = phi - beta*log(r).
Gauge g(omega) = G(z, x).  rho_g(y) = |y| exp(g(omega(y))), omega(y) = R_{-beta log|y|}(y/|y|).
Spiral field Y(y) = y + beta e3 x y.
Claim: tan^2(angle(Y, grad rho_g)) = F - 1 with
  F = (1+b^2 r^2) [1 - 2 b Gx + Gx^2 (b^2 + (1+b^2 z^2)/r^2) + 2 b z Gx Gz + r^2 Gz^2].
"""
import numpy as np

rng = np.random.default_rng(1)


def G(z, x, c):
    a1, a2, a3 = c
    return a1 * np.sin(2 * x) * (1 - z) ** 2 + a2 * np.cos(4 * x + 0.3) * z + a3 * z ** 2 * np.sin(2 * x + 1)


def Gder(z, x, c, h=1e-6):
    gx = (G(z, x + h, c) - G(z, x - h, c)) / (2 * h)
    gz = (G(z + h, x, c) - G(z - h, x, c)) / (2 * h)
    return gx, gz


def F_formula(z, x, b, c):
    r2 = 1 - z * z
    gx, gz = Gder(z, x, c)
    br = 1 - 2 * b * gx + gx ** 2 * (b ** 2 + (1 + b ** 2 * z ** 2) / r2) + 2 * b * z * gx * gz + r2 * gz ** 2
    return (1 + b ** 2 * r2) * br


def rho_g(y, b, c):
    s = np.linalg.norm(y)
    t = np.log(s)
    om = y / s
    a = -b * t
    ca, sa = np.cos(a), np.sin(a)
    om = np.array([ca * om[0] - sa * om[1], sa * om[0] + ca * om[1], om[2]])
    z = om[2]
    r = np.hypot(om[0], om[1])
    phi = np.arctan2(om[1], om[0])
    x = phi - b * np.log(r)
    return s * np.exp(G(z, x, c))


def tan2_direct(om, b, c, h=1e-6):
    grad = np.zeros(3)
    for i in range(3):
        e = np.zeros(3)
        e[i] = h
        grad[i] = (rho_g(om + e, b, c) - rho_g(om - e, b, c)) / (2 * h)
    Y = om + b * np.cross([0, 0, 1.0], om)
    cosang = Y @ grad / (np.linalg.norm(Y) * np.linalg.norm(grad))
    return 1 / cosang ** 2 - 1


maxerr = 0
for _ in range(200):
    c = rng.normal(size=3) * 0.3
    b = rng.uniform(-1.5, 1.5)
    z = rng.uniform(-0.6, 0.8)
    phi = rng.uniform(0, 2 * np.pi)
    r = np.sqrt(1 - z * z)
    om = np.array([r * np.cos(phi), r * np.sin(phi), z])
    x = phi - b * np.log(r)
    t_formula = F_formula(z, x, b, c) - 1
    t_direct = tan2_direct(om, b, c)
    maxerr = max(maxerr, abs(t_formula - t_direct))
print("max |tan^2 formula - tan^2 direct| over 200 random samples:", maxerr)
