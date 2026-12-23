# Curated by Paata Ivanisvili
"""Bodies invariant under O(p)xO(q), p,q >= 2, n = p+q (Section 7 of constructor_A.md); evidence only.

theta_phi = (sin(phi) xi, cos(phi) eta); section average a(phi) = E P(t), P(t) = rho(arccos t)^{n-1},
   t^2 = s^2 sin^2 phi + (1-s^2) B,  s ~ (1-s^2)^{(n-4)/2},  B ~ Beta((q-1)/2,(p-1)/2);
curvature function f = (h+h'') (h+h' cot phi)^{p-1} (h-h' tan phi)^{q-1}.
(1) ellipsoids: f/a^{n+1} and h a are constant.   (2) strict monotonicity: if h' <= 0 then (1/a)' < 0 (loop of Problem 5).
(3) Gauss-Newton search for solutions of f = a^{n+1}, h(pi/2) = 1, from random bodies.
"""
import numpy as np
from scipy.special import roots_jacobi

rng = np.random.default_rng(8)
J = 9
m = 2 * np.arange(J + 1)
NT = 801
tab = np.linspace(0, np.pi / 2, NT)
NP = 24
phi = (np.arange(NP) + 0.5) / NP * np.pi / 2


def trig(c, p):
    e = p[..., None] * m
    return np.cos(e) @ c, -np.sin(e) @ (m * c), -np.cos(e) @ (m * m * c)


TT = [np.cos(np.outer(tab, m)), np.sin(np.outer(tab, m))]
PP = [np.cos(np.outer(phi, m)), np.sin(np.outer(phi, m))]


def nodes(p, q):
    n = p + q
    x, w = roots_jacobi(24, (n - 4) / 2, (n - 4) / 2)
    b, v = roots_jacobi(24, (p - 3) / 2, (q - 3) / 2)
    b = (1 + b) / 2
    S2, B = np.meshgrid(x ** 2, b, indexing="ij")
    W = np.outer(w / w.sum(), v / v.sum())
    return S2.ravel(), B.ravel(), W.ravel()


def table(H, H1):
    return tab + np.arctan(H1 / H), np.hypot(H, H1), np.hypot(H, H1) * H1 / H


def section(H, H1, n, nd, ph):
    beta, rad, dr = table(H, H1)
    S2, B, W = nd
    t = np.sqrt(np.clip(np.sin(ph)[:, None] ** 2 * S2 + (1 - S2) * B, 0, 1))
    b = np.arccos(t)
    i = np.clip(np.searchsorted(beta, b) - 1, 0, NT - 2)
    d = beta[i + 1] - beta[i]
    z = (b - beta[i]) / d
    r = rad[i] * (1 + 2 * z) * (1 - z) ** 2 + dr[i] * d * z * (1 - z) ** 2 + rad[i + 1] * z * z * (3 - 2 * z) + dr[i + 1] * d * z * z * (z - 1)
    return (r ** (n - 1)) @ W


def curvature(h, h1, h2, p, q, ph):
    return (h + h2) * (h + h1 / np.tan(ph)) ** (p - 1) * (h - h1 * np.tan(ph)) ** (q - 1)


for p, q in [(2, 2), (2, 3), (3, 2), (3, 3), (2, 5), (4, 4)]:
    n, nd = p + q, nodes(p, q)
    R, b = 1.25, 0.7
    qf = lambda u: R * R * np.sin(u) ** 2 + b * b * np.cos(u) ** 2
    def ell(u):
        h = np.sqrt(qf(u))
        h1 = (R * R - b * b) * np.sin(u) * np.cos(u) / h
        return h, h1, (R * R - b * b) * np.cos(2 * u) / h - h1 ** 2 / h
    Ht = ell(tab)
    a = section(Ht[0], Ht[1], n, nd, phi)
    e = ell(phi)
    r1, r2 = curvature(*e, p, q, phi) / a ** (n + 1), e[0] * a
    print("(p,q)=(%d,%d): ellipsoid: spread of f/a^(n+1) %.1e, of h*a %.1e" % (p, q, np.ptp(r1) / r1.mean(), np.ptp(r2) / r2.mean()), end="; ")
    # (2) random bodies with h' <= 0
    cnt = bad = 0
    while cnt < 100:
        c = np.zeros(J + 1)
        c[0] = 1
        c[1:6] = rng.normal(size=5) * 0.3 / (1 + np.arange(1, 6) ** 2)
        H, H1, H2 = trig(c, tab)
        if H.min() < 0.2 or (H + H2).min() < 0.02 or H1[1:-1].max() > 0:
            continue
        cnt += 1
        a = section(H, H1, n, nd, phi)
        bad += np.any(np.diff(a) <= 0)
    print("h'<=0 but a not strictly increasing: %d of %d" % (bad, cnt), end="; ")

    def residual(c):
        H, H1, H2 = TT[0] @ c, -TT[1] @ (m * c), -TT[0] @ (m * m * c)
        if H.min() < 0.05 or (H + H2).min() < 1e-3:
            return None
        h, h1, h2 = PP[0] @ c, -PP[1] @ (m * c), -PP[0] @ (m * m * c)
        f = curvature(h, h1, h2, p, q, phi)
        if f.min() <= 0:
            return None
        return np.concatenate([f ** (1 / (n + 1)) - section(H, H1, n, nd, phi), [10 * ((-1.0) ** np.arange(J + 1) @ c - 1)]])

    ok = fail = 0
    dist = start = 0
    while ok + fail < 25:
        c = np.zeros(J + 1)
        c[0] = 1
        c[1:6] = rng.normal(size=5) * 0.45 / (1 + np.arange(1, 6) ** 2)
        H, H1, H2 = trig(c, tab)
        if H.min() < 0.25 or (H + H2).min() < 0.05:
            continue
        c /= (-1.0) ** np.arange(J + 1) @ c
        c0, F, lam = c.copy(), residual(c), 1e-3
        for it in range(120):
            D = np.empty((len(F), J + 1))
            good = True
            for j in range(J + 1):
                e = np.zeros(J + 1)
                e[j] = 1e-6
                u, v = residual(c + e), residual(c - e)
                if u is None or v is None:
                    good = False
                    break
                D[:, j] = (u - v) / 2e-6
            if not good:
                break
            s = np.linalg.solve(D.T @ D + lam * np.eye(J + 1), -D.T @ F)
            G = residual(c + s)
            if G is not None and np.linalg.norm(G) < np.linalg.norm(F):
                c, F, lam = c + s, G, max(lam / 5, 1e-14)
            else:
                lam *= 6
            if np.linalg.norm(F) < 1e-9 or lam > 1e8:
                break
        if np.linalg.norm(F) < 1e-7:
            ok += 1
            dist = max(dist, np.abs(TT[0] @ c - 1).max())
            start = max(start, np.abs(TT[0] @ c0 - 1).max())
        else:
            fail += 1
    print("search: %d of %d runs converged, start max|h-1| <= %.2f, limit max|h-1| <= %.1e" % (ok, ok + fail, start, dist), flush=True)
