# Curated by Paata Ivanisvili
"""Checks for blind_reconstruction_A.md. No proof depends on them.

1. Lemma 4.1: max_q |q - Z(Q)|^2 <= n J(Q), for explicit bodies in R^2 and R^3, random s, a, b, Q; the averages T_s are
   replaced by averages over a finite sample of P (the inequality holds for every probability measure).
2. Proposition 4.3 against an exactly computable family in high dimension: h(x) = |x| + kappa sum x_i|x_i|/(2|x|), kappa <= 2/3.
3. Theta(K) for the interval, the disc and the Reuleaux triangle (all must be >= r_infinity), and Lemma 2.2 for them.
4. The set C = {x >= 0, |x| <= sqrt 2} (diameter 2): typical radius sqrt3-1 of C' = {F_C <= 2}, and its volume radius.
"""
import numpy as np
from math import sqrt, log, exp, pi, e
from scipy.optimize import minimize_scalar, minimize
from scipy.special import erfc, gammaln

rng = np.random.default_rng(11)


# ---------- 1
def body2(eps):
    f = lambda phi: (1 + eps * np.cos(3 * phi), -3 * eps * np.sin(3 * phi))

    def X(v):                                  # v: (N,2), returns grad h
        phi = np.arctan2(v[:, 1], v[:, 0])
        h, dh = f(phi)
        u = np.c_[np.cos(phi), np.sin(phi)]
        up = np.c_[-np.sin(phi), np.cos(phi)]
        return h[:, None] * u + dh[:, None] * up
    h = lambda v: np.linalg.norm(v, axis=1) * f(np.arctan2(v[:, 1], v[:, 0]))[0]
    return X, h


def body3(eps):                                # g = eps x1 x2 x3/|x|^2
    def X(v):
        r2 = (v ** 2).sum(1)
        r = np.sqrt(r2)
        p = v[:, 0] * v[:, 1] * v[:, 2]
        dp = np.c_[v[:, 1] * v[:, 2], v[:, 0] * v[:, 2], v[:, 0] * v[:, 1]]
        return v / r[:, None] + eps * (dp / r2[:, None] - 2 * (p / r2 ** 2)[:, None] * v)
    h = lambda v: np.linalg.norm(v, axis=1) + eps * v[:, 0] * v[:, 1] * v[:, 2] / (v ** 2).sum(1)
    return X, h


for n, (X, h), name in ((2, body2(1 / 8), "R^2, h=1+cos(3phi)/8"), (3, body3(0.5), "R^3, g=x1x2x3/(2|x|^2)")):
    V = rng.normal(size=(200000, n))
    bd = X(V)
    diam = 0
    for _ in range(300):
        diam = max(diam, np.linalg.norm(bd - bd[rng.integers(len(bd))], axis=1).max())
    R = np.linalg.norm(bd, axis=1).max()
    gap = 9.0
    for trial in range(300):
        s = rng.uniform(0.05, 0.98)
        c = sqrt(1 - s * s)
        b = rng.uniform(0.05, 1)
        a = rng.uniform(0, 1.3)
        Q = rng.normal(size=n)
        G = s * Q + c * rng.normal(size=(4000, n))
        XG = sqrt(n) * X(G)
        eG = sqrt(n) * G / np.linalg.norm(G, axis=1)[:, None]
        TX, Te, TX2 = XG.mean(0), eG.mean(0), (XG ** 2).sum(1).mean()
        Z = a * Q + b * (TX - Te)
        w = a * Q - b * Te
        nJ = Z @ Z + 2 * (1 - b) * n + b * (4 * n - TX2) + 2 * sqrt(n) * h(-w[None, :])[0]
        gap = min(gap, (nJ - ((sqrt(n) * bd - Z) ** 2).sum(1).max()) / n)
    print("1. %s: diameter %.4f, circumradius %.4f, min over 300 cases of (nJ - max|q-Z|^2)/n = %.4f (must be >= 0)" % (name, diam, R, gap))

# ---------- 2
c2 = {0: 2 / pi}
for m in range(2, 121, 2):                     # squared Hermite coefficients of |x|: 2/pi * ((m-3)!!)^2/m!
    ldf = lambda k: 0.0 if k <= 0 else gammaln(k + 1) - ((k - 1) / 2) * log(2) - gammaln((k - 1) / 2 + 1)   # log k!! for odd k
    c2[m] = 2 / pi * exp(2 * ldf(m - 3) - gammaln(m + 1))
print("2. sum of squared Hermite coefficients of |x|: %.4f (limit 1), sum m c_m^2: %.4f (limit 1)" % (sum(c2.values()), sum(m * v for m, v in c2.items())))


