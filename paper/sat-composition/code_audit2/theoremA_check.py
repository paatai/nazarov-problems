"""Independent finite-n check of Theorem A (evidence only): S_n = ||T_n 1||^2 = sum_{k>=n} |hat(phi^n)(k)|^2.

phi_w = exp(-w H) of Example 8.11 (H from exact Fourier coefficients of chi), and an automorphism.
Coefficients of phi^n are computed by FFT on the circle |z| = rho = 1 - 30/N (aliasing error ~ e^{-30}).
S_n = int_T |phi|^{2n} dm - sum_{k<n} |hat(phi^n)(k)|^2. Single-threaded.
"""
import math
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import numpy as np


def chi_hat(k):
    k = np.asarray(k, dtype=float)
    def s(m):
        out = np.empty_like(m)
        z = np.abs(m) < 1e-12
        out[z] = math.pi
        out[~z] = 2 * np.sin(m[~z] * math.pi / 2) / m[~z]
        return out
    return (0.5 * s(k) + 0.25 * (s(2 - k) + s(-2 - k))) / (2 * math.pi)


def S_n_from_samples(vals_on_circle, rho, n, boundary_mass):
    N = len(vals_on_circle)
    c = np.fft.fft(vals_on_circle) / N
    k = np.arange(n)
    low = np.sum(np.abs(c[:n] / rho ** k) ** 2)
    return boundary_mass - low


def phi_w_check(w, ns, N=1 << 19):
    rho = 1 - 30 / N
    k = np.arange(N // 2)
    coef = np.zeros(N, dtype=complex)
    coef[0] = chi_hat([0.0])[0]
    coef[1:N // 2] = 2 * chi_hat(k[1:]) * rho ** k[1:]
    Hr = np.fft.ifft(coef) * N
    t = np.linspace(-math.pi / 2, math.pi / 2, 400001)
    pred_x = np.linspace(1e-7, math.pi - 1e-7, 400001)
    g = 4 * np.sin(pred_x) + math.pi * np.cos(2 * pred_x) + 2 * np.sin(2 * pred_x) * np.log(np.tan(pred_x / 2))
    pred = np.mean(w / (2 * math.pi) * g > 1) / 2
    for n in ns:
        off = np.trapezoid(np.exp(-2 * n * w * np.cos(t) ** 2), t) / (2 * math.pi)
        boundary_mass = 0.5 + off
        Sn = S_n_from_samples(np.exp(-n * w * Hr), rho, n, boundary_mass)
        print(f"   phi_w w={w} n={n}: S_n={Sn:.6f}  prediction={pred:.6f}  off-E mass={off:.6f}  S_n-off={Sn-off:.6f}")


def automorphism_check(a, ns, N=1 << 17):
    rho = 1 - 30 / N
    z = rho * np.exp(2j * math.pi * np.arange(N) / N)
    phi = (a - z) / (1 - np.conj(a) * z)
    for n in ns:
        Sn = S_n_from_samples(phi ** n, rho, n, 1.0)
        print(f"   automorphism |a|={abs(a)} n={n}: S_n={Sn:.6f}  prediction={math.acos(abs(a))/math.pi:.6f}")


if __name__ == "__main__":
    automorphism_check(0.5, [200, 800, 3200])
    automorphism_check(0.8j, [200, 800, 3200])
    phi_w_check(4.0, [256, 1024, 4096])
    phi_w_check(1.0, [256, 1024])
