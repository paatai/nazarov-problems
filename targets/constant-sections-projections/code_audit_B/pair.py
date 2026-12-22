"""Nonlinear pair for given d by direct collocation of M_{K_zeta} = M_{K_1}; the functional equation of the paper is NOT used here.
zeta(y) = phi(y) * (Chebyshev series), phi = exp(-kap/(w-1)), w = y^2/y0^2, on [y0,1]; p_zeta^(d-1) = p_1^(d-1) +- zeta at +-y."""
import numpy as np
from numpy.polynomial import polynomial as P, chebyshev as C
from lin import *
from t3_A4 import profile, a_poly


def double_zero(d, delta, y0, eps, verbose=False):
    """(mu,lam) such that y_+ - y_- has a double zero in x where y_- = y0; returns H_1 (coefficients), x0"""
    be = profile(d, delta)[0]

    def F(v):
        H = P.polyadd([1.0], eps*a_poly(be, y0, v[0], v[1])); L = Lin(H, d)
        x0 = L.x_of(y0); h = 2e-3
        g = lambda x: (lambda r: r[1]-r[2])(L.at_x(x))
        return np.array([g(x0), (8*(g(x0+h)-g(x0-h))-(g(x0+2*h)-g(x0-2*h)))/(12*h)])/eps, H, x0
    v = np.zeros(2)
    for it in range(12):
        f, H, x0 = F(v)
        if verbose: print('   ', it, v, f)
        if np.max(np.abs(f)) < 1e-13: break
        J = np.empty((2, 2)); e = 1e-5
        for k in range(2):
            w = v.copy(); w[k] += e; w2 = v.copy(); w2[k] -= e
            J[:, k] = (F(w)[0]-F(w2)[0])/(2*e)
        v = v-np.linalg.solve(J, f)
    return H, x0, v


class Pair:
    def __init__(self, coef, d, y0, kap, J=40, ng=140, nq=500):
        self.L = Lin(coef, d, n=nq); self.b = self.L.b; self.d = d; self.m = (d-2)/2; self.y0 = y0; self.kap = kap; self.J = J
        k = np.arange(ng); self.xi = np.cos(np.pi*(k+.5)/ng)[::-1]; self.g = y0+(1-y0)*(1+self.xi)/2     # grid in (y0,1)
        self.bw = ((-1.0)**k*np.sin(np.pi*(k+.5)/ng))[::-1]
        V = C.chebvander(self.xi, ng-1); Vi = np.linalg.inv(V)
        I = np.zeros((ng, ng))
        for j in range(ng):
            e = np.zeros(ng); e[j] = 1; I[:, j] = C.chebval(self.xi, C.chebint(e, lbnd=-1))
        self.Int = I@Vi*(1-y0)/2                         # integral from y0
        w = self.g**2/y0**2; wm = 1/y0**2
        self.phi = np.exp(-kap/(w-1)+kap/(wm-1)); dphi = self.phi*kap*(2*self.g/y0**2)/(w-1)**2
        T = C.chebvander(self.xi, J-1)
        dT = np.array([C.chebval(self.xi, C.chebder(np.eye(J)[j])) if j else 0*self.xi for j in range(J)]).T*2/(1-y0)
        self.Phi = self.phi[:, None]*T; self.dPhi = dphi[:, None]*T+self.phi[:, None]*dT
        self.end = C.chebvander(np.array([1.0]), J-1)[0]        # zeta(1) = sum c_j
        self.xa, self.wa = roots_jacobi(nq, self.m, self.m); self.xd, self.wd = roots_jacobi(nq, self.m-1, self.m-1)
        self.set(np.zeros(J))

    def interp(self, y):
        """barycentric interpolation matrix from the grid"""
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
            self.tab[sg] = (dlt, q-q1, dX, dH, p)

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
            for _ in range(50):
                p, q, X = self.pqX(y)
                N = x*(1-y*y)*p*p-(1-x)*(tau-X)**2; dN = -2*x*y*p*q+2*(1-x)*(tau-X)*q
                st = (N/dN).item(); y -= st
                if abs(st) < 1e-15: break
            out.append(sg*y)
        return out

    def quad(self, x, tau, xi):
        yp, ym = self.ends(x, tau); h = (yp+ym)/2; y = (yp-ym)/2+h*xi
        p, q, X = self.pqX(y)
        R = (x*(1-y*y)*p*p-(1-x)*(tau-X)**2)/((yp-y)*(y+ym))
        return y, p, q, X, R, h, yp, ym

    def D(self, x, tau):
        y, p, q, X, R, h, *_ = self.quad(x, tau, self.xd)
        return h**(2*self.m-1)*np.sum(self.wd*R**(self.m-1)*(tau-X)*q)

    def tau(self, x, t0=0.0):
        t1 = t0+1e-3; f0, f1 = self.D(x, t0), self.D(x, t1)
        for _ in range(40):
            if f1 == f0: break
            t2 = t1-f1*(t1-t0)/(f1-f0); t0, f0, t1 = t1, f1, t2; f1 = self.D(x, t1)
            if abs(t1-t0) < 1e-15: break
        return t1

    def M(self, x, tau=None):
        if tau is None: tau = self.tau(x)
        y, p, q, X, R, h, *_ = self.quad(x, tau, self.xa)
        return kappa(self.d)*x**((1-self.d)/2)*h**(2*self.m+1)*np.sum(self.wa*R**self.m*q)

    def row(self, x, tau):
        """derivative of M in the direction of the basis functions, formula of Lemma 2.3"""
        y, p, q, X, R, h, yp, ym = self.quad(x, tau, self.xd)
        G = np.zeros((len(y), self.J)); n = self.d-1
        for sg in (1, -1):
            i = sg*y > self.y0+1e-9
            if i.any():
                S = self.Int@(self.Phi/(n*self.tab[sg][4]**(n-1)*self.g**2)[:, None])
                G[i] = -sg*np.abs(y[i])[:, None]*(self.interp(np.abs(y[i]))@S)
        return 2*self.m*kappa(self.d)*x**((3-self.d)/2)*h**(2*self.m-1)*((self.wd*R**(self.m-1)*p*q)@G)
