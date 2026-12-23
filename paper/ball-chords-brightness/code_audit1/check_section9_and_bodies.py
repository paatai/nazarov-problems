# Curated by Paata Ivanisvili
"""Paper audit 1.
(1) The numerical statement in Section 9: for n = d-1 = 6, 7, 8 the bounds of Section 5 without the extra hypothesis.
(2) Lemma 4.1 / Lemma 5.1 tested as an inequality: Phi(a,x) >= g(alpha) for random (a, x, eta) with alpha >= D.
(3) Lemmas 2.1, 2.2 and the algebra of Lemma 4.1 on explicit bodies in R^3 with rho_K^p + rho_L^p = 2 (p = 1, 2), finite differences.
(4) Theorem 1.5: the integral identity (8.1) for an explicit odd function."""
import numpy as np
from numpy.polynomial.legendre import leggauss
rng = np.random.default_rng(5)

def gam(n):
    X, W = leggauss(200); t = np.pi / 4 * (X + 1); w = np.pi / 4 * W
    V = np.array([np.dot(leggauss(60)[1], np.sin(ti / 2 * (leggauss(60)[0] + 1)) ** (n - 1)) * ti / 2 for ti in t])
    return n * np.dot(w, V / np.sin(t) ** (n - 1))

print("(1) Section 9: min over eta of [inf g - 2] - eta log(2-exp(-n eta)), D = exp(-n gamma_n eta), (n+1)q >= 1")
for n in (4, 5, 6, 7, 8, 12):
    g = gam(n); best = (9e9, 0); simple = (9e9, 0)
    for eta in np.linspace(1e-3, n / (n + 1), 3000):
        q = 1 - eta; Q = q ** (-n); D = np.exp(-n * g * eta); al = D + (1 - D) * np.linspace(0, 1, 2000, endpoint=False) ** 3
        low = (Q * al + (2 - al) ** (n + 1) / (2 - q * al) ** n).min() - 2; up = eta * np.log(2 - np.exp(-n * eta))
        best = min(best, ((low - up) / eta ** 2, eta)); simple = min(simple, ((D * (Q - 1 - n * eta) - n * eta ** 2 / (1 + n * eta)) / eta ** 2, eta))
    print("  d=%2d  gamma_n=%.5f  min of (lower-upper)/eta^2 = %.4f at eta=%.3f;  with (5.3) and the second bound of Lemma 3.2: %.4f at eta=%.3f" % (n + 1, g, *best, *simple))

print("(2) Phi >= g(alpha), random test")
for n in (2, 3, 4, 5, 6, 9):
    gn = gam(n); worst = 9e9; cnt = 0
    while cnt < 200000:
        eta = rng.uniform(0, n / (n + 1), 20000); D = np.exp(-n * gn * eta)
        if n >= 6: D = np.maximum(D, 2 / (n + 1))
        al = D + (1 - D) * rng.uniform(0, 1, 20000); a = al + (1 - al) * rng.uniform(0, 1, 20000) ** 2
        x = (a / al) ** (2 / n) - 1; b = 2 - a; ka = a / b; t = 1 + ka ** 2 * x; q = 1 - eta; Q = q ** (-n)
        W = 1 + (n + 1) / n * ka * x - q * a / 2 * (1 + (n + 1) / n * x); A = 2 - b * t ** (-n / 2)
        ok = W > 0
        Phi = Q * A + b ** (n + 1) * t ** ((n + 2) / 2) / (2 * np.where(ok, W, 1)) ** n
        g = Q * al + (2 - al) ** (n + 1) / (2 - q * al) ** n
        worst = min(worst, ((Phi - g) / np.maximum(1e-12, a - al))[ok & (a - al > 1e-6)].min()); cnt += 20000
    print("  n=%d: min of (Phi-g)/(a-alpha) = %.3e" % (n, worst))

