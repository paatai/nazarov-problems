"""Check of the sentence added to Section 7 in revision 2 (line 497): for a polytope K in R^3 the section function A_K
is differentiable at every u for which u^perp contains no edge, in particular on the great circles v^perp (v a vertex)
away from the edge directions, while it has a kink in every direction when u^perp contains an edge (Lemma 2.2).

Part 1: exact section areas (convex hull of the points where the plane meets the segments between vertices; own code),
  one-sided directional derivatives A'(u;w) and A'(u;-w) by Richardson extrapolation of one-sided difference quotients.
  Differentiability at u means A'(u;w) + A'(u;-w) = 0 for all w in u^perp.
Part 2: the circle samples of polytope3d_check.py are taken at the parameters (k + 1/2) 2 pi / M; the distance from the
  edge directions (the conical points of IK) to the nearest sample, for the values of M used there.
Part 3: the effect of that distance: Psi(IK)/Psi(B) of polytope3d_check.py (Fibonacci points and circle samples) with
  and without the exact edge directions added, using the routines of ../code/polytope3d_check.py unchanged.
Run: python3 ridge_check.py  ->  ridge_check.txt
"""
import os
import sys
from itertools import combinations, product

import numpy as np
from scipy.spatial import ConvexHull

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "code"))
import polytope3d_check as pc

out = []


def say(s=""):
    print(s, flush=True)
    out.append(s)


def frame(u):
    ref = np.array([1.0, 0, 0]) if abs(u[0]) < 0.9 else np.array([0, 1.0, 0])
    a = np.cross(u, ref)
    a /= np.linalg.norm(a)
    return a, np.cross(u, a)


def area(V, x):
    nx = np.linalg.norm(x)
    th = x / nx
    s = V @ th
    pts = [V[i] for i in range(len(V)) if s[i] == 0.0]
    for i, j in combinations(range(len(V)), 2):
        if s[i] * s[j] < 0:
            t = s[i] / (s[i] - s[j])
            pts.append(V[i] + t * (V[j] - V[i]))
    P = np.array(pts)
    a, b = frame(th)
    return ConvexHull(np.c_[P @ a, P @ b]).volume / nx


def one_sided(V, u, w, h0=1e-3, levels=6):
    g0 = area(V, u)
    D = [[(area(V, u + h * w) - g0) / h for h in h0 / 2 ** np.arange(levels)]]
    for m in range(1, levels):
        D.append([(2 ** m * D[-1][i + 1] - D[-1][i]) / (2 ** m - 1) for i in range(len(D[-1]) - 1)])
    return D[-1][-1]


def edges_of(V):
    hull = ConvexHull(V)
    E = set()
    for simp in hull.simplices:
        for i, j in combinations(sorted(simp), 2):
            E.add((i, j))
    # merge coplanar triangles: keep only segments that are edges of the polytope (not diagonals of a facet)
    eq = hull.equations
    keep = []
    for i, j in E:
        on = [k for k in range(len(eq)) if abs(eq[k, :3] @ V[i] + eq[k, 3]) < 1e-9 and abs(eq[k, :3] @ V[j] + eq[k, 3]) < 1e-9]
        normals = {tuple(np.round(eq[k, :3], 9)) for k in on}
        if len(normals) >= 2:
            keep.append((i, j))
    return keep


def report(name, V, u, ws, label):
    # steps stay below 5% of the angular distance from u to the nearest plane v^perp not containing u, so the
    # difference quotients see only the singularity at u itself
    dist = np.abs(V @ u) / np.linalg.norm(V, axis=1)
    h0 = min(1e-3, 0.05 * dist[dist > 1e-9].min())
    sums = []
    for w in ws:
        w = w - (w @ u) * u
        w /= np.linalg.norm(w)
        dp, dm = one_sided(V, u, w, h0), one_sided(V, u, -w, h0)
        sums.append(dp + dm)
    say(f"  {name:15s} {label:44s} h0 = {h0:.1e}; A'(u;w)+A'(u;-w) for {len(ws)} w: "
        + ", ".join(f"{s:+.2e}" for s in sums))
    return sums


cube = np.array(list(product((-1.0, 1.0), repeat=3)))
octa = np.concatenate([np.eye(3), -np.eye(3)])
rng = np.random.default_rng(7)
X = rng.normal(size=(9, 3))
X = X / np.linalg.norm(X, axis=1, keepdims=True) * rng.uniform(0.8, 1.2, size=(9, 1))
rand = np.concatenate([X, -X])
rand = rand[ConvexHull(rand).vertices]

