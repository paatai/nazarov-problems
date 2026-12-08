"""Principal solutions of h_zbar = b nu_N chi h_z computed by a periodic spectral method.

nu_N = conj(G_N)/G_N with G_N = 1 + w + ... + w^(N-1); chi = 1 on |z| <= 3, chi = (1 + cos(pi(|z|-3)))/2
on 3 <= |z| <= 4, chi = 0 for |z| >= 4.  On the box [-Lb, Lb)^2 with n^2 grid points the Beurling
transform is the Fourier multiplier conj(xi)/xi; sigma = mu (1 + S sigma) is solved by Neumann
iteration and H_z = 1 + S sigma.

(1) First-order coefficients: S(nu_N chi) at w = 1 and w = 0, compared with the exact values
    B(nu_N chi)(z0) = B_{D(0,3)} nu_N(z0) + A_N(z0), where B_{D(0,3)} nu_N is given by Theorem C and
    A_N(z0) = -(1/pi) int_{3<|w|<4} nu_N chi (w - z0)^(-2) dA is computed by polar quadrature
    as a check (it vanishes: by Theorem C, B_{D(0,r)} nu_N(z0) does not depend on r > 1, so the
    integral of nu_N (w - z0)^(-2) over each circle |w| = r > 1 is zero, and chi is radial).
(2) D(b) = log|H_z(1)| - log|H_z(0)| for |b| = 0.3, 0.6, compared with the first-order value
    Re(b f'(0)), f'(0) = 1 - H_N + 1/(N(N-1)) (proof of Theorem B).
Evidence only; at most two threads.  Run:  python3 beltrami_fft.py > beltrami_fft_output.txt
"""
import time

import numpy as np
import scipy.fft as sfft


def harmonic(N):
    return sum(1.0 / j for j in range(1, N + 1))


def G_horner(N, Z):
    G = np.zeros_like(Z)
    for _ in range(N):
        G = G * Z + 1.0
    return G


def chi_of(R):
    t = np.clip(R - 3.0, 0.0, 1.0)
    return 0.5 * (1 + np.cos(np.pi * t))


def annulus_correction(N, z0, nt=4096, nr=64):
    x, w = np.polynomial.legendre.leggauss(nr)
    rho = 3.5 + 0.5 * x
    wr = 0.5 * w
    th = 2 * np.pi * np.arange(nt) / nt
    P, T = np.meshgrid(rho, th, indexing="ij")
    W = P * np.exp(1j * T)
    G = G_horner(N, W)
    f = np.conj(G) / G * chi_of(P) / (W - z0) ** 2 * P
    return -(1 / np.pi) * np.sum(wr[:, None] * f) * (2 * np.pi / nt)


class Solver:
    def __init__(self, N, Lb, n):
        self.h = 2 * Lb / n
        x = -Lb + self.h * np.arange(n)
        X, Y = np.meshgrid(x, x, indexing="xy")
        Z = X + 1j * Y
        G = G_horner(N, Z)
        with np.errstate(divide="ignore", invalid="ignore"):
            nu = np.conj(G) / G
        nu[~np.isfinite(nu)] = 0.0
        self.nuchi = nu * chi_of(np.abs(Z))
        del G, nu, Z, X, Y
        k = 2 * np.pi * sfft.fftfreq(n, d=self.h)
        KX, KY = np.meshgrid(k, k, indexing="xy")
        xi = KX + 1j * KY
        with np.errstate(divide="ignore", invalid="ignore"):
            self.mult = np.conj(xi) / xi
        self.mult[0, 0] = 0.0
        self.i0 = int(round(Lb / self.h))
        self.i1 = int(round((1 + Lb) / self.h))

    def S(self, f):
        return sfft.ifft2(self.mult * sfft.fft2(f, workers=2), workers=2)

    def first_order(self):
        s = self.S(self.nuchi)
        return s[self.i0, self.i1], s[self.i0, self.i0]

    def hz(self, b, tol=1e-11, maxit=500):
        mu = b * self.nuchi
        sigma = mu.copy()
        for it in range(maxit):
            new = mu * (1 + self.S(sigma))
            err = np.max(np.abs(new - sigma))
            sigma = new
            if err < tol:
                break
        Hz = 1 + self.S(sigma)
        return Hz[self.i0, self.i1], Hz[self.i0, self.i0], it + 1


def main():
    t0 = time.time()
    print("(1) first-order coefficients S(nu_N chi)(1), S(nu_N chi)(0) vs Theorem C + annulus term")
    for N in [4, 8, 16, 32]:
        e1 = 1 - harmonic(N) + annulus_correction(N, 1.0)
        e0 = 1.0 / N - 1.0 / (N - 1) + annulus_correction(N, 0.0)
        print(f"N={N:2d}: exact B(1) = {e1.real:+.6f}{e1.imag:+.1e}i   exact B(0) = {e0.real:+.6f}{e0.imag:+.1e}i"
              f"   (annulus terms {abs(annulus_correction(N, 1.0)):.1e}, {abs(annulus_correction(N, 0.0)):.1e})")
        for (Lb, n) in [(8.0, 1024), (8.0, 2048), (12.0, 3072)]:
            s1, s0 = Solver(N, Lb, n).first_order()
            print(f"      Lb={Lb:4.1f} n={n:4d} (h={2 * Lb / n:.4f}): S(1) = {s1.real:+.6f}{s1.imag:+.1e}i"
                  f"  |err| = {abs(s1 - e1):.1e};  S(0) = {s0.real:+.6f}{s0.imag:+.1e}i  |err| = {abs(s0 - e0):.1e}")
    print()
    print("(2) D(b) = log|H_z(1)| - log|H_z(0)| (Lb = 8, n = 2048) vs first-order value Re(b f'(0))")
    for N in [4, 8, 16, 32]:
        fp = 1 - harmonic(N) + 1.0 / (N * (N - 1))
        sol = Solver(N, 8.0, 2048)
        for b in [0.3, -0.3, 0.3j, 0.6, -0.6]:
            h1, h0, its = sol.hz(b)
            D = np.log(abs(h1)) - np.log(abs(h0))
            print(f"N={N:2d} b={b!s:>6}: D(b) = {D:+.4f}   Re(b f'(0)) = {np.real(b * fp):+.4f}"
                  f"   (f'(0) = {fp:+.4f}, H_z(1) = {h1:.4f}, H_z(0) = {h0:.4f}, {its} iterations)")
    print()
    print(f"runtime {time.time() - t0:.1f} s")


if __name__ == "__main__":
    main()
