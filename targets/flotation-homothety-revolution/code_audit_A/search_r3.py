# Curated by Paata Ivanisvili
"""Numerical search in R^3 (evidence only; the report has no numerics for n >= 3): bodies of revolution about the z-axis with K_delta = lambda K.
By [MR91, Theorem 3] the equation is: V(phi) = |K n {<x,theta_phi> >= lambda h(phi)}| is constant.  h(phi) = sum_{j<=J} c_j cos(2j phi), normalized by
h(0) = h(pi/2) = 1 (linear map).  V by slices z = const: area of a segment of a disc of radius a(z).  Damped Gauss-Newton from random convex bodies.
The second part does the same for the body of buoyancy: grad = lambda X, i.e. the moment h_B(phi) = (1/delta) int_{cap} <x,theta> = lambda h(phi) with the level t(phi) of
volume delta."""
import sys
import numpy as np
from scipy.optimize import brentq
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
J = 5; m = 2 * np.arange(J + 1); P = np.pi / 2
gx, gw = np.polynomial.legendre.leggauss(24)
phis = (np.arange(12) + .5) / 12 * P
tab = np.linspace(0, P, 300)
def F(c, p): e = np.multiply.outer(p, m); return np.cos(e) @ c, -np.sin(e) @ (m * c), -np.cos(e) @ (m * m * c)
def X(c, p): h, k, _ = F(c, p); return h * np.sin(p) + k * np.cos(p), h * np.cos(p) - k * np.sin(p)
def cap(c, ph, lev):
    """volume and moment int <x,theta> of the cap {<x,theta_ph> >= lev}"""
    g = lambda p: (lambda x: x[0] * np.sin(ph) + x[1] * np.cos(ph) - lev)(X(c, np.array(p)))
    p1, p2 = brentq(g, ph - np.pi, ph, xtol=1e-13), brentq(g, ph, ph + np.pi, xtol=1e-13)
    # z decreases on [0,pi]; the chord ends give the break points of the slices
    br = sorted({0.0, np.pi, abs(p1), p2 if p2 <= np.pi else 2 * np.pi - p2}); V = Mo = 0.0
    for u, v in zip(br[:-1], br[1:]):
        if v - u < 1e-13: continue
        p = (u + v) / 2 + (v - u) / 2 * np.sin(P * gx); w = P * gw * (v - u) / 2 * np.cos(P * gx)
        h, k, k2 = F(c, p); a, z = X(c, p); dz = (h + k2) * np.sin(p); a = np.maximum(a, 1e-15)
        s = np.clip((lev - z * np.cos(ph)) / (np.sin(ph) * a), -1, 1); A = a * a * (np.arccos(s) - s * np.sqrt(1 - s * s)); B = 2 / 3 * a ** 3 * (1 - s * s) ** 1.5
        V += (A * dz * w).sum(); Mo += ((B * np.sin(ph) + A * z * np.cos(ph)) * dz * w).sum()
    return V, Mo
def convex(c): h, _, k2 = F(c, tab); return h.min() > .1 and (h + k2).min() > 1e-3
def res_flot(c, lam):
    if not convex(c): return None
    V = np.array([cap(c, f, lam * F(c, np.array(f))[0])[0] for f in phis]); return np.concatenate([(V - V.mean()) / max(lam, .05), [5 * (c.sum() - 1), 5 * (c @ (-1.) ** np.arange(J + 1) - 1)]])
def res_buoy(c, D):
    if not convex(c): return None
    d = D * 2 * cap(c, 0.7, 0.0)[0]; out = []
    for f in phis:
        h = F(c, np.array(f))[0]; t = brentq(lambda s: cap(c, f, s)[0] - d, 0.0, h * (1 - 1e-9), xtol=1e-12) if D < .5 else 0.0; out.append(cap(c, f, t)[1] / d / h)
    out = np.array(out); return np.concatenate([out - out.mean(), [5 * (c.sum() - 1), 5 * (c @ (-1.) ** np.arange(J + 1) - 1)]])
def run(res, par, N):
    ok = fail = 0; far = st = 0.
    while ok + fail < N:
        c = np.zeros(J + 1); c[0] = 1; c[1:5] = rng.normal(size=4) * 1.0 / (1 + np.arange(1, 5) ** 2); c[1] -= c[1::2].sum(); c[0] = 1 - c[2::2].sum()
        if not convex(c) or np.abs(c[2:]).max() < .04: continue
        G = res(c, par)
        if G is None: continue
        s0 = np.abs(F(c, tab)[0] - 1).max(); mu = 1e-4
        for it in range(30):
            D = np.empty((len(G), J + 1)); good = True
            for j in range(J + 1):
                e = np.zeros(J + 1); e[j] = 1e-6; u, v = res(c + e, par), res(c - e, par)
                if u is None or v is None: good = False; break
                D[:, j] = (u - v) / 2e-6
            if not good: break
            d = np.linalg.solve(D.T @ D + mu * np.eye(J + 1), -D.T @ G); T = res(c + d, par)
            if T is not None and np.linalg.norm(T) < np.linalg.norm(G): c, G, mu = c + d, T, max(mu / 8, 1e-15)
            else: mu *= 8
            if np.linalg.norm(G) < 1e-10 or mu > 1e6: break
        if np.linalg.norm(G) < 1e-8: ok += 1; far = max(far, np.abs(F(c, tab)[0] - 1).max()); st = max(st, s0)
        else: fail += 1
    return ok, fail, st, far
if __name__ == '__main__':
    V, Mo = cap(np.eye(J + 1)[0], .6, .3); print('calibration (ball): V-exact %.1e, moment-exact %.1e' % (V - np.pi * (2 / 3 - .3 + .3 ** 3 / 3), Mo - np.pi * (1 - .09) ** 2 / 4))
    for lam in (.7, .4, .15): print('flotation, lambda=%.2f: converged %d, not %d, start max|h-1| up to %.3f, limit max|h-1| <= %.1e' % ((lam,) + run(res_flot, lam, 8)), flush=True)
    for D in (.5, .3, .1): print('buoyancy, D=%.2f: converged %d, not %d, start max|h-1| up to %.3f, limit max|h-1| <= %.1e' % ((D,) + run(res_buoy, D, 5)), flush=True)