say("Part 1. One-sided directional derivatives of the section function (exact areas, Richardson-extrapolated).")
say("  Zero sum = differentiable at u.  'circle' = u on a great circle v^perp, u^perp containing no edge.")
gen = [np.array([1.0, 0.3, -0.2]), np.array([-0.4, 1.0, 0.7]), np.array([0.2, -0.5, 1.0])]
worst_circle, least_edge = 0.0, np.inf
for name, V in (("cube", cube), ("octahedron", octa), ("random polytope", rand)):
    E = edges_of(V)
    v = V[0] / np.linalg.norm(V[0])
    a, b = frame(v)
    for alpha in (0.37, 1.91, 4.4):
        u = np.cos(alpha) * a + np.sin(alpha) * b
        dots = np.abs(V @ u)
        assert not any(dots[i] < 1e-9 and dots[j] < 1e-9 for i, j in E)
        s = report(name, V, u, [v] + gen, f"circle v^perp, alpha = {alpha}")
        worst_circle = max(worst_circle, max(abs(x) for x in s))
    eq = ConvexHull(V).equations
    for i, j in E[:3]:
        ue = np.cross(V[i], V[j])
        ue /= np.linalg.norm(ue)
        nr = [eq[k, :3] for k in range(len(eq)) if max(abs(eq[k, :3] @ V[i] + eq[k, 3]), abs(eq[k, :3] @ V[j] + eq[k, 3])) < 1e-9]
        ang = max(np.degrees(np.arccos(np.clip(p @ q, -1, 1))) for p in nr for q in nr)
        s = report(name, V, ue, gen, f"edge direction (edge {i}-{j}, normals {ang:.1f} deg)")
        least_edge = min(least_edge, min(-x for x in s))
say(f"  largest |sum| at circle points: {worst_circle:.1e};  smallest -sum at edge directions: {least_edge:.3f}")
say("  (the kink at an edge direction shrinks with the angle between the outer normals of the two facets at the edge)")

say()
say("Part 2. Distance from the edge directions to the circle samples of polytope3d_check.py, t = (k + 1/2) 2 pi / M.")
for name in ("cube", "octahedron"):
    V, E = pc.solid(name)
    cones = []
    for i, j in E:
        c = np.cross(V[i], V[j])
        cones += [c / np.linalg.norm(c), -c / np.linalg.norm(c)]
    cones = np.array(cones)
    row = []
    for M in (20000, 50000, 200000):
        worst = 0.0
        for c in cones:
            best = np.inf
            for v in V[: len(V) // 2]:
                v = v / np.linalg.norm(v)
                if abs(c @ v) > 1e-12:
                    continue
                ref = np.array([1.0, 0, 0]) if abs(v[0]) < 0.9 else np.array([0, 1.0, 0])
                a = np.cross(v, ref)
                a /= np.linalg.norm(a)
                b = np.cross(v, a)
                tc = np.arctan2(c @ b, c @ a) % (2 * np.pi)
                x = tc * M / (2 * np.pi) - 0.5
                best = min(best, abs(x - np.round(x)) * 2 * np.pi / M)
            worst = max(worst, best)
        row.append(f"M = {M}: {worst:.3e} rad (pi/M = {np.pi / M:.3e})")
    say(f"  {name:11s} {len(cones)} edge directions, largest distance to the nearest sample: " + "; ".join(row))

say()
say("Part 3. Psi(IK)/Psi(B) as in polytope3d_check.py (Fibonacci points and circle samples), and with the exact edge")
say("  directions added.")
for N in (50000, 200000):
    for name in ("cube", "octahedron"):
        V, E = pc.solid(name)
        th = np.concatenate([pc.fibonacci(N), pc.singular_circles(V, max(N // 4, 20000))])
        cones = []
        for i, j in E:
            c = np.cross(V[i], V[j])
            cones += [c / np.linalg.norm(c), -c / np.linalg.norm(c)]
        cones = np.array(cones) + 1e-12 * rng.normal(size=(len(cones), 3))
        cones /= np.linalg.norm(cones, axis=1, keepdims=True)
        A = pc.section_areas(th, V, E)
        p0 = pc.psibar_hull(A[:, None] * th)[0]
        th2 = np.concatenate([th, cones])
        A2 = pc.section_areas(th2, V, E)
        p1 = pc.psibar_hull(A2[:, None] * th2)[0]
        say(f"  N = {N:6d}, {name:10s}: as in polytope3d_check.py {p0:.7f}; with the edge directions {p1:.7f}; "
            f"difference {p0 - p1:.1e}")

open(os.path.join(HERE, "ridge_check.txt"), "w").write("\n".join(out) + "\n")
