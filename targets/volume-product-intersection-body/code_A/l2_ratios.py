# Curated by Paata Ivanisvili
"""L2 test on the sphere, n = 3, bodies with cubic or icosahedral symmetry (no harmonics of degree 2).
For a solution of h*A = C one has 1/h / E(1/h) - 1 = sum_{k>=4} P_k(0) f_k / f_0, f = rho^2.  Hence
 rA = Var(1/h)/E(1/h)^2 / (Var f / f_0^2) <= 9/64 = 0.1406,   rB = -Cov(f,1/h) f_0/(Var f E(1/h)) <= 5/16 = 0.3125.
Small perturbations of the ball have rA = 1/4, rB = 1/2.  Polytopes given by vertices: h = max <v,u>, rho = min over facets."""
import numpy as np
from scipy.spatial import ConvexHull
from symbody import group, triangle_rule, Sym
from search_p5 import random_convex


def ratios(rho, h, w):
    E = lambda q: w @ q
    f = rho**2
    H = 1/h
    vf = E(f*f)/E(f)**2 - 1
    return (E(H*H)/E(H)**2 - 1)/vf, -(E(f*H)/(E(f)*E(H)) - 1)/vf, vf


for name in ('O', 'I'):
    G, T = group(name)
    u, w = triangle_rule(T, 60)
    w = w/w.sum()
    rng = np.random.default_rng(1)
    pts = [('vertex type %d' % i, [T[i]]) for i in range(3)]
    for j in range(14):
        k = rng.integers(1, 4)
        P = rng.normal(size=(k, 3)); P /= np.linalg.norm(P, axis=1)[:, None]
        P *= rng.uniform(.8, 1.2, size=(k, 1))
        pts.append(('random %d orbits' % k, list(P)))
    for lab, P in pts:
        V = np.concatenate([np.einsum('gab,b->ga', G, p) for p in P])
        V = np.concatenate([V, -V])
        hull = ConvexHull(V)
        eq = hull.equations
        F = -eq[:, :3]/eq[:, 3:]
        h = (u @ V.T).max(1)
        rho = 1/(u @ F.T).max(1)
        rA, rB, vf = ratios(rho, h, w)
        print(name, '%-18s' % lab, 'rA %.4f  rB %.4f  Var f/f0^2 %.2e' % (rA, rB, vf))
