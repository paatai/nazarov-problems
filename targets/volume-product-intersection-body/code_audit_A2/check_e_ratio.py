"""e(K)/||grad phi||^2 for polytopes in R^3 with inscribed unit ball and many small facets (dual of a geodesic icosahedron, almost regular hexagons).
By hand, flat model with a hexagonal lattice: 2/5, not 1/2.  So e(K) = (1/2)||grad phi||^2 (1+o(1)) is false for non-smooth bodies near the ball."""
import numpy as np
from scipy.spatial import ConvexHull
g = (1 + 5 ** .5) / 2
V = np.array([[0, s, t * g] for s in (1, -1) for t in (1, -1)] + [[s, t * g, 0] for s in (1, -1) for t in (1, -1)] + [[t * g, 0, s] for s in (1, -1) for t in (1, -1)], float)
V /= np.linalg.norm(V[0])
un = lambda X: X / np.linalg.norm(X, axis=-1, keepdims=True)
F = ConvexHull(V).simplices
rng = np.random.default_rng(2)
for m in (4, 8, 16, 32):
    P = []
    for a, b, c in F:
        for i in range(m + 1):
            for j in range(m + 1 - i): P.append((i * V[a] + j * V[b] + (m - i - j) * V[c]) / m)
    P = un(np.unique(np.round(np.array(P), 10), axis=0))                     # facet normals, K = {<x,p> <= 1}
    H = ConvexHull(P); n = H.equations[:, :3]; Q = n / -H.equations[:, 3:]     # vertices of K
    e = g2 = 0.; N = 0
    for _ in range(12):
        w = un(rng.normal(size=(20000, 3)))
        c = (w @ P.T).max(1)
        h = (w @ Q.T).max(1) if len(Q) < 6000 else np.concatenate([(x @ Q.T).max(1) for x in np.array_split(w, 10)])
        e += np.sum(np.log(h) + np.log(c)); g2 += np.sum(1 / c ** 2 - 1); N += len(w)
    print(f"{len(P):6d} facets: roundness {np.log(np.linalg.norm(Q,axis=1).max())/2:.5f}, e(K)/||grad phi||^2 = {e/g2:.4f}")
