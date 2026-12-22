# Curated by Paata Ivanisvili
# Evidence only. Circle functional H(alpha) = int V log|g|^2 dm for real alpha = 2Re(eps Z(eps n) e^{iwn}) + correction,
# V(t) = 4 sin^2 t A(2 cos t), A = (x - 2cos w)^6 B(x): zeros of order 6 at +-w (m = 3).
# Checked: with the cubic correction -2Re(eps^3 Z^3 e^{3iwn}/(4 sin^2 w)) the energy is of order eps^7, and its limit is
# at least 2 D H_6(Z) (D = Taylor coefficient of V at w, exact formula; H_6 = sixth-order NLS energy). Without it: order eps^5.
# Extended precision (long double), because H is as small as 1e-13 while V is of size 1e3.
# (An earlier version of this file fitted D numerically; the fit was ill-conditioned and D was wrong.)
import numpy as np, sys
from numpy.polynomial import polynomial as P
LD, CLD = np.longdouble, np.clongdouble
def H_circle(alpha, V, M):
    pi = LD("3.14159265358979323846264338327950288"); t = 2 * pi * np.arange(M, dtype=LD) / M; z = np.cos(t) + 1j * np.sin(t)
    F, G = np.zeros(M, CLD), np.ones(M, CLD)
    for a in alpha[::-1]:
        r = np.sqrt(1 - a * a); F, G = (z * F + a * G) / r, (a * z * F + G) / r
    return np.mean(V(t) * np.log1p(np.abs(F) ** 2))
def H6(Zf):                                          # sixth-order energy of a rapidly decreasing profile
    L, N = 40.0, 8192; x = -L / 2 + L / N * np.arange(N); q = Zf(x); k = 2 * np.pi * np.fft.fftfreq(N, L / N); Q = np.fft.fft(q)
    q0, q1, q2, q3 = [np.fft.ifft((1j * k) ** j * Q) for j in range(4)]; rho = np.abs(q0) ** 2; p = np.conj(q0) * q1
    d = np.abs(q3) ** 2 + 12 * rho * np.abs(q2) ** 2 - 5 * np.abs(q1) ** 4 + 6 * (np.conj(q0) * np.conj(q2) * q1 ** 2).real \
        + 2 * (np.conj(q0) ** 2 * q2 ** 2).real + 70 * rho * p.real ** 2 + 30 * rho * p.imag ** 2 + 5 * rho ** 4
    return np.sum(d) * L / N
Zf = lambda t: (0.9 + 0.5j * t) * np.exp(-t ** 2 / 2) * np.exp(0.4j * t)
if __name__ == "__main__":
    w = float(sys.argv[1]); B = [1.3, 0.2, 0.1]; c0 = 2 * np.cos(LD(w))
    V = lambda t: 4 * np.sin(t) ** 2 * (2 * np.cos(t) - c0) ** 6 * (LD(B[0]) + LD(B[1]) * 2 * np.cos(t) + LD(B[2]) * 4 * np.cos(t) ** 2)
    D = 4 * np.sin(w) ** 2 * (2 * np.sin(w)) ** 6 * P.polyval(2 * np.cos(w), B); h6 = H6(Zf)
    print(f"w={w}: D={D:.5f}, H_6(Z)={h6:.5f}, lower bound 2 D H_6 = {2 * D * h6:.3f}")
    for corr in (1, 0):
        for eps in (0.04, 0.02, 0.01, 0.005):
            n = np.arange(-int(8 / eps), int(8 / eps) + 1); Z = eps * Zf(eps * n)
            al = 2 * (Z * np.exp(1j * w * n)).real - corr * 2 * (Z ** 3 * np.exp(3j * w * n) / (4 * np.sin(w) ** 2)).real
            Hv = H_circle(al.astype(LD), V, 1 << 14)
            print(f"  {'with' if corr else 'without'} correction, eps={eps}: H/eps^5 = {float(Hv) / eps ** 5:.5f}   H/eps^7 = {float(Hv) / eps ** 7:.3f}", flush=True)
