"""Exact (sympy) spherical gradient and Hessian of V(x) = sum_i log|x - x_i| on S^2 at face centres and edge
midpoints of the regular tetrahedron, octahedron and icosahedron.

Formulae (x0 in S^2, t, t' unit tangent vectors at x0, c_i = x0.x_i):
  grad_S V(x0) = -P_{x0} sum_i x_i / (2(1-c_i)),
  Hess_S V(t,t') = sum_i [ (t.t') / (2(1-c_i)) - (x_i.t)(x_i.t') / (2(1-c_i)^2) ] - (N/2) t.t'.
"""
import sympy as sp
from itertools import product

phi = (1 + sp.sqrt(5)) / 2


def normalize(v):
    n = sp.sqrt(sum(c ** 2 for c in v))
    return [sp.nsimplify(c / n) if False else c / n for c in v]


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def cross(u, v):
    return [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]]


def grad_hess(x0, pts):
    N = len(pts)
    cs = [sp.simplify(dot(x0, x)) for x in pts]
    g = [sum(-x[k] / (2 * (1 - c)) for x, c in zip(pts, cs)) for k in range(3)]
    gx = dot(g, x0)
    g = [sp.simplify(g[k] - gx * x0[k]) for k in range(3)]
    return g, cs


def hess(x0, t1, t2, pts):
    N = len(pts)
    cs = [dot(x0, x) for x in pts]
    H = lambda u, v: sp.simplify(sum(dot(u, v) / (2 * (1 - c)) - dot(x, u) * dot(x, v) / (2 * (1 - c) ** 2)
                                     for x, c in zip(pts, cs)) - sp.Rational(N, 2) * dot(u, v))
    return H(t1, t1), H(t1, t2), H(t2, t2)


def solids():
    tet = [[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]
    octa = [[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]]
    ico = []
    for s1, s2 in product([1, -1], repeat=2):
        ico += [[0, s1, s2 * phi], [s1, s2 * phi, 0], [s2 * phi, 0, s1]]
    return {'tetrahedron': (tet, 'edge'), 'octahedron': (octa, 'edge'), 'icosahedron': (ico, 'edge')}


def main():
    for name, (V, _) in solids().items():
        pts = [normalize([sp.S(c) for c in v]) for v in V]
        N = len(pts)
        d2 = [sp.simplify(sum((a - b) ** 2 for a, b in zip(pts[i], pts[j]))) for i in range(N) for j in range(i + 1, N)]
        emin = min(d2, key=lambda e: float(e))
        edges = [(i, j) for i in range(N) for j in range(i + 1, N)
                 if sp.simplify(sum((a - b) ** 2 for a, b in zip(pts[i], pts[j])) - emin) == 0]
        i, j = edges[0]
        # edge midpoint and an adjacent face centre
        m = normalize([pts[i][k] + pts[j][k] for k in range(3)])
        k3 = [k for k in range(N) if (min(i, k), max(i, k)) in edges and (min(j, k), max(j, k)) in edges][0]
        f = normalize([pts[i][k] + pts[j][k] + pts[k3][k] for k in range(3)])
        print(f"{name}: N={N}, #edges={len(edges)} (3N-6={3*N-6}), #faces expected 2N-4={2*N-4}")
        for label, x0, t1 in [('edge midpoint', m, normalize([pts[i][k] - pts[j][k] for k in range(3)])),
                              ('face centre', f, None)]:
            g, cs = grad_hess(x0, pts)
            if t1 is None:
                t1 = normalize([pts[i][k] - dot(pts[i], x0) * x0[k] for k in range(3)])
            t2 = cross(x0, t1)
            h11, h12, h22 = hess(x0, t1, t2, pts)
            print(f"   {label}: grad = {[sp.nsimplify(sp.simplify(c)) for c in g]},  Hess = [[{sp.nsimplify(h11)}, {sp.nsimplify(h12)}], [*, {sp.nsimplify(h22)}]]"
                  f"  ~ ({float(h11):.6f}, {float(h12):.2e}, {float(h22):.6f})")


if __name__ == '__main__':
    main()
