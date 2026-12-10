"""Paper audit 1, confirmation round: the mechanism of the grid bias for polytopes in R^3 (Section 5.4 of revision 1).

(i)  Across a great circle v^perp (v a vertex) at a generic point, the one-sided difference quotients of the section
     function A(theta) = vol_2(K cap theta^perp) on the two sides differ by O(h): A is C^1 there.  At a direction u for
     which u^perp contains an edge they differ by a nonzero amount: A has a kink there (Lemma 2.2).
(ii) Inner hull of IK from Fibonacci points together with only the directions +-(a x b)/|a x b| for the edges [a, b]
     (no samples of the circles v^perp): the products converge like 1/N to the values of the two hull computations of
     Section 5.4, so these conical points account for the first-order bias.
Run:  python3 -B conical_check.py  >  conical_check.txt
"""
import numpy as np

from polytope3d_check import fibonacci, psibar_hull, section_areas, solid


def unit(x):
    return x / np.linalg.norm(x, axis=-1, keepdims=True)


def kink(V, E, theta0, w, hs):
    rows = []
    for h in hs:
        t = np.array([-2 * h, -h, h, 2 * h])
        A = section_areas(unit(theta0[None] + t[:, None] * w[None]), V, E)
        dm, dp = (A[1] - A[0]) / h, (A[3] - A[2]) / h
        rows.append((h, dm, dp, dp - dm))
    return rows


if __name__ == "__main__":
    hs = (1e-2, 3e-3, 1e-3, 3e-4)
    cases = []
    V, E = solid("cube")
    v = unit(np.array([1.0, 1.0, 1.0]))
    th0 = unit(np.cross(v, unit(np.array([0.3, -0.7, 0.2]))))
    cases.append(("cube, across the circle v^perp, v = (1,1,1)", V, E, th0, v))
    u = unit(np.array([1.0, -1.0, 0.0]))
    cases.append(("cube, at u = (1,-1,0)/sqrt2 (u^perp contains two edges), w = e3", V, E, u, np.array([0, 0, 1.0])))
    cases.append(("cube, at u = (1,-1,0)/sqrt2, w = (1,1,0)/sqrt2", V, E, u, unit(np.array([1.0, 1.0, 0.0]))))
    V, E = solid("octahedron")
    th0 = np.array([0.0, np.cos(0.4), np.sin(0.4)])
    cases.append(("octahedron, across the circle e1^perp at (0, cos 0.4, sin 0.4)", V, E, th0, np.array([1.0, 0, 0])))
    w = unit(np.array([1.0, 0.37, 0.0]))
    cases.append(("octahedron, at u = e3 (u^perp contains four edges), w = (1, 0.37, 0)/|.|", V, E,
                  np.array([0, 0, 1.0]), w))
    for name, V, E, th0, w in cases:
        print(name)
        for h, dm, dp, d in kink(V, E, th0, w, hs):
            print(f"   h = {h:.0e}:  left slope {dm:+.8f}, right slope {dp:+.8f}, difference {d:+.3e}")
    print()
    for name, ref in (("cube", 0.80622), ("octahedron", 0.72900)):
        V, E = solid(name)
        U = unit(np.cross(V[E[:, 0]], V[E[:, 1]]))
        U = np.unique(np.round(np.concatenate([U, -U]), 12), axis=0)
        # exactly at these directions the plane passes through vertices and the edge-crossing area formula
        # degenerates; A is Lipschitz, so a shift by 1e-10 changes A(u) u by O(1e-10)
        U = unit(U + 1e-10 * unit(np.array([0.31, -0.52, 0.79])))
        print(f"{name}: A at the edge-plane normals: " + ", ".join(f"{a:.6f}" for a in section_areas(U, V, E)[:4]))
        vals = []
        for N in (25000, 100000, 400000):
            th = np.concatenate([fibonacci(N), U])
            vals.append(psibar_hull(section_areas(th, V, E)[:, None] * th)[0])
        ext = (4 * vals[-1] - vals[-2]) / 3
        print(f"{name:11s} Fibonacci + {len(U)} edge-plane normals, N = 25k, 100k, 400k: "
              + ", ".join(f"{x:.6f}" for x in vals) + f";  successive differences {vals[0] - vals[1]:.2e}, "
              f"{vals[1] - vals[2]:.2e};  1/N-extrapolated {ext:.6f}  (Section 5.4: {ref:.5f})", flush=True)
