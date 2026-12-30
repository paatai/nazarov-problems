# Curated by Paata Ivanisvili
"""Sharpness of Theorem 5: the bodies K_r = conv(B(0,r) u A), A = cap of angle alpha of the ball, cut by the slab |<x,nu>| <= r (contact normals nu, -nu, so i = 0 and the inradius is r).
R: unit ball about o = (1-r)e;  diameter: ball of radius 1-r about 0, alpha <= pi/6.  |s-i| = E[h_K(G)<G,e>] by a three-dimensional quadrature (floating point)."""
import numpy as np
from scipy.optimize import minimize_scalar
from scipy.special import gammaln
gl = lambda a, b, n: (lambda x, w: ((b-a)/2*x+(a+b)/2, (b-a)/2*w))(*np.polynomial.legendre.leggauss(n))
def val(d, r, al, kind):
    X, wX = gl(-8.5, 8.5, 220); q, wq = gl(0, 9.5, 150); g, wg = gl(0, 8.5, 110); k = d-2
    wX = wX*np.exp(-X*X/2)/np.sqrt(2*np.pi); wq = wq*np.exp((k-1)*np.log(q)-q*q/2-(k/2-1)*np.log(2)-gammaln(k/2)); wg = wg*2*np.exp(-g*g/2)/np.sqrt(2*np.pi); X, q, g = X[:, None, None], q[None, :, None], g[None, None, :]
    lam = 1 if kind == "R" else 1-r; o = 1-r if kind == "R" else 0; M = np.where(np.arctan2(q, X) <= al, np.hypot(X, q), X*np.cos(al)+q*np.sin(al)); y = np.where(M > 0, np.minimum(g/np.hypot(g, np.maximum(M, 1e-300)), r/lam), r/lam)
    h = np.maximum(r*np.sqrt(X*X+q*q+g*g), o*X+lam*(g*y+np.sqrt(1-y*y)*M)); return float(np.einsum("i,j,k,ijk->", wX, wq, wg, h*X))
for d, E in ((8, (1.41100863, .77702744)), (9, (1.44480409, .79365965)), (20, (1.643833, .879774))):
    for kind, e in zip(("R", "diam"), E):
        out = []
        for r in (0, 1e-3, 3e-3, 1e-2, 3e-2):
            f = minimize_scalar(lambda a: -val(d, r, a, kind), bounds=(.3, 1.) if kind == "R" else (.25, np.pi/6), method="bounded", options={"xatol": 1e-4}); out.append((r, -f.fun))
        print("d=%2d %-4s bound %.5f ; "%(d, kind, e)+" ; ".join("r=%g: %.5f"%t for t in out)+" ; slope at 0: %.3f (1/pi - g = %.3f with g = 1 + zeta resp. E' + Z about)"%((out[1][1]-out[0][1])/1e-3, 1/np.pi-(1.24 if kind == "R" else 1.16)), flush=True)
