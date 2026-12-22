# Curated by Paata Ivanisvili
"""Compare K and IK for smooth bodies: volume product deficits d = -log(vol prod/ball) and energies
 e(K) = mean over the sphere of log h_K - log rho_K  (invariant under polarity)."""
import sys
import numpy as np
from symbody import Sym
from search_p5 import random_convex


def derivs(S, c0, c):
    return c0 + c @ S.B, c @ S.G1, c @ S.G2, c @ S.H11, c @ S.H12, c @ S.H22


def data(S, c):
    h, x, f, lam = S.geom(c)
    w = S.w
    r = np.linalg.norm(x, axis=1)
    volK, volKo = w @ (h*f), w @ h**-3
    ElogrK = w @ (np.log(r)*h*f/r**3)
    ElogrA = w @ np.log(h)
    a0, a, _ = S.section(c, -1., (h, x, f, lam))
    A, A1, A2, a11, a12, a22 = derivs(S, a0, a)
    H = 1/A
    h1, h2 = -A1/A**2, -A2/A**2
    h11 = -a11/A**2 + 2*A1*A1/A**3 + H
    h12 = -a12/A**2 + 2*A1*A2/A**3
    h22 = -a22/A**2 + 2*A2*A2/A**3 + H
    F = h11*h22 - h12**2
    R = np.sqrt(H**2 + h1**2 + h2**2)
    volI, volIo = w @ A**3, w @ (H*F)
    ElogRho_Lo = w @ (np.log(R)*H*F/R**3)          # mean of log rho_{L°} = - mean log h_L
    return dict(dK=-np.log(volK*volKo), dI=-np.log(volI*volIo), eK=ElogrA - ElogrK, eI=-ElogRho_Lo - w @ np.log(A), lam=lam.min(), lamI=F.min(),
                check=w @ (h*f/r**3) - 1)


if __name__ == '__main__':
    name, L, nt = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    S = Sym(name, L, N=36)
    rng = np.random.default_rng(5)
    mx = [0, 0]
    for t in range(nt):
        c = random_convex(S, rng, decay=rng.uniform(.8, 3.5), frac=rng.uniform(.003, .3))
        q = data(S, c)
        r1, r2 = q['dI']/q['dK'], q['eI']/q['eK']
        mx = [max(mx[0], r1), max(mx[1], r2)]
        if t < 12:
            print(name, 'dK %.4f dI/dK %.4f | eK %.5f eI/eK %.4f | min radius %.3f check %.1e' % (q['dK'], r1, q['eK'], r2, q['lam'], q['check']))
    print('max ratios', mx)
