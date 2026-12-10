"""Numerical check of the identity behind Lemma N (blind reconstruction, H2):
    f - P_y * f = int_0^y P_s * (h f)' ds,   hence (hf)' <= C1  ==>  f <= P_y * f + C1 y.
Fourier multipliers: P_y -> exp(-2 pi y |xi|), h -> -i sgn(xi), d/dx -> 2 pi i xi, so (hf)' -> 2 pi |xi|.
Periodic FFT on a long interval; test functions = random positive bumps (tall/narrow and wide).
"""
import numpy as np

rng = np.random.default_rng(7)
n, half = 2 ** 20, 2000.0
dx = 2 * half / n
x = (np.arange(n) - n // 2) * dx
xi = np.fft.fftfreq(n, d=dx)
worst = -np.inf
for trial in range(20):
    f = np.zeros(n)
    for _ in range(rng.integers(1, 6)):
        H, w, c = 10 ** rng.uniform(-1, 2), 10 ** rng.uniform(-1.5, 1), rng.uniform(-50, 50)
        f += H * np.exp(-((x - c) / w) ** 2)
    F = np.fft.fft(f)
    dhf = np.real(np.fft.ifft(2 * np.pi * np.abs(xi) * F))
    C1 = dhf.max()
    for y in [0.01, 0.1, 1.0, 10.0]:
        Pyf = np.real(np.fft.ifft(np.exp(-2 * np.pi * y * np.abs(xi)) * F))
        worst = max(worst, (f - Pyf - C1 * y).max())
print(f"max over tests of  f - P_y f - y*max(hf)'  = {worst:.3e}   (Lemma N: <= 0 up to discretisation error)")
