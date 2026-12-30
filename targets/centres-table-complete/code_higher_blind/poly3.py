# Curated by Paata Ivanisvili
# Convex polytopes in R^3 (hull of points): Steiner point, centroid of the boundary, centroid, mean width, circumcentre.
import numpy as np
from scipy.spatial import ConvexHull
def data(P):
    H = ConvexHull(P); T = H.simplices.copy(); nor = H.equations[:, :3]
    c0 = P[H.vertices].mean(0); A = B = C = None
    a, b, c = P[T[:, 0]], P[T[:, 1]], P[T[:, 2]]
    ar = np.linalg.norm(np.cross(b - a, c - a), axis=1) / 2; S = ar.sum(); cb = (ar[:, None] * (a + b + c) / 3).sum(0) / S
    v = np.abs(np.einsum('ij,ij->i', a - c0, np.cross(b - c0, c - c0))) / 6; V = v.sum(); cv = (v[:, None] * (a + b + c + c0) / 4).sum(0) / V
    # edges: exterior angles between neighbouring facets
    M = 0.; ang = np.zeros(len(P)); nb = H.neighbors
    for i in range(len(T)):
        for k in range(3):
            j = nb[i, k]
            if j > i:
                e = np.delete(T[i], k); th = np.arctan2(np.linalg.norm(np.cross(nor[i], nor[j])), nor[i] @ nor[j]); M += np.linalg.norm(P[e[0]] - P[e[1]]) * th
    w = M / (4 * np.pi)
    # solid angles of the normal cones: 2 pi - sum of the face angles at the vertex
    fa = np.zeros(len(P))
    for t in T:
        for k in range(3):
            x, y, z = P[t[k]], P[t[(k + 1) % 3]], P[t[(k + 2) % 3]]; u1, u2 = y - x, z - x
            fa[t[k]] += np.arctan2(np.linalg.norm(np.cross(u1, u2)), u1 @ u2)
    ex = np.zeros(len(P)); ex[H.vertices] = 2 * np.pi - fa[H.vertices]; s = (ex[:, None] * P).sum(0) / (4 * np.pi)
    assert abs(ex.sum() - 4 * np.pi) < 1e-6
    return dict(cb=cb, cv=cv, s=s, w=w, S=S, V=V, H=H)
if __name__ == '__main__':
    import sys
    rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1); best = (0, None)
    def ratio(P):
        try: d = data(P)
        except Exception: return -1
        return np.linalg.norm(d['s'] - d['cb']) / d['w'] * 3
    for start in range(int(sys.argv[2]) if len(sys.argv) > 2 else 12):
        n = int(rng.integers(4, 12)); P = rng.normal(size=(n, 3)) * np.exp(rng.normal(size=3)); r = ratio(P); st = .3
        for it in range(3000):
            Q = P + rng.normal(size=P.shape) * st * np.abs(P).max() * (rng.random((n, 1)) < .4); q = ratio(Q)
            if q > r: P, r = Q, q
            elif it % 100 == 99: st = max(st * .8, 1e-4)
        ev = np.linalg.svd(P - P.mean(0))[1]; print('start', start, 'n', n, ' 3|s-c(bd)|/wbar =', round(r, 5), ' singular values', np.round(ev / ev[0], 4), flush=True)
