# Numerical check of (B1)(i): E(psi_L) <= 2*pi^2/L, where psi_L(x) = min(1, log_+(1/|x|)/L) and
# E(u) = double integral of ((u(x)-u(y))/(x-y))^2 = 4*pi^2 * int |xi| |u^(xi)|^2 dxi.
# Periodic FFT on [-P/2, P/2); the periodization error is O(1/P) and is estimated by doubling P.
import numpy as np

def energy(L, P, n):
    x = (np.arange(n) - n // 2) * (P / n)
    r = np.abs(x)
    u = np.minimum(1.0, np.log(np.maximum(1.0 / np.maximum(r, 1e-300), 1.0)) / L)
    uh = np.fft.fft(u) * (P / n)          # approximates the continuous Fourier transform
    xi = np.fft.fftfreq(n, d=P / n)
    return 4 * np.pi**2 * np.sum(np.abs(xi) * np.abs(uh)**2) / P

for L in [1.0, 2.0, 4.0, 8.0]:
    vals = []
    for P, n in [(16.0, 2**21), (32.0, 2**22)]:
        vals.append(energy(L, P, n))
    print(f"L={L:4.1f}  E(P=16)={vals[0]:.5f}  E(P=32)={vals[1]:.5f}  bound 2pi^2/L={2*np.pi**2/L:.5f}  "
          f"ratio={vals[1]/(2*np.pi**2/L):.4f}")
