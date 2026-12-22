# Curated by Paata Ivanisvili
# The kernels (4.4), (4.5) and kappa[k] of Lemma 4.1 (closed form for Taylor coefficients).
import numpy as np
from scipy.special import gamma, poch, factorial
from numpy.polynomial import chebyshev as Ch
from body import *

def kpm(H, d, x, t, sg, tau=None, n=60):
    """k_+ (sg=1) or k_- (sg=-1) of (4.4); t array."""
    m = (d-2)/2
    if tau is None: tau = tauH(H, d, x)
    ym, yp = ends(H, x, tau); ye = yp if sg == 1 else ym
    t = np.atleast_1d(np.asarray(t, float))
    th, w = gj(n, m-1)
    y = t[:, None]+(ye-t[:, None])*th[None, :]
    # Q = N(x, sg y)/(ye-y) : by the integral of the derivative (stable also near y = ye)
    gl, gw = np.polynomial.legendre.leggauss(24); gl = (gl+1)/2; gw = gw/2
    yy = y[..., None]+gl*(ye-y[..., None])
    p, q, X = H.pqX(sg*yy)
    dN = -2*x*sg*yy*p*q+2*(1-x)*(tau-X)*q
    Q = -np.sum(gw*sg*dN, axis=-1)
    p, q, X = H.pqX(sg*y)
    g = Q**(m-1)*p*q*y
    pt = H.pqX(sg*t)[0]
    return gamma(m+1)/((d-1)*pt**(d-2)*t**2)*np.sum(w*g, axis=1)

def taylor_at(H, d, x, Y, lo, sg, tau, deg=26):
    """coefficients c_j of k(Y-w) = sum c_j w^j on [lo,Y] (interpolation in Chebyshev points)."""
    s = np.cos(np.pi*(np.arange(deg+1)+0.5)/(deg+1))      # in [-1,1]
    w = (Y-lo)*(s+1)/2
    v = kpm(H, d, x, Y-w, sg, tau)
    c = Ch.chebfit(s, v, deg)
    pol = np.polynomial.Chebyshev(c).convert(kind=np.polynomial.Polynomial)
    # s = 2 w/(Y-lo) - 1
    res = pol(np.polynomial.Polynomial([-1, 2/(Y-lo)]))
    return res.coef

def kappa_from(c, rho):
    """hat kappa(w) = sum_{j>=1} c_j (rho)_j/(j-1)! w^{j-1}"""
    j = np.arange(1, len(c))
    return np.polynomial.Polynomial(c[1:]*poch(rho, j)/factorial(j-1))
