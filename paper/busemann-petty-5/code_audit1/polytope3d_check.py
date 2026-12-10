"""Paper audit 1: independent recomputation of Psi_bar(IK) for the cube and the octahedron in R^3 (Section 5.4, and the
constant c_3 ~ 0.67, which is attained by the octahedron).

Section areas A(theta) = vol_2(K cap theta^perp) are computed exactly as areas of the section polygons (plane-edge
intersections, sorted by angle, shoelace formula).  IK is approximated by the convex hull P_N of the N boundary points
A(theta_j) theta_j on a spherical Fibonacci grid (an inscribed polytope, so vol(P_N) < vol(IK)), and (IK)^o by the
polar polytope P_N^o (vertices = facet normals / facet offsets, so vol(P_N^o) > vol((IK)^o)).  The products converge
like 1/N; we extrapolate from N and 4N.  The ball (A = pi) is the control.  Psi_bar(K) = 6/pi^2 exactly for both.
Run:  python3 -B polytope3d_check.py  >  polytope3d_check.txt
"""
import itertools

import numpy as np
from scipy.spatial import ConvexHull

VB = 4 * np.pi / 3


def fibonacci(N):
    i = np.arange(N) + 0.5
    z = 1 - 2 * i / N
    phi = np.pi * (1 + 5 ** 0.5) * i
    r = np.sqrt(1 - z * z)
    return np.stack([r * np.cos(phi), r * np.sin(phi), z], 1)


def solid(name):
    if name == "cube":
        V = np.array(list(itertools.product((-1, 1), repeat=3)), float)
        E = [(a, b) for a in range(8) for b in range(a + 1, 8) if np.sum(V[a] != V[b]) == 1]
    else:
        V = np.concatenate([np.eye(3), -np.eye(3)])
        E = [(a, b) for a in range(6) for b in range(a + 1, 6) if not np.allclose(V[a], -V[b])]
    return V, np.array(E)


def section_areas(theta, V, E, chunk=20000):
    out = np.empty(len(theta))
    for s in range(0, len(theta), chunk):
        th = theta[s:s + chunk]
        ref = np.where(np.abs(th[:, :1]) < 0.9, np.array([[1.0, 0, 0]]), np.array([[0, 1.0, 0]]))
        a = np.cross(th, ref)
        a /= np.linalg.norm(a, axis=1, keepdims=True)
        b = np.cross(th, a)
        d = th @ V.T                                   # (M, nV) signed heights of vertices
        da, db = d[:, E[:, 0]], d[:, E[:, 1]]          # (M, nE)
        cross = da * db < 0
        t = np.where(cross, da / np.where(cross, da - db, 1.0), np.nan)
        P = V[E[:, 0]][None] + t[..., None] * (V[E[:, 1]] - V[E[:, 0]])[None]   # (M, nE, 3)
        x = np.einsum("mek,mk->me", P, a)
        y = np.einsum("mek,mk->me", P, b)
        ang = np.where(cross, np.arctan2(y, x), np.inf)
        o = np.argsort(ang, axis=1)
        xs, ys = np.take_along_axis(x, o, 1), np.take_along_axis(y, o, 1)
        k = cross.sum(1)
        idx = np.arange(len(E))[None, :]
        nxt = np.where(idx + 1 < k[:, None], idx + 1, 0)
        xn, yn = np.take_along_axis(xs, nxt, 1), np.take_along_axis(ys, nxt, 1)
        cr = np.where(idx < k[:, None], xs * yn - xn * ys, 0.0)
        out[s:s + chunk] = 0.5 * np.nansum(cr, axis=1)
    return out


def psibar_hull(points):
    hull = ConvexHull(points)
    nrm, off = hull.equations[:, :3], -hull.equations[:, 3]
    polar = ConvexHull(nrm / off[:, None])
    return hull.volume * polar.volume / VB ** 2, hull.volume / VB, polar.volume / VB


def singular_circles(V, M):
    """Directions theta on the great circles theta^perp ni v (v a vertex), where A is not smooth and IK has ridges and
    corners; shifted off the circle by 1e-10 (A is Lipschitz) to avoid degenerate plane-vertex incidences."""
    out = []
    for v in V[: len(V) // 2]:
        v = v / np.linalg.norm(v)
        ref = np.array([1.0, 0, 0]) if abs(v[0]) < 0.9 else np.array([0, 1.0, 0])
        a = np.cross(v, ref)
        a /= np.linalg.norm(a)
        b = np.cross(v, a)
        t = (np.arange(M) + 0.5) * 2 * np.pi / M
        for sgn in (1, -1):
            th = np.cos(t)[:, None] * a + np.sin(t)[:, None] * b + sgn * 1e-10 * v
            out.append(th / np.linalg.norm(th, axis=1, keepdims=True))
    return np.concatenate(out)


if __name__ == "__main__":
    print("check: section areas of the cube for theta = (1,1,1)/sqrt3 (expect 3*sqrt(3) = 5.196152), e3+1e-9 (expect 4):",
          section_areas(np.array([[1, 1, 1.0] / np.sqrt(3), [1e-9, 2e-9, 1.0]]), *solid("cube")))
    print("check: octahedron, theta = (1,1,1)/sqrt3 (expect 3*sqrt(3)/4 = 1.299038), e3+1e-9 (expect 2):",
          section_areas(np.array([[1, 1, 1.0] / np.sqrt(3), [1e-9, 2e-9, 1.0]]), *solid("octahedron")))
    Ns = (50000, 200000, 800000)
    res = {}
    for name in ("ball", "cube", "octahedron"):
        for aug in (False, True):
            if name == "ball" and aug:
                continue
            vals = []
            for N in Ns:
                th = fibonacci(N)
                if aug:
                    th = np.concatenate([th, singular_circles(solid(name)[0], max(N // 4, 20000))])
                A = np.full(len(th), np.pi) if name == "ball" else section_areas(th, *solid(name))
                vals.append(psibar_hull(A[:, None] * th))
            ps = [v[0] for v in vals]
            ext = [(4 * ps[i + 1] - ps[i]) / 3 for i in range(len(ps) - 1)]
            res[(name, aug)] = (ps[-1], ext[-1])
            tag = "Fibonacci + singular circles" if aug else "Fibonacci points only"
            print(f"{name:11s} [{tag}] Psi_bar(IK) for N = {Ns}: " + ", ".join(f"{v:.7f}" for v in ps)
                  + "; 1/N-extrapolated: " + ", ".join(f"{v:.7f}" for v in ext), flush=True)
            print(f"{'':11s}   vol(P_N)/vol(B): " + ", ".join(f"{v[1]:.7f}" for v in vals)
                  + ";  vol(P_N^o)/vol(B): " + ", ".join(f"{v[2]:.7f}" for v in vals), flush=True)
    psiK = 6 / np.pi ** 2
    for name, paper in (("cube", 0.8103), ("octahedron", 0.7372)):
        best, ext = res[(name, True)]
        print(f"{name}: Psi_bar(K) = 6/pi^2 = {psiK:.5f}; Psi_bar(IK) = {best:.5f} (largest N, with singular circles; "
              f"extrapolated {ext:.5f}); paper {paper}; deficit ratio (1 - Psi(IK))/(1 - Psi(K)) = "
              f"{(1 - best) / (1 - psiK):.4f}; exponent log Psi(IK)/log Psi(K) = {np.log(best) / np.log(psiK):.4f}")
    print("paper: octahedron ratio 0.670 (c_3 ~ 0.67), exponent at most 0.613")
