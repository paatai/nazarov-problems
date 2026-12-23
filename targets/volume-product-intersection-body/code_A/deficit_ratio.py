# Curated by Paata Ivanisvili
"""Largest quotient D(IK)/D(K) of Santalo deficits for smooth convex bodies in R^3 with a finite symmetry group (local value 9/16 at the ball)."""
import sys
import numpy as np
from scipy.optimize import minimize
from symbody import Sym
from search_p5 import random_convex


def deficits(S, c):
    geo = S.geom(c)
    h, x, f, lam = geo
    a0, a, _ = S.section(c, -1., geo)
    A = a0 + a @ S.B
    volK, volKo, volI = S.w @ (h*f), S.w @ h**-3., S.w @ A**3
    A1, A2 = a @ S.G1, a @ S.G2
    a11, a12, a22 = a @ S.H11, a @ S.H12, a @ S.H22
    H = 1/A
    h11 = -a11/A**2 + 2*A1*A1/A**3 + H
    h12 = -a12/A**2 + 2*A1*A2/A**3
    h22 = -a22/A**2 + 2*A2*A2/A**3 + H
    volIo = S.w @ (H*(h11*h22 - h12**2))
    return -np.log(volI*volIo), -np.log(volK*volKo), lam.min()


if __name__ == '__main__':
    name, L, N, nt = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    S = Sym(name, L, N=N)
    S2 = Sym(name, L, N=N + 14)
    rng = np.random.default_rng(3)
    best = (0, None)
    for t in range(nt):
        c0 = random_convex(S, rng, decay=rng.uniform(1.5, 3.5), frac=rng.uniform(.01, .3))

        def fun(c):
            dI, dK, lm = deficits(S, c)
            if lm < 1e-3 or dK < 1e-3:
                return 1 + max(0, 1e-3 - lm)*50 + max(0, 1e-3 - dK)*100
            return -dI/dK
        r = minimize(fun, c0, method='Nelder-Mead', options=dict(maxfev=2500, xatol=1e-5, fatol=1e-7, adaptive=True))
        dI, dK, lm = deficits(S2, r.x)
        print(name, t, 'ratio %.5f  D(K) %.4f  min radius %.4f  c %s' % (dI/dK, dK, lm, np.round(r.x[:6], 4)), flush=True)
        if dI/dK > best[0]:
            best = (dI/dK, r.x)
    print(name, 'largest quotient %.5f (9/16 = 0.5625)' % best[0], 'full c', np.round(best[1], 5).tolist())
