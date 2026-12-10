"""Corrected Psi(IK)/Psi(B) for the polytopes of code/santalo_3d.py (Section 5.4), with the conical points of IK included.

For a polytope K = conv(+-V) in R^3: exact section areas (intersection of the edges with the plane; edges of the
triangulated hull, since diagonals of facets only add points on the boundary of the section), inner hull approximation
P_m of IK on cube-sphere grids (N = 64, 128, 256) together with the directions u = a x b / |a x b| for all edges [a, b]
(u^perp contains the edge; by Lemma 2.2 these are the only directions where the section function can have a kink),
Psi(P_m) = vol(P_m) vol(P_m^o), Richardson extrapolation in N^-2.  Psi(K) = vol(K) vol(K^o) is exact.
The random polytopes are regenerated with the seed and the call order of code/santalo_3d.py; the paper's values are
read from code/santalo_3d.json for comparison.  The script is self-contained otherwise.
Run: python3 santalo3d_polytopes.py > santalo3d_polytopes.txt
"""
import sys
import os
import json
import numpy as np
from scipy.spatial import ConvexHull

HERE = os.path.dirname(os.path.abspath(__file__))
out = []


def say(s=""):
    print(s, flush=True)
    out.append(s)


def section_areas(V, E, TH):
    """Areas of conv(V) cap theta^perp for unit vectors TH (m x 3), by intersecting the edges with the plane."""
    d = TH @ V.T
    pts, valid = [], []
    for i, j in E:
        di, dj = d[:, i], d[:, j]
        cross = di * dj < 0
        s = np.where(cross, di / np.where(cross, di - dj, 1), 0)
        pts.append(V[i][None, :] + s[:, None] * (V[j] - V[i])[None, :])
        valid.append(cross)
    for i in range(len(V)):
        pts.append(np.repeat(V[i][None, :], len(TH), 0))
        valid.append(np.abs(d[:, i]) < 1e-14)
    P = np.stack(pts, 1)
    M = np.stack(valid, 1)
    a = np.where(np.abs(TH[:, :1]) < 0.9, np.array([[1.0, 0, 0]]), np.array([[0, 1.0, 0]]))
    b1 = a - np.sum(a * TH, 1, keepdims=True) * TH
    b1 /= np.linalg.norm(b1, axis=1, keepdims=True)
    b2 = np.cross(TH, b1)
    x = np.einsum("mkd,md->mk", P, b1)
    y = np.einsum("mkd,md->mk", P, b2)
    cnt = M.sum(1, keepdims=True)
    cx = np.where(M, x, 0).sum(1, keepdims=True) / cnt
    cy = np.where(M, y, 0).sum(1, keepdims=True) / cnt
    order = np.argsort(np.where(M, np.arctan2(y - cy, x - cx), np.inf), 1)
    xs, ys = np.take_along_axis(x, order, 1), np.take_along_axis(y, order, 1)
    idx = np.arange(P.shape[1])[None, :]
    nxt = np.where(idx + 1 < cnt, idx + 1, 0)
    term = np.where(idx < cnt, xs * np.take_along_axis(ys, nxt, 1) - ys * np.take_along_axis(xs, nxt, 1), 0.0)
    return 0.5 * np.abs(term.sum(1))


def cube_sphere(N):
    g = np.tan(np.pi / 4 * (2 * (np.arange(N) + 0.5) / N - 1))
    U, W = np.meshgrid(g, g)
    U, W = U.ravel(), W.ravel()
    faces = []
    for ax in range(3):
        for sg in (1, -1):
            X = np.zeros((len(U), 3))
            X[:, ax] = sg
            X[:, (ax + 1) % 3] = U
            X[:, (ax + 2) % 3] = W
            faces.append(X)
    X = np.concatenate(faces)
    return X / np.linalg.norm(X, axis=1, keepdims=True)


psiB = (4 * np.pi / 3) ** 2


