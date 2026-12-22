# Curated by Paata Ivanisvili
"""Hostile audit A: second numerical attack in R^4 (floating point, evidence only): bodies with the symmetry O(2) x O(2), K = {(p,q) in R^2 x R^2 : (|p|,|q|) in a convex polygon}.
rho = rho(theta), density 2 sin cos on [0, pi/2].  Section by u = (cos psi e, sin psi f): mean of rho^3 over S^2 with |p|^2 = x1^2 + x3^2 sin^2 psi.  Tests: Lemma 2, Lemma 3, (6.2) with the bounds of Lemmas 4, 5, Theorem B."""
import numpy as np
from math import pi, sqrt
from scipy.optimize import minimize
from attack import hullq, cp, kap, gl
rng = np.random.default_rng(8)
def edges(P):
    P = P[np.argsort(np.arctan2(P[:, 1], P[:, 0]))]; return np.array([[P[0, 0], 0.]] + list(P) + [[0., P[-1, 1]]])
def rho(E, c, s):
    r = np.full(c.shape, np.inf)
    for i in range(len(E) - 1):
        d = E[i + 1] - E[i]
        if np.hypot(*d) < 1e-13: continue
        nn = np.array([d[1], -d[0]]) / np.hypot(*d); r = np.minimum(r, (nn @ E[i]) / np.maximum(c * nn[0] + s * nn[1], 1e-300))
    return r
def grid(E, m=60):
    th = np.arctan2(E[:, 1], E[:, 0]); x, w = gl(m); T, W, H = [], [], []
    for i in range(len(E) - 1):
        if th[i + 1] - th[i] < 1e-13: continue
        T.append((th[i] + th[i + 1]) / 2 + (th[i + 1] - th[i]) / 2 * x); W.append(w * (th[i + 1] - th[i]) / 2); d = E[i + 1] - E[i]; H.append(np.full(m, np.array([d[1], -d[0]]) @ E[i] / np.hypot(*d)))
    T, W, H = map(np.concatenate, (T, W, H)); return T, W * 2 * np.sin(T) * np.cos(T), rho(E, np.cos(T), np.sin(T)), H
def iso(P):
    P = hullq(P)
    for _ in range(12):
        T, W, r, h = grid(edges(P)); P = P * np.array([(np.sum(W * r ** 6 * np.sin(T) ** 2) / np.sum(W * r ** 6 * np.cos(T) ** 2)) ** .5, 1])
    T, W, r, h = grid(edges(P)); P = P * np.sum(W * r ** 3) ** (-1 / 3); return edges(P)
x3, w3 = gl(80); x3 = (x3 + 1) / 2; w3 = w3 / 2; ph = (np.arange(64) + .5) * pi / 128
def section(E, psi):
    s1 = np.sqrt(1 - x3 ** 2)[:, None]; p2 = (s1 * np.cos(ph)) ** 2 + (x3[:, None] * np.sin(psi)) ** 2; return np.sum(w3 * np.mean(rho(E, np.sqrt(p2), np.sqrt(np.maximum(1 - p2, 0))) ** 3, axis=1))
def both(P, full=False):
    E = iso(P); T, W, r, h = grid(E); M = lambda f: np.sum(W * f); x, w = gl(40); ps = (x + 1) * pi / 4; wp = w * pi / 4 * 2 * np.sin(ps) * np.cos(ps); a = np.array([section(E, s) for s in ps]); A = lambda f: np.sum(wp * f)
    V = M(r ** 4 / h); J = np.log(A(a ** 5)) - 1.25 * np.log(A(a ** 4)); L = np.log(V) - .75 * np.log(M(r ** 4))
    if not full: return L, J
    lam = M(r ** 6) / M(r ** 4); r0 = sqrt(lam / 2); res = {'E a - 1': -abs(A(a) - 1), 'h - r': h.min() - r0, 'R - rho': sqrt(2.5 * lam) - max(E.max(), r.max()), '(e)': 1.4901883 * M(r ** 4) / sqrt(lam) - a.max()}
    for p in (1, 4, 12, 40): res['(d)%d' % p] = (cp(4, p) * lam ** (p / 2) * M(r ** 4) - M(r ** (4 + p))) * (1 if p > 2 else -1)
    om = lambda x: sqrt(r0) * (np.sqrt(x * (x + r0)) - r0 * np.arcsinh(np.sqrt(x / r0))); o = om(r) - om(1.0); D = V - 1
    res['Lemma 3'] = D - M(r0 * r / (r0 + r) * r ** 2 * ((r / h) ** 2 - 1)); res['Lemma 4'] = D - 24 * (M(o ** 2) - M(o) ** 2) + 16 * M((o - .027 * (r ** 6 - 1)) ** 2)
    y = r ** 3 - 1; EU = M(y ** 2 / 25 + 16 / 225 * (y - .2 * (r ** 6 - 1)) ** 2); res['Lemma 5'] = min(EU - A((a - 1) ** 2), sum(j * a.max() ** (j - 1) for j in range(1, 5)) / 4 * A((a - 1) ** 2) - J); res['Theorem B'] = L - J
    return L, J, lam, res
worst = {}; q = 1e9; lr = [9, 0]
for it in range(150):
    P = [rng.random((rng.integers(1, 6), 2)) ** rng.uniform(.2, 3), np.array([[1, rng.random()], [rng.random(), 1]]), np.array([[1, 1e-3], [1e-3, 1.], [.5 + .2 * rng.random(), .5]])][rng.integers(3)]
    L, J, lam, res = both(P, True); q = min(q, L / J) if J > 1e-9 else q; lr = [min(lr[0], lam), max(lr[1], lam)]
    for k, v in res.items(): worst[k] = min(worst.get(k, 9), v)
print('O(2)xO(2), n = 4, 150 bodies, lambda in [%.4f,%.4f], min L/J %.3f' % (lr[0], lr[1], q)); print('  smallest slack:', ', '.join('%s: %.1e' % kv for kv in worst.items()))
best = 1e9
for s in range(8):
    m = rng.integers(1, 5)
    def f(x):
        try: L, J = both(np.exp(x.reshape(-1, 2))); return L / J if J > 1e-6 else 60.
        except Exception: return 60.
    o = minimize(f, rng.normal(size=2 * m) * .5, method='Nelder-Mead', options=dict(maxfev=250)); best = min(best, o.fun); print('  minimisation %d (%d points): L/J = %.4f' % (s, m, o.fun), flush=True)
print('  smallest quotient: %.4f' % best)
