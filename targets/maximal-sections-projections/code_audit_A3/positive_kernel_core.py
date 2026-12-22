# Curated by Paata Ivanisvili
"""The functions F and Kh of Lemma K (see positive_kernel.py)."""
import numpy as np
from math import gamma, pi, sqrt
gl = np.polynomial.legendre.leggauss(60); rng = np.random.default_rng(2)
cd = lambda d: 2*gamma((d-1)/2)/(gamma((d-2)/2)*sqrt(pi)); mu = lambda d, a: gamma((a+1)/2)*gamma((d-1)/2)/(gamma((a+d-1)/2)*gamma(.5))
psi = pi*(np.arange(400)+.5)/400


def FK(d, al, be, ps=psi):
    al, be = np.broadcast_arrays(np.asarray(al, float), np.asarray(be, float)); s = np.sqrt((1-al**2)*(1-be**2)); u = (al*be)[..., None]+s[..., None]*np.cos(ps)
    v = np.maximum(1-u*u, 0); n = (d-4)/2; F = cd(d)*np.mean(v**n, -1); h = 2*n*cd(d)*u*(v**(n-1) if n > 0 else 0)
    return F, np.mean(h*np.sin(ps)**2, -1)
