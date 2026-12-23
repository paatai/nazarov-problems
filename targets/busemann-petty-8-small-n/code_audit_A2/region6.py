# Curated by Paata Ivanisvili
"""Hostile audit A2: the estimates (a)-(e) of Section 6 for concrete convex bodies of R^5 with the symmetry O(4), isotropic, E rho^4 = 1, for several split levels x0 (floating point, evidence only).
B_Q, B_y, B_sigma, b are the exact values for the body, so each inequality is tested in its sharpest form."""
import sys, numpy as np
sys.path.insert(0, '../code_audit_A')
from attack import Body, gl, hullq
from math import pi, sqrt
from scipy.optimize import brentq
rng = np.random.default_rng(66); low = {}
def ok(k, v): low[k] = min(low.get(k, 9e9), v)
def run(K):
    T, W, r, h = K.grid(); E = lambda f: np.sum(W * f); lam = E(r ** 7) / E(r ** 5); r0 = sqrt(3 * lam / 7); om = lambda x: (lambda w: w(x) - w(1.0))(lambda x: sqrt(r0) * (2 / 3 * (x + r0) ** 1.5 - 2 * r0 * np.sqrt(x + r0))); P2 = (5 * np.cos(T) ** 2 - 1) / 4 * sqrt(14)
    grad = r * np.sqrt(np.maximum((r / h) ** 2 - 1, 0)); y, Q, w = r ** 4 - 1, r ** 7 - 1, om(r); N, V = E(r ** 5), E(r ** 5 / h); D = V - 1; ok('|P2 norm - 1|', 1e-6 - abs(E(P2 ** 2) - 1)); ok('Q_2 = 0', 1e-6 - abs(E(Q * P2)))
    x, wx = gl(60); psi = (x + 1) * pi / 4; wp = wx * pi / 4 * np.sin(psi) ** 3 * 2 * 3 / 4; t, wt = gl(300); phi = (t + 1) * pi / 4; wphi = wt * np.cos(phi) ** 2; wphi /= wphi.sum(); R = lambda f: np.array([np.sum(wphi * f(K.rho(np.arccos(np.sin(s) * np.sin(phi))))) for s in psi]); a = R(lambda z: z ** 4); t2 = np.sum(wp * (a - 1) ** 2)
    ok('D >= energy', D - E(r0 * r ** 2 / (r0 + r) * grad ** 2))
    for x0 in np.linspace(1.01, max(r.max(), 1.02), 6)[:-1]:
        y0, Q0, w0 = x0 ** 4 - 1, x0 ** 7 - 1, om(x0); yh, Qh, wh = np.minimum(y, y0), np.minimum(Q, Q0), np.minimum(w, w0); yf, Qf, wf = y - yh, Q - Qh, w - wh; BQ, By, Bs, b = E(Qf), E(yf), E(1. * (r > x0)), -E(w)
        if Bs < 1e-6: continue
        for e in (.1, .2, .5, 1):
            for c in (0, .02, .05, .26, .4):
                for g, nm in ((wh, 'w'), (yh, 'y')): ok('(a) ' + nm, (1 + e) * E((g - c * Qh) ** 2) + (1 + 1 / e) * c * c * 14 * BQ * E(Qf) - E(g * P2) ** 2)
        G2 = r0 * r ** 2 / (r0 + r) * grad ** 2; be = brentq(lambda z: (2 - 3 * np.cos(z) + np.cos(z) ** 3) / 4 - Bs, 1e-4, pi - 1e-6); ok('(b) Faber-Krahn', (E(G2 * (r > x0)) - ((3.8317 / be) ** 2 - 2) * E(wf ** 2)) / max(E(wf ** 2), 1e-12)); ok('(b) spectral', E(G2 * (r <= x0)) - 28 * (E(wh ** 2) - E(wh) ** 2) + 18 * E(wh * P2) ** 2)
        d1 = sqrt(r0 / (1 + r0)) / 4; W1 = d1 * y - wh; ok('(c) W1 >= 0', W1.min()); ok('(c) b1', b + d1 * By - E(W1)); ok('(c) mean', b + d1 * By - E(W1) + 0 * E(wh)); ok('(c) E W1 = -E om^', 1e-9 - abs(E(W1) + E(wh)))
        si = lambda z: (z - np.sin(z) * np.cos(z)) / 2; s3 = lambda z: (2 - 3 * np.cos(z) + np.cos(z) ** 3) / 3; z = np.linspace(.03, 1.55, 300); kf = np.min(8 / (3 * pi) * (By / np.sin(z) + 2 * (max(r.max(), K.edges().max()) ** 4 - 1 - y0) * (si(z) - s3(z) / np.sin(z)) * 3 / 4))
        Rf = R(lambda q: np.maximum(q ** 4 - 1 - y0, 0)); ok('(d) kernel', kf * E(yf) - np.sum(wp * Rf ** 2))
        for e1 in (.05, .17, .5): ok('(d) E t^2', (1 + e1) * (E(yh ** 2) / 64 + 3 / 64 * E(yh * P2) ** 2) + (1 + 1 / e1) * kf * E(yf) - t2)
    return lam
g = np.linspace(0, pi / 2, 40); arc = np.c_[np.cos(g), np.sin(g)]
BODIES = [np.array([[1., 0], [1, z], [z, 1.]]) for z in np.linspace(.05, .95, 12)] + [hullq(np.r_[arc, [[z, 0.]]]) for z in (1.05, 1.1, 1.2, 1.35, 1.6, 2.)] + [hullq(np.r_[arc, [[0., z]]]) for z in (1.05, 1.1, 1.2, 1.4)] + [hullq(rng.random((rng.integers(2, 7), 2)) ** .5 + .05) for _ in range(40)]
L = [run(Body(P, 5).isotropic()) for P in BODIES]
print('%d bodies, lambda in [%.4f, %.4f]; smallest slack:' % (len(L), min(L), max(L)), ', '.join('%s: %.1e' % kv for kv in low.items()))
