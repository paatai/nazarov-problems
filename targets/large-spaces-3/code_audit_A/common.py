"""Potential of Section 2.1 and helper functions, written from the statement of the text (audit A)."""
import numpy as np


def consts(c):
    kap = c*c/8
    return kap, 2+2/kap                      # kappa, rho = 2+16/c^2


def phi(r, c):
    """phi(0)=0, phi'=-r on [0,2], phi'=-2+kappa(r-2) on [2,rho], phi'=0 beyond"""
    kap, rho = consts(c); r = np.asarray(r)
    a = -r*r/2; b = -2-2*(r-2)+kap*(r-2)**2/2
    return np.where(r <= 2, a, np.where(r <= rho, b, -rho))


def g(x, c): return phi(np.abs(x), c)


def Psi(V, al, c): return np.sum(al**2*g(V/al, c))


# the same in high precision (needed for small c: c^4 m/32 is far below the rounding error of double precision)
import mpmath as mp
mp.mp.dps = 60


def phi_mp(r, c):
    kap = c*c/8; rho = 2+2/kap
    return -r*r/2 if r <= 2 else (-2-2*(r-2)+kap*(r-2)**2/2 if r <= rho else -rho)


def Psi_mp(V, al, c): return mp.fsum(a*a*phi_mp(abs(v)/a, c) for v, a in zip(V, al))
