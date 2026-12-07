"""Exact (floating point) centroid, boundary centroid and mean width of convex polytopes in R^3.

Mean width of a 3-polytope: wbar = (1/(4 pi)) * sum_edges |e| * (exterior dihedral angle at e).
Edges of the Qhull triangulation lying inside a facet have exterior angle 0, so we may sum over the
triangulation.  Evidence-only numerics; single-threaded.
"""
import numpy as np
from scipy.spatial import ConvexHull


def hull_data(V):
    V = np.asarray(V, dtype=float)
    H = ConvexHull(V)
    return V, H


def centers_and_width(V):
    V, H = hull_data(V)
    p = V[H.vertices].mean(axis=0)
    vol = 0.0
    mom = np.zeros(3)
    area = 0.0
    bmom = np.zeros(3)
    normals = []
    for simp in H.simplices:
        a, b, c = V[simp]
        tv = abs(np.linalg.det(np.stack([a - p, b - p, c - p]))) / 6.0
        vol += tv
        mom += tv * (p + a + b + c) / 4.0
        cr = np.cross(b - a, c - a)
        ta = 0.5 * np.linalg.norm(cr)
        area += ta
        bmom += ta * (a + b + c) / 3.0
    for eq in H.equations:
        normals.append(eq[:3] / np.linalg.norm(eq[:3]))
    normals = np.array(normals)
    # exterior angles over triangulation edges
    total = 0.0
    seen = set()
    for i, simp in enumerate(H.simplices):
        for k in range(3):
            j = H.neighbors[i][k]
            # edge opposite vertex k of simplex i
            e = tuple(sorted(int(x) for x in np.delete(simp, k)))
            if e in seen:
                continue
            seen.add(e)
            cosang = np.clip(np.dot(normals[i], normals[j]), -1.0, 1.0)
            ang = np.arccos(cosang)
            total += np.linalg.norm(V[e[0]] - V[e[1]]) * ang
    wbar = total / (4.0 * np.pi)
    c = mom / vol
    cb = bmom / area
    return c, cb, wbar, vol, area


def diam(V):
    V = np.asarray(V, dtype=float)
    D = np.linalg.norm(V[:, None, :] - V[None, :, :], axis=-1)
    return D.max()


def width(V, u):
    s = np.asarray(V, dtype=float) @ u
    return s.max() - s.min()


def mc_mean_width(V, n=200000, seed=0):
    rng = np.random.default_rng(seed)
    U = rng.standard_normal((n, 3))
    U /= np.linalg.norm(U, axis=1, keepdims=True)
    S = np.asarray(V, dtype=float) @ U.T
    return (S.max(axis=0) - S.min(axis=0)).mean()


if __name__ == "__main__":
    cube = np.array([[x, y, z] for x in (0, 1) for y in (0, 1) for z in (0, 1)], float)
    c, cb, w, vol, ar = centers_and_width(cube)
    print("cube: c", c, "c_bd", cb, "wbar", w, "(expect 1.5), MC", mc_mean_width(cube))
    T = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]], float) / (2 * np.sqrt(2))
    c, cb, w, vol, ar = centers_and_width(T)
    print("reg. tetra edge 1: wbar", w, "expect", 3 / (2 * np.pi) * np.arccos(-1 / 3), "MC", mc_mean_width(T))
