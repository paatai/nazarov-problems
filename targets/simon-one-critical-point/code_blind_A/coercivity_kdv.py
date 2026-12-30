# Curated by Paata Ivanisvili
"""Numerical test of the coercivity of the scaling limit on the line (zeros of multiplicity 2k at the edge):
the KdV energy E_{2k}(V) = int(|V^{(2k)}|^2 + ... + const V^{2k+2}) dx for -d^2/dx^2 + V, real V, from
sigma_1 = V, sigma_{j+1} = -sigma_j' - sum_{a+b=j} sigma_a sigma_b,  E proportional to int sigma_{4k+3} dx.
We minimize E / int(|V^{(2k)}|^2 + |V|^{2k+2}) over 2 pi-periodic trigonometric polynomials."""
import numpy as np
from scipy.optimize import minimize


def make(k, K):
    G = max(2 * (2 * k + 2) * (K + 1) * 2, 64)
    x = 2 * np.pi * np.arange(G) / G
    B = np.concatenate([np.ones((G, 1))] + [np.stack([np.cos(j * x), np.sin(j * x)], 1) for j in range(1, K + 1)], axis=1)
    freq = np.fft.fftfreq(G, 1.0 / G)
    M = 2 * k

    def D(f, p=1):
        w = (1j * freq) ** p
        return np.real(np.fft.ifft(w.reshape((-1,) + (1,) * (f.ndim - 1)) * np.fft.fft(f, axis=0), axis=0))

    def raw(V):
        s = [None, V]
        for j in range(1, 4 * k + 3):
            t = 0
            for a in range(1, j):
                t = t + s[a] * s[j - a]
            s.append(-D(s[j]) - t)
        return np.mean(s[4 * k + 3], axis=0)

    # normalization from the quadratic part: V = eps cos x
    eps = 1e-3
    norm = raw(eps * np.cos(x)) / (eps ** 2 / 2)

    def parts(c):
        V = B @ c
        return raw(V) / norm, np.mean(D(V, M) ** 2 + np.abs(V) ** (2 * k + 2), axis=0)

    return parts, 2 * K + 1


def run(k, K, starts, seed):
    parts, n = make(k, K)
    rng = np.random.default_rng(seed)
    vals = []

    def fun(v):
        h = 1e-6
        W = v[:, None] + h * np.concatenate([np.zeros((n, 1)), np.eye(n), -np.eye(n)], axis=1)
        E, N = parts(W)
        r = E / N
        return r[0], (r[1:n + 1] - r[n + 1:]) / (2 * h)

    best = 1e9
    for s in range(starts):
        amp = 10 ** rng.uniform(-1, 1.5)
        j = np.concatenate([[0], np.repeat(np.arange(1, K + 1), 2)])
        v0 = amp * rng.normal(size=n) / (1 + j) ** rng.uniform(0, 2)
        res = minimize(fun, v0, jac=True, method="BFGS", options={"maxiter": 500, "gtol": 1e-7})
        vals.append(res.fun)
        if res.fun < best:
            best, bv = res.fun, res.x
    return best, sorted(vals)[:6], bv


if __name__ == "__main__":
    for k in [1, 2, 3]:
        parts, n = make(k, 1)
        c = np.zeros(n)
        c[0] = 1.0
        E, N = parts(c)
        print("k=%d: constant potentials +1, -1: ratio %.4f %.4f" % (k, E / N, (lambda p: p[0] / p[1])(parts(-c))))
        for K in [2, 4, 6]:
            b, v, _ = run(k, K, 12, 100 * k + K)
            print("  K=%d min ratio %.5f  smallest" % (K, b), ["%.4f" % t for t in v], flush=True)
