"""Global numerical search (evidence only) over admissible polygons Q with N pieces, free shear and free
eps = 1/ell in [0, 2] (eps = 0 is the wide limit). Parametrization guarantees admissibility:
  normalized slopes  lam_i = k - sum_{j>=i} a_j^2  (nondecreasing),  u_i = k + sum_{j>=i} b_j^2 (nonincreasing),
  so lam_N <= k <= u_N (strip condition); W(-1) >= 0 is enforced by rescaling (a,b) if needed.
"""
import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(2026)
KAPPA = 0.09028658295807028


def value(p, N):
    z = p[:N - 1]
    xs = np.concatenate(([-1.0], np.sort(-1 + 1 / (1 + np.exp(-z))), [0.0]))
    a = p[N - 1:2 * N - 1] ** 2
    b = p[2 * N - 1:3 * N - 1] ** 2
    k = p[3 * N - 1]
    eps = min(abs(p[3 * N]), 2.0)
    lam = k - np.cumsum(a[::-1])[::-1]
    u = k + np.cumsum(b[::-1])[::-1]
    dx = np.diff(xs)
    w = u - lam
    tot = np.sum(w * dx)
    if tot > 1:
        w = w / tot
        lam = k - (k - lam) / tot
        u = k + (u - k) / tot
    W1 = 1 - np.sum(w * dx)
    # W at breakpoints
    Wb = np.concatenate(([W1], W1 + np.cumsum(w * dx)))
    A = np.sum((Wb[:-1] + Wb[1:]) / 2 * dx)
    Ma = np.sum(dx * (xs[:-1] * (2 * Wb[:-1] + Wb[1:]) + xs[1:] * (Wb[:-1] + 2 * Wb[1:])) / 6)
    h = ((np.sqrt(eps ** 2 + u ** 2) - u) + (np.sqrt(eps ** 2 + lam ** 2) + lam)) / 2
    H = np.sum(h * dx)
    X = np.sum(h * (xs[1:] ** 2 - xs[:-1] ** 2) / 2)
    return (-A / 2 + X) / (1 + H) - Ma / A


best = (-1, None)
for N in [1, 2, 3, 4, 6]:
    bN = -1
    for trial in range(150 if N <= 3 else 80):
        p0 = np.concatenate((rng.normal(0, 1.5, N - 1), rng.normal(0, 1, 2 * N), [rng.normal(0, 1)], [rng.uniform(0, 0.3)]))
        r = minimize(lambda p: -value(p, N), p0, method='Nelder-Mead',
                     options={'maxiter': 6000 * N, 'xatol': 1e-10, 'fatol': 1e-14})
        v = -r.fun
        if v > bN:
            bN = v
            pb = r.x
        if v > best[0]:
            best = (v, (N, r.x))
    print("N=%d pieces: best value %.12f (kappa - best = %.2e), eps at best = %.2e" % (N, bN, KAPPA - bN, abs(pb[3 * N])))
print("overall best %.12f, kappa = %.12f" % (best[0], KAPPA))
