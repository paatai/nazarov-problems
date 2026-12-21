"""Flat-case normalization check (evidence only).

For mu = H^{d-1} restricted to {x_d = 0} and K(z) = z/|z|^d the field at (0, t), t > 0, is
    W(0, t) = e_d * int_{R^{d-1}} t (|y'|^2 + t^2)^{-d/2} dy' = e_d * omega_{d-1} int_0^infty r^{d-2} (1 + r^2)^{-d/2} dr,
which should equal (omega_d / 2) e_d, omega_m = H^{m-1}(S^{m-1}); this is the constant omega_d/2 of (K3) and of the
jump term in Lemma A.5 of constructor_A.md.
"""
import math

from scipy import integrate


def sphere_area(m):
    return 2.0 * math.pi ** (m / 2.0) / math.gamma(m / 2.0)


for d in range(2, 8):
    val = sphere_area(d - 1) * integrate.quad(lambda r: r ** (d - 2) * (1 + r * r) ** (-d / 2.0), 0, math.inf)[0]
    print(f"d={d}: plane field = {val:.12f}, omega_d/2 = {sphere_area(d) / 2:.12f}")
