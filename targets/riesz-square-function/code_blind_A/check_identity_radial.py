"""Theorem 2 (a)+(b) for the radial density mu = exp(-|y|^2/2) dy.

LHS = int |R^s mu|^2 dmu               (closed form of R^s mu through 1F1, 1-d quadrature)
RHS = 1/(2(s-1)) int [ sum_l int b_l(tau) |M_l(x,tau)|^2 dtau ] dmu(x),
      b_l(tau) = c(s,d) tau Im k_l(tau),  c(s,d) = pi^{d/2-1} Gamma((d-s+1)/2)/Gamma((s-1)/2).
For |x|=X only the zonal harmonic contributes, and
 int_{S^{d-1}} exp(-X rho w_1) P_l(w_1) dw = (-1)^l (2 pi)^{d/2} (X rho)^{1-d/2} I_{l+d/2-1}(X rho).
"""
import numpy as np
from math import comb
from scipy.special import ive, hyp1f1, gamma, loggamma

def dimH(l, d):
    if d == 2:
        return 1 if l == 0 else 2
    return comb(l + d - 1, d - 1) - (comb(l + d - 3, d - 1) if l >= 2 else 0)

def bl(l, tau, s, d):
    c = np.pi ** (d / 2 - 1) * gamma((d - s + 1) / 2) / gamma((s - 1) / 2)
    it = 1j * tau
    k = np.exp(loggamma((l + s + it) / 2) + loggamma((l - 1 - it) / 2 + 0j)
               - loggamma((l + d - s - it) / 2) - loggamma((l + d + 1 + it) / 2))
    return c * tau * k.imag

def both(d, s, Lmax=48):
    S = 2 * np.pi ** (d / 2) / gamma(d / 2)
    x, w = np.polynomial.legendre.leggauss(36)
    X = 4.0 * (x + 1); wX = 4.0 * w
    a = s - 1
    R = (1 / (s - 1)) * (2 * np.pi) ** (d / 2) * 2 ** (-a / 2) * gamma((d - a) / 2) / gamma(d / 2) * a / d * X \
        * hyp1f1(a / 2 + 1, d / 2 + 1, -X ** 2 / 2)
    lhs = np.sum(wX * S * X ** (d - 1) * np.exp(-X ** 2 / 2) * R ** 2)
    h = 0.07
    t = np.arange(-25 / (d - s) - 1, 3.0, h); rho = np.exp(t)
    dt = 0.12
    tau = np.arange(0, 32, dt) + dt / 2         # midpoint grid, avoids tau=0
    E = np.exp(-1j * np.outer(tau, t))
    B = np.array([bl(l, tau, s, d) for l in range(Lmax)])
    pt = np.zeros_like(X); perl = np.zeros(Lmax)
    for i, Xi in enumerate(X):
        z = Xi * rho
        for l in range(Lmax):
            g = rho ** (d - s) * np.exp(-(Xi - rho) ** 2 / 2) * z ** (1 - d / 2) * ive(l + d / 2 - 1, z)
            M = np.sqrt(dimH(l, d) / S) * (2 * np.pi) ** (d / 2) * h * (E @ g)
            v = 2 * dt * np.sum(B[l] * np.abs(M) ** 2)
            pt[i] += v
            perl[l] += wX[i] * S * Xi ** (d - 1) * np.exp(-Xi ** 2 / 2) * v
            if l > 6 and v < 1e-12 * pt[i]:
                break
    rhs = np.sum(wX * S * X ** (d - 1) * np.exp(-X ** 2 / 2) * pt) / (2 * (s - 1))
    return lhs, rhs, perl / (2 * (s - 1)) / rhs

if __name__ == "__main__":
    for d, s in [(3, 1.5), (4, 2.0), (5, 2.5), (2, 1.5), (3, 2.5), (6, 3.0), (12, 6.0)]:
        l, r, perl = both(d, s)
        print(f"d={d} s={s}:  int|R mu|^2 dmu = {l:.12g}   (1/2(s-1)) int sum b_l|M|^2 = {r:.12g}   rel.diff={r/l-1:.2e}   shares l=0..4:",
              np.round(perl[:5], 4), flush=True)
