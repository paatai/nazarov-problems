# Curated by Paata Ivanisvili
# (Ze): for a measure mu that maximizes cost_mu(K) among all measures of mass M, is max_T |v| <= Lambda(M,|K|) = L_n(-2M)?  (At a maximizer |v| = max|v|
# on supp mu.) If (Ze) holds for K, then c = max_mu cost^2 satisfies c' = 2(max|v|^2 - c) <= 2(Lambda^2 - c), hence c <= D(M,n)^2 (Conjecture X for K).
# The maximizer is computed on a grid of m points by the exponentiated gradient of joint_search.py (K fixed), then polished: the support is reduced
# to the grid points with mass > 1e-4 M and their positions and masses are refined by Nelder-Mead in double precision.
# Prints cost/D, max|v|/Lambda, and the KKT residual (max|v| - min over the support of |v|)/max|v|. Usage: extremal_supnorm.py seconds seed Mmin Mmax nmax Qmax
import sys, time, math
import numpy as np
from math import gcd
from functools import reduce
from scipy.optimize import minimize
from joint_search import delta, cert
from random_test import logD
from ode_test import Ecoef
GRID = 720
def ascend(K, M, m, iters=250, start=None, rng=None):
    N = K[-1]; F = np.exp(-2j * np.pi * np.outer(np.arange(N + 1), np.arange(m)) / m); p = start if start is not None else rng.dirichlet(np.ones(m) * 0.3) * M
    best = None; eta = 1.0
    for it in range(iters):
        lc, v = cert(delta(F @ p, N), K)
        if lc is None: return None
        if best is None or lc > best[0] + 1e-12: best = (lc, p.copy(), v)
        elif lc < best[0] - 1e-7: eta *= 0.5; p = best[1].copy()
        g = np.abs(np.exp(2j * np.pi * np.outer(np.arange(m), np.arange(len(v))) / m) @ v) ** 2 / (np.abs(v) ** 2).sum()
        p = p * np.exp(eta * (g - (g * p).sum() / M) / max(1.0, g.max())); p *= M / p.sum()
    return best
def polish(K, M, p, m):
    N = K[-1]; idx = [i for i in range(m) if p[i] > 1e-4 * M]
    # merge neighbouring grid points into atoms
    groups = []; 
    for i in idx:
        if groups and (i - groups[-1][-1] <= 1): groups[-1].append(i)
        else: groups.append([i])
    if len(groups) > 1 and groups[0][0] == 0 and groups[-1][-1] == m - 1: groups[0] = groups[-1] + groups[0]; groups.pop()
    x = np.array([np.angle(np.sum(p[g] * np.exp(2j * np.pi * np.array(g) / m))) / (2 * np.pi) for g in groups]) % 1; w = np.array([p[g].sum() for g in groups])
    def f(t):
        ww = np.exp(t[len(x):]); ww = ww * M / ww.sum(); mh = (ww[None, :] * np.exp(-2j * np.pi * np.outer(np.arange(N + 1), t[:len(x)]))).sum(1); lc, _ = cert(delta(mh, N), K); return -lc if lc is not None else 1e3
    r = minimize(f, np.concatenate([x, np.log(w)]), method="Nelder-Mead", options=dict(maxiter=600, xatol=1e-7, fatol=1e-10)); x = r.x[:len(x)] % 1; w = np.exp(r.x[len(x):]); w *= M / w.sum()
    mh = (w[None, :] * np.exp(-2j * np.pi * np.outer(np.arange(N + 1), x))).sum(1); lc, v = cert(delta(mh, N), K)
    G = np.abs(np.fft.ifft(np.concatenate([v, np.zeros(GRID * 4 - len(v))])) * GRID * 4); on = np.array([abs(np.polyval(v[::-1], np.exp(2j * np.pi * t))) for t in x])
    return lc, x, w, G.max(), on
if __name__ == "__main__":
    T, seed, Mmin, Mmax, nmax, Qmax = float(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
    rng = np.random.default_rng(seed); t0 = time.time(); rows = []
    while time.time() - t0 < T:
        n = int(rng.integers(1, nmax + 1)); K = sorted(rng.choice(np.arange(1, Qmax + 1), n, replace=False).tolist()); M = float(np.exp(rng.uniform(math.log(Mmin), math.log(Mmax))))
        m = 120; b = None
        for s in range(2):
            r = ascend(K, M, m, start=None if s else np.full(m, M / m), rng=rng)
            if r is not None and (b is None or r[0] > b[0]): b = r
        if b is None: continue
        lc, x, w, sup, on = polish(K, M, b[1], m); L = float(Ecoef(M, n).sum()); lD = logD(M, n)
        print('.', end='', flush=True); rows.append((sup / L, lc - lD, (sup - on.min()) / sup, K, M, len(x), [(round(float(a), 4), round(float(b_), 4)) for a, b_ in zip(w, x)]))
    rows.sort(key=lambda r: -r[0])
    print("(Ze): %d heads (seed %d, %.0f s, %g <= M <= %g, n <= %d, positions <= %d). Largest max|v|/Lambda at computed maximizers (columns: ratio, log cost - log D, KKT gap, K, M, atoms):" % (len(rows), seed, time.time() - t0, Mmin, Mmax, nmax, Qmax))
    for r in rows[:12]: print("  %.6f  %+.6f  %.1e  K = %s  M = %.3f  %d atoms %s" % r)
    good = [r for r in rows if r[2] < 1e-3]; print("  heads with KKT gap < 1e-3: %d; among them the largest ratio %.6f and the largest log cost - log D %.6f" % (len(good), max(r[0] for r in good), max(r[1] for r in good)))
