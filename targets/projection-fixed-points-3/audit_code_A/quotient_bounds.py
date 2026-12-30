# Curated by Paata Ivanisvili
# Random test of the pointwise bounds used in Section 3.9 for the reduction from dimension d to dimension 3.
# T = (X_4,...,X_d), |xi(X_p)| <= A0; pi_T: kernel span(T), pi_T e_i = e_i (i <= 3).
import numpy as np

rng = np.random.default_rng(11)
RS = 0.1


def lu(shape, lo=1e-9, hi=1.0):
    return 10 ** rng.uniform(np.log10(lo), np.log10(hi), shape) * rng.choice([-1, 1], shape)


def capdev(n, d, i, r):
    v = r * lu((n, d))
    v[:, i] = 0
    return v


def piT(devs, d):
    """devs: list over p=3..d-1 of xi(X_p) (n,d). Returns (n,3,d): pi_T e_k as columns."""
    n = devs[0].shape[0]
    K = np.zeros((n, d - 3, d))
    for a, xi in enumerate(devs):
        K[:, a, :] = xi
        K[:, a, 3 + a] = 1.0
    # pi e_p for p>=4:  sum_p' K[a,p'] pi e_p' = - K[a,:3]
    M = K[:, :, 3:]
    R = -K[:, :, :3]
    S = np.linalg.solve(M, R)                      # (n,d-3,3)
    P = np.zeros((n, 3, d))
    P[:, :, :3] = np.eye(3)
    P[:, :, 3:] = np.transpose(S, (0, 2, 1))
    return P


def app(P, x):
    return np.einsum('nij,nj->ni', P, x)


def second(a):
    return np.sort(np.abs(a), axis=1)[:, -2]


def third(a):
    return np.sort(np.abs(a), axis=1)[:, -3]


for d in (4, 5, 6):
    for A0 in (1e-2, 1e-4):
        n = 100000
        devs = []
        for p in range(3, d):
            v = lu((n, d), 1e-6, 1.0) * A0 / np.sqrt(d)
            v[:, p] = 0
            devs.append(v)
        P = piT(devs, d)
        res = {}
        # (1) x in U_i, i <= 3, and x in O
        xi = capdev(n, d, 0, RS); x = xi.copy(); x[:, 0] = 1
        y = np.abs(app(P, x)).min(1)
        res['1 cap'] = (y / (third(x) + A0 * np.linalg.norm(xi, axis=1))).max()
        q = lu((n, d)); q /= np.linalg.norm(q, axis=1, keepdims=True)
        aq = np.sort(np.abs(q), 1); sel = aq[:, -2] > RS * aq[:, -1]
        y = np.abs(app(P, q)).min(1)
        res['1 O'] = (y / (third(q) + A0))[sel].max()
        # (2) x in U_p, p = 4 (index 3)
        xi = np.where((rng.random(n) < .5)[:, None], devs[0] + capdev(n, d, 3, A0), capdev(n, d, 3, RS))
        x = xi.copy(); x[:, 3] = 1
        D = xi - devs[0]
        v = app(P, x)
        res['2 min'] = (np.abs(v).min(1) / (second(D) + A0 * np.linalg.norm(D, axis=1))).max()
        res['2 norm'] = (np.linalg.norm(v, axis=1) / np.linalg.norm(D, axis=1)).max()
        # (3) pairs in one cap U_1
        a = capdev(n, d, 0, RS); b = np.where((rng.random(n) < .5)[:, None], a + capdev(n, d, 0, RS / 10), capdev(n, d, 0, RS))
        xa, xb = a.copy(), b.copy(); xa[:, 0] = xb[:, 0] = 1
        va, vb = app(P, xa), app(P, xb)
        va, vb = va / va[:, :1], vb / vb[:, :1]
        m = np.abs(va - vb)[:, 1:].min(1)
        res['3 pair'] = (m / (second(a - b) + A0 * (np.linalg.norm(a, axis=1) + np.linalg.norm(b, axis=1)))).max()
        # (4) x in U_1, y elsewhere with image in the cap U_1(3 r_*)
        v = app(P, np.where((rng.random(n) < .5)[:, None], q, x))
        w = v / v[:, :1]
        sel = np.abs(w[:, 1:]).max(1) <= 3 * RS
        m = np.abs(va - w)[:, 1:].min(1) * np.linalg.norm(v, axis=1)
        res['4 mixed'] = (m / (np.linalg.norm(v, axis=1) * np.linalg.norm(a, axis=1) + np.abs(v).min(1)))[sel].max()
        print(d, A0, {k: round(float(r), 3) for k, r in res.items()}, 'mixed n', int(sel.sum()), flush=True)
