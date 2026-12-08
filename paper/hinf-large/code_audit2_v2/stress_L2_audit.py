"""Stress test of Corollary 9.11 (||g||^2 <= 3||f||^2 for every f in L^2) and Lemma 9.4 in the strongly nonlinear
regime (large ||f||), discrete model with N grid points (paper audit 2, version 2). Evidence only.

Also checks Lemma 9.4(a) (X_R <= 2 M^2 ||f||^2 / (arctan(R)^2 R), M = pi/2) over a range of R, and Lemma 9.10 pointwise.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.optimize import minimize

N = 1024
K = np.arange(N // 2, N)
Hh = np.arange(N // 2)
zeta = np.exp(2j * np.pi * np.arange(N) / N)
coef = lambda u: np.fft.fft(u) / N
from_coef = lambda c: np.fft.ifft(c) * N
phi = lambda r: r * np.arctan(r) - 0.5 * np.log1p(r * r)


def gradPhi(z):
    r = np.abs(z)
    out = np.zeros_like(z)
    nz = r > 0
    out[nz] = np.arctan(r[nz]) * z[nz] / r[nz]
    return out


def partial_min(f, lam):
    def unpack(x):
        c = np.zeros(N, complex)
        c[K] = x[: len(K)] + 1j * x[len(K):]
        return from_coef(c)

    def J(x):
        k = unpack(x)
        g = f + k
        gr = coef(gradPhi(g) + lam * k)[K]
        return np.mean(phi(np.abs(g))) + 0.5 * lam * np.mean(np.abs(k) ** 2), np.concatenate([gr.real, gr.imag])

    res = minimize(J, np.zeros(2 * len(K)), jac=True, method="L-BFGS-B",
                   options=dict(maxiter=50000, maxcor=50, gtol=1e-12, ftol=1e-18))
    k = unpack(res.x)
    resid = np.sqrt(np.sum(np.abs(coef(gradPhi(f + k) + lam * k)[K]) ** 2))
    return k, res.nit, resid


def spike(width):
    u = np.zeros(N)
    u[:width] = 1.0
    u = np.roll(u, -width // 2)
    c = coef(u)
    c[K] = 0
    p = from_coef(c)
    return p / np.sqrt(np.mean(np.abs(p) ** 2))


def kernel(r):
    p = np.sqrt(1 - r * r) / (1 - r * zeta)
    return p / np.sqrt(np.mean(np.abs(p) ** 2))


if __name__ == "__main__":
    inputs = {"spike w=4": spike(4), "spike w=16": spike(16), "kernel r=0.99": kernel(0.99), "kernel r=0.9": kernel(0.9)}
    worst = dict(L2=0, apriori_a=0, apriori_b=0)
    for name, psi in inputs.items():
        for c in [1.0, 3.0, 10.0, 30.0]:
            for lam in [1e-2, 1e-4]:
                f = c * psi
                k, nit, resid = partial_min(f, lam)
                g = f + k
                G = gradPhi(g)
                f2 = np.mean(np.abs(f) ** 2)
                g2 = np.mean(np.abs(g) ** 2)
                v = np.abs(g) * np.arctan(np.abs(g))
                W = v + lam * np.abs(k) ** 2
                lhs = np.mean(W ** 2) + np.mean(W) ** 2
                rb = lhs / (2 * (np.pi / 2) ** 2 * f2)
                ra = 0
                for R in np.geomspace(0.5, 200, 40):
                    XR = np.mean(np.maximum(np.abs(g) - R, 0))
                    ra = max(ra, XR / (2 * (np.pi / 2) ** 2 * f2 / (np.arctan(R) ** 2 * R)))
                worst["L2"] = max(worst["L2"], g2 / (3 * f2))
                worst["apriori_a"] = max(worst["apriori_a"], ra)
                worst["apriori_b"] = max(worst["apriori_b"], rb)
                print(f"{name:14s} c={c:5.1f} lam={lam:.0e}: nit={nit:5d} resid={resid:.1e} max|g|={np.max(np.abs(g)):8.2f} "
                      f"||g||^2/(3||f||^2)={g2/(3*f2):.3f}  Lemma9.4(a) ratio={ra:.3f}  Lemma9.4(b) ratio={rb:.3f}")
    print("worst ratios (all should be <= 1):", {k: round(v, 4) for k, v in worst.items()})
    r = np.concatenate([np.linspace(0, 5, 200001), np.geomspace(5, 1e8, 200001)])
    E = 2 * phi(r) + 4 / np.pi ** 2 * (r * np.arctan(r)) ** 2 - r * r
    print("Lemma 9.10 on a grid: min E(r) =", E.min(), " min E(r)/min(r^4, r) for r > 0:", np.min(E[1:] / np.minimum(r[1:] ** 4, r[1:])))
