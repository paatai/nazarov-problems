# Curated by Paata Ivanisvili
"""Numerical search (evidence only) for planar convex bodies with two axes of symmetry and K_delta = lambda K (Theorem 1, n = 2).

h(phi) = sum_{j<=7} c_j cos(2 j phi), normalized by h(0) = h(pi/2) = 1.  Residual: the area of K n {<x,theta_phi> >= lambda h(phi)} minus its mean over
18 angles.  Chord ends by a bracketed Newton iteration in the normal angle, areas by Gauss quadrature.  Damped Gauss-Newton from random convex bodies.
Calibration: at the disc the linearization on cos(k phi) agrees to 5 digits with -m_k, m_k = sqrt(1-lambda^2)-sin(k arccos lambda)/(k lambda).
Usage: python3 search_planar.py [seed]
"""
import sys
import numpy as np

P = np.pi / 2
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
J = 7
m = 2 * np.arange(J + 1)
gx, gw = np.polynomial.legendre.leggauss(32)
phis = (np.arange(18) + 0.5) / 18 * P
tab = np.linspace(0, P, 400)
CT, ST = np.cos(np.outer(tab, m)), np.sin(np.outer(tab, m))
def F(c, p):
    e = np.multiply.outer(p, m); return np.cos(e) @ c, -np.sin(e) @ (m * c), -np.cos(e) @ (m * m * c)
def X(c, p):
    h, h1, _ = F(c, p); return h * np.sin(p) + h1 * np.cos(p), h * np.cos(p) - h1 * np.sin(p)
def newton(c, ph, lev, p):
    left = p < ph
    lo, hi = (ph - np.pi, ph) if left else (ph, ph + np.pi)
    for _ in range(80):
        x, z = X(c, p); s = x * np.sin(ph) + z * np.cos(ph) - lev
        if (s > 0) == left: hi = p
        else: lo = p
        h, h1, h2 = F(c, p); d = (h + h2) * np.sin(ph - p)
        q = p - s / d if d != 0 else (lo + hi) / 2
        if not (lo < q < hi): q = (lo + hi) / 2
        if abs(q - p) < 1e-14: return q
        p = q
    return p
def res(c, lam):
    H, H1, H2 = CT @ c, -ST @ (m * c), -CT @ (m * m * c)
    if H.min() < 0.1 or (H + H2).min() < 1e-3: return None
    A = []
    g0 = np.arccos(lam)
    for ph in phis:
        lev = lam * F(c, np.array(ph))[0]
        p1, p2 = newton(c, ph, lev, ph - g0), newton(c, ph, lev, ph + g0)
        p = (p1 + p2) / 2 + (p2 - p1) / 2 * gx; h, h1, h2 = F(c, p)
        a, b = X(c, p1), X(c, p2)
        A.append((h * (h + h2) * gw).sum() * (p2 - p1) / 4 - abs(a[0] * b[1] - a[1] * b[0]) / 2)
    A = np.array(A)
    return np.concatenate([(A - A.mean()) / max(lam, 0.05), [5 * (c.sum() - 1), 5 * (c @ (-1.0) ** np.arange(J + 1) - 1)]])
for lam in (0.7, 0.4, 0.2, 0.05):
    ok = fail = 0; far = 0; st = 0
    while ok + fail < 15:
        c = np.zeros(J + 1); c[0] = 1; c[1:5] = rng.normal(size=4) * 1.1 / (1 + np.arange(1, 5) ** 2)
        # make h(0)=h(pi/2)=1
        c[1] -= (c[1::2]).sum(); c[0] = 1 - c[2::2].sum()
        if res(c, lam) is None or np.abs(c[2:]).max() < 0.04: continue
        s0 = np.abs(CT @ c - 1).max(); G = res(c, lam); mu = 1e-4
        for it in range(40):
            D = np.empty((len(G), J + 1)); good = True
            for j in range(J + 1):
                e = np.zeros(J + 1); e[j] = 1e-6; u, v = res(c + e, lam), res(c - e, lam)
                if u is None or v is None: good = False; break
                D[:, j] = (u - v) / 2e-6
            if not good: break
            d = np.linalg.solve(D.T @ D + mu * np.eye(J + 1), -D.T @ G); T = res(c + d, lam)
            if T is not None and np.linalg.norm(T) < np.linalg.norm(G): c, G, mu = c + d, T, max(mu / 8, 1e-15)
            else: mu *= 8
            if np.linalg.norm(G) < 1e-11 or mu > 1e6: break
        if np.linalg.norm(G) < 1e-9: ok += 1; far = max(far, np.abs(CT @ c - 1).max()); st = max(st, s0)
        else: fail += 1
    print('lambda=%.2f: converged %d, not converged %d, start max|h-1| up to %.3f, limit max|h-1| <= %.1e' % (lam, ok, fail, st, far), flush=True)
