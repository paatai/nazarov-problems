# Curated by Paata Ivanisvili
"""Numerical test of the coercivity of the scaling limit on the circle:
E_m(u) = int xi^{2m} log|a(xi;u)|^2 dxi / (2 pi)  (Zakharov-Shabat, defocusing), written as
E_m(u) = (-1)^{m+1} int conj(u) f_{2m+1} dx,  f_1 = -u, f_{j+1} = -f_j' + conj(u) sum_{a+b=j} f_a f_b.
We minimize E_m(u) / int(|u^{(m)}|^2 + |u|^{2m+2}) over 2 pi-periodic trigonometric polynomials u
of degree <= K (random starts of various amplitudes)."""
import sys
import numpy as np
from scipy.optimize import minimize


def make(m, K):
    G = 2 * (m + 1) * (K + 1)
    G = max(G * 2, 64)
    x = 2 * np.pi * np.arange(G) / G
    k = np.arange(-K, K + 1)
    B = np.exp(1j * np.outer(x, k))
    freq = np.fft.fftfreq(G, 1.0 / G)

    def D(f):
        return np.fft.ifft((1j * freq).reshape((-1,) + (1,) * (f.ndim - 1)) * np.fft.fft(f, axis=0), axis=0)

    def parts(c):
        u = B @ c
        ub = np.conj(u)
        f = [None, -u]
        for j in range(1, 2 * m + 1):
            s = 0
            for a in range(1, j):
                s = s + f[a] * f[j - a]
            f.append(-D(f[j]) + ub * s)
        E = (-1) ** (m + 1) * np.real(np.mean(ub * f[2 * m + 1], axis=0))
        um = B @ ((1j * k[:, None]) ** m * c if c.ndim == 2 else (1j * k) ** m * c)
        N = np.mean(np.abs(um) ** 2 + np.abs(u) ** (2 * m + 2), axis=0)
        return E, N

    return parts, 2 * K + 1


def ratio_min(m, K, starts, seed, real=False):
    parts, n = make(m, K)
    rng = np.random.default_rng(seed)
    best = 9e9
    vals = []

    def fun(v):
        h = 1e-6
        V = v[:, None] + h * np.concatenate([np.zeros((len(v), 1)), np.eye(len(v)), -np.eye(len(v))], axis=1)
        C = V[:n] + 1j * V[n:]
        E, N = parts(C)
        r = E / N
        p = len(v)
        return r[0], (r[1:p + 1] - r[p + 1:]) / (2 * h)

    for s in range(starts):
        amp = 10 ** rng.uniform(-0.5, 1.0) * K / 3
        k = np.arange(-K, K + 1)
        c = (rng.normal(size=n) + 1j * rng.normal(size=n)) * amp / (1 + np.abs(k)) ** rng.uniform(0, 2) / 2
        v0 = np.concatenate([c.real, c.imag])
        res = minimize(fun, v0, jac=True, method="BFGS", options={"maxiter": 400, "gtol": 1e-7})
        vals.append(res.fun)
        if res.fun < best:
            best = res.fun
            bestv = res.x
    return best, sorted(vals)[:5], bestv[:n] + 1j * bestv[n:]


if __name__ == "__main__":
    for m in [1, 2, 3, 4]:
        for K in [2, 4, 6]:
            b, v, c = ratio_min(m, K, 8 if m < 4 else 6, 10 * m + K)
            print("m=%d K=%d  min ratio %.5f   five smallest" % (m, K, b), ["%.4f" % t for t in v], flush=True)
