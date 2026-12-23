# Curated by Paata Ivanisvili
"""N121, blind reconstruction A2: direct tests of the statement (evidence only).
1  planar form: random convex Q with [-e,e] in Q in the half disc, weight r^(d-2): |centroid| <= c_d; also a local search for the maximum
2  convex hulls in R^3 that contain two antipodal points of the unit sphere and lie in the unit ball: |centroid| < c_3
3  thin bodies: |centroid| tends to c_d"""
import numpy as np
from scipy.spatial import ConvexHull
from verify_small_d import approx_h
rng = np.random.default_rng(121)
C = {d: d * float(approx_h(d).mid()) / (d + 1) for d in (3, 4, 5, 8, 20)}
gx, gw = np.polynomial.legendre.leggauss(24); gx = (gx + 1) / 2; gw = gw / 2


def cent(P, d):
    """centroid of the polygon with the vertices P (counterclockwise, P[0] = e, P[-1] = -e) for the weight r^(d-2): triangles from the origin"""
    m = 0; c = np.zeros(2)
    for A, B in zip(P[:-1], P[1:]):
        J = A[0] * B[1] - A[1] * B[0]
        s = gx[:, None]; X = (1 - s) * A + s * B; r = np.maximum(X[:, 1], 0)               # points on the edge; radial integrals are explicit
        w = J * gw * r ** (d - 2); m += w.sum() / d; c += (w[:, None] * X).sum(0) / (d + 1)
    return c / m


def poly(th, rad):
    X = np.concatenate([[[1, 0]], np.c_[rad * np.cos(th), rad * np.sin(th)], [[-1, 0]]]); H = ConvexHull(X); v = H.vertices; i = list(v).index(0); return X[np.roll(v, -i)]


for d in C:
    best = 0
    for _ in range(4000):
        n = rng.integers(1, 9); th = np.sort(rng.uniform(0, np.pi, n)); rad = np.ones(n) if rng.random() < .5 else rng.uniform(.3, 1, n) ** .3
        P = poly(th, rad); best = max(best, np.linalg.norm(cent(P, d)))
    top = 0
    for start in range(12):                                          # local search over inscribed polygons with 14 free vertices
        th = np.sort(rng.uniform(.05, np.pi - .05, 14)); val = np.linalg.norm(cent(poly(th, np.ones(14)), d)); step = .3
        while step > 1e-4:
            t2 = np.sort(np.clip(th + step * rng.normal(size=14) * (rng.random(14) < .4), 1e-6, np.pi - 1e-6)); v2 = np.linalg.norm(cent(poly(t2, np.ones(14)), d))
            if v2 > val: th, val = t2, v2
            else: step *= .985
        c = cent(poly(th, np.ones(14)), d)
        if val > top: top, arg = val, c
    print('d = %2d: c_d = %.6f; random polygons: max |centroid| = %.6f; local search: %.6f at centroid (%.4f, %.4f)' % (d, C[d], best, top, *arg))


def cent3(X):
    H = ConvexHull(X); o = X.mean(0); v = 0; c = np.zeros(3)
    for s in H.simplices:
        A = X[s] - o; w = abs(np.linalg.det(A)) / 6; v += w; c += w * (A.sum(0) / 4 + o)
    return c / v


best = 0
for _ in range(20000):
    n = rng.integers(2, 12); U = rng.normal(size=(n, 3)); q = rng.normal(size=3); q /= np.linalg.norm(q); U = U * rng.uniform(.02, 1) + q * rng.uniform(0, 2); U /= np.linalg.norm(U, axis=1)[:, None]
    p = np.array([0, 0, 1.]); best = max(best, np.linalg.norm(cent3(np.r_[U, [p, -p]])))
print('R^3, 20000 random hulls with two antipodal points: max |centroid| = %.4f < c_3 = %.4f' % (best, C[3]))
h = 4 / 3 * C[3]; q = np.sqrt(1 - h * h); arc = np.linspace(np.arcsin(h), np.pi - np.arcsin(h), 60)
for eps in (.5, .1, .01):
    X = [[0, 0, 1], [0, 0, -1]] + [[np.sin(t) * np.cos(f), np.sin(t) * np.sin(f), np.cos(t)] for t in arc for f in (-eps, eps)]
    print('thin body, half-opening %.2f: |centroid| = %.5f' % (eps, np.linalg.norm(cent3(np.array(X)))))
