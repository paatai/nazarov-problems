# Curated by Paata Ivanisvili
"""Theorem B for smooth convex bodies with cubic or icosahedral symmetry (such bodies are in isotropic position); independent of p8_check_steps.py.
Support function = 1 + harmonics; surface area, volume and sections by spectral quadrature.  Prints the least quotient of the two sides."""
import numpy as np
from symbody import Sym
from search_p5 import random_convex

for name, L in (('O', 14), ('I', 24)):
    S = Sym(name, L, N=30)
    rng = np.random.default_rng(7)
    q = []
    for t in range(300):
        c = random_convex(S, rng, decay=rng.uniform(.5, 4), frac=rng.uniform(.003, .6))
        h, x, f, lam = S.geom(c)
        a0, a, _ = S.section(c, -1., (h, x, f, lam))
        A = np.pi*(a0 + a @ S.B)                      # area of the central section
        V = S.w @ f                                   # surface area / 4 pi
        vol = S.w @ (h*f)                             # E rho^3
        J = np.log(S.w @ A**4) - 4/3*np.log(S.w @ A**3)
        q.append(((np.log(V) - 2/3*np.log(vol))/J, J))
    q = np.array(q)
    i = q[:, 0].argmin()
    print(name, 'bodies', len(q), 'least quotient %.3f at J = %.2e; second order predicts %.1f (degree 4), %.1f (degree 6)' % (q[i, 0], q[i, 1], 9/1.125, 20/(8*(5/16)**2)))
