"""Independent rerun of entries of Table 1 (datum A, M = 12, 24; saddle datum, M = 32) and of the inviscid proxy
M = 1e6 for datum A (Section 7 of the paper); evidence only.

Pseudo-spectral critical SQG on [0, 2pi)^2, 2/3 dealiasing, integrating-factor RK4 (Lambda exact),
dt = 0.4 dx / max|u|.  Records max over the grid of |grad theta| divided by its value at t = 0,
and also divided by the exact ||grad theta_0||_inf = (3 sqrt 6 / 8) M.  Time in units s = M t.
For the saddle datum (M / sqrt 2)(sin x1 sin x2 + cos x2) the exact maximum is replaced by the maximum on a
2001^2 grid of the analytic gradient.
Usage: python3 ratio_check.py M N s_max [A|saddle]
"""
import os
import sys

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"
import numpy as np

M, N, smax = float(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
k = np.fft.fftfreq(N, d=1.0 / N)
k1, k2 = np.meshgrid(k, k, indexing="ij")
kk = np.hypot(k1, k2)
inv = np.where(kk > 0, 1.0 / np.where(kk > 0, kk, 1.0), 0.0)
mask = ((np.abs(k1) < N / 3) & (np.abs(k2) < N / 3)).astype(float)
fft, ifft = np.fft.fft2, lambda a: np.real(np.fft.ifft2(a))

x = 2 * np.pi * np.arange(N) / N
X1, X2 = np.meshgrid(x, x, indexing="ij")
datum = sys.argv[4] if len(sys.argv) > 4 else "A"
if datum == "A":
    f = lambda s: np.sin(s) + 0.25 * np.cos(2 * s)
    th = fft(0.5 * M * (f(X1) - f(X2)))
    g0exact = 3 * np.sqrt(6) / 8 * M
else:
    th = fft(M / np.sqrt(2) * (np.sin(X1) * np.sin(X2) + np.cos(X2)))
    y = np.linspace(0, 2 * np.pi, 2001)
    Y1, Y2 = np.meshgrid(y, y, indexing="ij")
    g0exact = M / np.sqrt(2) * np.sqrt((np.cos(Y1) * np.sin(Y2)) ** 2
                                       + (np.sin(Y1) * np.cos(Y2) - np.sin(Y2)) ** 2).max()
    del Y1, Y2


def vel(th_hat):
    p = inv * th_hat
    return ifft(-1j * k2 * p), ifft(1j * k1 * p)


def N_(th_hat):
    u1, u2 = vel(th_hat)
    return -mask * fft(u1 * ifft(1j * k1 * th_hat) + u2 * ifft(1j * k2 * th_hat))


def gradmax(th_hat):
    return np.sqrt(ifft(1j * k1 * th_hat) ** 2 + ifft(1j * k2 * th_hat) ** 2).max()


g0grid = gradmax(th)
t, tmax, dx = 0.0, smax / M, 2 * np.pi / N
best, tailmax = (1.0, 0.0), 0.0
hi = (kk > 0.8 * N / 3) & (mask > 0)
while t < tmax - 1e-14:
    u1, u2 = vel(th)
    dt = min(0.4 * dx / np.sqrt(u1 ** 2 + u2 ** 2).max(), tmax - t)
    E, E2 = np.exp(-kk * dt), np.exp(-kk * dt / 2)
    a = N_(th)
    b = N_(E2 * (th + dt / 2 * a))
    c = N_(E2 * th + dt / 2 * b)
    d = N_(E * th + dt * E2 * c)
    th = E * th + dt / 6 * (E * a + 2 * E2 * (b + c) + d)
    t += dt
    r = gradmax(th) / g0grid
    if r > best[0]:
        best = (r, M * t)
    tailmax = max(tailmax, np.abs(th[hi]).max() / np.abs(th).max())
print("datum %s M=%g N=%d s_max=%g: R_max(grid/grid)=%.5f at s=%.2f; grid max at t=0 / exact = %.6f; "
      "R_max(grid/exact)=%.5f; max spectral tail=%.1e"
      % (datum, M, N, smax, best[0], best[1], g0grid / g0exact, best[0] * g0grid / g0exact, tailmax))
