"""Hostile audit E: independent chord geometry for planar convex bodies given by trigonometric support functions.

Written from the definitions in main.tex (lem:chord, eq:Phi) only.  No import from code_E/ or code_B/.
h(beta) = c0 + sum_k (a_k cos k beta + b_k sin k beta).
"""
import numpy as np


class Body:
    def __init__(self, modes, c0=1.0):
        # modes: list of (k, a_k, b_k)
        self.c0 = c0
        self.modes = [(int(k), float(a), float(b)) for k, a, b in modes]

    def d(self, beta, n=0):
        """n-th derivative of h at beta (vectorised)."""
        beta = np.asarray(beta, dtype=float)
        out = np.full(beta.shape, self.c0 if n == 0 else 0.0)
        for k, a, b in self.modes:
            # d^n/dbeta^n of a cos(k beta) + b sin(k beta)
            c, s = np.cos(k * beta), np.sin(k * beta)
            # derivative cycle: cos -> -k sin -> -k^2 cos -> k^3 sin
            ph = n % 4
            kn = float(k) ** n
            if ph == 0:
                out = out + kn * (a * c + b * s)
            elif ph == 1:
                out = out + kn * (-a * s + b * c)
            elif ph == 2:
                out = out + kn * (-a * c - b * s)
            else:
                out = out + kn * (a * s - b * c)
        return out

    def rho(self, beta, n=0):
        return self.d(beta, n) + self.d(beta, n + 2)

    def R(self, beta, n=0):
        """R = h^2 + h'^2 and its derivatives up to n = 2."""
        h0, h1, h2, h3 = (self.d(beta, j) for j in range(4))
        if n == 0:
            return h0 ** 2 + h1 ** 2
        if n == 1:
            return 2 * h1 * (h0 + h2)
        if n == 2:
            return 2 * h1 ** 2 + 2 * h0 * h2 + 2 * h2 ** 2 + 2 * h1 * h3
        raise ValueError

    def beta_plus(self, theta, u, iters=70):
        """Normal angle of the upper endpoint (larger e'(theta)-coordinate) of the chord at level u:
        unique zero in (theta, theta+pi) of G(beta) = h cos(beta-theta) - h' sin(beta-theta) - u (decreasing)."""
        theta = np.asarray(theta, float)
        u = np.broadcast_to(np.asarray(u, float), theta.shape).copy()
        lo = theta.copy()
        hi_ = theta + np.pi
        for _ in range(iters):
            mid = 0.5 * (lo + hi_)
            G = self.d(mid) * np.cos(mid - theta) - self.d(mid, 1) * np.sin(mid - theta) - u
            pos = G > 0
            lo = np.where(pos, mid, lo)
            hi_ = np.where(pos, hi_, mid)
        beta = 0.5 * (lo + hi_)
        for _ in range(3):  # Newton polish
            G = self.d(beta) * np.cos(beta - theta) - self.d(beta, 1) * np.sin(beta - theta) - u
            Gp = -self.rho(beta) * np.sin(beta - theta)
            beta = beta - G / Gp
        return beta

    def beta_minus(self, theta, u, iters=70):
        """Normal angle of the lower endpoint: zero in (theta-pi, theta) of G (increasing there)."""
        theta = np.asarray(theta, float)
        u = np.broadcast_to(np.asarray(u, float), theta.shape).copy()
        lo = theta - np.pi
        hi_ = theta.copy()
        for _ in range(iters):
            mid = 0.5 * (lo + hi_)
            G = self.d(mid) * np.cos(mid - theta) - self.d(mid, 1) * np.sin(mid - theta) - u
            pos = G > 0
            hi_ = np.where(pos, mid, hi_)
            lo = np.where(pos, lo, mid)
        beta = 0.5 * (lo + hi_)
        for _ in range(3):
            G = self.d(beta) * np.cos(beta - theta) - self.d(beta, 1) * np.sin(beta - theta) - u
            Gp = -self.rho(beta) * np.sin(beta - theta)
            beta = beta - G / Gp
        return beta

    def bcoord(self, theta, beta):
        return self.d(beta) * np.sin(beta - theta) + self.d(beta, 1) * np.cos(beta - theta)

    def chord(self, theta, u):
        """chord length = b_+ - b_- (general body)."""
        bp = self.bcoord(theta, self.beta_plus(theta, u))
        bm = self.bcoord(theta, self.beta_minus(theta, u))
        return bp - bm

    def Phi(self, theta, lam, nq=48):
        """Phi_lambda(theta) = (1/(2 lam)) int_0^{lam h(theta)} ell(theta,u) du   (eq:Phi), Gauss-Legendre in u."""
        theta = np.asarray(theta, float)
        x, w = np.polynomial.legendre.leggauss(nq)
        u1 = lam * self.d(theta)
        tot = np.zeros_like(theta)
        for xi, wi in zip(x, w):
            u = 0.5 * u1 * (xi + 1)
            tot += wi * self.chord(theta, u)
        return tot * 0.5 * u1 / (2 * lam)


def spec_deriv(vals, n, period=2 * np.pi, cut=None):
    """n-th spectral derivative of samples of a smooth periodic function on a uniform grid of [0, period)."""
    M = len(vals)
    F = np.fft.fft(vals)
    k = np.fft.fftfreq(M, d=1.0 / M) * (2 * np.pi / period)
    if cut is not None:
        F[np.abs(k) > cut] = 0
    if M % 2 == 0:
        F[M // 2] = 0 if n % 2 == 1 else F[M // 2]
    return np.real(np.fft.ifft((1j * k) ** n * F))


def norms(body, M=4096):
    t = np.linspace(0, 2 * np.pi, M, endpoint=False)
    a = [np.max(np.abs(body.d(t, j) - (body.c0 if j == 0 else 0.0))) for j in range(5)]
    d = np.cumsum(a)
    return a, d
