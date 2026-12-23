# Curated by Paata Ivanisvili
"""Numerical checks for blind_reconstruction_A7.md (evidence only; no proof uses them).

1  the walk of Section 2 (Statement 1), n = 3, 4, 5, 6: v(z) rho(z)^2 D^(n-2) is bounded from
   above and below, uniformly in epsilon and in the inner scale of delta
2  the walk of Section 3 (Statement 2), n = 3, 4, 5, 6: visits of B(y,t) times (d/t)^(n-2),
   uniformly in the number of points and in t/d

Small balls are rarely visited, so the walk is simulated with splitting: when a walker comes for
the first time within the distance 2^-k of the target set, it is replaced by 2^(n-2) copies with
2^-(n-2) times its weight. The weighted counts are unbiased.
"""
import numpy as np
from math import gamma, pi

rng = np.random.default_rng(7)


def ball(m, n):
    v = rng.normal(size=(m, n))
    v /= np.linalg.norm(v, axis=1)[:, None]
    return v * (rng.random(m) ** (1 / n))[:, None]


def vol(n):
    return pi ** (n / 2) / gamma(n / 2 + 1)


def split(X, W, lev, dist, kmax):
    new = np.clip(np.floor(-np.log2(np.maximum(dist, 1e-12))), 0, kmax).astype(int)
    up = np.maximum(new - lev, 0)
    copies = 2 ** ((X.shape[1] - 2) * up)
    W = W / copies
    lev = np.maximum(lev, new)
    return np.repeat(X, copies, axis=0), np.repeat(W, copies), np.repeat(lev, copies)


print("== 1. Statement 1: D = 1, x = 0, delta(z) = max(|z - y0|, s), |y0| = 2.5; shells around y0")
for n in (3, 4, 5, 6):
    for eps, s in ((0.5, 0.2), (0.5, 0.05), (0.25, 0.1)):
        N = 20000
        y0 = np.zeros(n)
        y0[0] = 2.5
        X, W, lev = ball(N, n), np.ones(N), np.zeros(N, int)
        kmax = int(np.ceil(-np.log2(s)))
        edges = np.array([0.0] + [s * 2.0 ** k for k in range(0, 12)])
        edges = edges[edges <= 0.5]
        cnt, w = np.zeros(len(edges) - 1), np.zeros(len(edges) - 1)
        while len(X):
            X, W, lev = split(X, W, lev, np.linalg.norm(X - y0, axis=1), kmax)
            r = np.linalg.norm(X - y0, axis=1)
            rho = eps * np.maximum(r, s)
            k = np.searchsorted(edges, r, side="right") - 1
            ok = k < len(cnt)
            np.add.at(w, k[ok], W[ok] * rho[ok] ** 2)
            np.add.at(cnt, k[ok], 1)
            X = X + rho[:, None] * ball(len(X), n)
            keep = np.linalg.norm(X, axis=1) < 11
            X, W, lev = X[keep], W[keep], lev[keep]
        val = w / N / (vol(n) * (edges[1:] ** n - edges[:-1] ** n))
        print(f"n = {n}, eps = {eps}, s = {s}: mean of v rho^2 D^(n-2) on the shells: "
              + ", ".join(f"{a:.4f}" for a in val) + f"   (counts {int(cnt.min())} to {int(cnt.max())})", flush=True)


def separated(m, sep, n):
    P = []
    for p in ball(60 * m, n):
        if all(np.linalg.norm(p - q) >= sep for q in P):
            P.append(p)
            if len(P) == m:
                break
    return np.array(P)


print("== 2. Statement 2: d = 1, Lambda = 1 (L = 3), start uniform on B(0,2)")
for n in (3, 4, 5, 6):
    for m, t in ((1, 0.08), (1, 0.02), (20, 0.08)):
        Y = separated(m, 6 * t, n)
        N = 20000 if len(Y) == 1 else 8000
        X, W, lev = 2 * ball(N, n), np.ones(N), np.zeros(N, int)
        kmax = int(np.ceil(-np.log2(t)))
        vis, cnt = np.zeros(len(Y)), np.zeros(len(Y))
        near = lambda X: np.min(np.stack([np.linalg.norm(X - y, axis=1) for y in Y]), axis=0)
        while len(X):
            X, W, lev = split(X, W, lev, near(X), kmax)
            dist = np.stack([np.linalg.norm(X - y, axis=1) for y in Y])
            idx = dist.argmin(axis=0)
            dl = dist[idx, np.arange(len(X))]
            ins = dl <= t
            np.add.at(vis, idx[ins], W[ins])
            np.add.at(cnt, idx[ins], 1)
            rho = np.where(dl > 2 * t, dl / 2, np.where(ins, t, 3 * t))
            X = X + rho[:, None] * ball(len(X), n)
            if ins.any():
                X[ins] += t * ball(int(ins.sum()), n)
            keep = np.linalg.norm(X, axis=1) < 8
            X, W, lev = X[keep], W[keep], lev[keep]
        q = vis / N * t ** (2 - n)
        print(f"n = {n}, #Y = {len(Y)}, t = {t}: visits of B(y,t) times (d/t)^(n-2): mean {q.mean():.4f}, min {q.min():.4f}, max {q.max():.4f}"
              f"   (counts {int(cnt.min())} to {int(cnt.max())})", flush=True)
