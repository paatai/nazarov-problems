"""Pseudo-spectral tools on T^2 = (R/2piZ)^2 for critical SQG (single-threaded numpy FFT).

Conventions (as in the reconstruction): Lambda has symbol |k|, u = grad^perp Lambda^{-1} theta, grad^perp = (-d2, d1).
Arrays are indexed [i1, i2] with x1 = 2*pi*i1/N, x2 = 2*pi*i2/N.
"""
import numpy as np


class Grid:
    def __init__(self, N):
        self.N = N
        k = np.fft.fftfreq(N, 1.0 / N)
        self.k1, self.k2 = np.meshgrid(k, k, indexing="ij")
        self.kk = np.sqrt(self.k1 ** 2 + self.k2 ** 2)
        self.kinv = np.where(self.kk > 0, 1.0 / np.where(self.kk > 0, self.kk, 1.0), 0.0)
        x = 2 * np.pi * np.arange(N) / N
        self.x1, self.x2 = np.meshgrid(x, x, indexing="ij")
        kmax = N // 3
        self.dealias = (np.abs(self.k1) <= kmax) & (np.abs(self.k2) <= kmax)

    def fft(self, f):
        return np.fft.fft2(f)

    def ifft(self, F):
        return np.real(np.fft.ifft2(F))

    def grad(self, F):
        return self.ifft(1j * self.k1 * F), self.ifft(1j * self.k2 * F)

    def Lam(self, F):
        return self.ifft(self.kk * F)

    def vel_hat(self, F):
        """Fourier coefficients of u = grad^perp Lambda^{-1} theta."""
        psi = self.kinv * F
        return -1j * self.k2 * psi, 1j * self.k1 * psi

    def grad_u(self, F):
        """Return du[i][j] = d_j u_i on the grid."""
        U1, U2 = self.vel_hat(F)
        return [[self.ifft(1j * self.k1 * U1), self.ifft(1j * self.k2 * U1)],
                [self.ifft(1j * self.k1 * U2), self.ifft(1j * self.k2 * U2)]]

    def rhs(self, F, kappa=1.0):
        """Fourier transform of -(u . grad theta) - kappa*Lambda theta (2/3 dealiased)."""
        U1, U2 = self.vel_hat(F)
        u1, u2 = self.ifft(U1), self.ifft(U2)
        t1, t2 = self.grad(F)
        N = self.fft(u1 * t1 + u2 * t2)
        return -(N * self.dealias) - kappa * self.kk * F


def rk4(grid, F, dt, nsteps, kappa=1.0, callback=None):
    for n in range(nsteps):
        a = grid.rhs(F, kappa)
        b = grid.rhs(F + 0.5 * dt * a, kappa)
        c = grid.rhs(F + 0.5 * dt * b, kappa)
        d = grid.rhs(F + dt * c, kappa)
        F = F + dt / 6.0 * (a + 2 * b + 2 * c + d)
        if callback is not None:
            callback(n + 1, F)
    return F


def upsample(F, N, Nf):
    """Zero-pad Fourier coefficients from an N grid to an Nf grid (Nf > N), returning the spectrum on Nf."""
    G = np.zeros((Nf, Nf), dtype=complex)
    h = N // 2
    idx = np.r_[0:h, Nf - h:Nf]
    src = np.r_[0:h, N - h:N]
    G[np.ix_(idx, idx)] = F[np.ix_(src, src)]
    return G * (Nf / N) ** 2


def gradmax(grid, F, refine=None):
    """sup |grad theta| on the grid (optionally after spectral upsampling to `refine` points)."""
    if refine is not None and refine > grid.N:
        g2 = Grid(refine)
        F = upsample(F, grid.N, refine)
        grid = g2
    t1, t2 = grid.grad(F)
    return float(np.sqrt(np.max(t1 ** 2 + t2 ** 2)))
