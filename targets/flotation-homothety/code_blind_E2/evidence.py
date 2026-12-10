"""Numerical evidence for R3 (not part of the proof).

Part 1: the L1(R) norm of the kernel g = inverse FT of psi_2 (the symbol used in the proof), versus Carlson's bound
        (||psi||_2 ||psi'||_2)^(1/2).  g = (s/(2c^2)) 1_{|t|<1} + inverse FT of r, r = psi_2 - (s/c^2) sinc (r = O(x^-2)).
Part 2: a linear-programming lower bound for the best constant C*(kappa, lambda): maximise (T F)(0) = sum_k b_k/m_k over
        F = sum b_k cos(k theta) (k in the admissible set, k <= Kmax) with |F| <= 1 on a grid, then re-evaluate sup|F| on a
        finer grid.  ||G||/||L G|| with G = T F is a valid ratio for the trigonometric polynomial G.
Run: nice -n 10 python3 evidence.py
"""
import numpy as np
from scipy.optimize import linprog

kappa = 0.091
mu = 1.05


def sinc(x):
    return np.sinc(x / np.pi)


def psi2_on_R(x, beta0):
    c, s = np.cos(beta0), beta0 / np.sin(beta0)
    ax = np.abs(x)
    p_k = 1.0 / (c - s * sinc(kappa)) - 1.0 / c
    out = np.where(ax >= kappa, 1.0 / (c - s * sinc(np.maximum(ax, kappa))) - 1.0 / c,
                   p_k * np.cosh(mu * np.minimum(ax, kappa) / kappa) / np.cosh(mu))
    return out, c, s


def part1(beta0, logN=24, ppk=400):
    dx = kappa / ppk
    N = 2 ** logN
    x = dx * np.arange(N)
    psi, c, s = psi2_on_R(x, beta0)
    r = psi - (s / c ** 2) * sinc(x)
    w = np.ones(N)
    w[0] = 0.5
    # rhat(t_m) = (1/pi) int_0^X r(x) cos(x t_m) dx, t_m = 2 pi m / (N dx)   (trapezoid)
    R = np.fft.rfft(r * w).real * dx / np.pi
    t = 2 * np.pi * np.arange(R.size) / (N * dx)
    g = R + np.where(t < 1, s / (2 * c ** 2), 0.0)
    dt = t[1] - t[0]
    L1 = 2 * np.sum(np.abs(g)) * dt
    # Carlson bound for the same psi_2: closed form on [-kappa, kappa], adaptive quadrature on [kappa, 4000]
    from scipy.integrate import quad
    p_k = 1.0 / (c - s * sinc(kappa)) - 1.0 / c
    ch2 = np.cosh(mu) ** 2
    a = (1 + np.sinh(2 * mu) / (2 * mu)) / ch2
    b = mu ** 2 * (np.sinh(2 * mu) / (2 * mu) - 1) / ch2
    f = lambda x: (1.0 / (c - s * np.sin(x) / x) - 1.0 / c) ** 2
    df = lambda x: (s * (x * np.cos(x) - np.sin(x)) / x ** 2 / (c - s * np.sin(x) / x) ** 2) ** 2
    pts = np.concatenate([kappa * np.geomspace(1, 10 / kappa, 60), np.arange(10, 4000, 5.0)])
    I = p_k ** 2 * kappa * a + 2 * sum(quad(f, lo, hi, limit=200)[0] for lo, hi in zip(pts[:-1], pts[1:]))
    J = p_k ** 2 * b / kappa + 2 * sum(quad(df, lo, hi, limit=200)[0] for lo, hi in zip(pts[:-1], pts[1:]))
    return L1, (I * J) ** 0.25, psi[0], np.max(np.abs(psi)), t[-1]


def mk(k, beta0):
    c, s = np.cos(beta0), beta0 / np.sin(beta0)
    return c + (-1.0) ** (k // 2) * s * sinc(k * beta0)


def part2(n, Kmax_factor=10, classes=(2,), M=3000, refine=20):
    lam = kappa / (4 * n + 0.5)
    beta0 = np.arcsin(lam)
    N0 = int(np.ceil(kappa / lam))
    ks = np.array([k for k in range(N0 + 1, Kmax_factor * N0 + 1) if k % 2 == 0 and (k % 4) in classes])
    m = mk(ks, beta0)
    th = np.linspace(0, np.pi / 2, M)
    A = np.cos(np.outer(th, ks))
    res = linprog(-1.0 / m, A_ub=np.vstack([A, -A]), b_ub=np.ones(2 * M), bounds=[(None, None)] * ks.size,
                  method="highs")
    b = res.x
    thf = np.linspace(0, np.pi / 2, M * refine)
    F = np.cos(np.outer(thf, ks)) @ b
    G = np.cos(np.outer(thf, ks)) @ (b / m)
    ratio = np.max(np.abs(G)) / np.max(np.abs(F))
    return dict(lam=lam, N0=N0, kstar=ks[0], single=1 / m[0], lp=-res.fun, ratio=ratio, nvar=ks.size)


if __name__ == "__main__":
    for beta0 in [kappa / 16, 1e-6]:
        L1, carl, p0, pmax, tmax = part1(beta0)
        print("Part 1, beta0=%.3e: ||g||_L1(R) ~ %.2f (t up to %.0f), Carlson bound %.2f, psi2(0)=%.2f, sup|psi2|=%.2f"
              % (beta0, L1, tmax, carl, p0, pmax))
    for n, classes, M in [(10, (2,), 3000), (10, (0, 2), 3000), (25, (2,), 3000), (25, (0, 2), 3000), (50, (2,), 6000),
                          (100, (2,), 12000)]:
        if True:
            r = part2(n, classes=classes, M=M)
            print("Part 2, lambda=%.3e N0=%d k*=%d classes=%s nvar=%d: 1/m_k* = %.2f, LP value %.2f, verified ratio %.2f"
                  % (r["lam"], r["N0"], r["kstar"], classes, r["nvar"], r["single"], r["lp"], r["ratio"]))
