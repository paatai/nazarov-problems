"""Non-inner test family (evidence only).

phi_w = exp(-w (chi + i chi~)), chi(t) = cos(t)^2 on |t| < pi/2, chi = 0 on E0 = [pi/2, 3pi/2].
|phi_w| = exp(-w chi) on T, so E = E0 (measure 1/2); phi_w is analytic across int E0 and there
beta(e^{is}) = |phi_w'| = 2w int chi(xi)/|xi - e^{is}|^2 dm(xi)
            = (w/pi) int_{-pi/2}^{pi/2} cos^2(tau) / (4 sin^2((tau - s)/2)) dtau.
beta(pi/2) = w/2 and beta(pi) = w(4 - pi)/(2 pi).

Prediction (Theorem A of constructor_A.md): lim_n sum_{k>=n} |hat{phi^n}(k)|^2 = m(E cap {beta > 1}).
S_n = int |phi|^{2n} dm - sum_{k<n} |hat{phi^n}(k)|^2, low coefficients on |z| = r < 1 as in sat_check.py.
The off-E part int_{T minus E} exp(-2 n w chi) dm decays only like n^{-1/2}, so S_n converges slowly; we
also print D_n = S_n - int_{T minus E}|phi|^{2n} dm, which removes the trivial off-E mass bound.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq

M = 2**18
L = 30.0
r = 1.0 - L / M
t = 2 * np.pi * np.arange(M) / M
chi = np.where(np.cos(t) > 0, np.cos(t) ** 2, 0.0)
chat = np.fft.fft(chi) / M            # Fourier coefficients of chi (aliasing O(M^-3))
kk = np.arange(M)
coef = np.zeros(M, dtype=complex)
coef[0] = chat[0]
half = M // 2
coef[1:half] = 2 * chat[1:half] * r ** kk[1:half]
H = np.fft.ifft(coef) * M             # H(r e^{it}) = chi_hat(0) + 2 sum_k chi_hat(k) (r e^{it})^k


def beta_E(s, w):
    f = lambda tau: np.cos(tau) ** 2 / (4 * np.sin((tau - s) / 2) ** 2)
    val, _ = quad(f, -np.pi / 2, np.pi / 2, limit=200)
    return w / np.pi * val


def predicted(w):
    b_end, b_mid = w / 2, w * (4 - np.pi) / (2 * np.pi)
    if b_end <= 1:
        return 0.0
    if b_mid >= 1:
        return 0.5
    s_star = brentq(lambda s: beta_E(s, w) - 1.0, np.pi / 2 + 1e-9, np.pi)
    return (s_star - np.pi / 2) / np.pi   # {beta>1} = [pi/2, s*) u (2pi - s*, 3pi/2]


def S_n(w, n):
    phi_r = np.exp(-w * H)
    c = np.fft.fft(phi_r ** n) / M
    c = c[:n] * r ** (-kk[:n].astype(float))
    full = np.mean(np.exp(-2 * n * w * chi))
    off = np.mean(np.where(chi > 0, np.exp(-2 * n * w * chi), 0.0))
    S = full - np.sum(np.abs(c) ** 2)
    return S, S - off, off


if __name__ == "__main__":
    print("check beta(pi/2)=w/2, beta(pi)=w(4-pi)/(2pi) for w=1:", beta_E(np.pi / 2 + 1e-6, 1.0), beta_E(np.pi, 1.0),
          (4 - np.pi) / (2 * np.pi))
    for w in [1.0, 3.0, 4.0, 5.0, 10.0]:
        pred = predicted(w)
        print("w=%.1f  phi(0)=%.4f  predicted limit m(E cap {beta>1}) = %.5f" % (w, np.exp(-w * chat[0].real), pred))
        for n in [64, 256, 1024, 4096]:
            S, D, off = S_n(w, n)
            print("   n=%5d  S_n=%.5f  S_n-off=%.5f  off-E mass=%.5f  S_n-pred=%+.4f" % (n, S, D, off, S - pred))
