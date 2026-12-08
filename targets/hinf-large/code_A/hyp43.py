"""Evidence only: does the optimal anti-analytic correction keep ||g||_2 bounded (Hypothesis 4.3 of constructor_A.md)?

Single-function system psi_1 = f, a_1 = 1, with f = P_+ u for a real spike u of height H on an arc of width w (mean u^2 = 1).
g = f + k, k anti-analytic minimizing mean phi(f + k) (discrete model of check_main.py, lambda = 0).
u itself is admissible (u - f = P_- u), so I(g) <= I(u) ~ (pi/2) sqrt(w/M).
Reports ||f||_2, ||g||_2, I(f), I(u), I(g), max|g|.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
from scipy.optimize import minimize

M = 2048
HALF = M // 2
ANTI = np.arange(HALF, M)


def vals(c):
    return np.fft.ifft(c) * M


def coefs(v):
    return np.fft.fft(v) / M


def phi(z):
    r = np.abs(z)
    return r * np.arctan(r) - 0.5 * np.log1p(r * r)


def gphi(z):
    r = np.abs(z)
    out = np.zeros_like(z)
    nz = r > 0
    out[nz] = np.arctan(r[nz]) * z[nz] / r[nz]
    return out


def partial_min(fv, x0):
    def obj(x):
        kc = np.zeros(M, complex)
        kc[ANTI] = x[:HALF] + 1j * x[HALF:]
        g = fv + vals(kc)
        gc = coefs(gphi(g))[ANTI]
        return phi(g).mean(), np.concatenate([gc.real, gc.imag])
    res = minimize(obj, x0, jac=True, method="L-BFGS-B", options={"maxiter": 20000, "gtol": 1e-13, "ftol": 1e-16})
    kc = np.zeros(M, complex)
    kc[ANTI] = res.x[:HALF] + 1j * res.x[HALF:]
    return fv + vals(kc), res


def main():
    print("  w    H      ||f||  ||g||   I(f)    I(u)    I(g)    max|g|  max|u|  anti-leak(F)")
    for w in [2, 4, 8, 16, 32, 64]:
        H = np.sqrt(M / w)
        u = np.zeros(M)
        u[:w] = H
        uc = coefs(u.astype(complex))
        fc = uc.copy()
        fc[ANTI] = 0
        fv = vals(fc)
        kc0 = uc[ANTI]                       # start from g = u
        x0 = np.concatenate([kc0.real, kc0.imag])
        g, res = partial_min(fv, x0)
        g2, res2 = partial_min(fv, np.zeros(2 * HALF))  # and from k = 0
        if phi(g2).mean() < phi(g).mean():
            g = g2
        F = gphi(g)
        Fc = coefs(F)
        leak = np.linalg.norm(Fc[ANTI]) / np.linalg.norm(Fc)
        print(f"{w:4d} {H:6.1f}  {np.sqrt(np.mean(abs(fv)**2)):.3f}  {np.sqrt(np.mean(abs(g)**2)):.3f}  "
              f"{phi(fv).mean():.4f}  {phi(u).mean():.4f}  {phi(g).mean():.4f}  {abs(g).max():6.1f}  {H:6.1f}  {leak:.1e}")


if __name__ == "__main__":
    main()
