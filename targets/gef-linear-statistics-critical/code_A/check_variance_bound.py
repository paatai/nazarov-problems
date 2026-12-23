# Curated by Paata Ivanisvili
"""Numerical check (evidence only) of the variance bounds used in constructor_A4.md.

Finite-dimensional model: F(z) = sum_{k<n} zeta_k z^k / sqrt(k!), weight
exp(-|zeta|^2 - beta * int_D psi_eps(F^) dA), D = D(0, rho).
For f = int w psi_eps(F^) dA with a radial neutral weight w we compare
    Var f   <=   E < (d dbar V)^{-1} dbar f, dbar f >   <=   (1/(2 beta)) E int |psi|^2 dm_eps ,
and for f = log(1+N), N = int_{D(0,R1)} |F^|^2 dA / pi:   Var f <= E |dbar f|^2 <= 1.
Expectations are computed by importance sampling from the standard Gaussian law.
"""
import math
import numpy as np

rng = np.random.default_rng(78)


def main():
    n, rho, beta, eps = 14, 3.0, 0.45, 0.25
    h = 0.15
    ax = np.arange(-rho, rho + h / 2, h)
    X, Y = np.meshgrid(ax, ax)
    z = (X + 1j * Y).ravel()
    z = z[np.abs(z) < rho]
    dA = h * h
    k = np.arange(n)
    logfac = np.array([math.lgamma(j + 1) for j in k])
    e = (z[:, None] ** k[None, :]) * np.exp(-0.5 * np.abs(z)[:, None] ** 2 - 0.5 * logfac[None, :])
    # covariant derivative of e_k: e^{-|z|^2/2} (k z^{k-1} - conj(z) z^k)/sqrt(k!)
    dz = np.zeros_like(e)
    dz[:, 1:] = e[:, :-1] * np.sqrt(k[1:])[None, :]
    dz = dz - np.conj(z)[:, None] * e

    def bump(r, a):
        y = (r / a) ** 2
        return np.where(y < 1, 4 / (math.pi * a * a) * (1 - y) ** 3, 0.0)

    def mass(r, a):
        y = np.minimum((r / a) ** 2, 1.0)
        return 1 - (1 - y) ** 4

    r = np.abs(z)
    a0, a1 = 1.0, 2.8
    w = bump(r, a0) - bump(r, a1)
    w -= w.mean()
    M = mass(r, a0) - mass(r, a1)
    psi2 = np.where(r > 1e-9, M ** 2 / (math.pi * np.maximum(r, 1e-9)) ** 2, 0.0)
    ind1 = r < 1.5

    m = 60000
    zeta = (rng.standard_normal((m, n)) + 1j * rng.standard_normal((m, n))) / math.sqrt(2)
    logq, f, quad, zb, g, dg2 = (np.zeros(m) for _ in range(6))
    for i in range(m):
        Fh = e @ zeta[i]
        DF = dz @ zeta[i]
        N = np.abs(Fh) ** 2
        ps = 0.5 * np.log(N + eps ** 2)
        logq[i] = -beta * ps.sum() * dA
        f[i] = (w * ps).sum() * dA
        rho_e = 0.5 * eps ** 2 / (N + eps ** 2) ** 2
        grad = 0.5 * (e * (w * np.conj(Fh) / (N + eps ** 2))[:, None]).sum(axis=0) * dA
        hess = np.eye(n) + beta * dA * (e.conj().T * rho_e[None, :]) @ e
        quad[i] = np.real(np.conj(grad) @ np.linalg.solve(hess.conj(), grad))
        zb[i] = (psi2 * 2 * rho_e * np.abs(DF) ** 2).sum() * dA / (2 * beta)
        NN = (N * ind1).sum() * dA / math.pi
        g[i] = math.log1p(NN)
        dgv = (e * (np.conj(Fh) * ind1)[:, None]).sum(axis=0) * dA / math.pi / (1 + NN)
        dg2[i] = np.sum(np.abs(dgv) ** 2)
    p = np.exp(logq - logq.max())
    p /= p.sum()
    print("effective sample size:", round(1 / np.sum(p ** 2)))

    def var(x):
        mu = np.sum(p * x)
        return np.sum(p * (x - mu) ** 2)

    print(f"f = int w psi_eps:  Var = {var(f):.4f}   E<Hess^-1 grad,grad> = {np.sum(p*quad):.4f}"
          f"   zero-count bound = {np.sum(p*zb):.4f}")
    print(f"f = log(1+N):       Var = {var(g):.4f}   E|dbar f|^2 = {np.sum(p*dg2):.4f}   (<= 1)")


if __name__ == "__main__":
    main()