print("(3) bodies in R^3 with rho_K^p+rho_L^p=2, checks at random points (finite differences, step 1e-3)")
C = rng.normal(size=(4, 3)); C /= np.linalg.norm(C, axis=1)[:, None]
odd = lambda u: 0.05 * (u @ C[0]) + 0.05 * (u @ C[1]) ** 3 - 0.04 * (u @ C[2]) ** 3 + 0.03 * (u @ C[3]) ** 5
def rho(p, u): return (1 + odd(u)) ** (1 / p)
def local(p, u, sgn):
    e1 = np.cross(u, C[0]); e1 /= np.linalg.norm(e1); e2 = np.cross(u, e1); h = 1e-3
    f = lambda s, t: np.log(rho(p, sgn * ((lambda r: np.cos(r) * u + (np.sin(r) / r if r > 0 else 1) * (s * e1 + t * e2))(np.hypot(s, t)))))
    f0 = f(0, 0); v = np.array([f(h, 0) - f(-h, 0), f(0, h) - f(0, -h)]) / (2 * h)
    H = np.array([[f(h, 0) - 2 * f0 + f(-h, 0), (f(h, h) - f(h, -h) - f(-h, h) + f(-h, -h)) / 4], [0, f(0, h) - 2 * f0 + f(0, -h)]]) / h ** 2; H[1, 0] = H[0, 1]
    return v, np.eye(2) + np.outer(v, v) - H
for p in (1, 2):
    err = 0
    for _ in range(200):
        u = rng.normal(size=3); u /= np.linalg.norm(u)
        v, B = local(p, u, 1); vt, Bt = local(p, u, -1); a = rho(p, u) ** p; b = 2 - a; k = a / b
        err = max(err, np.abs(vt + k * v).max(), np.abs(a * B / 2 + b * Bt / 2 - np.eye(2) - (1 + p) * k * np.outer(v, v)).max())
    print("  p=%d: largest error in Lemma 2.2: %.1e" % (p, err))

print("(4) identity (8.1) for phi = <c,theta>^3, d = 3: left side and right side at three directions")
c = np.array([0.6, 0.0, 0.8]); X, W = leggauss(60)
def Yf(s):                                                    # phi = s^3, s = <c,theta>, |c|=1: phi'=3s^2, phi''=6s; on S^2
    g2 = 9 * s ** 4 * (1 - s ** 2); lap = lambda f1, f2: (1 - s ** 2) * f2 - 2 * s * f1
    Xx = lap(3 * s ** 2, 6 * s); Xp = np.polynomial.polynomial.Polynomial([0, 6, 0, -12]).deriv()(s)   # Delta s^3 = 6s-12s^3
    hess2 = (6 * s * (1 - s ** 2) - s * 3 * s ** 2) ** 2 + (s * 3 * s ** 2) ** 2
    return 2 * 3 * s ** 2 * Xp * (1 - s ** 2) + Xx ** 2 + hess2 + 2 * g2
ph = 2 * np.pi * np.arange(400) / 400
z = np.linspace(-1, 1, 4001); zz = (z[1:] + z[:-1]) / 2; dz = z[1] - z[0]
for u in (np.array([0, 0, 1.0]), np.array([1.0, 0, 0]), np.array([0.48, 0.6, 0.64])):
    e1 = np.cross(u, [0.3, 0.5, -0.2]); e1 /= np.linalg.norm(e1); e2 = np.cross(u, e1)
    th = np.outer(np.cos(ph), e1) + np.outer(np.sin(ph), e2); s = th @ c
    left = np.mean((3 * s ** 2 * (c @ u)) ** 2) * 2 * np.pi
    S = zz[:, None] * (c @ u) + np.sqrt(1 - zz ** 2)[:, None] * (np.cos(ph) * (c @ e1) + np.sin(ph) * (c @ e2))[None, :]
    right = 0.5 * np.sum(np.abs(zz)[:, None] * Yf(S)) * dz * 2 * np.pi / 400
    print("  %.6f  %.6f" % (left, right))
