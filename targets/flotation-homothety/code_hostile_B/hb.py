"""Hostile audit B: an implementation independent of code_B/nb.py.

Body: h = 1 + f, f a real trigonometric polynomial with even frequencies (origin-symmetric).
Differences from nb.py:
  * chord endpoints by a bracketed (Newton + bisection) solver, both endpoints solved separately;
  * Phi_lambda from CAP AREAS (second expression in eq:Phi of the paper), the cap area by Green's formula
        A(theta,u) = 1/2 [R(beta_+) - R(beta_-)] + 1/2 det(x(beta_+), x(beta_-)),   R' = r h,
    with R computed exactly from Fourier coefficients (r h = h^2 - h'^2 + (h h')');
  * E_lambda both from its definition (Xi-integral) and as (Phi_cap - Phi_0)/lambda^2.
Evidence only.
"""
import numpy as np

GLX, GLW = np.polynomial.legendre.leggauss(64)


class TrigBody:
    def __init__(self, modes):
        """modes: dict k -> (a_k, b_k), f = sum a_k cos k t + b_k sin k t, k even >= 2."""
        self.modes = {int(k): (float(a), float(b)) for k, (a, b) in modes.items()}
        ks = sorted(self.modes)
        self.kmax = max(ks) if ks else 0
        n = 2 * self.kmax
        # complex coefficients of h on frequencies -kmax..kmax
        c = np.zeros(2 * self.kmax + 1, complex)
        c[self.kmax] = 1.0
        for k, (a, b) in self.modes.items():
            c[self.kmax + k] += (a - 1j * b) / 2
            c[self.kmax - k] += (a + 1j * b) / 2
        self.c = c
        freqs = np.arange(-self.kmax, self.kmax + 1)
        # p = h^2 - h'^2 : coefficients by direct convolution (exact)
        p = np.zeros(4 * self.kmax + 1, complex)
        for i, ki in enumerate(freqs):
            for j, kj in enumerate(freqs):
                p[ki + kj + 2 * self.kmax] += c[i] * c[j] * (1 + ki * kj)
        self.p = p
        self.pf = np.arange(-2 * self.kmax, 2 * self.kmax + 1)
        self.area = np.pi * (p[2 * self.kmax].real)  # (1/2) int_0^{2pi} r h = (1/2) int (h^2 - h'^2)

    def f(self, t, d=0):
        t = np.asarray(t, float)
        out = np.zeros_like(t)
        for k, (a, b) in self.modes.items():
            ph = d * np.pi / 2
            out = out + k ** d * (a * np.cos(k * t + ph) + b * np.sin(k * t + ph))
        return out

    def h(self, t, d=0):
        return self.f(t, d) + (1.0 if d == 0 else 0.0)

    def r(self, t, d=0):
        return self.h(t, d) + self.h(t, d + 2)

    def R(self, beta):
        """int_0^beta r h ."""
        beta = np.asarray(beta, float)
        out = self.p[2 * self.kmax].real * beta
        for n, pn in zip(self.pf, self.p):
            if n != 0 and pn != 0:
                out = out + (pn * (np.exp(1j * n * beta) - 1) / (1j * n)).real
        return out + self.h(beta) * self.h(beta, 1) - self.h(0.0) * self.h(0.0, 1)

    def x(self, beta):
        beta = np.asarray(beta, float)
        hb, hp = self.h(beta), self.h(beta, 1)
        return np.stack([hb * np.cos(beta) - hp * np.sin(beta), hb * np.sin(beta) + hp * np.cos(beta)])

    def endpoint(self, theta, u, side=+1, iters=200):
        """normal angle beta of the chord endpoint at level u: side=+1 -> beta in (theta, theta+pi), side=-1 -> (theta-pi, theta)."""
        theta, u = np.broadcast_arrays(np.asarray(theta, float), np.asarray(u, float))
        theta, u = theta.copy(), u.copy()
        if side > 0:
            lo, hi = theta.copy(), theta + np.pi
            beta = theta + np.arccos(np.clip(u, -1, 1))
        else:
            lo, hi = theta - np.pi, theta.copy()
            beta = theta - np.arccos(np.clip(u, -1, 1))
        for _ in range(iters):
            tau = beta - theta
            g = self.h(beta) * np.cos(tau) - self.h(beta, 1) * np.sin(tau) - u
            dg = -self.r(beta) * np.sin(tau)
            # g is decreasing on (theta, theta+pi) and increasing on (theta-pi, theta)
            if side > 0:
                hi = np.where(g < 0, beta, hi)
                lo = np.where(g >= 0, beta, lo)
            else:
                lo = np.where(g < 0, beta, lo)
                hi = np.where(g >= 0, beta, hi)
            with np.errstate(divide="ignore", invalid="ignore"):
                nb = beta - g / dg
            bad = ~np.isfinite(nb) | (nb <= lo) | (nb >= hi)
            nb = np.where(bad, 0.5 * (lo + hi), nb)
            if np.max(np.abs(nb - beta)) < 1e-15:
                beta = nb
                break
            beta = nb
        return beta

    def cap_area(self, theta, u):
        bp = self.endpoint(theta, u, +1)
        bm = self.endpoint(theta, u, -1)
        xp, xm = self.x(bp), self.x(bm)
        det = xp[0] * xm[1] - xp[1] * xm[0]
        return 0.5 * (self.R(bp) - self.R(bm)) + 0.5 * det

    def Phi_cap(self, lam, theta):
        theta = np.asarray(theta, float)
        return (self.area / 2 - self.cap_area(theta, lam * self.h(theta))) / (2 * lam)

    def psi(self, theta):
        return self.endpoint(theta, 0 * np.asarray(theta, float), +1)

    def rho_perp(self, theta):
        """rho(theta + pi/2) = e'(theta)-coordinate of the upper endpoint of the chord through 0."""
        theta = np.asarray(theta, float)
        b = self.psi(theta)
        xb = self.x(b)
        return -np.sin(theta) * xb[0] + np.cos(theta) * xb[1]

    def Phi0(self, theta):
        return self.h(theta) * self.rho_perp(theta)

    def Xi(self, theta, u):
        b = self.endpoint(theta, u, +1)
        return -1.0 / (self.r(b) * np.sin(b - theta) ** 3)

    def E_def(self, lam, theta):
        theta = np.atleast_1d(np.asarray(theta, float))
        H = self.h(theta)
        s = 0.5 * (GLX[None, :] + 1) * H[:, None]
        w = 0.5 * GLW[None, :] * H[:, None]
        th = np.repeat(theta[:, None], len(GLX), axis=1)
        Lam = self.Xi(th, lam * s) + self.Xi(th, -lam * s)
        return 0.25 * (((H[:, None] - s) ** 2) * Lam * w).sum(axis=1)

    def E_cap(self, lam, theta):
        return (self.Phi_cap(lam, theta) - self.Phi0(theta)) / lam ** 2

    def Psi2(self, theta):
        """paper eq:Psi2."""
        theta = np.asarray(theta, float)
        p = self.psi(theta)
        return -self.h(theta) ** 3 / (6 * self.r(p) * np.sin(p - theta) ** 3)

    def cnorm(self, j, n=8192):
        t = np.linspace(0, np.pi, n, endpoint=False)
        return sum(np.max(np.abs(self.f(t, i))) for i in range(j + 1))

    def scaled(self, s):
        return TrigBody({k: (s * a, s * b) for k, (a, b) in self.modes.items()})


def m_k(lam, k):
    return np.sqrt(1 - lam ** 2) - np.sin(k * np.arccos(lam)) / (k * lam)


def fourier_pi(g):
    """coefficients ghat_k, k = 0, 2, 4, ..., of a pi-periodic g sampled on linspace(0, pi, n, endpoint=False)."""
    n = len(g)
    c = np.fft.fft(g) / n          # c[j] ~ coefficient of e^{2 i j t}
    return c


def spectral_deriv(g):
    n = len(g)
    c = np.fft.fft(g)
    j = np.fft.fftfreq(n, d=1.0 / n)
    return np.real(np.fft.ifft(c * 2j * j))      # d/dt of sum c_j e^{2 i j t}


def random_body(rng, ks, c4=0.1):
    modes = {int(k): (rng.normal(), rng.normal()) for k in ks}
    B = TrigBody(modes)
    return B.scaled(c4 / B.cnorm(4))
