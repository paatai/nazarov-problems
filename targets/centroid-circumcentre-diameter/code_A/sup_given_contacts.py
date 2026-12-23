# Curated by Paata Ivanisvili
"""Numerical lower bounds (floating point, evidence only) for
   sup |g(K)| over convex K in R^3 with P in K, K in B(0,1) and K in all balls B(p_j, D),  D = max |p_i-p_j|,
for given contact points P with 0 in conv P.  K = conv(P u {x_1,...,x_N}); the x_i are moved by projected gradient ascent
of |g|; the gradient of the centroid with respect to a vertex is exact (facet integrals)."""
import numpy as np
from scipy.spatial import ConvexHull

C3 = 0.5970828


def centroid_grad(X):
    """volume, centroid and d(centroid component along g)/dX"""
    H = ConvexHull(X); S = H.simplices; o = X[H.vertices].mean(0)
    A, B, C = X[S[:, 0]], X[S[:, 1]], X[S[:, 2]]
    N = np.cross(B - A, C - A)                      # 2*area*normal
    s = np.sign(np.einsum('ij,ij->i', N, A - o)); N *= s[:, None]
    v6 = np.einsum('ij,ij->i', N, A - o)
    V = v6.sum() / 6
    g = (v6[:, None] * (A + B + C + o)).sum(0) / 24 / V
    n = np.linalg.norm(g); v = g / n
    y = X @ v - n
    G = np.zeros_like(X)
    ya, yb, yc = y[S[:, 0]], y[S[:, 1]], y[S[:, 2]]
    t = ya + yb + yc
    for k, yk in enumerate((ya, yb, yc)):
        np.add.at(G, S[:, k], N * ((t + yk) / 24)[:, None])   # area*(..)/12, |N| = 2 area
    return V, n, v, G / V


def project(X, P, D):
    for _ in range(4):
        r = np.linalg.norm(X, axis=1); X = X / np.maximum(r, 1)[:, None]
        for p in P:
            Y = X - p; r = np.linalg.norm(Y, axis=1); X = p + Y / np.maximum(r / D, 1)[:, None]
    return X


def ascend(P, D, X, it=400, step=0.5):
    k = len(P); best = -1; Xb = X
    f_old = -1
    for i in range(it):
        Z = np.vstack([P, X])
        V, n, v, G = centroid_grad(Z)
        if n > best: best, Xb, gb = n, X.copy(), n * v
        if n < f_old - 1e-12: step *= 0.6; X = Xb.copy(); f_old = -1; Z = np.vstack([P, X]); V, n, v, G = centroid_grad(Z)
        else: step *= 1.05
        f_old = n
        if step < 1e-5: break
        X = project(X + step * G[k:], P, D)
    return best, Xb, gb


def start(P, D, v, h, N, rng, eps=None, w=None):
    """points of the sphere with height >= h; if w is given, only a strip |<x,w>| <= eps"""
    U = rng.normal(size=(40 * N, 3)); U /= np.linalg.norm(U, axis=1)[:, None]
    U = U[U @ v >= h]
    if w is not None:
        U = U - np.outer((U @ w) * (1 - eps), w); U /= np.linalg.norm(U, axis=1)[:, None]; U = U[U @ v >= h]
    return project(U[:N], P, D)


def sup(P, rng, N=45, tries=6, it=250, dirs=None):
    D = max(np.linalg.norm(p - q) for p in P for q in P)
    best = (0, None, None)
    for t in range(tries):
        if dirs is not None: v = dirs[t % len(dirs)]
        else: v = rng.normal(size=3)
        v = v / np.linalg.norm(v)
        w = np.cross(v, rng.normal(size=3)); w /= np.linalg.norm(w)
        for (h, eps) in ((0.7, 1.0), (0.75, 0.3)):
            X = start(P, D, v, h, N, rng, eps, w)
            try: b, Xb, g = ascend(P, D, X, it)
            except Exception: continue
            if b > best[0]: best = (b, g, Xb)
    return best, D


def triangle(beta, betap):
    """p2 = e1, p3 = -e1 turned by beta to one side, p1 = -e1 turned by betap to the other side"""
    return np.array([[1, 0, 0], [-np.cos(beta), np.sin(beta), 0], [-np.cos(betap), -np.sin(betap), 0]])


if __name__ == "__main__":
    rng = np.random.default_rng(1)
    print("k = 3; columns: beta, beta', D, sup|g| found, ratio to (c_3/2) D, angle of g to the plane of the triangle (deg)")
    for beta, betap in ((np.pi/3, np.pi/3), (0.8, 0.8), (0.8, 1.1), (0.6, 0.6), (0.6, 1.2), (0.4, 0.4), (0.4, 1.3), (0.3, 0.3), (0.3, 0.8), (0.2, 0.2), (0.2, 1.4), (0.1, 0.1), (0.1, 0.5), (0.1, 1.5)):
        P = triangle(beta, betap)
        dirs = [np.array(a, float) for a in ((0, 0, 1), (0, 1, 0.01), (0, -1, 0.01), (0, 1, 1), (0, -1, 1), (.4, 0, 1), (-.4, 0, 1), (.5, 1, .1), (.5, -1, .1))]
        (b, g, X), D = sup(P, rng, tries=len(dirs), dirs=dirs)
        print("%.4f %.4f  D=%.4f  %.4f  ratio %.4f   %.1f deg  g=(%.3f %.3f %.3f)" % (beta, betap, D, b, b / (C3 * D / 2), np.degrees(np.arcsin(min(1, abs(g[2]) / b))), *g), flush=True)
