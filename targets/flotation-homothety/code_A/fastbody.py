"""Vectorized geometry of an origin-symmetric planar body given by a cosine/sine support-function series."""
import numpy as np


class FB:
    def __init__(self, a, b=None):
        self.a = np.asarray(a, float)
        self.b = np.zeros_like(self.a) if b is None else np.asarray(b, float)
        self.k = np.arange(len(self.a))

    def h(self, t, d=0):
        t = np.atleast_1d(np.asarray(t, float))
        kt = np.outer(t, self.k)
        C, S = np.cos(kt), np.sin(kt)
        kd = self.k.astype(float) ** d
        if d % 4 == 0:
            v = C * self.a + S * self.b
        elif d % 4 == 1:
            v = -S * self.a + C * self.b
        elif d % 4 == 2:
            v = -(C * self.a + S * self.b)
        else:
            v = S * self.a - C * self.b
        return (v * kd).sum(axis=1)

    def x(self, p):
        h, hp = self.h(p), self.h(p, 1)
        return np.stack([h * np.cos(p) - hp * np.sin(p), h * np.sin(p) + hp * np.cos(p)], axis=-1)

    def r(self, p):
        return self.h(p) + self.h(p, 2)

    def polar_angle(self, p):
        return p + np.arctan2(self.h(p, 1), self.h(p))

    def p_of_phi(self, phi, tol=1e-15):
        """normal angle of the boundary point with polar angle phi (Newton, vectorized)"""
        phi = np.atleast_1d(np.asarray(phi, float))
        p = phi.copy()
        for _ in range(60):
            h, h1, h2 = self.h(p), self.h(p, 1), self.h(p, 2)
            g = p + np.arctan2(h1, h) - phi
            g = (g + np.pi) % (2 * np.pi) - np.pi
            dg = h * (h + h2) / (h * h + h1 * h1)
            step = g / dg
            p = p - step
            if np.max(np.abs(step)) < tol:
                break
        return p

    def rho(self, phi):
        p = self.p_of_phi(phi)
        return np.hypot(self.h(p), self.h(p, 1))

    def F(self, t):  # Phi_0 = h(t) rho(t + pi/2)
        return self.h(t) * self.rho(t + np.pi / 2)

    def psi(self, t):  # normal angle at y(t), y(t) = boundary point in direction t + pi/2
        return self.p_of_phi(t + np.pi / 2)

    def Psi2(self, t):
        p = self.psi(t)
        a = np.cos(p - (t + np.pi / 2))
        return -self.h(t) ** 3 / self.r(p) / (6 * a ** 3)

    def kca(self, p):  # centro-affine curvature at the point with normal p
        return 1.0 / (self.r(p) * self.h(p) ** 3)
