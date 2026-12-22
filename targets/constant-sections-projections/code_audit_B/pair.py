"""Nonlinear pair by direct collocation of M_{K_zeta} = M_{K_1}; the functional equation of the paper is NOT used here.
Unknown: E(y) = phi(s) * (Chebyshev series), s=(y-y0)/(1-y0), phi = exp(-kap(1/s-1)), and zeta = D^(m+1) E (fractional derivative with
base point y0), only as a parametrization of zeta; p_zeta^(d-1) = p_1^(d-1) +- zeta at +-y."""
import numpy as np
from numpy.polynomial import polynomial as P, chebyshev as C
from lin import *
from profile_lp import choose


class Ends:
    """T = y_+ o y_-^(-1) and nu for a general H (formula (3.1))"""
    def __init__(self, b, d, n=60):
        self.b, self.d, self.m, self.S = b, d, (d-2)/2, Section(b, d, n)

    def at_x(self, x):
        t = self.S.tau(x) if x < 1 else 0.0
        return (t,)+tuple(self.S.ends(x, t))

    x_of = Lin.x_of

    def kend(self, x, tau, sg, y):
        p, q, X = pqX(self.b, sg*y)
        return abs(self.S.dN(x, tau, sg*y))**(self.m-1)*q/(y*p**(self.d-3))

    def T_nu(self, z):
        x = self.x_of(z); t, yp, ym = self.at_x(x)
        return yp, self.kend(x, t, -1, ym)/self.kend(x, t, 1, yp), x


def exact_contact(d, ac, y0, eps, n=60):
    """H_1 = 1+eps*(a + v0 y^3/3 + v1 y^5/5), v such that y_+ - y_- has a double zero at the x with y_-(x)=y0"""
    c3, c5 = C.poly2cheb([0, 0, 0, 1/3]), C.poly2cheb([0, 0, 0, 0, 0, 1/5])

    def F(v):
        H = C.chebadd([1.0], eps*C.chebadd(ac, C.chebadd(v[0]*c3, v[1]*c5))); L = Ends(ChebH(H), d, n); x0 = L.x_of(y0); h = 1e-3
        g = lambda x: (lambda r: r[1]-r[2])(L.at_x(x))
        return np.array([g(x0), (8*(g(x0+h)-g(x0-h))-(g(x0+2*h)-g(x0-2*h)))/(12*h)])/eps, H, x0
    v = np.zeros(2)
    for it in range(7):
        f, H, x0 = F(v)
        if np.max(np.abs(f)) < 3e-11: break
        J = np.empty((2, 2)); e = 1e-4
        for k in range(2):
            w = v.copy(); w[k] += e; w2 = v.copy(); w2[k] -= e
            J[:, k] = (F(w)[0]-F(w2)[0])/(2*e)
        v = v-np.linalg.solve(J, f)
    return H, x0, v, f


