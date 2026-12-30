# Curated by Paata Ivanisvili
# Numerical check of the exact identities (2.9), (2.10) [exact form] and (2.14) in the proof of Theorem Z1
# (blind report n045_ZD7), d = 2, k = 1, n = 1, for a random finite sum of point masses nu_1.
import numpy as np

rng = np.random.default_rng(5)
d, k, n = 2, 1, 1
s = 1.13
pts = np.c_[rng.uniform(-1.5, 1.5, 7), rng.uniform(-0.6, 0.6, 7)]
w = rng.uniform(0.2, 1.0, 7)
L, N = 9.0, 1501
g = np.linspace(-L, L, N)
h = g[1] - g[0]
Z1, Z2 = np.meshgrid(g, g, indexing="ij")


def Th(t, tt=None, scale=1.0):
    tt = t if tt is None else tt
    return t ** (-s / 2) * sum(wi * np.exp(-(p[0] - Z1 / scale) ** 2 / (2 * tt) - (p[1] - Z2) ** 2 / (2 * t)) for wi, p in zip(w, pts))


def d1(f):
    return np.gradient(f, h, axis=0, edge_order=2)


F1 = lambda y: y * np.exp(-y * y / 2)
for t in (0.05, 0.12):
    # left side of (2.9): T_1(2t)
    X = pts[:, 0]
    diff2 = ((pts[:, None, :] - pts[None, :, :]) ** 2).sum(-1)
    lhs = 0.5 * (2 * t) ** (-s / 2 - 1) * np.sum(w[:, None] * w[None, :] * (F1(X)[:, None] - F1(X)[None, :]) * (X[:, None] - X[None, :]) * np.exp(-diff2 / (4 * t)))
    A = t ** (-s / 2) * sum(wi * F1(p[0]) * np.exp(-((p[0] - Z1) ** 2 + (p[1] - Z2) ** 2) / (2 * t)) for wi, p in zip(w, pts))
    T0 = Th(t)
    C0 = 2 ** (-s / 2) * np.pi ** (-d / 2)
    rhs = -C0 * t ** ((s - d) / 2) * np.sum(A * d1(T0)) * h * h
    # (2.10): A = (1+t)^(-k/2) E [ z'/(1+t) X_1 + t grad' X_1 ]
    E = np.exp(-Z1 ** 2 / (2 * (1 + t)))
    X1 = (1 + t) ** (k / 2) * Th(t, t / (1 + t), 1 + t)
    A2 = (1 + t) ** (-k / 2) * E * (Z1 / (1 + t) * X1 + t * d1(X1))
    print(f"t={t}: (2.9) {lhs:.8f} = {rhs:.8f};   max|A - formula| = {np.abs(A - A2).max():.1e}")


def W(psi, t):
    return t ** ((s - d) / 2) * np.sum(psi * Th(t) ** 2) * h * h


psi = 1 / np.cosh(g)[:, None]
lap = np.gradient(np.gradient(psi[:, 0], h, edge_order=2), h, edge_order=2)[:, None]
for t in (0.05, 0.12, 0.4):
    dt = 1e-4 * t
    left = (W(psi, t + dt) - W(psi, t - dt)) / (2 * dt)
    m = [t ** (-s / 2) * wi * np.exp(-(p[0] - g) ** 2 / (2 * t)) for wi, p in zip(w, pts)]
    R = 0
    for i in range(len(w)):
        for j in range(len(w)):
            r2 = (pts[i, 1] - pts[j, 1]) ** 2
            R += np.sum(psi[:, 0] * m[i] * m[j]) * h * r2 * np.exp(-r2 / (4 * t))
    R *= t ** ((s - d) / 2) * (np.pi * t) ** (n / 2) / (4 * t * t)
    right = (k - s) / (2 * t) * W(psi, t) + 0.5 * W(lap, t) - t ** ((s - d) / 2) * np.sum(psi * d1(Th(t)) ** 2) * h * h + R
    print(f"t={t}: (2.14) W' = {left:.6f},  right side = {right:.6f}")
