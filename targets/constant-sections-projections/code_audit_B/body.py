"""Bodies of revolution given by H (support function h(v) = H(<v,e>)), written from the definitions.
H is a polynomial (power basis in y) or any object with methods H(y), dH(y), d2H(y).
Used by the other scripts of audit B."""
import numpy as np
from numpy.polynomial import polynomial as P
from scipy.special import roots_jacobi, gamma


class PolyH:
    def __init__(self, coef):
        self.c = np.atleast_1d(np.asarray(coef, float))
        self.c1 = P.polyder(self.c) if len(self.c) > 1 else np.zeros(1)
        self.c2 = P.polyder(self.c1) if len(self.c1) > 1 else np.zeros(1)

    def H(self, y): return P.polyval(y, self.c)
    def dH(self, y): return P.polyval(y, self.c1)
    def d2H(self, y): return P.polyval(y, self.c2)


class ChebH:
    """H given by a Chebyshev series on [-1,1]"""
    def __init__(self, coef):
        from numpy.polynomial import chebyshev as C
        self.C = C; self.c = np.asarray(coef, float); self.c1 = C.chebder(self.c); self.c2 = C.chebder(self.c1)

    def H(self, y): return self.C.chebval(y, self.c)
    def dH(self, y): return self.C.chebval(y, self.c1)
    def d2H(self, y): return self.C.chebval(y, self.c2)


def pqX(b, y):
    h, h1, h2 = b.H(y), b.dH(y), b.d2H(y)
    p = h-y*h1
    return p, p+(1-y*y)*h2, y*h+(1-y*y)*h1


def kappa(d):                       # volume of the unit ball of R^(d-2)
    k = d-2
    return np.pi**(k/2)/gamma(k/2+1)


class Section:
    """volume of K cut with u^perp + s*tau*u, s=<u,e>, x=1-s^2 (Lemma 1.3), and the critical tau"""

    def __init__(self, b, d, n=60):
        self.b, self.d, self.m = b, d, (d-2)/2
        self.xa, self.wa = roots_jacobi(n, self.m, self.m)
        self.xd, self.wd = roots_jacobi(n, self.m-1, self.m-1)

    def N(self, x, tau, y):
        p, q, X = pqX(self.b, y)
        return x*(1-y*y)*p*p-(1-x)*(tau-X)**2

    def dN(self, x, tau, y):
        p, q, X = pqX(self.b, y)
        return -2*x*y*p*q+2*(1-x)*(tau-X)*q

    def ends(self, x, tau):
        out = []
        for sg in (1, -1):
            y, last = sg*np.sqrt(x), 1.0
            for _ in range(12):
                st = self.N(x, tau, y)/self.dN(x, tau, y)
                y -= st
                if abs(st) < 3e-15 or (abs(st) < 1e-12 and abs(st) >= last): break
                last = abs(st)
            out.append(np.asarray(sg*y).item())
        return out                  # y_plus, y_minus > 0

    def _nodes(self, x, tau, xi):
        yp, ym = self.ends(x, tau)
        mid, half = (yp-ym)/2, (yp+ym)/2
        y = mid+half*xi
        R = self.N(x, tau, y)/((yp-y)*(y+ym))
        return y, R, half

    def A(self, x, tau):
        y, R, h = self._nodes(x, tau, self.xa)
        q = pqX(self.b, y)[1]
        return kappa(self.d)*x**((1-self.d)/2)*h**(2*self.m+1)*np.sum(self.wa*R**self.m*q)

    def weighted(self, x, tau, f):  # int N^(m-1) f(y) dy
        y, R, h = self._nodes(x, tau, self.xd)
        return h**(2*self.m-1)*np.sum(self.wd*R**(self.m-1)*f(y))

    def D(self, x, tau):
        def f(y):
            p, q, X = pqX(self.b, y)
            return (tau-X)*q
        return self.weighted(x, tau, f)

    def tau(self, x):
        t0, t1 = 0.0, 1e-3
        f0, f1 = self.D(x, t0), self.D(x, t1)
        for _ in range(14):
            if f1 == f0: break
            t2 = t1-f1*(t1-t0)/(f1-f0)
            t0, f0, t1 = t1, f1, t2
            if abs(t1-t0) < 2e-15: break
            f1 = self.D(x, t1)
        return float(t1)

    def M(self, x):
        return self.A(x, self.tau(x))
