"""Sign check of Lemma Q.1 (ell = -Gamma) and Lemma Q.2 (first variation) for a finite discrete measure."""
import numpy as np

beta = 0.4
rng = np.random.default_rng(1)
k = lambda z: np.where(z == 0, 0.0, np.sign(z) * np.abs(z) ** (-beta))
V = lambda z: -np.abs(z) ** (1 - beta) / (1 - beta)
ind = lambda t: (np.abs(t) > 1).astype(float)

pos = np.sort(np.concatenate([rng.uniform(-6, 9, 9), rng.uniform(0.2, 2.8, 6)]))
w = rng.uniform(0.3, 2.0, pos.size)
a, b = 0.1, 2.9
inn = (pos > a) & (pos <= b)
xo, wo = pos[~inn], w[~inn]
xi, wi = pos[inn], w[inn]
C_Om = np.sum(wi * k(-xi) * ind(xi))


def W_Om(t):
    t = np.atleast_1d(t)[:, None]
    return np.sum(wo * (k(t - xo) - k(-xo) * ind(xo)), axis=1) - C_Om


def int_W(s):
    s = np.atleast_1d(s)[:, None]
    ext = np.sum(wo * (V(a - xo) - V(s - xo) - k(-xo) * ind(xo) * (s - a)), axis=1)
    return ext - (s[:, 0] - a) * C_Om


def gfun(x):
    return np.where((x > 0.5) & (x < 2.5), np.sin(np.pi * (x - 0.5) / 2.0) ** 2 * (x - 1.3), 0.0)


def Gamma(gv):
    D = xi[:, None] - xi[None, :]
    pair = 0.5 * np.sum(wi[:, None] * wi[None, :] * k(D) * (gv[:, None] - gv[None, :]))
    return pair + np.sum(wi * gv * W_Om(xi))


def J(T, c):
    D = T[:, None] - T[None, :]
    return 0.5 * np.sum(wi[:, None] * wi[None, :] * V(D)) + np.sum(wi * (c * T - int_W(T)))


c = 0.7
gv = gfun(xi)
eps = 1e-6
num = (J(xi + eps * gv, c) - J(xi - eps * gv, c)) / (2 * eps)
print("Lemma Q.2: numerical derivative", num, " formula c*int g - Gamma", c * np.sum(wi * gv) - Gamma(gv))

# Lemma Q.1: make g mean zero by subtracting a multiple of a bump supported in (a,b), then compare with ell = Q_nu/2.
bump = lambda x: np.where((x > 0.3) & (x < 2.7), np.cos(np.pi * (x - 1.5) / 2.4) ** 2, 0.0)
lam = np.sum(w * gfun(pos)) / np.sum(w * bump(pos))
G = lambda x: gfun(x) - lam * bump(x)
Gall = G(pos)
D = pos[:, None] - pos[None, :]
ell = 0.5 * np.sum(w[:, None] * w[None, :] * k(D) * (Gall[None, :] - Gall[:, None]))
print("Lemma Q.1: mean of G", np.sum(w * Gall), " ell", ell, " -Gamma", -Gamma(G(xi)))
