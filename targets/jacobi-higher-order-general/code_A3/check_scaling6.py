# Curated by Paata Ivanisvili
# Evidence only. Circle functional H(alpha) = int V log|g|^2 dm for real alpha = 2Re(eps Z(eps n) e^{iwn}) + correction,
# V(t) = 4 sin^2 t A(2 cos t), A = (x - 2cos w)^6 B(x): zeros of order 6 at +-w (m = 3).
# Claims checked: with the cubic correction -2Re(eps^3 Z^3 e^{3iwn}/(4 sin^2 w)) the energy is of order eps^7 (weights 5, 6 vanish),
# and eps^{-7} H tends to a limit >= 2 D H_6(Z) (D = Taylor coefficient of V at w, H_6 = sixth-order NLS energy of Z).
# Without the correction H is of order eps^5.
import numpy as np, sys
from numpy.polynomial import polynomial as P
sys.path.insert(0, "/tmp/work/n149")
from h6 import H6dens
def H_circle(alpha, V, M):
    t = 2 * np.pi * np.arange(M) / M; z = np.exp(1j * t); F, G = np.zeros(M, complex), np.ones(M, complex)
    for n in reversed(range(len(alpha))):
        a = alpha[n]; r = np.sqrt(1 - abs(a) ** 2); F, G = (z * F + a * G) / r, (np.conj(a) * z * F + G) / r
    return np.mean(V(t) * 2 * np.log(np.abs(G)))
w = float(sys.argv[1]); B = [1.3, 0.2, 0.1]
A = P.polymul(P.polypow([-2 * np.cos(w), 1], 6), B); V = lambda t: 4 * np.sin(t) ** 2 * P.polyval(2 * np.cos(t), A)
h = 1e-3; tt = w + h * np.arange(-8, 9); D = np.polyfit(h * np.arange(-8, 9), V(tt), 10)[-7]   # coefficient of xi^6
Zf = lambda t: (0.9 + 0.5j * t) * np.exp(-t ** 2 / 2) * np.exp(0.4j * t)
L = 40.0; Nn = 8192; tg = -L / 2 + L / Nn * np.arange(Nn); d = H6dens(Zf(tg), L); H6 = np.sum(d[0]) * L / Nn
print(f"w={w:.4f}: D={D:.5f}, H_6(Z)={H6:.5f}, lower bound 2 D H_6 = {2*D*H6:.5f}")
for corr in (1, 0):
    for eps in (0.08, 0.04, 0.02, 0.01):
        n = np.arange(-int(7 / eps), int(7 / eps) + 1); Z = eps * Zf(eps * n)
        al = 2 * (Z * np.exp(1j * w * n)).real - corr * 2 * (Z ** 3 * np.exp(3j * w * n) / (4 * np.sin(w) ** 2)).real
        Hv = H_circle(al, V, 1 << 16)
        print(f"  {'with' if corr else 'without'} correction, eps={eps}: H/eps^5 = {Hv/eps**5:.5f}   H/eps^7 = {Hv/eps**7:.4f}", flush=True)
