"""Numerical attempt to continue a non-elliptic Radon body to a solution of K^D = lam K (origin-symmetric, D near 1/2).

Equation (Lemma 1): Phi_lam(K)(t) = (|K|/2 - A_K(t, lam h(t))) / (2 lam) is constant in t.
Unknowns: cosine coefficients a_k (k even) of h, with a_0 = 1 (scaling) and a_2 = 0 (removes the ellipse
direction diag(s,1/s)) frozen.  Levenberg-Marquardt from the Radon body radon_eps0.01.txt.
Prints the residual and the 'Radon parameter' a_6 along the iteration.
"""
import sys
import numpy as np
from fastbody import FB

KMAX = 96
KS = np.arange(0, KMAX + 1, 2)
M = 240
T = np.pi * (np.arange(M) + 0.5) / M


def prim_coeffs(K):
    # Fourier coefficients of p = h (h + h'') via sampling (exact for trig polynomials with enough points)
    n = 4 * (KMAX + 2)
    s = 2 * np.pi * np.arange(n) / n
    p = K.h(s) * K.r(s)
    c = np.fft.rfft(p) / n
    return c  # p = c0 + 2 Re sum_{j>=1} c_j e^{ijs}


def prim(c, s):
    j = np.arange(1, len(c))
    E = np.exp(1j * np.outer(s, j))
    return c[0].real * s + 2 * np.real(((E - 1) / (1j * j)) @ c[1:])


def cap_area(K, c, theta, t):
    # endpoints phi_-<theta<phi_+ with <x(phi), e(theta)> = t ; Newton from the disc guess
    out = []
    for sgn in (+1, -1):
        g0 = np.arccos(np.clip(t / K.h(theta), -1, 1))
        p = theta + sgn * g0
        for _ in range(50):
            h, h1, h2 = K.h(p), K.h(p, 1), K.h(p, 2)
            g = h * np.cos(p - theta) - h1 * np.sin(p - theta) - t
            dg = -(h + h2) * np.sin(p - theta)
            st = g / dg
            p = p - st
            if np.max(np.abs(st)) < 1e-15:
                break
        out.append(p)
    pp, pm = out
    xp, xm = K.x(pp), K.x(pm)
    return 0.5 * (prim(c, pp) - prim(c, pm)) + 0.5 * (xp[:, 0] * xm[:, 1] - xp[:, 1] * xm[:, 0])


def Phi(coef, lam):
    a = np.zeros(KMAX + 1); a[KS] = coef
    K = FB(a)
    c = prim_coeffs(K)
    area = np.pi * 2 * c[0].real / 2  # |K| = 1/2 int_0^{2pi} p
    A = cap_area(K, c, T, lam * K.h(T))
    return (0.5 * area - A) / (2 * lam)


def resid(coef, lam):
    P = Phi(coef, lam)
    return P / np.mean(P) - 1.0


def lm(coef, lam, fixed=(0, 1), iters=40, log=None):
    coef = np.array(coef, float)
    free = [i for i in range(len(KS)) if i not in fixed]
    mu = 1e-6
    r = resid(coef, lam)
    for it in range(iters):
        J = np.zeros((M, len(free)))
        for j, i in enumerate(free):
            e = np.zeros_like(coef); e[i] = 1e-7
            J[:, j] = (resid(coef + e, lam) - resid(coef - e, lam)) / 2e-7
        while True:
            A = J.T @ J + mu * np.diag(np.diag(J.T @ J) + 1e-30)
            step = np.linalg.solve(A, -J.T @ r)
            trial = coef.copy(); trial[free] += step
            rt = resid(trial, lam)
            if np.linalg.norm(rt) < np.linalg.norm(r):
                coef, r = trial, rt
                mu = max(mu / 3, 1e-12)
                break
            mu *= 10
            if mu > 1e8:
                break
        msg = (f"lam={lam} it={it} |res|_inf={np.max(np.abs(r)):.3e} a6={coef[3]:+.6f} a10={coef[5]:+.6f} "
               f"a4={coef[2]:+.3e} a12={coef[6]:+.3e} mu={mu:.1e}")
        print(msg, flush=True)
        if log:
            log.write(msg + "\n"); log.flush()
        if np.max(np.abs(r)) < 1e-12 or mu > 1e8:
            break
    return coef, r


if __name__ == "__main__":
    lam = float(sys.argv[1]) if len(sys.argv) > 1 else 0.05
    c0 = np.loadtxt("radon_eps0.01.txt")
    with open(f"full_solve_lam{lam}.log", "w") as log:
        r0 = resid(c0, lam)
        log.write(f"start: Radon body eps=0.01, |res|_inf={np.max(np.abs(r0)):.3e}, |res|/lam^2={np.max(np.abs(r0))/lam**2:.4f}\n")
        coef, r = lm(c0, lam, log=log)
        np.savetxt(f"full_solve_lam{lam}_coef.txt", coef)
