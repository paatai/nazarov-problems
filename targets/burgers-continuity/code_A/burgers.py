"""Pseudo-spectral solver and diagnostics for u_t + u u_x + Lambda u = nu u_xx on T = R/Z.

Numerical evidence only. nu >= 0 keeps every structural property used in the proof
(comparison principle, Galilean invariance, Oleinik bound); it only serves to resolve fronts.
"""
import numpy as np
from scipy.special import zeta


def wavenumbers(n):
    return np.fft.fftfreq(n, d=1.0 / n)


class Solver:
    def __init__(self, n, nu=0.0, dt=1e-5):
        self.n = n
        self.k = wavenumbers(n)
        self.L = -(2 * np.pi * np.abs(self.k) + nu * (2 * np.pi * self.k) ** 2)
        self.dealias = np.abs(self.k) < n / 3
        self.set_dt(dt)

    def set_dt(self, dt):
        # ETDRK4 coefficients (Kassam-Trefethen contour integral)
        self.dt = dt
        L = self.L
        self.E = np.exp(dt * L)
        self.E2 = np.exp(dt * L / 2)
        m = 32
        roots = np.exp(1j * np.pi * (np.arange(1, m + 1) - 0.5) / m)
        LR = dt * L[:, None] + roots[None, :]
        self.Q = dt * np.real(np.mean((np.exp(LR / 2) - 1) / LR, axis=1))
        self.f1 = dt * np.real(np.mean((-4 - LR + np.exp(LR) * (4 - 3 * LR + LR ** 2)) / LR ** 3, axis=1))
        self.f2 = dt * np.real(np.mean((2 + LR + np.exp(LR) * (-2 + LR)) / LR ** 3, axis=1))
        self.f3 = dt * np.real(np.mean((-4 - 3 * LR - LR ** 2 + np.exp(LR) * (4 - LR)) / LR ** 3, axis=1))

    def N(self, vh):
        v = np.fft.ifft(vh).real
        return -0.5j * 2 * np.pi * self.k * np.fft.fft(v * v) * self.dealias

    def step(self, vh):
        Nv = self.N(vh)
        a = self.E2 * vh + self.Q * Nv
        Na = self.N(a)
        b = self.E2 * vh + self.Q * Na
        Nb = self.N(b)
        c = self.E2 * a + self.Q * (2 * Nb - Nv)
        Nc = self.N(c)
        return self.E * vh + Nv * self.f1 + 2 * (Na + Nb) * self.f2 + Nc * self.f3

    def run(self, u0, times):
        """Return list of u(t) for t in sorted times (t=0 allowed)."""
        vh = np.fft.fft(u0) * self.dealias
        out, t = [], 0.0
        for T in times:
            while t < T - 1e-14:
                h = min(self.dt, T - t)
                if abs(h - self.dt) > 1e-15:
                    saved = self.dt
                    self.set_dt(h)
                    vh = self.step(vh)
                    self.set_dt(saved)
                else:
                    vh = self.step(vh)
                t += h
            out.append(np.fft.ifft(vh).real.copy())
        return out


def hr_seminorm_fourier(f, r):
    """[f]_r^2 = c_r sum |k|^{2r} |fhat_k|^2 with fhat the Fourier coefficients on T."""
    n = len(f)
    fh = np.fft.fft(f) / n
    k = wavenumbers(n)
    return c_r(r) * np.sum(np.abs(k) ** (2 * r) * np.abs(fh) ** 2)


def c_r(r):
    # c_r = int_R 4 sin^2(pi s)|s|^{-1-2r} ds = 8 pi^{2r} int_0^inf sin^2(y) y^{-1-2r} dy,
    # int_0^inf sin^2(y) y^{-1-2r} dy = pi 2^{2r} / (4 Gamma(1+2r) sin(pi r))   (0<r<1)
    from scipy.special import gamma
    I = np.pi * 2 ** (2 * r) / (4 * gamma(1 + 2 * r) * np.sin(np.pi * r))
    return 8 * np.pi ** (2 * r) * I


def shift(f, h):
    """f(x+h) by Fourier interpolation (f periodic, sampled on n points)."""
    n = len(f)
    k = wavenumbers(n)
    return np.fft.ifft(np.fft.fft(f) * np.exp(2j * np.pi * k * h)).real


def Phi(f, h, lam):
    """Phi_f(h, lam) = int_T (f(x) - f(x+h) - lam)_+ dx."""
    return np.mean(np.maximum(f - shift(f, h) - lam, 0.0))


def parts_RC(f, r, nh=None):
    """Compression / rarefaction halves C(f), R(f) of [f]_r^2 by quadrature in h over one period
    with the Hurwitz-zeta weight sum_{m>=0} (h+m)^{-1-2r}. Uses grid steps h = j/n (np.roll)."""
    n = len(f)
    js = np.arange(1, n)
    hs = js / n
    w = zeta(1 + 2 * r, hs)
    Cint = np.empty(n - 1)
    Rint = np.empty(n - 1)
    for i, j in enumerate(js):
        d = np.roll(f, -j) - f  # f(x+h) - f(x)
        Rint[i] = np.mean(np.maximum(d, 0) ** 2)
        Cint[i] = np.mean(np.maximum(-d, 0) ** 2)
    # trapezoid on (0,1); near h=0 the integrand ~ h^{1-2r} * const -> add the [0,1/n] piece analytically
    dh = 1.0 / n
    def integ(F):
        # trapezoid with F(0)=F(1)=0, then replace the [0,dh] trapezoid half by the analytic piece
        # F(h) ~ F(dh)(h/dh)^2, weight ~ h^{-1-2r}
        tot = np.sum(F * w) * dh
        tot += F[0] * dh ** (-2) * dh ** (2 - 2 * r) / (2 - 2 * r)
        tot -= 0.5 * dh * F[0] * w[0]
        return tot
    return 2 * integ(Cint), 2 * integ(Rint)
