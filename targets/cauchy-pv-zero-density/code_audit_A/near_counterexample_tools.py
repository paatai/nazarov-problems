# Curated by Paata Ivanisvili
# Shared helpers: corner Cantor set of level n (centres, radii of the bumps) and the integral of log|C nu| against selected bumps of nu.
import numpy as np
def cantor(lam, n):
    c = np.array([1+1j, 1-1j, -1+1j, -1-1j])*.5; p = np.array([0j])
    for k in range(n): p = (lam**k*(1-lam)*c[None, :]*.8+p[:, None]).ravel()
    return p, np.full(len(p), .8*lam**n/2)
def quad(c, idx, nr=14, nt=32):
    x, w = np.polynomial.legendre.leggauss(nr); s = .5*(x+1); t = 2*np.pi*(np.arange(nt)+.5)/nt; tot = 0.
    for i in idx:
        z = c.p[i]+c.r[i]*s[:, None]*np.exp(1j*t)[None, :]
        tot += (np.log(np.abs(c.f(z))).mean(1)*c.m[i]*4/np.pi*(1-s**2)**3*2*np.pi*s*.5*w).sum()
    return tot
