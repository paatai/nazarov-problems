"""Energy of truncated logarithmic spikes (blind reconstruction, H2).

w_L(s) = min(L, log_+(1/|s|)).  E(u) = int int ((u(x)-u(y))/(x-y))^2 dx dy = 4 pi^2 int |xi| |u^(xi)|^2 dxi
(u^(xi) = int u e^{-2 pi i x xi} dx).  The proof uses E(w_L) <= C0 L, i.e. E(u_L) <= C0/L for u_L = w_L/L.
Computed by FFT on a uniform grid fine enough to resolve the inner radius e^{-L}.
"""
import numpy as np


def energy(u, dx):
    U = np.fft.rfft(u) * dx
    xi = np.fft.rfftfreq(u.size, d=dx)
    dxi = xi[1] - xi[0]
    return 4 * np.pi ** 2 * 2 * np.sum(xi * np.abs(U) ** 2) * dxi   # factor 2: negative frequencies


for L in [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]:
    dx = min(np.exp(-L) / 8, 1e-3)
    half = 8.0
    n = int(2 * half / dx)
    n += n % 2
    s = (np.arange(n) - n // 2) * dx
    with np.errstate(divide="ignore"):
        w = np.minimum(L, np.log(np.maximum(1.0 / np.abs(s), 1.0)))
    w[np.abs(s) == 0] = L
    E = energy(w, dx)
    print(f"L={L:2d}  n={n:9d}  E(w_L)={E:9.3f}  E(w_L)/L={E / L:7.3f}   (2 pi^2 = {2 * np.pi ** 2:.3f})")
