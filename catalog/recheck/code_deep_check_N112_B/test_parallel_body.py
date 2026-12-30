# Curated by Paata Ivanisvili
"""Numerical test (quadrature in the polar angle) of Lemma 15.1 (parallel body bound for p(L), L=J^o) and of the support-excess
inequalities of Section 25.3 on convex bodies of revolution J in R^n: z=rho_J, H=h_J, d=H-z, <z>=1."""
import os
os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np
from math import log, sqrt

M = 6000
phi = (np.arange(M) + .5) * np.pi / M
c, s = np.cos(phi), np.sin(phi)


def geg(n, k, t):
    a, b = np.ones_like(t), t
    if k == 0:
        return a
    for j in range(1, k):
        a, b = b, ((2 * j + n - 2) * t * b - j * a) / (j + n - 2)
    return b


def analyse(n, z, name):
    w = s ** (n - 2); w = w / w.sum()
    av = lambda f: float((w * f).sum())
    z = z / av(z)
    dph = np.pi / M
    # even smooth reflection for derivatives
    zz = np.concatenate([z[2::-1], z, z[:-4:-1]])
    z1 = (zz[4:-2] - zz[2:-4]) / (2 * dph); z2 = (zz[4:-2] - 2 * zz[3:-3] + zz[2:-4]) / dph ** 2
    # convexity of J: 1/z is a support function restricted...: gauge 1/z convex: g''+g>=0 and g cot.. >=0
    g = 1 / z; gz = np.concatenate([g[2::-1], g, g[:-4:-1]])
    g1 = (gz[4:-2] - gz[2:-4]) / (2 * dph); g2 = (gz[4:-2] - 2 * gz[3:-3] + gz[2:-4]) / dph ** 2
    if min((g2 + g).min(), (g1 * c / s + g).min()) < 0 or z.min() < .5:
        return None
    # support function H(phi)=max_psi z(psi) cos(phi-psi)
    H = np.empty(M)
    for i in range(0, M, 1):
        a, b = max(0, i - 1500), min(M, i + 1500)
        H[i] = (z[a:b] * np.cos(phi[a:b] - phi[i])).max()
    d = H - z
    lam1, lam2 = z2, z1 * c / s
    gr2 = z1 ** 2; hs = lam1 ** 2 + (n - 2) * lam2 ** 2; lap = lam1 + (n - 2) * lam2
    pL = n / 2 * log(av(z ** -2.0)) - log(av(H ** -float(n)))
    best = 9e9; ok = True
    for eps in (.05, .1, .2, .3, .5, 1, 2, 5):
        eta = 1 / (1 + eps); G = -log(1 - eta) - eta
        for q in (max(3, 2 + eta ** 2 / G), max(3, 2 + eta ** 2 / G) + 2):
            wt = np.minimum(1, z ** q); B = av(wt); V = av((z - 1) ** 2)
            rhs = 4 * n * V + q * q * V / B ** 2 + (n * q * V + av(gr2) + G * av(hs) + n * (1 - eta) * av(wt * d)) / B
            ok &= rhs >= pL - 1e-9; best = min(best, rhs)
    Z = H.max() ** 2
    ok2 = True
    for p0 in (3, 4, 6):
        F = np.minimum(1, z ** p0) * d
        ok2 &= av(F) <= av(gr2) - av(F * (lap + z - 1)) + 1e-7
        Z3 = max(Z, 3.0)
        ok2 &= (F ** 2 <= gr2 * (Z3 - (1 + F) ** 2) + 1e-6).all()
    print("n=%3d %-26s p(L)=%.5f  bound %.5f  min z %.3f  Lemma16.1 %s  support excess %s" % (n, name, pL, best, z.min(), ok, ok2))
    return ok and ok2


res = []
for n in (4, 6, 10, 30, 90, 200):
    for a, p in ((1.2, 2), (1.5, 2), (1.3, 3), (1.15, 4), (1.0, 2.6), (1.0, 3.5), (.8, 2.3)):
        z = ((np.abs(c) / a) ** p + s ** p) ** (-1 / p)
        res.append(analyse(n, z, "revolution l_%s, axis %s" % (p, a)))
    for k, e in ((4, .05), (4, -.03), (6, .02), (6, -.02), (8, .01)):
        res.append(analyse(n, 1 + e * geg(n, k, c) , "ball + %.2f P_%d" % (e, k)))
print("tested", sum(r is not None for r in res), "bodies; all ok:", all(r for r in res if r is not None))