class Pair:
    def __init__(self, coef, d, y0, kap, J=40, ng=180, nq=100):
        self.b = ChebH(coef); self.L = Ends(self.b, d, 60); self.d = d; self.m = (d-2)/2; self.y0 = y0; self.kap = kap; self.J = J
        k = np.arange(ng); self.xi = np.cos(np.pi*(k+.5)/ng)[::-1]; self.g = y0+(1-y0)*(1+self.xi)/2
        self.bw = ((-1.0)**k*np.sin(np.pi*(k+.5)/ng))[::-1]
        V = C.chebvander(self.xi, ng-1); Vi = np.linalg.inv(V)
        I = np.zeros((ng, ng))
        for j in range(ng):
            e = np.zeros(ng); e[j] = 1; I[:, j] = C.chebval(self.xi, C.chebint(e, lbnd=-1))
        self.Int = I@Vi*(1-y0)/2
        al = self.m+1; nn = int(np.ceil(al-1e-9)); fr = nn-al
        if fr > 1e-9:
            t, w = roots_jacobi(90, fr-1, 0); t, w = (1+t)/2, w*2.0**(-fr)/gamma(fr)
            f = lambda k: np.array([(gg-y0)**fr*(w@self.fder(y0+t*(gg-y0), k)) for gg in self.g])
        else: f = lambda k: self.fder(self.g, k)
        self.Phi, self.dPhi = f(nn), f(nn+1)                    # zeta_j = D^al f_j and its derivative
        self.end = np.ones(J)                                  # E(1) = sum c_j
        self.setq(nq); self.set(np.zeros(J))

    def fder(self, y, k):
        """k-th derivative of f_j = phi T_j at the points y (matrix)"""
        from math import comb
        s = (y-self.y0)/(1-self.y0); u = 1/s; kap = self.kap; pol = [np.array([1.0])]
        for i in range(k):
            q = pol[-1]; pol.append(P.polysub(kap*np.concatenate([[0, 0], q]), np.concatenate([[0, 0], P.polyder(q)]) if len(q) > 1 else [0.0]))
        ph = np.exp(-kap*(u-1)); out = 0; xi = 2*s-1
        for i in range(k+1):
            r = k-i; E = np.eye(self.J); Dm = C.chebder(E, r, axis=0) if r else E
            T = C.chebval(xi, Dm).T*2.0**r if Dm.shape[0] else np.zeros((len(y), self.J))
            out = out+comb(k, i)*(ph*P.polyval(u, pol[i]))[:, None]*T
        return out/(1-self.y0)**k

    def rowscale(self, z): return np.exp(-self.kap*((1-self.y0)/(z-self.y0)-1))

    def setq(self, nq):
        self.nout = nq; self.gl = {k: np.polynomial.legendre.leggauss(k) for k in (90, nq)}

    def interp(self, y):
        D = y[:, None]-self.g[None, :]; D[np.abs(D) < 1e-15] = 1e-15
        W = self.bw/D
        return W/W.sum(1)[:, None]

    def set(self, c):
        self.c = c; n = self.d-1; g = self.g; z = self.Phi@c; dz = self.dPhi@c; self.z = z
        self.tab = {}
        for sg in (1, -1):
            p1, q1, X1 = pqX(self.b, sg*g); dp1 = -sg*g*self.b.d2H(sg*g)
            p = (p1**n+sg*z)**(1/n)
            dlt = p-p1 if n != 2 else sg*z/(p+p1)
            I = self.Int@(dlt/g**2); dH = -g*I
            dX = sg*(g*dH+(1-g*g)*(dH-dlt)/g)
            dp = (p1**(n-1)*dp1+dz/n)/p**(n-1)
            q = p-(1-g*g)*dp/(sg*g)
            self.tab[sg] = (dlt, q-q1, dX, dH, p, q)

    def pqX(self, y):
        y = np.atleast_1d(y); p, q, X = [np.array(v, float) for v in pqX(self.b, y)]
        for sg in (1, -1):
            i = sg*y > self.y0+1e-9
            if i.any():
                B = self.interp(np.abs(y[i])); t = self.tab[sg]
                p[i] += B@t[0]; q[i] += B@t[1]; X[i] += B@t[2]
        return p, q, X

    def ends(self, x, tau):
        out = []
        for sg in (1, -1):
            y = sg*np.sqrt(x)
            for _ in range(9):
                p, q, X = self.pqX(y)
                N = x*(1-y*y)*p*p-(1-x)*(tau-X)**2; dN = -2*x*y*p*q+2*(1-x)*(tau-X)*q
                st = (N/dN).item(); y -= st
                if abs(st) < 3e-15: break
            out.append(sg*y)
        return out

    def quad(self, x, tau):
        """y = mid + h sin(theta): the integrands are smooth in theta; pieces split at +-y0, Gauss-Legendre on each"""
        yp, ym = self.ends(x, tau); h = (yp+ym)/2; mid = (yp-ym)/2
        cut = [-np.pi/2, np.pi/2]
        if yp > self.y0: cut.append(np.arcsin((self.y0-mid)/h))
        if ym > self.y0: cut.append(np.arcsin((-self.y0-mid)/h))
        cut = np.sort(cut); th = []; w = []
        for l, r in zip(cut, cut[1:]):
            gx, gw = self.gl[90 if (r-l) > 1.2 else self.nout]; th.append(l+(r-l)*(1+gx)/2); w.append(gw*(r-l)/2)
        th, w = np.concatenate(th), np.concatenate(w); y = mid+h*np.sin(th); co = np.cos(th)
        p, q, X = self.pqX(y)
        R = (x*(1-y*y)*p*p-(1-x)*(tau-X)**2)/(h*co)**2       # N = (y+-y)(y+y-) R
        return y, p, q, X, R, h, co, w

    def D(self, x, tau):
        y, p, q, X, R, h, co, w = self.quad(x, tau)
        return h**(2*self.m-1)*np.sum(w*co**(2*self.m-1)*R**(self.m-1)*(tau-X)*q)

    def tau(self, x, t0=0.0):
        t1 = t0+1e-3; f0, f1 = self.D(x, t0), self.D(x, t1)
        for _ in range(10):
            if f1 == f0: break
            t2 = t1-f1*(t1-t0)/(f1-f0); t0, f0, t1 = t1, f1, t2
            if abs(t1-t0) < 3e-15: break
            f1 = self.D(x, t1)
        return t1

    def M(self, x, tau=None):
        if tau is None: tau = self.tau(x)
        y, p, q, X, R, h, co, w = self.quad(x, tau)
        return kappa(self.d)*x**((1-self.d)/2)*h**(2*self.m+1)*np.sum(w*co**(2*self.m+1)*R**self.m*q)

    def row(self, x, tau):
        """derivative of M in the direction of the basis functions (formula of Lemma 2.3), the two outer pieces separately"""
        n = self.d-1; tot = 0
        if not hasattr(self, 'th1'):
            t, w = roots_jacobi(90, self.m-1, 0); self.th1, self.w1 = (1+t)/2, w*2.0**(-self.m)
        for sg, Y in zip((1, -1), self.ends(x, tau)):
            if Y <= self.y0+1e-12: continue
            y = self.y0+(Y-self.y0)*self.th1; p, q, X = self.pqX(sg*y)
            Q = (x*(1-y*y)*p*p-(1-x)*(tau-X)**2)/(Y-y)
            S = self.Int@(self.Phi/(n*self.tab[sg][4]**(n-1)*self.g**2)[:, None])
            G = -sg*y[:, None]*(self.interp(y)@S)
            tot = tot+(Y-self.y0)**self.m*((self.w1*Q**(self.m-1)*p*q)@G)
        return 2*self.m*kappa(self.d)*x**((3-self.d)/2)*tot
