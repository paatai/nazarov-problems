"""Planar origin-symmetric convex bodies given by a trigonometric support function.

h(phi) = sum_k a_k cos(k phi) + b_k sin(k phi), k even (origin-symmetric).
Boundary point with outer normal e(phi): x(phi) = h e(phi) + h' e'(phi).
Cap area A(theta, t) = |K cap {<x, e(theta)> >= t}| is computed exactly up to root finding:
  A = 1/2 int_{phi_-}^{phi_+} h (h + h'') dphi + 1/2 det(x(phi_+), x(phi_-)),
with the integral of the trigonometric polynomial h (h + h'') done in closed form.
"""
import numpy as np
from scipy.optimize import brentq


class Body:
    def __init__(self, a, b=None):
        a = np.asarray(a, dtype=float)
        n = len(a)
        b = np.zeros(n) if b is None else np.asarray(b, dtype=float)
        self.k = np.arange(n)
        self.a, self.b = a, b
        # product p(phi) = h (h + h'') as a trig polynomial, coefficients up to 2(n-1)
        m = 2 * n
        P = np.zeros(m, dtype=complex)  # complex coefficients c_j of e^{i j phi}, j>=0 (real part conv.)
        # represent h = sum_k Re( (a_k - i b_k) e^{ik phi} ); use complex full spectrum
        c = np.zeros(2 * n - 1, dtype=complex)  # index j+n-1 for j in [-(n-1), n-1]
        for kk in range(n):
            z = (a[kk] - 1j * b[kk]) / 2.0
            if kk == 0:
                c[n - 1] += a[0]
            else:
                c[n - 1 + kk] += z
                c[n - 1 - kk] += np.conj(z)
        js = np.arange(-(n - 1), n)
        d = c * (1 - js ** 2)  # coefficients of h + h''
        prod = np.convolve(c, d)  # indices for j in [-(2n-2), 2n-2]
        self.pj = np.arange(-(2 * n - 2), 2 * n - 1)
        self.pc = prod
        self.hc, self.hj = c, js

    def h(self, phi, der=0):
        phi = np.asarray(phi, dtype=float)
        out = 0.0
        for kk in range(len(self.a)):
            if self.a[kk] == 0 and self.b[kk] == 0:
                continue
            if der % 4 == 0:
                cc, ss = np.cos(kk * phi), np.sin(kk * phi)
                out = out + (kk ** der) * (self.a[kk] * cc + self.b[kk] * ss)
            elif der % 4 == 1:
                out = out + (kk ** der) * (-self.a[kk] * np.sin(kk * phi) + self.b[kk] * np.cos(kk * phi))
            elif der % 4 == 2:
                out = out - (kk ** der) * (self.a[kk] * np.cos(kk * phi) + self.b[kk] * np.sin(kk * phi))
            else:
                out = out + (kk ** der) * (self.a[kk] * np.sin(kk * phi) - self.b[kk] * np.cos(kk * phi))
        return out

    def x(self, phi):
        h, hp = self.h(phi), self.h(phi, 1)
        return np.stack([h * np.cos(phi) - hp * np.sin(phi), h * np.sin(phi) + hp * np.cos(phi)], axis=-1)

    def r(self, phi):  # radius of curvature
        return self.h(phi) + self.h(phi, 2)

    def prim(self, phi):  # antiderivative of h (h + h'')
        j = self.pj
        val = self.pc[j == 0].real[0] * phi
        nz = j != 0
        val = val + np.real(np.sum(self.pc[nz] * (np.exp(1j * j[nz] * phi) - 1) / (1j * j[nz])))
        return val

    def area(self):
        return 0.5 * (self.prim(2 * np.pi) - self.prim(0.0))

    def level(self, phi, theta):
        return self.h(phi) * np.cos(phi - theta) - self.h(phi, 1) * np.sin(phi - theta)

    def cap_ends(self, theta, t):
        g = lambda p: self.level(p, theta) - t
        pp = brentq(g, theta, theta + np.pi, xtol=1e-15, rtol=1e-15, maxiter=500)
        pm = brentq(g, theta - np.pi, theta, xtol=1e-15, rtol=1e-15, maxiter=500)
        return pm, pp

    def cap_area(self, theta, t):
        pm, pp = self.cap_ends(theta, t)
        xp, xm = self.x(pp), self.x(pm)
        return 0.5 * (self.prim(pp) - self.prim(pm)) + 0.5 * (xp[0] * xm[1] - xp[1] * xm[0])

    def normal_of_direction(self, phi):
        """normal angle psi of the boundary point in polar direction phi"""
        f = lambda p: self.level(p, phi + np.pi / 2)  # <x(p), e'(phi)> = 0
        # <x(p), e(phi + pi/2)> changes sign near p = phi
        return brentq(f, phi - np.pi / 2 + 1e-9, phi + np.pi / 2 - 1e-9, xtol=1e-15, rtol=1e-15, maxiter=500)

    def rho(self, phi):
        p = self.normal_of_direction(phi)
        return np.linalg.norm(self.x(p))

    def Phi(self, theta, lam):
        """(|K|/2 - A(theta, lam h(theta))) / (2 lam)"""
        A = self.cap_area(theta, lam * self.h(theta))
        return (0.5 * self.area() - A) / (2 * lam)

    def Phi0(self, theta):
        return self.h(theta) * self.rho(theta + np.pi / 2)

    def Psi2(self, theta):
        """-(h^3 kappa(y))/(6 a^3), y = boundary point in direction theta+pi/2,
        a = sin of angle between the tangent at y and the line 0y."""
        p = self.normal_of_direction(theta + np.pi / 2)
        kap = 1.0 / self.r(p)
        a = np.cos(p - (theta + np.pi / 2))  # angle between normal at y and direction of y
        return -self.h(theta) ** 3 * kap / (6 * a ** 3)
