"""Numerical sanity checks (evidence only) of the identities used in blind_reconstruction_A.md.

Test bodies: K = {(x,y) in R^p x R^q : (|x|/Q)^a + (|y|/P)^b <= 1}, 1 < a, b < infinity (not ellipsoids unless a=b=2).
Notation: normal u_phi = (sin phi xi, cos phi eta); support point (X(phi), Z(phi)); lam = X/sin phi, mu = Z/cos phi;
g(v) = rho_K^{n-1} at the direction with |y-component|^2 = v.
"""
import numpy as np
from math import gamma, pi
from scipy.optimize import brentq
from scipy.integrate import quad

def sph(k):            # |S^{k-1}|, surface of the unit sphere of R^k
    return 2 * pi ** (k / 2) / gamma(k / 2)

def ball(k):           # volume of the unit ball of R^k
    return pi ** (k / 2) / gamma(k / 2 + 1)

class Body:
    def __init__(s, Q, P, a, b):
        s.Q, s.P, s.a, s.b = Q, P, a, b
    def r(s, z):       # |x|-radius at height |y| = z
        return s.Q * max(0.0, 1 - (z / s.P) ** s.b) ** (1 / s.a)
    def rho(s, psi):   # radial function, psi = angle from the y-axis
        S, C = np.sin(psi), np.cos(psi)
        f = lambda t: (t * S / s.Q) ** s.a + (t * C / s.P) ** s.b - 1
        return brentq(f, 1e-12, 2 * (s.Q + s.P), xtol=1e-14, rtol=1e-14)
    def normal(s, psi):  # normal angle at the boundary point in direction psi
        t = s.rho(psi); X, Z = t * np.sin(psi), t * np.cos(psi)
        return np.arctan2(s.a * X ** (s.a - 1) / s.Q ** s.a, s.b * Z ** (s.b - 1) / s.P ** s.b)
    def support_point(s, phi):
        psi = brentq(lambda p: s.normal(p) - phi, 1e-9, pi / 2 - 1e-9, xtol=1e-14)
        t = s.rho(psi)
        return t * np.sin(psi), t * np.cos(psi)
    def h(s, phi):
        X, Z = s.support_point(phi)
        return X * np.sin(phi) + Z * np.cos(phi)

def g_of_v(K, v, n):
    return K.rho(np.arccos(np.sqrt(v))) ** (n - 1)

def dg_formula(K, v, n):
    """g'(v) = ((n-1)/2) rho^{n+1}/h * (1/lam - 1/mu) at the boundary point in direction v."""
    psi = np.arccos(np.sqrt(v)); t = K.rho(psi); phi = K.normal(psi)
    lam, mu = t * np.sin(psi) / np.sin(phi), t * np.cos(psi) / np.cos(phi)
    h = t * np.cos(phi - psi)
    return (n - 1) / 2 * t ** (n + 1) / h * (1 / lam - 1 / mu)

def A_revolution(K, phi, n):
    """A_K(u_phi) for q = 1 by the average over S^{n-2}: kappa_{n-1} * int g(w sin^2 phi) dbeta_n(w), w = cos^2 t."""
    c = sph(n - 2) if n > 3 else 2.0          # |S^{n-3}|, with |S^0| = 2
    f = lambda t: g_of_v(K, max(1e-300, (np.cos(t) * np.sin(phi)) ** 2), n) * np.sin(t) ** (n - 3)
    return 2 * c * quad(f, 0, pi / 2, epsabs=1e-11, epsrel=1e-11)[0] / (n - 1)

def A_slices(K, phi, n):
    """A_K(u_phi) = 2 kappa_{n-2}/sin(phi) * int_0^P (r(z)^2 - z^2 cot^2 phi)_+^{(n-2)/2} dz."""
    ct = 1 / np.tan(phi)
    f = lambda z: max(0.0, K.r(z) ** 2 - (z * ct) ** 2) ** ((n - 2) / 2)
    zmax = brentq(lambda z: K.r(z) - z * ct, 0, K.P)
    return 2 * ball(n - 2) / np.sin(phi) * quad(f, 0, zmax, epsabs=1e-11, epsrel=1e-11, limit=200)[0]

def dA_formula(K, phi, n):
    """A'(phi) = 2 kappa_{n-1} sin cos int g'(w s) w dbeta_n(w) = (2 sin cos/(n-1)) int_{S^{n-2}} c^2 g'(c^2 s)."""
    c = sph(n - 2) if n > 3 else 2.0
    s = np.sin(phi) ** 2
    f = lambda t: dg_formula(K, (np.cos(t)) ** 2 * s, n) * np.cos(t) ** 2 * np.sin(t) ** (n - 3)
    return 2 * np.sin(phi) * np.cos(phi) * 2 * c * quad(f, 0, pi / 2 - 1e-7, epsabs=1e-10, epsrel=1e-10, limit=200)[0] / (n - 1)

if __name__ == "__main__":
    for n in (3, 4, 5, 7):
        for (Q, P, a, b) in ((1.0, 1.0, 2.0, 2.0), (1.3, 0.8, 1.7, 2.6), (0.7, 1.4, 3.0, 1.6)):
            K = Body(Q, P, a, b)
            for phi in (0.4, 0.9, 1.3):
                e = 1e-5
                A1, A2 = A_revolution(K, phi, n), A_slices(K, phi, n)
                dA = (A_revolution(K, phi + e, n) - A_revolution(K, phi - e, n)) / (2 * e)
                X, Z = K.support_point(phi)
                dh = (K.h(phi + e) - K.h(phi - e)) / (2 * e)
                lam, mu = X / np.sin(phi), Z / np.cos(phi)
                v = np.cos(phi) ** 2
                dg = (g_of_v(K, v + 1e-6, n) - g_of_v(K, v - 1e-6, n)) / 2e-6
                print(f"n={n} body=({Q},{P},{a},{b}) phi={phi}: "
                      f"A avg/slice {A1:.8f} {A2:.8f} | A' num/formula {dA:+.6f} {dA_formula(K, phi, n):+.6f} | "
                      f"h' num/sc(lam-mu) {dh:+.6f} {np.sin(phi)*np.cos(phi)*(lam-mu):+.6f} | "
                      f"g' num/formula {dg:+.6f} {dg_formula(K, v, n):+.6f}")
