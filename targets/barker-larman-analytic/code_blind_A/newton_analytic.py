"""Numerical evidence for Theorem E / Theorem A (not part of the proof).

Unknown: sigma = id + q, q a real trigonometric polynomial of degree J.  Equation: the pi-antiperiodic part of
    E[sigma](t) = e(sigma(t)-t) - e(t-sigma^{-1}(t)),   e(x) = tan(beta + x/N),
vanishes.  Gauss-Newton with minimal norm corrections, started from the formal solution
    q = eps sin t - (2 kappa/3) eps^2 sin^2 t + ...,  kappa = tan(beta)/N.
Printed: residual on a finer grid, decay of the Fourier coefficients of q (analyticity), and a direct check of the
chord lengths of K and of the rotated body from the radial function.
"""
import numpy as np
from scipy.optimize import brentq


def basis(t, J):
    k = np.arange(1, J + 1)
    return np.concatenate([np.ones((len(t), 1)), np.cos(np.outer(t, k)), np.sin(np.outer(t, k))], axis=1)


def dbasis(t, J):
    k = np.arange(1, J + 1)
    return np.concatenate([np.zeros((len(t), 1)), -k * np.sin(np.outer(t, k)), k * np.cos(np.outer(t, k))], axis=1)


def solve(N, p, eps, J=60, n=512, rcs=(1e-8, 1e-8, 1e-9, 1e-10, 1e-11, 1e-12, 1e-12)):
    beta = np.pi * p / N
    e = lambda x: np.tan(beta + x / N)
    de = lambda x: 1 / np.cos(beta + x / N) ** 2 / N
    kap = np.tan(beta) / N
    c = np.zeros(2 * J + 1)                       # q = V + V V'/2, V = eps sin t - (2 kappa/3) eps^2 sin^2 t
    c[J + 1] = eps
    c[0] = -(2 * kap / 3) * eps ** 2 / 2
    c[2] = +(2 * kap / 3) * eps ** 2 / 2
    c[J + 2] = eps ** 2 / 4

    def inverse(t, c):
        h = t.copy()
        for _ in range(50):
            h = h - (h + basis(h, J) @ c - t) / (1 + dbasis(h, J) @ c)
        return h

    def residual(t, c, jac):
        h = inverse(t, c)
        q, qm = basis(t, J) @ c, t - h
        val = e(q) - e(qm)
        if not jac:
            return val, None
        Jm = de(q)[:, None] * basis(t, J) - (de(qm) / (1 + dbasis(h, J) @ c))[:, None] * basis(h, J)
        return val, Jm

    t = 2 * np.pi * np.arange(n) / n
    half = n // 2
    best = (np.inf, c)
    for it, rc in enumerate(rcs):
        v, Jm = residual(t, c, True)
        g = (v[:half] - v[half:]) / 2
        if np.max(np.abs(g)) < best[0]:
            best = (np.max(np.abs(g)), c)
        G = (Jm[:half] - Jm[half:]) / 2
        # weights penalise high frequencies, so that the minimal correction is smooth
        k = np.r_[1, np.arange(1, J + 1), np.arange(1, J + 1)].astype(float)
        wgt = np.exp(-0.25 * k)
        dc = wgt * np.linalg.lstsq(G * wgt, -g, rcond=rc)[0]
        c = c + dc
        print(f"   step {it}: residual {np.max(np.abs(g)):.2e}")
    c = best[1]
    tt = 2 * np.pi * (np.arange(4 * n) + 0.37) / (4 * n)
    v, _ = residual(tt, c, False)
    print(f"  N={N} p={p} eps={eps}: antiperiodic part on a finer grid {np.max(np.abs(v[:2*n]-v[2*n:]))/2:.2e}, "
          f"periodic part {np.max(np.abs(v)):.2e}")
    amp = np.hypot(c[1:J + 1], c[J + 1:])
    print("  |q_k|, k=1,2,3,5,9,17,33:", " ".join(f"{amp[k - 1]:.1e}" for k in (1, 2, 3, 5, 9, 17, 33)))
    return beta, c


def bodies(N, beta, c):
    J = (len(c) - 1) // 2
    q = lambda t: (basis(np.array([t]), J) @ c)[0]
    P = 2 * np.pi / N
    phi = lambda th: beta + th + q(N * th / 2) / N

    def rho(a):
        th = brentq(lambda s: phi(s) - a, a - beta - 1, a - beta + 1, xtol=1e-15, rtol=1e-15)
        return 1 / np.cos(beta + q(N * th / 2) / N)

    def chord(th):
        F = lambda s: np.sqrt(1 + s * s) - rho(th + np.arctan(s))
        T = np.tan(beta)
        return brentq(F, 0.5 * T, 2 * T, xtol=1e-15) - brentq(F, -2 * T, -0.5 * T, xtol=1e-15)

    ths = np.linspace(0, 2 * np.pi, 11)
    d = max(abs(chord(th + P) - chord(th)) for th in ths)
    r = max(abs(rho(a) - rho(a - P)) for a in np.linspace(0, 2 * np.pi, 41))
    var = [chord(th) for th in ths]
    a = np.linspace(0, 2 * np.pi, 400, endpoint=False)
    th = np.array([brentq(lambda s: phi(s) - x, x - beta - 1, x - beta + 1, xtol=1e-14) for x in a])
    r0 = 1 / np.cos(beta + basis(N * th / 2, J) @ c / N)
    f = np.fft.fft(r0)
    m = np.fft.fftfreq(400, 1 / 400)
    r1, r2 = np.real(np.fft.ifft(1j * m * f)), np.real(np.fft.ifft(-m ** 2 * f))
    curv = np.min((r0 ** 2 + 2 * r1 ** 2 - r0 * r2) / (r0 ** 2 + r1 ** 2) ** 1.5)
    print(f"  bodies: max |l_K(th+P)-l_K(th)| = {d:.1e}, max |rho_K - rho_RotK| = {r:.3f}, "
          f"l_K in [{min(var):.4f},{max(var):.4f}], min curvature {curv:.2f}")


if __name__ == "__main__":
    for N, p, eps in ((4, 1, 0.3), (4, 1, 0.6), (6, 1, 0.5), (8, 3, 0.15)):
        beta, c = solve(N, p, eps)
        bodies(N, beta, c)