def true_radius(kap):
    def f(z):
        p, bp = 1 / (1 + exp(-z[0])), 1 / (1 + exp(-z[1]))
        beta = 2 * bp - 1
        A1, A2 = 1 + kap * (1 - beta / 2), 1 - kap * (1 + beta / 2)
        if A2 <= 0:
            return 9.0
        H = -p * log(p) - (1 - p) * log(1 - p)
        return -(p * log(A1) + (1 - p) * log(A2) + H - log(2) + 0.5 * (p * log(bp / p) + (1 - p) * log((1 - bp) / (1 - p))))
    return exp(-min(minimize(f, z0, method="Nelder-Mead").fun for z0 in ([0, 0], [1, 1], [0.5, 1.5])))


def lower(kap):
    best = 0
    for s in np.linspace(0.3, 0.99, 70):
        for b in np.linspace(0.05, 1, 39):
            A = 2 + b * (2 * s - 1) + kap ** 2 * sum(v * (b - b * b * s ** (2 * m)) for m, v in c2.items())
            a = sqrt(1 + A) - 1
            th = kap ** 2 * sum(m * s ** (2 * m - 2) * v for m, v in c2.items() if m)
            if a > b * s / sqrt(1 - s * s):
                best = max(best, a * (1 - (b * s / a) ** 2) ** (th / 2))
    return best


for kap in (0.0, 0.2, 0.4, 0.6, 2 / 3):
    print("   kappa=%.3f: volume radius (n->infinity) %.4f, lower bound of Proposition 4.3 with the best s,b: %.4f" % (kap, true_radius(kap), lower(kap)))

# ---------- 3
r = minimize_scalar(lambda t: exp(4 * t) * sqrt(pi / t) * erfc(sqrt(t)), bounds=(0.01, 3), method="bounded")
print("3. interval: Theta = %.4f" % (r.fun / sqrt(2 * pi * e)))
g = np.linspace(-4.5, 4.5, 1801)
dx = g[1] - g[0]
XX, YY = np.meshgrid(g, g)
F2disc = (1 + np.hypot(XX, YY)) ** 2
# Reuleaux triangle of width 2: vertices v_k at distance 2/sqrt3; farthest point: a vertex, or the point of the opposite arc
cos30 = sqrt(3) / 2
vs = [2 / sqrt(3) * np.array([np.cos(t), np.sin(t)]) for t in (pi / 2, pi / 2 + 2 * pi / 3, pi / 2 + 4 * pi / 3)]
F = np.max([np.hypot(XX - v[0], YY - v[1]) for v in vs], axis=0)
for k, v in enumerate(vs):                     # arc centred at v, radius 2, directions within 30 degrees of -v
    d = np.hypot(XX - v[0], YY - v[1])
    cosang = ((v[0] - XX) * (-v[0]) + (v[1] - YY) * (-v[1])) / (np.maximum(d, 1e-12) * np.hypot(*v))
    F = np.where(cosang >= cos30, np.maximum(F, d + 2), F)
for name, F2, vol in (("disc", F2disc, pi), ("Reuleaux triangle", F ** 2, 2 * (pi - sqrt(3)))):
    I = lambda t: np.exp(t * (4 - F2)).sum() * dx * dx
    r = minimize_scalar(I, bounds=(0.05, 3), method="bounded")
    print("   %s: |{F<=2}| = %.4f (exact %.4f), r_2 of the body %.4f, Theta = %.4f at t=%.3f, I/|K| = %.3f <= exp(-4t)+4sqrt(pi t) = %.3f"
          % (name, (F2 <= 4).sum() * dx * dx, vol, sqrt(vol / pi), sqrt(2 / (2 * pi * e)) * sqrt(r.fun), r.x, r.fun / vol, exp(-4 * r.x) + 4 * sqrt(pi * r.x)))


# ---------- 4
def f(z):
    p, bm = 1 / (1 + exp(-z[0])), 1 / (1 + exp(-z[1]))          # fraction and mass of the negative coordinates
    H = -p * log(p) - (1 - p) * log(1 - p)
    return -(log(sqrt(2 + 2 * bm) - sqrt(2 * bm)) + H - log(2) + 0.5 * (p * log(bm / p) + (1 - p) * log((1 - bm) / (1 - p))))


res = min((minimize(f, z0, method="Nelder-Mead") for z0 in ([0, 0], [-1, -1], [-1, -2])), key=lambda r: r.fun)
print("4. typical radius of C': %.4f = sqrt3-1; volume radius of C' (n->infinity): %.5f" % (sqrt(3) - 1, exp(-res.fun)))
