# Curated by Paata Ivanisvili
"""Search for solutions of the normalized equation f = a^{n+1}, x(pi/2) = 1 among bodies of revolution (evidence only).

h(phi) = sum_{j<=J} c_j cos(2 j phi).  Unknowns c_0..c_J.  Residual at collocation points: f^{1/(n+1)} - a, together with h(pi/2) - 1.
Damped Gauss-Newton from random convex starting bodies that are far from the ball.  Theorem 1 says that for even n the only solution is
h = 1.  Odd n (not covered by Theorem 1) is included as numerical information.
Usage: python3 search_solutions.py
"""
import numpy as np
from scipy.special import roots_jacobi

rng = np.random.default_rng(12)
J = 12
NP = 30
phi = (np.arange(NP) + 0.5) / NP * np.pi / 2
m = 2 * np.arange(J + 1)
tab = np.linspace(0, np.pi / 2, 1601)
Ct, St = np.cos(np.outer(tab, m)), np.sin(np.outer(tab, m))
Cp, Sp = np.cos(np.outer(phi, m)), np.sin(np.outer(phi, m))


def residual(c, n, s, ws):
    H, H1, H2 = Ct @ c, -St @ (m * c), -Ct @ (m * m * c)
    if H.min() <= 0.05 or (H + H2).min() <= 1e-3:
        return None
    beta = tab + np.arctan(H1 / H)
    rad = np.hypot(H, H1)
    h, h1, h2 = Cp @ c, -Sp @ (m * c), -Cp @ (m * m * c)
    t = np.sin(phi)[:, None] * s[None, :]
    # cubic Hermite interpolation of rho(beta), rho' = rho h'/h
    b = np.arccos(t)
    i = np.clip(np.searchsorted(beta, b) - 1, 0, len(tab) - 2)
    d = beta[i + 1] - beta[i]
    z = (b - beta[i]) / d
    dr = rad * H1 / H
    r = (rad[i] * (1 + 2 * z) * (1 - z) ** 2 + dr[i] * d * z * (1 - z) ** 2 + rad[i + 1] * z * z * (3 - 2 * z) + dr[i + 1] * d * z * z * (z - 1))
    a = (r ** (n - 1)) @ ws
    p2 = h + h1 / np.tan(phi)
    if p2.min() <= 0:
        return None
    f = (h + h2) * p2 ** (n - 2)
    return np.concatenate([f ** (1 / (n + 1)) - a, [10 * ((-1.0) ** np.arange(J + 1) @ c - 1)]])


def start():
    while True:
        k = rng.integers(2, 7)
        c = np.zeros(J + 1)
        c[0] = 1
        c[1:k + 1] = rng.normal(size=k) * 0.5 / (1 + np.arange(1, k + 1) ** 2)
        H, H2 = Ct @ c, -Ct @ (m * m * c)
        if H.min() > 0.2 and (H + H2).min() > 0.02:
            return c / ((-1.0) ** np.arange(J + 1) @ c)


for n in (3, 4, 5, 6, 7, 8):
    x, w = roots_jacobi(40, (n - 4) / 2, (n - 4) / 2)      # weight (1-s^2)^{(n-4)/2} on (-1,1)
    s, ws = np.abs(x), w / w.sum()
    ok = residual(np.eye(J + 1)[0], n, s, ws)
    conv, fail, dist, begin = 0, 0, [], []
    for trial in range(60):
        c = start()
        c0 = c.copy()
        F = residual(c, n, s, ws)
        if F is None:
            continue
        lam = 1e-3
        for it in range(200):
            Jm = np.zeros((len(F), J + 1))
            bad = False
            for j in range(J + 1):
                e = np.zeros(J + 1)
                e[j] = 1e-6
                Fp, Fm = residual(c + e, n, s, ws), residual(c - e, n, s, ws)
                if Fp is None or Fm is None:
                    bad = True
                    break
                Jm[:, j] = (Fp - Fm) / 2e-6
            if bad:
                break
            step = np.linalg.solve(Jm.T @ Jm + lam * np.eye(J + 1), -Jm.T @ F)
            Fn = residual(c + step, n, s, ws)
            if Fn is not None and np.linalg.norm(Fn) < np.linalg.norm(F):
                c, F, lam = c + step, Fn, max(lam / 5, 1e-14)
            else:
                lam *= 6
            if np.linalg.norm(F) < 1e-10 or lam > 1e8:
                break
        if np.linalg.norm(F) < 1e-8:
            conv += 1
            dist.append(np.abs(Ct @ c - 1).max())
            begin.append(np.abs(Ct @ c0 - 1).max())
        else:
            fail += 1
    print("n=%d: residual at the ball %.1e; converged runs %d, not converged %d; start max|h-1| up to %.2f; limits: max|h-1| <= %.1e"
          % (n, np.abs(ok).max(), conv, fail, max(begin or [0]), max(dist or [0])), flush=True)
