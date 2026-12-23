# Curated by Paata Ivanisvili
"""Branches of (E_p) from the ball at p = -3/2: fix the amplitude s of the first harmonic, solve for p and the other coefficients."""
import sys
import numpy as np
from symbody import Sym

name, L, lead = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
S = Sym(name, L, N=int(sys.argv[4]) if len(sys.argv) > 4 else 24)
print(name, 'degrees', [int(k) for k in S.deg])
n = S.nb


def F(y, s):
    c = y.copy(); p = y[lead]; c[lead] = s
    r, lam = S.residual(c, p)
    return r, lam


def newton(y, s):
    for it in range(25):
        r, lam = F(y, s)
        if r is None:
            return y, 1., -1.
        if np.linalg.norm(r) < 1e-12:
            break
        J = np.zeros((n, n))
        for i in range(n):
            d = np.zeros(n); d[i] = 1e-6
            a, b = F(y + d, s)[0], F(y - d, s)[0]
            if a is None or b is None:
                return y, 1., -1.
            J[:, i] = (a - b)/2e-6
        y = y - np.linalg.solve(J, r)
    r, lam = F(y, s)
    return y, np.linalg.norm(r) if r is not None else 1., lam


for sgn in (1, -1):
    y = np.zeros(n); y[lead] = -1.5
    for s in sgn*np.array([1e-3, 2e-3, 3e-3, 4e-3, 5e-3, 7e-3, 9e-3, .011, .013, .015, .018, .021, .024, .027, .03]):
        y0 = y.copy()
        y, nr, lam = newton(y, s)
        c = y.copy(); c[lead] = s
        print('s %+.4f  p %.6f  residual %.1e  min radius %.4f  c' % (s, y[lead], nr, lam), np.round(c[:6], 5))
        if nr > 1e-8 or lam < 0:
            break
