# Curated by Paata Ivanisvili
"""Random tests of Theorems 1-3 (floating point, evidence only).  All printed ratios have to be <= 1 (up to rounding; for d >= 3 in Theorem 2 up to
the error of the sampled directions)."""
import math
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import ConvexHull

rng = np.random.default_rng(3)


def inball(N, O):
    d = N.shape[1]
    r = linprog(np.r_[np.zeros(d), -1], A_ub=np.c_[N, np.ones(len(N))], b_ub=O, bounds=[(None, None)] * d + [(0, None)], method="highs")
    return r.x[:-1], r.x[-1]


def theorem1(X, Nv=300):
    """max over directions of d<b-i,v> / ((d-1)(h_K(v)-<i,v>+r))"""
    H = ConvexHull(X); d = X.shape[1]
    T = X[H.simplices]; E = T[:, 1:] - T[:, :1]
    A = np.sqrt(np.maximum(np.linalg.det(E @ E.transpose(0, 2, 1)), 0)) / math.factorial(d - 1)
    N, O = H.equations[:, :-1], -H.equations[:, -1]
    i, r = inball(N, O)
    b = (A[:, None] * T.mean(1)).sum(0) / A.sum()
    U = np.vstack([rng.normal(size=(Nv, d)), (b - i)[None], (i - b)[None], np.eye(d), -np.eye(d)])
    U /= np.linalg.norm(U, axis=1)[:, None]
    h = ((X - i) @ U.T).max(0)
    return ((b - i) @ U.T * d / ((d - 1) * (h + r))).max()


def smallest_circle(V):
    best = None
    ok = lambda c, R: (np.linalg.norm(V - c, axis=1) <= R + 1e-9).all()
    n = len(V)
    for a in range(n):
        for b in range(a):
            c = (V[a] + V[b]) / 2; R = np.linalg.norm(V[a] - c)
            if ok(c, R) and (best is None or R < best[1]): best = (c, R)
    if best: return best
    for a in range(n):
        for b in range(a):
            for e in range(b):
                M = 2 * np.array([V[b] - V[a], V[e] - V[a]])
                if abs(np.linalg.det(M)) < 1e-12: continue
                c = np.linalg.solve(M, [V[b] @ V[b] - V[a] @ V[a], V[e] @ V[e] - V[a] @ V[a]]); R = np.linalg.norm(V[a] - c)
                if ok(c, R) and (best is None or R < best[1]): best = (c, R)
    return best


def main():
    for d in (2, 3, 4):
        m = 0
        for tr in range(800 if d < 4 else 250):
            n = rng.integers(d + 1, d + 12)
            X = rng.normal(size=(n, d)) * np.exp(rng.normal(size=d) * rng.choice([0, 1, 2]))
            if tr % 2:
                t = rng.random(n); X = np.c_[t, (rng.random((n, d - 1)) - .5) * np.exp(rng.normal(size=d - 1) * 2)]; X[:, 1] *= rng.choice([.02, .1, 1])
                if d > 2: X[:, 2:] *= t[:, None]
            try: m = max(m, theorem1(X))
            except Exception: continue
        print("Theorem 1, d = %d: largest ratio %.4f" % (d, m), flush=True)
    w = dict(T2=0, T3a=0, T3b_width=0, T3b_diam=0)
    th = np.linspace(0, 2 * math.pi, 181); U = np.c_[np.cos(th), np.sin(th)]
    for tr in range(3000):
        n = rng.integers(3, 11); X = rng.normal(size=(n, 2)) * np.exp(rng.normal(size=2) * rng.choice([0, 1, 2.5]))
        if tr % 4 == 1: t = rng.uniform(0, math.pi, n); X = np.vstack([np.c_[np.cos(t), np.sin(t) * rng.choice([1, .3, .05])], [[1, 0], [-1, 0]]])
        if tr % 4 == 2: t = rng.uniform(0, 2 * math.pi, n); X = np.c_[np.cos(t), np.sin(t)]
        H = ConvexHull(X); V = X[H.vertices]
        e = np.roll(V, -1, 0) - V; a = np.arctan2(e[:, 1], e[:, 0]); s = (((a - np.roll(a, 1)) % (2 * math.pi))[:, None] * V).sum(0) / (2 * math.pi)
        i, r = inball(H.equations[:, :-1], -H.equations[:, -1]); o, R = smallest_circle(V)
        mw = np.linalg.norm(e, axis=1).sum() / math.pi; D = np.sqrt(((V[:, None] - V[None]) ** 2).sum(-1)).max(); W = (V @ U.T).max(0) - (V @ U.T).min(0)
        w["T2"] = max(w["T2"], np.linalg.norm(V - s, axis=1).max() / (mw * math.pi / 4))
        w["T3a"] = max(w["T3a"], ((s - i) @ U.T / (W / 2)).max()); w["T3b_width"] = max(w["T3b_width"], ((s - o) @ U.T / (W / 2)).max())
        w["T3b_diam"] = max(w["T3b_diam"], np.linalg.norm(s - o) * 2 * math.pi / D)
    print("Theorems 2, 3 in the plane:", {k: round(float(v), 4) for k, v in w.items()})
    for d in (3, 5):
        U = rng.normal(size=(100000, d)); U /= np.linalg.norm(U, axis=1)[:, None]; U = np.vstack([U, -U]); gam = np.abs(U).mean(); m = 0
        for tr in range(60):
            X = rng.normal(size=(rng.integers(2, 9), d)) * np.exp(rng.normal(size=d) * rng.choice([0, 1, 2])); A = U @ X.T; s = X[A.argmax(1)].mean(0)
            m = max(m, np.linalg.norm(X - s, axis=1).max() * gam / A.max(1).mean())
        print("Theorem 2, d = %d: largest ratio %.4f (sampled directions)" % (d, m))


if __name__ == "__main__":
    main()
