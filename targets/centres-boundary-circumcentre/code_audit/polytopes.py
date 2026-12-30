# Curated by Paata Ivanisvili
# d = 3: maximise <b,v> (v = third axis) over convex hulls of prescribed contact points (0 in their convex hull) and N free points of the unit ball.
# Gradient ascent with the exact gradient of area and first moment; no symmetry assumed.
import sys
import numpy as np
from scipy.spatial import ConvexHull


def value_grad(P):
    H = ConvexHull(P)
    T = H.simplices; n = H.equations[:, :3]
    a, b, c = P[T[:, 0]], P[T[:, 1]], P[T[:, 2]]
    cr = np.cross(b - a, c - a); ar = 0.5 * np.linalg.norm(cr, axis=1)
    u = cr / (2 * ar[:, None] + 1e-300)
    z = (a[:, 2] + b[:, 2] + c[:, 2]) / 3
    A = ar.sum(); b3 = (ar * z).sum() / A
    G = np.zeros_like(P)
    w = (z - b3)[:, None]
    for i, (p, q) in enumerate(((b, c), (c, a), (a, b))):
        g = 0.5 * np.cross(u, q - p)            # gradient of the area with respect to the vertex opposite to pq
        np.add.at(G, T[:, i], w * g)
        np.add.at(G[:, 2], T[:, i], ar / 3)
    return b3, G / A, H


def ascend(C, N, seed, it=1500, zmin=-0.2):
    rng = np.random.default_rng(seed)
    X = rng.normal(size=(6 * N, 3)); X /= np.linalg.norm(X, axis=1)[:, None]
    X = X[X[:, 2] > 0.3][:N]
    k = len(C); best = -1; eta = 0.02
    for t in range(it):
        P = np.vstack([C, X])
        v, G, H = value_grad(P)
        if v > best: best, Pb = v, P.copy()
        g = G[k:]; m = np.zeros(len(P), bool); m[H.vertices] = True
        nn = np.linalg.norm(g, axis=1); act = nn > 0
        step = eta * (1 - t / it) + 2e-5
        X = X + step * g / (np.percentile(nn[act], 80) + 1e-300)
        dead = ~m[k:]
        if dead.any() and t < 0.8 * it:          # points inside the hull: move to a random facet barycentre, slightly outwards
            f = rng.integers(len(H.simplices), size=dead.sum())
            X[dead] = P[H.simplices[f]].mean(axis=1) + 1e-3 * H.equations[f, :3]
        r = np.linalg.norm(X, axis=1); X = np.where(r[:, None] > 1, X / np.maximum(r, 1e-300)[:, None], X)
    return best, Pb


if __name__ == '__main__':
    e = np.array([[1., 0, 0], [-1, 0, 0]])
    for N in (100, 200, 400, 800):
        v, P = ascend(e, N, 1, it=1500 if N < 800 else 2500)
        print(f'antipodal contact points at the height 0, N = {N}: {v:.5f}'); sys.stdout.flush()
    np.save('/tmp/best3.npy', P)
