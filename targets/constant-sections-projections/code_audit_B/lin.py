"""Objects of Section 3 (T, nu, L1, L2) for a polynomial H, computed from the definitions."""
import numpy as np
from numpy.polynomial import polynomial as P, chebyshev as C
from scipy.special import roots_jacobi, gamma, gammaln
from body import *


class Lin:
    def __init__(self, coef, d, n=40, nth=24, deg=14):
        self.b, self.d, self.m = PolyH(coef), d, (d-2)/2
        self.S = Section(self.b, d, n)
        m = self.m
        xi, w = roots_jacobi(nth, m-1, 0)
        self.th, self.wth = (1+xi)/2, w*2.0**(-m)          # int_0^1 (1-th)^(m-1) F dth
        c = self.b.c
        yc = np.array([0, 1.0])
        self.p = P.polysub(c, P.polymul(yc, self.b.c1))
        self.q = P.polyadd(self.p, P.polymul([1, 0, -1], self.b.c2))
        self.X = P.polyadd(P.polymul(yc, c), P.polymul([1, 0, -1], self.b.c1))
        self.p2 = P.polymul([1, 0, -1], P.polymul(self.p, self.p))
        self.pq = P.polymul(self.p, self.q)
        self.deg = deg
        k = np.cos(np.pi*(np.arange(deg+1)+.5)/(deg+1))
        self.v = (1+k)/2                                    # nodes in v = u/U in (0,1)
        self.V = np.linalg.inv(np.vander(2*self.v-1, deg+1, increasing=False)[:, ::-1]) if False else None
        self.k = k
        al = m+1
        j = np.arange(deg+1)
        self.cj = np.exp(gammaln(j+1+al)-gammaln(j+1)-gammaln(al))

    def Npoly(self, x, tau):
        a = P.polysub([tau], self.X)
        return P.polysub(x*self.p2, (1-x)*P.polymul(a, a))

    def side(self, x, tau, sg, yend):
        """returns the function k_sg(x,.)"""
        n = self.Npoly(x, tau).copy()
        n = n*(float(sg)**np.arange(len(n)))
        S = np.zeros(len(n)-1); S[-1] = n[-1]               # synthetic division by (y-yend)
        for i in range(len(n)-2, 0, -1):
            S[i-1] = n[i]+yend*S[i]
        m, d = self.m, self.d

        def k(t):
            t = np.atleast_1d(np.asarray(t, float))
            y = t[:, None]+self.th[None, :]*(yend-t)[:, None]
            Q = -P.polyval(y, S)
            g = Q**(m-1)*P.polyval(sg*y, self.pq)*y
            return gamma(m+1)/((d-1)*P.polyval(sg*t, self.p)**(d-2)*t*t)*(g@self.wth)
        return k

    def kend(self, x, tau, sg, y):
        """formula (3.1)"""
        dN = abs(self.S.dN(x, tau, sg*y))
        m, d = self.m, self.d
        return gamma(m)/(d-1)*dN**(m-1)*P.polyval(sg*y, self.q)/(y*P.polyval(sg*y, self.p)**(d-3))

    def varkappa(self, k, Y, low):
        """kernel of Lemma 3.1 as a function of t in [low, Y]: power series in v=(Y-t)/U"""
        U = max(Y-low, .02)
        f = k(Y-U*self.v)
        ch = C.chebfit(self.k, f, self.deg)
        pw = C.cheb2poly(ch)                                # powers of (2v-1)
        r = np.zeros(self.deg+1)                            # powers of v
        base = np.array([1.0])
        for cc in pw:
            r[:len(base)] += cc*base
            base = P.polymul(base, [-1.0, 2.0])
        a = r[1:]*self.cj[:self.deg]/U
        return lambda t: P.polyval((Y-np.asarray(t))/U, a)

    def at_x(self, x):
        tau = self.S.tau(x)
        yp, ym = self.S.ends(x, tau)
        return tau, yp, ym

    def x_of(self, z):
        """x with y_minus(x) = z"""
        if z >= 1: return 1.0
        x0, x1 = z*z, min(z*z*1.0001, .5*(1+z*z))
        f0, f1 = self.at_x(x0)[2]-z, self.at_x(x1)[2]-z
        for _ in range(12):
            if f1 == f0: break
            x2 = min(x1-f1*(x1-x0)/(f1-f0), 1.0)
            x0, f0, x1 = x1, f1, x2
            if abs(x1-x0) < 3e-15: break
            f1 = self.at_x(x1)[2]-z
        return x1

    def data(self, z, low):
        x = self.x_of(z)
        tau, Tz, ym = self.at_x(x) if z < 1 else (0.0, 1.0, 1.0)
        kp, km = self.side(x, tau, 1, Tz), self.side(x, tau, -1, ym)
        k0 = self.kend(x, tau, 1, Tz)
        nu = self.kend(x, tau, -1, ym)/k0
        vp, vm = self.varkappa(kp, Tz, low), self.varkappa(km, ym, low)
        return dict(x=x, tau=tau, T=Tz, nu=nu, kp=kp, km=km, k0=k0, L1=lambda t: -vp(t)/k0, L2=lambda t: vm(t)/k0, vp=vp, vm=vm)
