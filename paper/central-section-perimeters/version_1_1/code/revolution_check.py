"""Bodies of revolution: rho(x) = R(x_3), R even, R(0) = 1.

(R1) per(s) for the plane u^perp with s = sin(angle(u, axis)):  per(s) = int_0^{2pi} sqrt(R(s sin t)^2 + (s cos t R'(s sin t))^2) dt,
     checked against the general great-circle code.
(R2) exact Abel-inversion identity, valid for every C^1 even profile with R(0) = 1:
     R(z) - 1 = (2/pi) d/dz int_0^z s h(s) / sqrt(z^2 - s^2) ds  -  (2z/pi) int_0^z R'(w)^2 M(w,z) dw,
     h(s) = per(s)/4 - pi/2,  M(w,z) = int_0^{pi/2} sin^2(psi) dpsi / sqrt(R(w)^2 + R'(w)^2 (z^2-w^2) sin^2(psi))  in (0, pi/(4R(w))].
     If per is constant (= 2 pi R(0)) the first term vanishes, so R <= 1 and R - 1 = -(2z/pi) int_0^z R'^2 M.
"""
import numpy as np
from numpy.polynomial.legendre import leggauss
from sphere_tools import circle_points, fft_deriv

a, b, c6 = 0.3, -0.25, 0.1


def R(z):
    return 1 + a * z ** 2 + b * z ** 4 + c6 * z ** 6


def Rp(z):
    return 2 * a * z + 4 * b * z ** 3 + 6 * c6 * z ** 5


Mt = 4096
tt = 2 * np.pi * np.arange(Mt) / Mt


def per_rev(s):
    z = s * np.sin(tt)
    return np.sqrt(R(z) ** 2 + (s * np.cos(tt) * Rp(z)) ** 2).sum() * (2 * np.pi / Mt)


print("== (R1) one-variable formula vs direct great-circle computation")
for alpha in [0.0, 0.3, 0.9, 1.4]:
    u = np.array([[np.sin(alpha), 0.0, np.cos(alpha)]])
    P, T = circle_points(u, 2048)
    vals = R(P[0, :, 2])
    der = fft_deriv(vals, 1)
    direct = np.sqrt(vals ** 2 + der ** 2).sum() * (2 * np.pi / 2048)
    print(f"  alpha={alpha:.2f}: direct={direct:.12f}  formula={per_rev(np.sin(alpha)):.12f}")

print("== (R2) exact identity R(z) - 1 = Term1 + Term2")
xg, wg = leggauss(80)
phi = (xg + 1) * np.pi / 4
wphi = wg * np.pi / 4


def T(z):
    s = z * np.sin(phi)
    h = np.array([per_rev(si) / 4 - np.pi / 2 for si in s])
    return z * np.sum(wphi * np.sin(phi) * h)


def M(w, z):
    sp = np.sin(phi)
    return np.sum(wphi * sp ** 2 / np.sqrt(R(w) ** 2 + Rp(w) ** 2 * (z ** 2 - w ** 2) * sp ** 2))


def term2(z):
    w = (xg + 1) * z / 2
    ww = wg * z / 2
    return -(2 * z / np.pi) * np.sum(ww * np.array([Rp(wi) ** 2 * M(wi, z) for wi in w]))


hstep = 1e-4
for z in [0.1, 0.3, 0.5, 0.7, 0.9]:
    t1 = (2 / np.pi) * (T(z + hstep) - T(z - hstep)) / (2 * hstep)
    t2 = term2(z)
    print(f"  z={z:.1f}: R(z)-1={R(z)-1:+.10f}  Term1+Term2={t1+t2:+.10f}  (Term1={t1:+.6f}, Term2={t2:+.6f})")
