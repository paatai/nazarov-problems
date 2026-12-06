"""Fast double-precision evaluation of M_p(x,y) = x^p F_k(y/x) (Ivanisvili-Volberg Gaussian function).
h_nu(z) := H_nu(z) z^{-nu}  (z>0).  t(z) = (k/z) h_{k-1}/h_k,  F = h_{k+1}/h_k^{1+1/k}.
Evidence only."""
import numpy as np
import scipy.special as sp
from scipy.optimize import brentq

ZSW = 25.0


def h(nu, z):
    if z <= ZSW:
        d, _ = sp.pbdv(nu, z)
        return np.exp(z * z / 4.0) * d * z ** (-nu)
    # asymptotic series H_nu(z) ~ z^nu sum_n (-1)^n (-nu)_{2n} / (n! (2 z^2)^n)
    s = 1.0
    term = 1.0
    n = 0
    while True:
        # ratio term_{n+1}/term_n = - (-nu+2n)(-nu+2n+1) / ((n+1) 2 z^2)
        r = -((-nu + 2 * n) * (-nu + 2 * n + 1)) / ((n + 1) * 2.0 * z * z)
        term *= r
        n += 1
        s += term
        if abs(term) < 1e-18 or n > 60:
            break
    return s


def H(nu, z):
    if z > 0:
        return h(nu, z) * z ** nu
    d, _ = sp.pbdv(nu, z)
    return np.exp(z * z / 4.0) * d


class FastM:
    def __init__(self, p):
        self.p = float(p)
        self.k = 1.0 / (self.p - 1.0)
        # scipy's pbdv loses accuracy ~ eps/|nu-n| near integer orders n: snap, and refuse orders 1e-12..1e-4 from an integer
        if abs(self.k - round(self.k)) < 1e-9:
            self.k = float(round(self.k))
        elif abs(self.k - round(self.k)) < 1e-4:
            raise ValueError('k too close to an integer for scipy.pbdv')
        k = self.k
        # rightmost zero of H_k: scan down from sqrt(4k+2)+2
        x = np.sqrt(4 * k + 2) + 2
        while H(k, x) > 0:
            x -= 0.01
        self.R = brentq(lambda t: H(k, t), x, x + 0.01, xtol=1e-15, rtol=1e-15)
        self.c = k ** k / (k + 1) ** (k + 1)
        self.kappa = (k * H(k - 1, self.R)) ** (1 - self.p)
        # Taylor coefficients of F at 0: 1 + c2 t^2 + c4 t^4
        p = self.p
        self.c2 = -p * (p - 1) / 2
        self.c4 = p * (p - 1) ** 2 * (2 - p) / 8

    def t_of_z(self, z):
        k = self.k
        return (k / z) * h(k - 1, z) / h(k, z) if z > 0 else k * H(k - 1, z) / H(k, z)

    def F_of_z(self, z):
        k = self.k
        if z > 0:
            return h(k + 1, z) / h(k, z) ** (1 + 1 / k)
        return H(k + 1, z) / H(k, z) ** (1 + 1 / k)

    def z_of_t(self, t):
        k = self.k
        lo = self.R * (1 + 1e-15) + 1e-300
        if self.R <= 0:
            raise ValueError
        hi = max(2 * k / t, self.R + 1.0)
        while self.t_of_z(hi) > t:
            hi *= 2
        # t_of_z decreasing; at lo it's huge
        return brentq(lambda z: self.t_of_z(z) - t, lo + 1e-13, hi, xtol=1e-15, rtol=1e-15, maxiter=500)

    def F(self, t):
        if t == 0:
            return 1.0
        if t < 1e-4:
            return 1 + self.c2 * t * t + self.c4 * t ** 4
        return self.F_of_z(self.z_of_t(t))

    def __call__(self, x, y):
        y = abs(y)
        if x < -1e-15:
            raise ValueError('x<0: %g' % x)
        if x <= 0:
            return -self.kappa * y ** self.p
        t = y / x
        if t > 1e8:
            return -self.kappa * y ** self.p  # crude; not used in scans
        return x ** self.p * self.F(t)

    def E(self, y, a, b, x=1.0):
        """two-point deficit (8), N=1: 2M(x,y) - M(x+a, sqrt(a^2+(y+b)^2)) - M(x-a, sqrt(a^2+(y-b)^2))"""
        return 2 * self(x, y) - self(x + a, np.hypot(a, y + b)) - self(x - a, np.hypot(a, y - b))

    def hess(self, x, y, d=1e-4):
        f = self
        Mxx = (f(x + d, y) - 2 * f(x, y) + f(x - d, y)) / d ** 2
        Myy = (f(x, y + d) - 2 * f(x, y) + f(x, y - d)) / d ** 2
        Mxy = (f(x + d, y + d) - f(x + d, y - d) - f(x - d, y + d) + f(x - d, y - d)) / (4 * d * d)
        My = (f(x, y + d) - f(x, y - d)) / (2 * d)
        return np.array([[Mxx + My / y, Mxy], [Mxy, Myy]])


if __name__ == '__main__':
    for p in [1.5, 1.6, 1.25]:
        fm = FastM(p)
        print(p, fm.R, fm.kappa, [fm.F(t) for t in [0.1, 1, 3]])
