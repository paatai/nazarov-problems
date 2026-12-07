"""Exact (floating point) functionals of convex polytopes in R^3 given by their vertices.

centroid (volume), boundary centroid (surface area), mean width (edge formula),
Steiner point (external angles = solid angles of normal cones / 4 pi), width in a direction,
and an independent evaluation of <s, e1> through the cross-section formula (claim C5).
"""
import numpy as np
from scipy.spatial import ConvexHull


def _facets(P):
    """Merge coplanar hull triangles into facets: returns list of (unit normal, offset, vertex index list)."""
    H = ConvexHull(P)
    facets = {}
    for simplex, eq in zip(H.simplices, H.equations):
        n, off = eq[:3], eq[3]
        key = None
        for k, (n2, off2, _) in facets.items():
            if np.dot(n, n2) > 1 - 1e-12 and abs(off - off2) < 1e-9 * (1 + abs(off)):
                key = k
                break
        if key is None:
            key = len(facets)
            facets[key] = (n, off, set())
        facets[key][2].update(simplex.tolist())
    return H, [(n, off, sorted(vs)) for (n, off, vs) in facets.values()]


def volume_centroid(P):
    H = ConvexHull(P)
    o = P[H.vertices].mean(axis=0)
    V, M = 0.0, np.zeros(3)
    for s in H.simplices:
        a, b, c = P[s]
        v = abs(np.dot(a - o, np.cross(b - o, c - o))) / 6
        V += v
        M += v * (a + b + c + o) / 4
    return M / V, V


def boundary_centroid(P):
    H = ConvexHull(P)
    A, M = 0.0, np.zeros(3)
    for s in H.simplices:
        a, b, c = P[s]
        ar = np.linalg.norm(np.cross(b - a, c - a)) / 2
        A += ar
        M += ar * (a + b + c) / 3
    return M / A, A


def width(P, u):
    x = P @ u
    return x.max() - x.min()


def _edges(P):
    """Edges between merged facets: dict (i,j) -> list of facet normals."""
    H, F = _facets(P)
    edge_normals = {}
    for (n, off, vs) in F:
        vs = list(vs)
        # order facet vertices cyclically
        pts = P[vs]
        cen = pts.mean(axis=0)
        e1 = pts[0] - cen
        e1 /= np.linalg.norm(e1)
        e2 = np.cross(n, e1)
        ang = np.arctan2((pts - cen) @ e2, (pts - cen) @ e1)
        order = [vs[k] for k in np.argsort(ang)]
        for k in range(len(order)):
            i, j = order[k], order[(k + 1) % len(order)]
            key = (min(i, j), max(i, j))
            edge_normals.setdefault(key, []).append(n)
    return F, edge_normals


def mean_width(P):
    _, E = _edges(P)
    tot = 0.0
    for (i, j), ns in E.items():
        assert len(ns) == 2, ns
        ext = np.arccos(np.clip(np.dot(ns[0], ns[1]), -1, 1))
        tot += np.linalg.norm(P[i] - P[j]) * ext
    return tot / (4 * np.pi)


def _solid_angle_cone(normals):
    """Solid angle of the convex cone spanned by unit vectors (assumed to be the vertices of a convex spherical polygon)."""
    N = np.array(normals)
    m = N.mean(axis=0)
    m /= np.linalg.norm(m)
    e1 = N[0] - np.dot(N[0], m) * m
    e1 /= np.linalg.norm(e1)
    e2 = np.cross(m, e1)
    ang = np.arctan2(N @ e2, N @ e1)
    N = N[np.argsort(ang)]
    tot = 0.0
    for k in range(1, len(N) - 1):
        a, b, c = N[0], N[k], N[k + 1]
        num = abs(np.dot(a, np.cross(b, c)))
        den = 1 + np.dot(a, b) + np.dot(b, c) + np.dot(c, a)
        tot += 2 * np.arctan2(num, den)
    return tot


def steiner_point(P):
    F, _ = _edges(P)
    vert_normals = {}
    for (n, off, vs) in F:
        for v in vs:
            vert_normals.setdefault(v, []).append(n)
    s = np.zeros(3)
    tot = 0.0
    for v, ns in vert_normals.items():
        om = _solid_angle_cone(ns) / (4 * np.pi)
        tot += om
        s += om * P[v]
    return s, tot


def Phi3(a):
    return 0.5 * (1 + a / np.sqrt(1 + a * a))


def steiner_x_by_sections(P, nomega=20000):
    """Claim C5 for d = 3: <s,e1> = x_min + int E_omega Phi_3(d/dt h_{K_t}(omega)) dt (K projected on [x_min, x_max])."""
    H, F = _facets(P)
    _, E = _edges(P)
    edges = list(E.keys())
    xs = np.unique(np.round(P[:, 0], 14))
    om = (np.arange(nomega) + 0.5) / nomega * 2 * np.pi
    W = np.stack([np.cos(om), np.sin(om)], axis=1)  # directions in (y,z)
    total = 0.0
    for a, b in zip(xs[:-1], xs[1:]):
        if b - a < 1e-14:
            continue
        tm = 0.5 * (a + b)
        # cross-section vertices at tm: intersections of edges spanning the slab
        pts, slopes = [], []
        for (i, j) in edges:
            p, q = P[i], P[j]
            if p[0] > q[0]:
                p, q = q, p
            if p[0] <= a + 1e-14 and q[0] >= b - 1e-14 and q[0] - p[0] > 1e-14:
                lam = (tm - p[0]) / (q[0] - p[0])
                pts.append(p[1:] + lam * (q[1:] - p[1:]))
                slopes.append((q[1:] - p[1:]) / (q[0] - p[0]))
        pts, slopes = np.array(pts), np.array(slopes)
        vals = W @ pts.T  # (nomega, npts)
        k = np.argmax(vals, axis=1)
        g = np.einsum("ij,ij->i", W, slopes[k])
        total += (b - a) * Phi3(g).mean()
    return xs[0] + total


if __name__ == "__main__":
    rng = np.random.default_rng(1)
    # sanity: cube
    C = np.array([[i, j, k] for i in (0, 1) for j in (0, 1) for k in (0, 1)], float)
    print("cube: mean width", mean_width(C), "(exact 1.5); steiner", steiner_point(C))
    # random polytopes: Steiner point by external angles vs by sections (claim C5)
    for trial in range(5):
        P = rng.normal(size=(12, 3)) * np.array([1.0, 2.0, 0.5])
        P = P[ConvexHull(P).vertices]
        s, tot = steiner_point(P)
        sx2 = steiner_x_by_sections(P)
        print(f"trial {trial}: sum ext angles={tot:.12f}  s_x(angles)={s[0]:.9f}  s_x(sections, C5)={sx2:.9f}")