def psi_K(P):
    hull = ConvexHull(P)
    eq = hull.equations
    return hull.volume * ConvexHull(eq[:, :3] / (-eq[:, 3:4])).volume / psiB


def edges_of(P):
    hull = ConvexHull(P)
    E = set()
    for s in hull.simplices:
        for i in range(3):
            a, b = sorted((s[i], s[(i + 1) % 3]))
            E.add((a, b))
    return sorted(E)


def psi_IK(P, E, N, rot):
    cones = []
    for i, j in E:
        c = np.cross(P[i], P[j])
        if np.linalg.norm(c) > 1e-12:
            cones += [c / np.linalg.norm(c), -c / np.linalg.norm(c)]
    TH = np.concatenate([cube_sphere(N) @ rot.T, np.array(cones)])
    A = np.concatenate([section_areas(P, E, TH[i:i + 20000]) for i in range(0, len(TH), 20000)])
    return psi_K(A[:, None] * TH)


rng = np.random.default_rng(0)
polys = {"cube": np.array([[s1, s2, 1.0] for s1 in (1, -1) for s2 in (1, -1)]), "octahedron": np.eye(3),
         "cuboctahedron": np.array([[1, 1, 0], [1, -1, 0], [1, 0, 1], [1, 0, -1], [0, 1, 1], [0, 1, -1.0]]),
         "prism_hex": np.array([[np.cos(k * np.pi / 3), np.sin(k * np.pi / 3), 0.8] for k in range(6)])}
for s in range(6):
    polys[f"random_polytope_{s}"] = rng.normal(size=(int(rng.integers(5, 16)), 3)) * np.array([1, 1 + s / 3, 1 / (1 + s / 4)])
paper = json.load(open(os.path.join(HERE, "..", "code", "santalo_3d.json")))
rot, _ = np.linalg.qr(np.random.default_rng(3).normal(size=(3, 3)))


def body(name):
    P = np.concatenate([polys[name], -polys[name]])
    P = P[ConvexHull(P).vertices]
    return P, edges_of(P)


if sys.argv[1:2] == ["fine"]:
    # python3 santalo3d_polytopes.py fine NAME N1 N2 ...  (single resolutions, for the bodies that converge slowly)
    name = sys.argv[2]
    P, E = body(name)
    for N in [int(a) for a in sys.argv[3:]]:
        say(f"{name:18s} N={N:4d}: Psi(P_m)/Psi(B) = {psi_IK(P, E, N, rot):.6f}")
    open(os.path.join(HERE, f"santalo3d_polytopes_fine_{name}.txt"), "w").write("\n".join(out) + "\n")
    sys.exit()
names = sys.argv[1:] or list(polys)
for name in names:
    P, E = body(name)
    pk = psi_K(P)
    v = [psi_IK(P, E, N, rot) for N in (64, 128, 256)]
    r0, r = (4 * v[1] - v[0]) / 3, (4 * v[2] - v[1]) / 3
    pp = paper[name]
    say(f"{name:18s} Psi(K) exact {pk:.5f} (paper {pp['Psi_K']:.5f});  Psi(IK): N=64 {v[0]:.6f}, N=128 {v[1]:.6f}, "
        f"N=256 {v[2]:.6f}, extrapolated {r0:.6f}, {r:.6f}")
    say(f"{'':18s} with {r:.5f}: paper {pp['Psi_IK']:.5f}, bias {pp['Psi_IK'] - r:+.4f};  margin {r - pk:.4f};  "
        f"deficit ratio {(1 - r) / (1 - pk):.3f} (paper {(1 - pp['Psi_IK']) / (1 - pp['Psi_K']):.3f});  "
        f"exponent {np.log(r) / np.log(pk):.3f} (paper {pp['q']:.3f})")
tag = "" if not sys.argv[1:] else "_" + "_".join(sys.argv[1:])
open(os.path.join(HERE, f"santalo3d_polytopes{tag}.txt"), "w").write("\n".join(out) + "\n")
