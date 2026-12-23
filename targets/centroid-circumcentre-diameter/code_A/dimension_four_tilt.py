# Curated by Paata Ivanisvili
"""Dimension four, three contact points (floating point, lower bounds, evidence only).  Bodies in R^4=R^2xR^2 that are thin around R^2x(R e):
|g| = |int_Q x y dx|/int_Q y dx, Q convex in B(0,1) and in {y>=0}, Q contains the contact triangle T in {y=0} and lies in the balls B(p_j,D).
Projected gradient ascent of |g| (all directions of g are allowed), several starts for each triangle."""
import numpy as np
from scipy.spatial import ConvexHull
from sup_given_contacts import project, triangle
from dimension_four import QP, C4


def value_grad(X):
    H = ConvexHull(X); S = H.simplices; o = X[H.vertices].mean(0); A, B, C = X[S[:, 0]], X[S[:, 1]], X[S[:, 2]]
    N = np.cross(B - A, C - A); s = np.sign(np.einsum('ij,ij->i', N, A - o)); N *= s[:, None]; V = np.einsum('ij,ij->i', N, A - o) / 6
    T = np.stack([A, B, C, np.broadcast_to(o, A.shape)], 1); Y = T[:, :, 2]; m = (V * Y.sum(1)).sum() / 4
    g = (V[:, None] * (T.sum(1) * Y.sum(1)[:, None] + (T * Y[:, :, None]).sum(1))).sum(0) / 20 / m; n = np.linalg.norm(g); v = g / n; G = np.zeros_like(X)
    for lam, w in QP:
        x = lam[0] * A + lam[1] * B + lam[2] * C; F = w * x[:, 2] * (x @ v - n) / 2
        for k in range(3): np.add.at(G, S[:, k], N * (F * lam[k])[:, None])
    return n, g, G / m


def best(P, rng, N=70, it=400, starts=10):
    D = max(np.linalg.norm(p - q) for p in P for q in P); top = (0, None)
    for t in range(starts):
        v = np.array([0, 0, 1.0]) + (0 if t == 0 else .5) * np.r_[rng.normal(size=2), 0]; v /= np.linalg.norm(v); eps = (1, 1, .4, .15)[t % 4]
        w = np.cross(v, rng.normal(size=3)); w /= np.linalg.norm(w); U = rng.normal(size=(80 * N, 3)); U /= np.linalg.norm(U, axis=1)[:, None]; U = U[U @ v >= .5]
        U -= np.outer((U @ w) * (1 - eps), w); U /= np.linalg.norm(U, axis=1)[:, None]; U = U[(U[:, 2] > 0) & (U @ v >= .84)][:N]; X = project(U, P, D); b = -1; step = .5; old = -1; Xb = X; gb = None
        for i in range(it):
            n, g, G = value_grad(np.vstack([P, X]))
            if n > b: b, Xb, gb = n, X.copy(), g
            if n < old - 1e-12: step *= .6; X = Xb.copy(); n, g, G = value_grad(np.vstack([P, X]))
            else: step *= 1.05
            old = n
            if step < 1e-6: break
            X = project(X + step * G[3:], P, D); X[:, 2] = np.maximum(X[:, 2], 0)
        if b > top[0]: top = (b, gb)
    return top[0], top[1], D


if __name__ == "__main__":
    rng = np.random.default_rng(4); print("beta beta'  D   |g|/D / (c_4/2)   angle between g and the plane of T (deg)")
    for b, bp in ((np.pi / 3, np.pi / 3), (1.0, 1.0), (1.02, 1.06), (0.9, 1.0), (0.8, 0.9), (0.6, 0.7), (0.3, 0.3)):
        h, g, D = best(triangle(b, bp), rng); print("%.3f %.3f %.4f  %.4f  %.1f" % (b, bp, D, h / D / (C4 / 2), np.degrees(np.arcsin(min(1, g[2] / h)))), flush=True)
