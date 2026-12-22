# Curated by Paata Ivanisvili
"""Unit ball cut by planes at distance cos(theta) with normals in an orbit (icosahedral / cubic group).
phi = log rho, psi = log h, a = log A (A = section area / pi).  Spectral data and the size of the residual H = psi + a of Problem 5."""
import sys
import numpy as np
from symbody import Sym, group


def orbit(G, n):
    n = np.array(n, float)/np.linalg.norm(n)
    N = []
    for g in G:
        m = g @ n
        if not any(np.abs(m - q).max() < 1e-9 for q in N):
            N.append(m)
    return np.array(N)


def cut(N, th):
    """radial and support functions of B cut by {<x,n> <= cos th} (disjoint facets)"""
    c = np.cos(th)

    def rho(w):
        return np.minimum(1, 1/np.maximum(1e-9, np.max(w @ N.T, axis=-1)/c))

    def h(p):
        t = np.max(p @ N.T, axis=-1)
        ang = np.arccos(np.clip(t, -1, 1))
        return np.where(ang < th, np.cos(th - ang), 1.)
    return rho, h


def circle_mean(f, p, M=1440):
    a = np.where(np.abs(p[:, :1]) < .7, [[1., 0, 0]], [[0, 1., 0]])
    e1 = np.cross(p, a)
    e1 /= np.linalg.norm(e1, axis=1)[:, None]
    e2 = np.cross(p, e1)
    out = np.zeros(len(p))
    for t in (np.arange(M) + .5)*np.pi/M:
        out += f(e1*np.cos(t) + e2*np.sin(t))
    return out/M


if __name__ == '__main__':
    for name, n, angs in (('I', (0, 1, (1 + 5**.5)/2), (12, 16, 20, 24, 28, 31.7)), ('I', (1, 1, 1), (12, 16, 20.9)),
                          ('O', (0, 0, 1), (20, 30, 40, 45)), ('O', (1, 1, 1), (20, 30, 35.2)), ('O', (1, 1, 0), (15, 20, 25, 30))):
        S = Sym(name, 4 if name == 'O' else 6, N=60)
        N = orbit(group(name)[0], n)
        for d in angs:
            rho, h = cut(N, np.radians(d))
            u, w = S.u, S.w
            ph, ps = np.log(rho(u)), np.log(h(u))
            A = circle_mean(lambda q: rho(q)**2, u)
            a = np.log(A)
            E = lambda f: w @ f
            c = lambda f, g: E(f*g) - E(f)*E(g)
            H = ps + a
            v = c(ph, ph)
            print('%s %2d planes %4.1f deg: osc phi %.3f, <phi,psi> %.3f, <phi,a> %.3f, sum %.3f, |psi|^2 %.3f, |a|^2 %.3f, |H|^2 %.4f (units |phi|^2), osc H / osc phi %.3f'
                  % (name, len(N), d, np.ptp(ph), c(ph, ps)/v, c(ph, a)/v, c(ph, H)/v, c(ps, ps)/v, c(a, a)/v, c(H, H)/v, np.ptp(H)/np.ptp(ph)))
