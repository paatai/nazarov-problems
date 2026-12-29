# Curated by Paata Ivanisvili
"""Hostile audit A, N019: the explicit pair for n = 2 and n = 3 (Lebesgue measure on [0,1]^{n-1} x {0}; atoms at the points (c_I, 2^-k)).

Checks: (1) growth of ||R_n 1||^2 in L^2(nu) and of the operator norm; (2) sup of P_Q(mu)P_Q(nu); (3) growth conditions of
Lemma 2 with s = n-1; (4) porosity of the union of the supports.
"""
import numpy as np
from scipy.spatial import cKDTree

rng = np.random.default_rng(2)


def atoms(n, K):
    pts, w, gen = [], [], []
    for k in range(1, K + 1):
        g = (np.arange(2 ** k) + 0.5) / 2 ** k
        if n == 2:
            c = g[:, None]
        else:
            a, b = np.meshgrid(g, g, indexing="ij")
            c = np.stack([a.ravel(), b.ravel()], axis=1)
        pts.append(np.hstack([c, np.full((len(c), 1), 2.0 ** (-k))]))
        w.append(np.full(len(c), 2.0 ** (-k * (n + 1))))
        gen.append(np.full(len(c), k))
    return np.vstack(pts), np.concatenate(w), np.concatenate(gen)


def plate(n, m):
    g = (np.arange(m) + 0.5) / m
    if n == 2:
        c = g[:, None]
    else:
        a, b = np.meshgrid(g, g, indexing="ij")
        c = np.stack([a.ravel(), b.ravel()], axis=1)
    return np.hstack([c, np.zeros((len(c), 1))]), np.full(len(c), 1.0 / len(c))


def P(c, l, x, m, n):
    out = np.empty(len(c))
    for i in range(0, len(c), 64):
        d = np.sqrt(((x[None, :, :] - c[i:i + 64, None, :]) ** 2).sum(axis=2))
        out[i:i + 64] = l[i:i + 64] ** n * ((l[i:i + 64, None] + d) ** (-2.0 * n) @ m)
    return out


