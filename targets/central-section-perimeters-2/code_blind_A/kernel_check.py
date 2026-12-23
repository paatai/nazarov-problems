# Curated by Paata Ivanisvili
"""Checks of Lemma 6 of blind_reconstruction_A.md (floating point).
(1) formula (3.1) against the finite difference of the length of the section of the body rho_t(1+e F cos(n theta)), n = 0, 4;
(2) symmetry of the kernel at t=0;  (3) positivity of the curvature bracket."""
import numpy as np
from common import bump, r_t


def cheb(n, z, C, de):
    if n == 0: return 1 + 0 * z
    T = C - z * z; return 1 - 8 * z * z * T * (1 - de * C) / (C * (1 - de * z * z)) ** 2


def A(F, C, t, N, g, n, M=4000):
    ph = (np.arange(M) + .5) * np.pi / 2 / M; z = np.sqrt(C) * np.sin(ph); T = C * np.cos(ph) ** 2      # dz/sqrt(T) = dphi
    return np.sum((1 + T) ** -1.5 * cheb(n, z, C, N ** -2.) * r_t(z, T, t, N ** -2., g)[0] * F(z)) * np.pi / 2 / M


def length(F, C, t, N, g, n, e, M=4096):
    de = N ** -2.; s = (1 / C - de) / (1 + de); be = np.arctan2(1, np.sqrt(s)); ph = np.arange(M) * 2 * np.pi / M
    w1, w2, w3 = np.cos(be) * np.sin(ph), np.cos(ph), np.sin(be) * np.sin(ph); q = np.sqrt(w1 ** 2 + w2 ** 2 + w3 ** 2 / (1 + N * N)); z = w3 / q / np.sqrt(1 + de)
    th = np.arctan2(w2, w1); rho = np.sqrt(1 - de * t * g(z)[0]) / q * (1 + e * F(z) * np.cos(n * th))
    d = np.fft.ifft(1j * np.fft.fftfreq(M, 1 / M) * np.fft.fft(rho)).real; return np.sqrt(rho ** 2 + d ** 2).sum() * 2 * np.pi / M


if __name__ == "__main__":
    g = bump(.5, 2.5); F = lambda z: np.exp(-z * z / 7) * (1 + z * z / 3); worst = 0
    for N in (3., 6.):
        for t in (0., .7, -1.):
            for n in (0, 4):
                for C in (.4, 2., 5., .7 * N * N, .98 * N * N):
                    e = 1e-4; fd = (length(F, C, t, N, g, n, e) - length(F, C, t, N, g, n, -e)) / (2 * e); fo = 4 * (1 + C) * A(F, C, t, N, g, n); worst = max(worst, abs(fd - fo))
                    if C in (2., .98 * N * N): print("N=%g t=%+.1f n=%d C=%6.2f  finite difference %.8f  formula %.8f" % (N, t, n, C, fd, fo))
    print("largest difference: %.2e" % worst)
    de = 1 / 36.; z, zs = np.random.default_rng(1).uniform(0, 4, (2, 5)); K = lambda z, s: cheb(4, z, 36 - s * s, de)
    print("symmetry of T_4 factor:", np.abs(K(z, zs) - K(zs, z)).max(), " closed form:", np.abs(K(z, zs) - (1 - 8 * de ** 3 * (36 - z * z - zs * zs) * (z * zs) ** 2 / ((1 - de * z * z) * (1 - de * zs * zs)) ** 2)).max())
    zz = np.linspace(0, 3, 3001); G = np.abs(bump(.5, 2.5)(zz)[2]).max(); print("max |g''| of the bump: %.2f; bracket minimum for g/max|g''|, N=6: %.3f" % (G, min(r_t(zz[zz ** 2 < C], C - zz[zz ** 2 < C] ** 2, s / G, de, g)[1].min() for C in np.linspace(.01, 36, 200) for s in (1, -1))))
