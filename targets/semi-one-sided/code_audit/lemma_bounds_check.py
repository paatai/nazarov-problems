"""Sanity test: proven head bounds of constructor_A.md (Lemma 5.1, Lemma 4.1, Prop. 6.2, Lemma 1.3) versus the exact
extremal value K_P(rho) on the half circle (primal-dual computation of primal_dual_check.py).  A violation would
signal an error in a proof.  Evidence only; single-threaded."""
import math
import numpy as np
import mpmath as mp
from primal_dual_check import K_bounds, outer_coeffs_half

# 1. outer coefficients: arctan recurrence vs FFT (double precision), t = 1e3
t = 1e3
M = 2 ** 16
s = (np.arange(M) + 0.5) / M - 0.5
logmod = 0.5 * np.log1p(t) * (np.abs(s) < 0.25)
ph = np.fft.fft(logmod) / M  # ph[k] = int logmod e^{-2 pi i k s}, s-grid shifted: fix phase
k = np.arange(M)
ph = ph * np.exp(-2j * np.pi * k * (0.5 / M - 0.5))
H = np.zeros(M, complex)
H[0] = ph[0]
H[1:M // 2] = 2 * ph[1:M // 2]
# exp of power series on circle radius r<1 via FFT
r = 0.999
z = r * np.exp(2j * np.pi * np.arange(M) / M)
Hz = np.polynomial.polynomial.polyval(z, H[:400]) if False else None
vals = np.exp(np.fft.ifft(H * (r ** k)) * M)
coef = np.fft.fft(vals) / M / (r ** k)
mp.mp.dps = 30
c_rec = [complex(x) for x in outer_coeffs_half(mp.mpf(t), 40)]
err = max(abs(coef[j] - c_rec[j]) / max(1, abs(c_rec[j])) for j in range(41))
print(f"outer coeffs t=1e3, k<=40: max rel. diff FFT vs recurrence = {err:.2e}")


def lemma51_bound(rho, d, eta):
    lam = -mp.log(rho)
    A = (mp.e * (5.74 + 4 * lam / d) / eta) ** d
    return 2 * mp.sqrt(3) * mp.sqrt(rho) * A, 7 * rho ** mp.mpf(0.25) * (32 / eta) ** d


def lemma41_bound(rho, s):
    G = mp.sqrt(2) * mp.sqrt(rho)
    return (mp.e / 2) ** s * mp.e ** (4 / (3 * mp.e)) * (2 ** s * (1 + mp.log(1 / G)) ** s * G) ** (mp.mpf(1) / 3)


def prop62_bound(rho, n, q, eta):
    return 2 * rho ** (mp.mpf(1) / 8) * (4900 * q * q / eta) ** (3.05 * n)


cases51 = [  # (P = depths below target N, d, eta): head positions N - m must lie in [0, (1-eta) N]
    ([8], 1, 1.0),
    ([8, 4], 2, 0.5),
    ([4, 3, 2], 3, 0.5),
    ([6, 4, 3], 3, 0.5),
    ([40, 39, 37, 30, 20], 5, 0.5),
]
print("# Lemma 5.1(i): ratio K_exact / bound (must be <= 1); also absorbed form 7 rho^(1/4) (32/eta)^d")
for lam in [20, 60, 200]:
    mp.mp.dps = int(2.2 * lam) + 60
    rho = mp.e ** (-lam)
    for P, d, eta in cases51:
        lo, up, _ = K_bounds(rho, P)
        b1, b2 = lemma51_bound(rho, d, eta)
        print(f"  lam={lam:4d} P={P}: log10 K={float(mp.log10(up)):9.3f}  log10(K/bound)={float(mp.log10(up / b1)):8.3f}"
              f"  log10(K/absorbed)={float(mp.log10(up / b2)):8.3f}", flush=True)

print("# Lemma 4.1 (smallness form, G = sqrt2 rho^(1/2), L = 0) and Prop. 6.2 (lacunary, groups of size 1, eta=1/2)")
for lam in [60, 200, 800]:
    mp.mp.dps = int(2.2 * lam) + 60
    rho = mp.e ** (-lam)
    for n in [1, 2, 3]:
        P = [2 ** j for j in range(1, n + 1)]
        lo, up, _ = K_bounds(rho, P)
        b41 = lemma41_bound(rho, n)
        b62 = prop62_bound(rho, n, n, 0.5)
        print(f"  lam={lam:4d} lacunary n={n}: log10 K={float(mp.log10(up)):9.3f}  log10(K/L4.1)={float(mp.log10(up / b41)):8.3f}"
              f"  log10(K/P6.2)={float(mp.log10(up / b62)):8.3f}", flush=True)

print("# Lemma 1.3 / dense heads: K <= 2^n e^{4/3e} (sqrt2 rho^(1/2))^(1/3)")
for lam in [10, 40]:
    mp.mp.dps = int(2.2 * lam) + 60
    rho = mp.e ** (-lam)
    for n in [1, 3, 6]:
        lo, up, _ = K_bounds(rho, list(range(1, n + 1)))
        b = 2 ** n * mp.e ** (4 / (3 * mp.e)) * (mp.sqrt(2) * mp.sqrt(rho)) ** (mp.mpf(1) / 3)
        print(f"  lam={lam} dense n={n}: log10(K/bound) = {float(mp.log10(up / b)):8.3f}")
