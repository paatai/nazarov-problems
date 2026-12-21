# Curated by Paata Ivanisvili
"""Numerical checks (evidence only) for Theorem 4 (circle, all m_k = 1).

H(alpha) = - int |P|^2 log(1-|f|^2) dm for finitely supported Verblunsky coefficients, P(z) = prod (z - e^{i th_k}).
(1) quartic density of H on alpha_n = eps sum_k zeta_k e^{-i th_k n} (periodic): compare with sum_k D_k |zeta_k|^4;
(2) minimum of H/(Q + l4^4) over random and optimized small finitely supported alpha, N = 3 points (check_coercivity.py).
The density is computed from the exact trace-type formula: H = int |P|^2 2 log|g| dm with g from the transfer matrices.
"""
import numpy as np


def H_circle(alpha, ths, M=None):
    """finitely supported alpha (array), returns H by quadrature on a fine grid (trapezoid; integrand smooth)."""
    n = len(alpha)
    M = M or max(4096, 16 * n)
    th = 2 * np.pi * np.arange(M) / M
    z = np.exp(1j * th)
    phi = np.zeros(M, complex); g = np.ones(M, complex)
    for k in range(n - 1, -1, -1):
        a = alpha[k]; r = 1 / np.sqrt(1 - abs(a) ** 2)
        zk = np.exp(1j * th * k)
        phi, g = r * (phi + a * zk * g), r * (g + np.conj(a) * np.conj(zk) * phi)
    P2 = np.ones(M)
    for t in ths:
        P2 = P2 * np.abs(z - np.exp(1j * t)) ** 2
    return np.mean(P2 * 2 * np.log(np.abs(g)))


def Q_circle(alpha, ths):
    """|| prod_k (S - e^{-i th_k}) alpha ||_2^2, (S alpha)_n = alpha_{n+1}."""
    c = np.array([1.0 + 0j])
    for t in ths:
        c = np.convolve(c, [1.0, -np.exp(-1j * t)])
    return np.sum(np.abs(np.convolve(alpha, c)) ** 2)


if __name__ == "__main__":
    rng = np.random.default_rng(5)
    ths = [0.4, 1.7, 3.9]
    a = 0.2 * (rng.standard_normal(30) + 1j * rng.standard_normal(30)) / 2
    for e in (1e-1, 1e-2):
        print("quadratic part:", H_circle(e * a, ths) / e ** 2, Q_circle(a, ths))
    D = [np.prod([abs(np.exp(1j * s) - np.exp(1j * t)) ** 2 for t in ths if t != s]) for s in ths]
    print("D_k", D)
    # (1) long constant amplitude windows with smooth ends
    for zeta in ([1, 0, 0], [0.7, 0.5j, 0.4], [0.5, 0.6, -0.7]):
        zeta = np.array(zeta, complex)
        for eps in (0.05, 0.025):
            R = 12
            n = np.arange(-int(1 / eps), int((R + 1) / eps) + 1)
            t = eps * n
            def ramp(s):
                s = np.clip(s, 0, 1); return s ** 3 * (10 - 15 * s + 6 * s ** 2)
            chi = ramp(t + 1) * ramp(R + 1 - t)
            al = eps * chi * sum(zeta[k] * np.exp(-1j * ths[k] * n) for k in range(3))
            H = H_circle(al, ths) / eps ** 3
            dchi = np.gradient(chi, t)
            low = sum(D[k] * abs(zeta[k]) ** 2 for k in range(3)) * np.trapezoid(dchi ** 2, t) + sum(D[k] * abs(zeta[k]) ** 4 for k in range(3)) * np.trapezoid(chi ** 4, t)
            print("zeta", zeta, "eps", eps, "H/eps^3", round(H, 4), " sum D|zeta|^2 int chi'^2 + sum D|zeta|^4 int chi^4 =", round(low, 4))
