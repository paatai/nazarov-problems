# Curated by Paata Ivanisvili
"""Numerical check (evidence only) of the two inequalities of Lemma 18 in constructor_A3.md
for finite centred circular complex Gaussian vectors V.

(a) covariance of log|V_i|, log|V_j| under the law with density ~ prod |V_k|^(-w_k) is >= 0;
(b) E prod|V_i|^(b_i) prod|V_j|^(-w_j) <= E prod|V_i|^(b_i) * E prod|V_j|^(-w_j).

For N = 2 the values are compared with the closed formula with 2F1.
"""
import math
import numpy as np
from mpmath import hyp2f1, gamma

rng = np.random.default_rng(78)


def sample(cov, m):
    n = cov.shape[0]
    chol = np.linalg.cholesky(cov + 1e-12 * np.eye(n))
    z = (rng.standard_normal((m, n)) + 1j * rng.standard_normal((m, n))) / math.sqrt(2)
    return z @ chol.T


def random_cov(n, rank):
    a = rng.standard_normal((n, rank)) + 1j * rng.standard_normal((n, rank))
    a /= np.linalg.norm(a, axis=1, keepdims=True)
    return a @ a.conj().T


def gef_cov(z):
    z = np.asarray(z)
    return np.exp(np.outer(z, z.conj()) - 0.5 * np.abs(z[:, None]) ** 2 - 0.5 * np.abs(z[None, :]) ** 2)


def main():
    m = 2_000_000
    print("N=2: Monte Carlo / closed formula")
    for a, b, rho in [(-0.8, -0.7, 0.8), (1.5, -0.8, 0.8), (3.0, -0.6, 0.9)]:
        v = np.abs(sample(np.array([[1, rho], [rho, 1]], dtype=complex), m))
        mc = np.mean(v[:, 0] ** a * v[:, 1] ** b)
        ex = gamma(1 + a / 2) * gamma(1 + b / 2) * hyp2f1(-a / 2, -b / 2, 1, rho ** 2)
        print(f"  a={a:5.2f} b={b:5.2f} rho={rho:4.2f}  mc={mc:.4f}  exact={float(ex):.4f}")

    worst_a, worst_b = 1e9, -1e9
    for trial in range(40):
        n = int(rng.integers(3, 6))
        if trial % 2:
            cov = random_cov(n, int(rng.integers(2, n + 1)))
        else:
            cov = gef_cov(rng.uniform(-1, 1, n) + 1j * rng.uniform(-1, 1, n))
        logv = np.log(np.abs(sample(cov, 400_000)))
        w = rng.uniform(0, 0.9 / max(1, n - 2), n)
        dens = np.exp(-(logv @ w))
        dens /= dens.mean()
        mean = (dens[:, None] * logv).mean(axis=0)
        c = (dens[:, None] * (logv - mean)).T @ (logv - mean) / len(logv)
        off = c[~np.eye(n, dtype=bool)].min()
        worst_a = min(worst_a, off)
        k = int(rng.integers(1, n))
        bb = np.zeros(n)
        bb[:k] = rng.uniform(0, 2, k)
        ww = np.zeros(n)
        ww[k:] = rng.uniform(0, 0.9 / max(1, n - k), n - k)
        e1, e2 = np.exp(logv @ bb), np.exp(-(logv @ ww))
        ratio = (e1 * e2).mean() / (e1.mean() * e2.mean())
        worst_b = max(worst_b, ratio)
    print(f"(a) smallest off-diagonal covariance over 40 random systems: {worst_a:.4f} (predicted >= 0)")
    print(f"(b) largest ratio E[XY]/(E[X]E[Y]) over 40 random systems: {worst_b:.4f} (predicted <= 1)")


if __name__ == "__main__":
    main()
