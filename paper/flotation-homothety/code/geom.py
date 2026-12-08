"""Independent geometry routines for the hostile audit (no code shared with code_A/).

A symmetric planar convex body is given by a closed boundary curve X(s), s in R (2*pi-periodic parameter),
together with a lifted, increasing normal-angle function nu(s), nu(s+2pi)=nu(s)+2pi.
Chords are found by bracketing roots of <X(s),e(theta)>-u on the arc where it is monotone.
"""
import numpy as np
from scipy.optimize import brentq

TWO_PI = 2 * np.pi


def e(t):
    return np.array([np.cos(t), np.sin(t)])


def ep(t):
    return np.array([-np.sin(t), np.cos(t)])


def det(v, w):
    return v[0] * w[1] - v[1] * w[0]


class Curve:
    """Base class. Subclasses implement X(s) and nu(s)."""

    def X(self, s):
        raise NotImplementedError

    def nu(self, s):
        raise NotImplementedError

    def s_of_nu(self, th):
        """parameter s with nu(s)=th (lifted)."""
        m = np.floor(th / TWO_PI)
        th0 = th - m * TWO_PI
        f = lambda s: self.nu(s) - th0
        lo, hi = -0.5, TWO_PI + 0.5
        return brentq(f, lo, hi, xtol=1e-15, rtol=1e-15, maxiter=200) + m * TWO_PI

    def h(self, th):
        s = self.s_of_nu(th)
        return float(self.X(s) @ e(th))

    def endpoint(self, th, u, side=+1):
        """boundary parameter of the chord endpoint on {<x,e(th)>=u}.
        side=+1: endpoint whose normal angle lies in (th, th+pi) (larger e'-coordinate);
        side=-1: normal angle in (th+pi, th+2pi)."""
        a = self.s_of_nu(th)
        b = self.s_of_nu(th + np.pi)
        if side == -1:
            a, b = b, self.s_of_nu(th + TWO_PI)
        f = lambda s: float(self.X(s) @ e(th)) - u
        return brentq(f, a, b, xtol=1e-15, rtol=1e-15, maxiter=300)

    def ell(self, th, u):
        sp = self.endpoint(th, u, +1)
        sm = self.endpoint(th, u, -1)
        return float((self.X(sp) - self.X(sm)) @ ep(th))

    def Phi(self, th, lam, n=48):
        """Phi_lambda(theta) = (1/2) int_0^{h} ell(theta, lam v) dv  (Gauss-Legendre)."""
        H = self.h(th)
        xg, wg = np.polynomial.legendre.leggauss(n)
        v = 0.5 * H * (xg + 1)
        w = 0.5 * H * wg
        return 0.5 * sum(wi * self.ell(th, lam * vi) for vi, wi in zip(v, w))

    def Phi0(self, th):
        return 0.5 * self.h(th) * self.ell(th, 0.0)

    def y_param(self, th):
        return self.endpoint(th, 0.0, +1)

    def psi(self, th):
        return self.nu(self.y_param(th))

    def kappa(self, s, d=1e-5):
        """curvature by central differences: nu'(s)/|X'(s)|."""
        dnu = (self.nu(s + d) - self.nu(s - d)) / (2 * d)
        dX = (self.X(s + d) - self.X(s - d)) / (2 * d)
        return dnu / np.linalg.norm(dX)

    def hpt(self, s):
        return float(self.X(s) @ e(self.nu(s)))

    def kca(self, s):
        """centro-affine curvature kappa/h_pt^3."""
        return self.kappa(s) / self.hpt(s) ** 3

    def Psi2(self, th):
        """-h^3 kappa_y / (6 a^3), a = sin(psi-theta)."""
        sy = self.y_param(th)
        H = self.h(th)
        a = np.sin(self.nu(sy) - th)
        return -H ** 3 * self.kappa(sy) / (6 * a ** 3)

    def polar_angle_param(self, phi):
        """parameter s with arg X(s) = phi (lifted near the right branch)."""
        m = np.floor(phi / TWO_PI)
        p0 = phi - m * TWO_PI

        def f(s):
            Xs = self.X(s)
            a = np.arctan2(Xs[1], Xs[0])
            d = (a - p0 + np.pi) % TWO_PI - np.pi
            return d
        # polar angle is increasing in s; bracket near s with nu(s)~phi
        s0 = self.s_of_nu(p0)
        for w in (0.3, 0.6, 1.0, 1.4):
            lo, hi = s0 - w, s0 + w
            if f(lo) < 0 < f(hi):
                return brentq(f, lo, hi, xtol=1e-15, rtol=1e-15, maxiter=300) + m * TWO_PI
        raise RuntimeError("bracket failed")


class TrigBody(Curve):
    """support function h = sum a_k cos k t + b_k sin k t, k even (origin-symmetric)."""

    def __init__(self, coef):
        # coef: dict k -> (a_k, b_k)
        self.ks = np.array(sorted(coef))
        self.a = np.array([coef[k][0] for k in self.ks])
        self.b = np.array([coef[k][1] for k in self.ks])

    def hh(self, t, der=0):
        k = self.ks
        c, s = np.cos(k * t), np.sin(k * t)
        if der == 0:
            return float(self.a @ c + self.b @ s)
        if der == 1:
            return float(k @ (-self.a * s + self.b * c))
        if der == 2:
            return float(-(k ** 2) @ (self.a * c + self.b * s))
        if der == 3:
            return float(-(k ** 3) @ (-self.a * s + self.b * c))

    def X(self, s):
        return self.hh(s) * e(s) + self.hh(s, 1) * ep(s)

    def nu(self, s):
        return s

    def s_of_nu(self, th):
        return th

    def h(self, th):
        return self.hh(th)

    def r(self, t):
        return self.hh(t) + self.hh(t, 2)

    def kappa(self, s, d=None):
        return 1.0 / self.r(s)


class RadonQuarter(Curve):
    """Radon body from a quarter arc Gamma with support function hG on [0, pi/2],
    hG(0)=hG(pi/2)=1, hG'(0)=hG'(pi/2)=0 (points e1, e2), completed by rotated polarity
    P(s) = (1/hG(s)) e(s+pi/2) and by central symmetry.  Constant c = 1."""

    def __init__(self, hG, dhG):
        self.hG, self.dhG = hG, dhG

    def xG(self, s):
        return self.hG(s) * e(s) + self.dhG(s) * ep(s)

    def argxG(self, s):
        return s + np.arctan(self.dhG(s) / self.hG(s))

    def _split(self, s):
        m = np.floor(s / TWO_PI)
        s0 = s - m * TWO_PI
        q = min(int(s0 // (np.pi / 2)), 3)
        sig = s0 - q * np.pi / 2
        return m, q, sig

    def X(self, s):
        m, q, sig = self._split(s)
        if q == 0:
            return self.xG(sig)
        if q == 1:
            return (1.0 / self.hG(sig)) * e(sig + np.pi / 2)
        if q == 2:
            return -self.xG(sig)
        return -(1.0 / self.hG(sig)) * e(sig + np.pi / 2)

    def nu(self, s):
        m, q, sig = self._split(s)
        if q == 0:
            v = sig
        elif q == 1:
            v = self.argxG(sig) + np.pi / 2
        elif q == 2:
            v = sig + np.pi
        else:
            v = self.argxG(sig) + 3 * np.pi / 2
        return v + m * TWO_PI
