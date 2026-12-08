"""Hostile-audit checks (evidence only) of Theorem A / Theorem B on maps not covered by code_A.

(a) phi = S * phi_w, S(z) = exp(-c (zeta0 + z)/(zeta0 - z)) a singular inner factor with one atom zeta0, phi_w the outer map of
    Example 6.5 (chi = cos^2 t on |t| < pi/2, E = E0 = {Re zeta <= 0}).  On int E0 minus {zeta0}:
        beta = beta_S + beta_w,  beta_S = 2c/|zeta0 - zeta|^2,  beta_w = 2w int chi/|xi - zeta|^2 dm   (both factors unimodular
    and analytic across the arc, zeta f'/f = |f'| > 0, so the angular derivatives add); beta(zeta0) = infinity.
    (a1) zeta0 = -1 in int E: prediction m(E0 cap {beta > 1}) > 0 -> NOT SAT although beta < 1 on most of E.
    (a2) zeta0 = +1 off E: on int E0, beta_S = 2c/|1 - zeta|^2 <= c (|1 - zeta|^2 >= 2) and beta_w < w/2, so with c = 0.5,
         w = 1 we get beta < 1 on int E0 (sup 1 approached only at the endpoints) -> SAT despite the singular factor.
(b) The threshold of Example 6.5: w = 2.0 (SAT, beta < 1 on int E0, sup = 1 not attained) versus w = 2.2 (not SAT).
(c) (*) with f != 1 for an automorphism: lim ||T_n f||^2 = int_{O>} |f o phi|^2 dm, f(z) = 1 + z, phi = (a - z)/(1 - a z).
S_n = int |phi|^{2n} |g|^2 dm - sum_{k<n} |hat{phi^n g}(k)|^2 (g = f o phi), low coefficients on |z| = r = 1 - 30/M (aliasing
<= e^{-30} times sup-norm bounds). Single-threaded.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.integrate import quad

TWO_PI = 2 * np.pi
M = 2 ** 20
L = 30.0
R = 1.0 - L / M
T = TWO_PI * np.arange(M) / M
Z = R * np.exp(1j * T)

# outer map phi_w data
chi = np.where(np.cos(T) > 0, np.cos(T) ** 2, 0.0)
CH = np.fft.fft(chi) / M
kk = np.arange(M)
co = np.zeros(M, dtype=complex)
co[0] = CH[0]
co[1:M // 2] = 2 * CH[1:M // 2] * R ** kk[1:M // 2]
H_r = np.fft.ifft(co) * M                      # H(r e^{it})
INE0 = np.cos(T) <= 0                           # E0 on the grid (boundary)


def beta_w(s, w):
    f = lambda tau: np.cos(tau) ** 2 / (4 * np.sin((tau - s) / 2) ** 2)
    return w / np.pi * quad(f, -np.pi / 2, np.pi / 2, limit=200)[0]


def S_n(phi_r, g_r, n, full):
    v = phi_r ** n * g_r
    c = np.fft.fft(v) / M
    k = np.arange(n)
    return full - np.sum(np.abs(c[:n] * R ** (-k.astype(float))) ** 2)


def prediction_on_E0(beta_fun, N=20001):
    s = np.linspace(np.pi / 2, 3 * np.pi / 2, N)[1:-1]
    b = np.array([beta_fun(x) for x in s])
    return np.mean(b > 1) * 0.5, b


if __name__ == "__main__":
    # (a1), (a2)
    for (z0, c, w, label) in [(-1.0, 0.05, 1.0, "a1: atom at -1 (in E)"), (1.0, 0.5, 1.0, "a2: atom at +1 (off E)"),
                              (-1.0, 0.02, 1.5, "a1': atom at -1, smaller c")]:
        S_r = np.exp(-c * (z0 + Z) / (z0 - Z))
        phi_r = S_r * np.exp(-w * H_r)
        bfun = lambda s: 2 * c / abs(z0 - np.exp(1j * s)) ** 2 + beta_w(s, w)
        pred, b = prediction_on_E0(bfun, N=4001)
        print("(%s) c=%.2f w=%.1f phi(0)=%.4f: beta on E0 in [%.3f, %.3f]; prediction m(E cap {beta>1}) = %.5f"
              % (label, c, w, np.exp(-c) * np.exp(-w / 4), b.min(), b.max(), pred))
        # |phi| on T: |S| = 1 a.e., |phi_w| = exp(-w chi)
        for n in [256, 1024, 4096, 16384]:
            full = np.mean(np.exp(-2 * n * w * chi))
            off = np.mean(np.where(INE0, 0.0, np.exp(-2 * n * w * chi)))
            s = S_n(phi_r, 1.0, n, full)
            print("   n=%5d: S_n = %.5f  (S_n - pred = %+.4f, off-E mass %.4f)" % (n, s, s - pred, off))
    # (b) threshold of Example 6.5
    for w in [2.0, 2.2]:
        phi_r = np.exp(-w * H_r)
        pred, b = prediction_on_E0(lambda s: beta_w(s, w), N=4001)
        print("(b) outer phi_w, w=%.1f: sup_E beta ~ %.4f, prediction %.5f" % (w, b.max(), pred))
        for n in [256, 1024, 4096, 16384]:
            full = np.mean(np.exp(-2 * n * w * chi))
            off = np.mean(np.where(INE0, 0.0, np.exp(-2 * n * w * chi)))
            s = S_n(phi_r, 1.0, n, full)
            print("   n=%5d: S_n = %.5f  (S_n - pred = %+.4f, off-E mass %.4f)" % (n, s, s - pred, off))
    # (c) f = 1 + z, automorphism
    for a in [0.3, 0.6]:
        phi_r = (a - Z) / (1 - a * Z)
        g_r = 1 + phi_r
        tt = TWO_PI * (np.arange(2 ** 20) + 0.5) / 2 ** 20
        zz = np.exp(1j * tt)
        ph = (a - zz) / (1 - a * zz)
        dphi = (1 - a * a) / np.abs(1 - a * zz) ** 2
        pred = np.mean(np.where(dphi > 1, np.abs(1 + ph) ** 2, 0.0))
        full = np.mean(np.abs(1 + ph) ** 2)
        print("(c) automorphism a=%.1f, f = 1+z: prediction int_{O>} |1+phi|^2 dm = %.6f (vs m(O>) = %.6f, ||f o phi||^2 = %.4f)"
              % (a, pred, np.mean(dphi > 1), full))
        for n in [256, 1024, 4096, 16384]:
            s = S_n(phi_r, g_r, n, full)
            print("   n=%5d: ||T_n f||^2 = %.6f  (diff %+.2e)" % (n, s, s - pred))
