# Curated by Paata Ivanisvili
"""The extremal pairs (E+), (E0), (E-) in the plane, in needle coordinates.

Every case provides
  height(w)    : the function h with K = {h <= 1}, C = {h <= 0} (inf outside K)
  point(o,tau) : the point with parameter o on the needle and height tau
  coord(w)     : inverse of point on K minus C
  sigma(o)     : density of the parameter measure, eta(tau): density along needles
  omega        : interval of parameters, u = mu(C), kappa
"""
import numpy as np


class DiscCentre:                 # (E+), kappa = 1/2, K unit disc, p = 0
    name, kappa, omega, periodic = "E+ disc, p=centre", 0.5, (-np.pi, np.pi), True

    def __init__(self, s=0.5):
        self.s, self.u = s, s**2

    def height(self, w):
        r = np.hypot(w[..., 0], w[..., 1])
        return np.where(r <= 1 + 1e-12, (r - self.s) / (1 - self.s), np.inf)

    def point(self, o, tau):
        r = self.s + tau * (1 - self.s)
        return np.stack([r * np.cos(o), r * np.sin(o)], -1)

    def coord(self, w):
        return np.arctan2(w[..., 1], w[..., 0])

    def sigma(self, o):
        return np.ones_like(o)

    def eta(self, tau):
        return (self.s + tau * (1 - self.s))**(1 / self.kappa - 1)


class DiscBoundary(DiscCentre):   # (E+), kappa = 1/3, K unit disc centred (0,1), p = 0
    name, kappa, omega, periodic = "E+ disc, p on boundary", 1 / 3, (0.0, np.pi), False

    def __init__(self, s=0.5):
        self.s, self.u = s, s**3

    def height(self, w):
        x, y = w[..., 0], w[..., 1]
        r2 = x * x + y * y
        with np.errstate(divide="ignore", invalid="ignore"):
            j = np.where(r2 > 0, r2 / np.maximum(2 * y, 1e-300), 0.0)
        return np.where(j <= 1 + 1e-9, (j - self.s) / (1 - self.s), np.inf)

    def point(self, o, tau):
        r = 2 * np.sin(o) * (self.s + tau * (1 - self.s))
        return np.stack([r * np.cos(o), r * np.sin(o)], -1)

    def sigma(self, o):
        return np.sin(o)**(1 / self.kappa - 2) * (2 * np.sin(o))**(1 / self.kappa)


class ExpHalfPlane:               # (E0), D = [-1,1], psi = w^2, density e^t
    name, kappa, omega, periodic = "E0 parabola, density e^t", 0.0, (-1.0, 1.0), False

    def __init__(self, a=1.0):
        self.a, self.u = a, np.exp(-a)

    def height(self, w):
        x, t = w[..., 0], w[..., 1]
        g = t + x * x
        ok = (np.abs(x) <= 1 + 1e-12) & (g <= 1e-9)
        return np.where(ok, 1 + g / self.a, np.inf)

    def point(self, o, tau):
        return np.stack([o, -o * o - self.a + tau * self.a], -1)

    def coord(self, w):
        return w[..., 0]

    def sigma(self, o):
        return np.exp(-o * o)

    def eta(self, tau):
        return np.exp(-self.a * (1 - tau))


class NegativeKappa:              # (E-), D = [-1,1], alpha = 2 - v^2, kappa = -1
    name, kappa, omega, periodic = "E- cone, kappa=-1", -1.0, (-1.0, 1.0), False

    def __init__(self, S=2.0):
        self.S, self.u = S, 1 / S

    def height(self, w):
        y, t = w[..., 0], w[..., 1]
        with np.errstate(divide="ignore", invalid="ignore"):
            v = np.where(t > 0, y / np.where(t > 0, t, 1), 9.0)
        g = t * (2 - v * v)
        ok = (np.abs(v) <= 1 + 1e-12) & (g >= 1 - 1e-9)
        return np.where(ok, (self.S - g) / (self.S - 1), np.inf)

    def point(self, o, tau):
        t = (self.S - tau * (self.S - 1)) / (2 - o * o)
        return np.stack([t * o, t], -1)

    def coord(self, w):
        return w[..., 0] / w[..., 1]

    def sigma(self, o):
        return (2 - o * o)**(-1 / self.kappa)

    def eta(self, tau):
        return (self.S - tau * (self.S - 1))**(1 / self.kappa - 1)


def phi(u, kappa, d):
    return u**d if kappa == 0 else (d * u**kappa + 1 - d)**(1 / kappa)


ALL = [DiscCentre, DiscBoundary, ExpHalfPlane, NegativeKappa]