for n, K, m, N, umax in [(2, 11, 8192, 6000, 8.5), (3, 6, 160, 3000, 5.0)]:
    print("n = %d, generations 1..%d" % (n, K))
    X, W, G = atoms(n, K)
    E, ME = plate(n, m)
    print(" nu total %.6f (1/3 in the limit)" % W.sum())
    if n == 2:
        def F(t, y):
            return t / (y * np.sqrt(t * t + y * y))
        val = F(1 - X[:, 0], X[:, 1]) - F(-X[:, 0], X[:, 1])
    else:
        def F(a, b, y):   # antiderivative of y (a^2+b^2+y^2)^(-2) in a and b
            r, s = np.sqrt(a * a + y * y), np.sqrt(b * b + y * y)
            return (a / r * np.arctan(b / r) + b / s * np.arctan(a / s)) / (2 * y)
        a1, a0, b1, b0, y = 1 - X[:, 0], -X[:, 0], 1 - X[:, 1], -X[:, 1], X[:, 2]
        val = F(a1, b1, y) - F(a0, b1, y) - F(a1, b0, y) + F(a0, b0, y)
        i = np.where(G <= 3)[0][::7]
        fine, wf = plate(3, 400)
        num = np.array([(X[j, 2] * ((fine - X[j]) ** 2).sum(axis=1) ** (-2.0) * wf).sum() for j in i])
        print(" check of the closed form of R_3 1 against a sum over 400^2 points, relative error %.1e" % np.max(np.abs(num / val[i] - 1)))
    print(" (1) generation: min R1(z_I)/2^k, contribution to ||R 1||^2, partial sum")
    tot = 0
    for k in range(1, K + 1):
        s = G == k
        c = (W[s] * val[s] ** 2).sum()
        tot += c
        print("   k=%2d  %.4f  %.4f  %.4f" % (k, (val[s] / 2.0 ** k).min(), c, tot))
    print("     norm of the matrix L^2(mu) -> L^2(nu), atoms of the generations 1..K', and norm^2/K'")
    for K2 in range(1, 8 if n == 2 else 5):
        E2, M2 = plate(n, 2 ** (K2 + 2) if n == 2 else min(2 ** (K2 + 1), 32))
        s = G <= K2
        d2 = ((X[s][:, None, :] - E2[None, :, :]) ** 2).sum(axis=2)
        A = np.sqrt(W[s])[:, None] * X[s][:, -1:] * d2 ** (-(n + 1) / 2) * np.sqrt(M2)[None, :]
        nrm = np.sqrt(np.linalg.eigvalsh(A @ A.T)[-1])
        print("     K'=%d  %.4f  %.4f" % (K2, nrm, nrm ** 2 / K2))
    print(" (2) largest P_Q(mu)P_Q(nu) found, by range of the side 2^-u")
    edges = np.linspace(-5, umax, 6)
    for lo, hi in zip(edges[:-1], edges[1:]):
        l = 2.0 ** (-rng.uniform(lo, hi, N))
        r = rng.random(N)
        base = np.where(r[:, None] < 0.3, rng.uniform(-0.5, 1.5, (N, n)), np.where(r[:, None] < 0.6, E[rng.integers(len(E), size=N)], X[rng.integers(len(X), size=N)]))
        c = base + l[:, None] * rng.normal(size=(N, n)) * np.where(rng.random(N) < 0.5, 1.0, 0.1)[:, None]
        v = P(c, l, E, ME, n) * P(c, l, X, W, n)
        j = np.argsort(v)[-8:]
        cc, ll, vv = c[j], l[j], v[j]
        for it in range(40):
            c2 = cc + ll[:, None] * rng.normal(size=(8, n)) * 0.3 * 0.9 ** it
            l2 = np.maximum(ll * np.exp(rng.normal(size=8) * 0.3 * 0.9 ** it), 2.0 ** (-umax))
            w2 = P(c2, l2, E, ME, n) * P(c2, l2, X, W, n)
            b = w2 > vv
            cc, ll, vv = np.where(b[:, None], c2, cc), np.where(b, l2, ll), np.where(b, w2, vv)
        print("   u in [%.1f,%.1f]: random %.4f, after local search %.4f, side %.2e, centre %s" % (lo, hi, v.max(), vv.max(), ll[vv.argmax()], np.round(cc[vv.argmax()], 4)))
    print(" (3) sup nu(B(x,rho))/rho^(n+1) for rho >= dist(x,E)/2")
    tree = cKDTree(X)
    sup = 0.0
    for it in range(6000):
        rho = 2.0 ** (-rng.uniform(-2, K))
        x = (X[rng.integers(len(X))] if rng.random() < 0.6 else E[rng.integers(len(E))]) + rho * rng.normal(size=n) * rng.random()
        dE = np.sqrt((np.maximum(np.maximum(-x[:-1], x[:-1] - 1), 0) ** 2).sum() + x[-1] ** 2)
        if rho >= 0.5 * dE:
            sup = max(sup, W[tree.query_ball_point(x, rho)].sum() / rho ** (n + 1))
    print("   %.3f" % sup)
    print(" (4) porosity: min over Q of max over a grid in Q of dist(a,F)/l(Q)")
    worst = (1, None)
    gsz = 40 if n == 2 else 16
    g = np.stack(np.meshgrid(*[(np.arange(gsz) + 0.5) / gsz] * n, indexing="ij"), axis=-1).reshape(-1, n)
    for it in range(4000 if n == 2 else 1500):
        l = 2.0 ** (-rng.uniform(-3, K - 5 if n == 2 else 2))
        c = rng.uniform(-0.3, 1.3, n) if rng.random() < 0.2 else np.append(rng.random(n - 1), l * rng.uniform(-1, 3))
        A = c + l * (g - 0.5)
        dE = np.sqrt((np.maximum(np.maximum(-A[:, :-1], A[:, :-1] - 1), 0) ** 2).sum(axis=1) + np.maximum(A[:, -1] - 2.0 ** (-K), 0) ** 2 + np.minimum(A[:, -1], 0) ** 2)
        d = np.minimum(dE, tree.query(A)[0])
        if d.max() / l < worst[0]:
            worst = (d.max() / l, np.append(c, l))
    print("   smallest value found %.4f at (c,l) = %s   (atoms below height 2^-%d are replaced by a solid layer)" % (worst[0], np.round(worst[1], 4), K))
