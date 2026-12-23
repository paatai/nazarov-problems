# Curated by Paata Ivanisvili
"""S_e in arbitrary linear positions: e(gK) - e(I(gK)) for smooth K with cubic/icosahedral symmetry and g = diag(s) O."""
import sys
import numpy as np
from symbody import Sym, group
from search_p5 import random_convex
from energy_test import derivs


def setup(S, c):
    h, x, f, lam = S.geom(c)
    a0, a, _ = S.section(c, -1., (h, x, f, lam))
    A, A1, A2, a11, a12, a22 = derivs(S, a0, a)
    H = 1/A
    h1, h2 = -A1/A**2, -A2/A**2
    h11 = -a11/A**2 + 2*A1*A1/A**3 + H
    h12 = -a12/A**2 + 2*A1*A2/A**3
    h22 = -a22/A**2 + 2*A2*A2/A**3 + H
    F = h11*h22 - h12**2
    y = H[:, None]*S.u + h1[:, None]*S.e1 + h2[:, None]*S.e2
    return h, x, h*f, A, y, H*F


def energies(S, D, g):
    h, x, hf, A, y, HF = D
    G, _ = group(S.name)
    d = np.linalg.det(g)
    gi = np.linalg.inv(g).T
    eK = eI = nrm = 0
    for k in G:
        gk, gik = g @ k, gi @ k
        r = np.linalg.norm(x @ gk.T, axis=1)
        q = np.linalg.norm(S.u @ gik.T, axis=1)
        r2 = np.linalg.norm(y @ gk.T, axis=1)
        eK += S.w @ (np.log(h/q)*q**-3/d) - S.w @ (np.log(r)*d*r**-3*hf)
        eI += -S.w @ (np.log(r2)*d*r2**-3*HF) - S.w @ (np.log(A*q)*q**-3/d)
        nrm += S.w @ (q**-3/d)
    m = len(G)
    return eK/m, eI/m, nrm/m


if __name__ == '__main__':
    name, L, nt = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    S = Sym(name, L, N=30)
    rng = np.random.default_rng(3)
    for t in range(nt):
        c = random_convex(S, rng, decay=rng.uniform(.8, 3.5), frac=rng.uniform(.003, .2))
        D = setup(S, c)
        out = []
        for st in (0., .1, .3, .6, 1., 1.5):
            Qm, _ = np.linalg.qr(rng.normal(size=(3, 3)))
            z = rng.normal(size=3); z -= z.mean(); z *= st/np.abs(z).max()
            g = np.diag(np.exp(z)) @ Qm
            if np.linalg.det(g) < 0:
                g[:, 0] *= -1
            eK, eI, nr = energies(S, D, g)
            out.append('%.1f: %.5f %+.2e' % (st, eK, eK - eI))
        print(name, t, ' | '.join(out))
