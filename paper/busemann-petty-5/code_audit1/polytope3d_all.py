"""Paper audit 1: Psi_bar(K) and Psi_bar(IK) for all ten polytopes of Section 5.4 (cube, octahedron, cuboctahedron,
hexagonal prism, six random polytopes generated exactly as in santalo_3d.py), compared with the stored values in
santalo_3d.json (read from this directory if present, otherwise from ../code/).

Psi_bar(K) is exact (convex hull of +-V and its polar polytope).  For IK: section areas A(theta) are exact polygon
areas (see polytope3d_check.py); IK is approximated from inside by the convex hull of the points A(theta) theta, where
theta runs over a Fibonacci grid of N points together with dense samples of every great circle v^perp (v a vertex),
on which A is not smooth (IK has ridges there), and the pairwise intersections of these circles (corners of IK).
Without these extra samples a discrete maximum underestimates h_IK by an amount of first order in the grid spacing
(polytope3d_check.py); with them the values below change by less than 1e-4 between N = 2e5 and N = 8e5.
Run:  python3 -B polytope3d_all.py  >  polytope3d_all.txt
"""
import json
import os

import numpy as np
from scipy.spatial import ConvexHull

from polytope3d_check import VB, fibonacci, section_areas

HERE = os.path.dirname(os.path.abspath(__file__))
STORED = os.path.join(HERE, "santalo_3d.json")
if not os.path.exists(STORED):
    STORED = os.path.join(HERE, "..", "code", "santalo_3d.json")


def bodies():
    rng = np.random.default_rng(0)
    out = {"cube": np.array([[s1, s2, 1.0] for s1 in (1, -1) for s2 in (1, -1)]),
           "octahedron": np.eye(3),
           "cuboctahedron": np.array([[1, 1, 0], [1, -1, 0], [1, 0, 1], [1, 0, -1], [0, 1, 1], [0, 1, -1.0]]),
           "prism_hex": np.array([[np.cos(k * np.pi / 3), np.sin(k * np.pi / 3), 0.8] for k in range(6)])}
    for s in range(6):
        V = rng.normal(size=(int(rng.integers(5, 16)), 3)) * np.array([1, 1 + s / 3, 1 / (1 + s / 4)])
        out[f"random_polytope_{s}"] = V
    return out


def psibar_exact(P):
    hull = ConvexHull(P)
    polar = ConvexHull(hull.equations[:, :3] / -hull.equations[:, 3:])
    return hull.volume * polar.volume / VB ** 2


def edges_of(hull):
    E = set()
    for tri in hull.simplices:
        for i in range(3):
            a, b = sorted((tri[i], tri[(i + 1) % 3]))
            E.add((a, b))
    return np.array(sorted(E))


def extra_directions(Vt, M, rng):
    units = Vt / np.linalg.norm(Vt, axis=1, keepdims=True)
    out = []
    t = (np.arange(M) + 0.5) * 2 * np.pi / M
    for v in units:
        ref = np.array([1.0, 0, 0]) if abs(v[0]) < 0.9 else np.array([0, 1.0, 0])
        a = np.cross(v, ref)
        a /= np.linalg.norm(a)
        b = np.cross(v, a)
        for sgn in (1, -1):
            out.append(np.cos(t)[:, None] * a + np.sin(t)[:, None] * b + sgn * 1e-10 * v)
    corners = []
    for i in range(len(units)):
        for j in range(i + 1, len(units)):
            c = np.cross(units[i], units[j])
            if np.linalg.norm(c) > 1e-9:
                c /= np.linalg.norm(c)
                corners += [c, -c]
    corners = np.array(corners)
    out.append(corners + 1e-10 * rng.normal(size=corners.shape))
    th = np.concatenate(out)
    return th / np.linalg.norm(th, axis=1, keepdims=True)


def psibar_IK(P, N, M, rng):
    hull = ConvexHull(P)
    Vt, E = P, edges_of(hull)
    verts = P[hull.vertices]
    th = np.concatenate([fibonacci(N), extra_directions(verts, M, rng)])
    A = section_areas(th, Vt, E)
    return psibar_exact(A[:, None] * th)


if __name__ == "__main__":
    stored = json.load(open(STORED))
    rng = np.random.default_rng(12345)
    rows = []
    for name, V in bodies().items():
        P = np.concatenate([V, -V])
        pk = psibar_exact(P)
        vals = [psibar_IK(P, N, M, rng) for N, M in ((200000, 25000), (800000, 50000))]
        pl = vals[-1]
        st = stored[name]
        ratio, ratio_st = (1 - pl) / (1 - pk), (1 - st["Psi_IK"]) / (1 - st["Psi_K"])
        q, q_st = np.log(pl) / np.log(pk), st["q"]
        rows.append((name, pk, pl, ratio, q))
        print(f"{name:18s} Psi(K) exact {pk:.5f} (stored {st['Psi_K']:.5f});  Psi(IK) N=200k: {vals[0]:.6f}, "
              f"N=800k: {vals[1]:.6f} (stored {st['Psi_IK']:.5f}, difference {st['Psi_IK'] - pl:+.5f});  "
              f"margin {pl - pk:.4f} (stored {st['Psi_IK'] - st['Psi_K']:.4f});  deficit ratio {ratio:.4f} "
              f"(stored {ratio_st:.4f});  exponent {q:.4f} (stored {q_st:.4f})", flush=True)
    rnd = [r for r in rows if r[0].startswith("random")]
    print(f"random polytopes: margins between {min(r[2] - r[1] for r in rnd):.4f} and {max(r[2] - r[1] for r in rnd):.4f}")
    best = max(rows, key=lambda r: r[3])
    print(f"largest deficit ratio among the polytopes: {best[3]:.4f} ({best[0]}); largest exponent: "
          f"{max(r[4] for r in rows):.4f} ({max(rows, key=lambda r: r[4])[0]})")
