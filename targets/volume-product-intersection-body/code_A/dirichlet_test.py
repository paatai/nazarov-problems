# Curated by Paata Ivanisvili
"""Dirichlet energies on the sphere: N_h = E|grad log h_K|^2, N_rho = E|grad log rho_K|^2, N_A = E|grad log A_K|^2 (n = 3).
Equality N_A = N_h for solutions of h*A = C.  In the plane N_h = N_rho for every convex body."""
import sys
import numpy as np
from symbody import Sym
from search_p5 import random_convex


def nums(S, c):
    h, x, f, lam = S.geom(c)
    w = S.w
    g2 = (c @ S.G1)**2 + (c @ S.G2)**2
    Nh = w @ (g2/h**2)
    r = np.linalg.norm(x, axis=1)
    Nr = w @ (g2/h**2*h*f/r**3)
    a0, a, _ = S.section(c, -1., (h, x, f, lam))
    A = a0 + a @ S.B
    NA = w @ (((a @ S.G1)**2 + (a @ S.G2)**2)/A**2)
    return Nh, Nr, NA, lam.min()


if __name__ == '__main__':
    name, L, nt = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    S = Sym(name, L, N=40)
    rng = np.random.default_rng(7)
    res = []
    for t in range(nt):
        c = random_convex(S, rng, decay=rng.uniform(.5, 4), frac=rng.uniform(.002, .4))
        Nh, Nr, NA, lam = nums(S, c)
        res.append((NA/Nh, Nh/Nr, NA/Nr, lam, c[:3]))
    res.sort(key=lambda q: -q[0])
    for q in res[:6] + res[-3:]:
        print(name, 'N_A/N_h %.4f  N_h/N_rho %.4f  N_A/N_rho %.4f  min radius %.3f' % q[:4], np.round(q[4], 4))
    print('range of N_h/N_rho', min(q[1] for q in res), max(q[1] for q in res))
