# Curated by Paata Ivanisvili
"""Numerical lower bounds for Delta_4 = sup |g-o|/diam K (floating point, evidence only).
Bodies K_eps in R^4=R^2xR^2 that are thin around R^2x(R e): the height of the centroid tends to int_Q y^2/int_Q y, Q convex in
B(0,1), Q contains the contact triangle T in {y=0}, Q in {y>=0} and in the balls B(p_j,D), D = longest side of T.
Q = conv(T u {x_i}); projected gradient ascent for the x_i.  Compared with (c_4/2) D, c_4 = 0.6896424."""
import sys
import numpy as np
from scipy.spatial import ConvexHull
from sup_given_contacts import project, triangle
C4 = 0.68964236
QP = []                                        # quadrature of degree 4 on a triangle
for a, w in ((0.445948490915965, 0.223381589678011), (0.091576213509771, 0.109951743655322)):
    QP += [((1 - 2 * a, a, a), w), ((a, 1 - 2 * a, a), w), ((a, a, 1 - 2 * a), w)]


def value_grad(X):
    H = ConvexHull(X); S = H.simplices; o = X[H.vertices].mean(0); A, B, C = X[S[:, 0]], X[S[:, 1]], X[S[:, 2]]
    N = np.cross(B - A, C - A); s = np.sign(np.einsum('ij,ij->i', N, A - o)); N *= s[:, None]; V = np.einsum('ij,ij->i', N, A - o) / 6
    Y = np.stack([A[:, 2], B[:, 2], C[:, 2], np.full(len(S), o[2])], 1); m1 = (V * Y.sum(1)).sum() / 4; m2 = (V * (Y.sum(1) ** 2 + (Y ** 2).sum(1))).sum() / 20
    h = m2 / m1; G = np.zeros_like(X)
    for lam, w in QP:
        y = lam[0] * A[:, 2] + lam[1] * B[:, 2] + lam[2] * C[:, 2]; F = w * y * (y - h) / 2
        for k in range(3): np.add.at(G, S[:, k], N * (F * lam[k])[:, None])
    return h, G / m1


def best(P, rng, N=60, it=350):
    D = max(np.linalg.norm(p - q) for p in P for q in P); top = 0
    for (h0, eps) in ((0.8, 1.0), (0.85, 1.0), (0.8, 0.35), (0.85, 0.12)):
        for w in (np.array([0, 1.0, 0]), np.array([1.0, 0, 0])):
            U = rng.normal(size=(60 * N, 3)); U /= np.linalg.norm(U, axis=1)[:, None]; U[:, 2] = abs(U[:, 2]); U -= np.outer((U @ w) * (1 - eps), w); U /= np.linalg.norm(U, axis=1)[:, None]
            X = project(U[U[:, 2] >= h0][:N], P, D); b = -1; Xb = X; step = 0.5; old = -1
            for i in range(it):
                h, G = value_grad(np.vstack([P, X]))
                if h > b: b, Xb = h, X.copy()
                if h < old - 1e-12: step *= 0.6; X = Xb.copy(); h, G = value_grad(np.vstack([P, X]))
                else: step *= 1.05
                old = h
                if step < 1e-6: break
                X = project(X + step * G[3:], P, D); X[:, 2] = np.maximum(X[:, 2], 0)
            top = max(top, b)
    return top, D


if __name__ == "__main__":
    rng = np.random.default_rng(0)
    print("beta beta'  D  height/D  quotient by (c_4/2)")
    for b, bp in ((np.pi / 3, np.pi / 3), (1.0, 1.0), (1.0, 1.07), (0.9, 0.9), (0.9, 1.1), (0.8, 0.8), (0.8, 1.17), (0.6, 0.6), (0.6, 1.27), (0.4, 0.4), (0.4, 1.3), (0.2, 0.2), (0.2, 1.4), (0.1, 0.1)):
        h, D = best(triangle(b, bp), rng); print("%.3f %.3f %.4f %.4f %.4f" % (b, bp, D, h / D, h / D / (C4 / 2)), flush=True)
