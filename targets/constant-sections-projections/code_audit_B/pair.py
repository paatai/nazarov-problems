"""Nonlinear pair by direct collocation of M_{K_zeta} = M_{K_1}; the functional equation of the paper is NOT used here.
Unknown: E(y) = phi(s) * sum c_j T_j(xi(s)), s=(y-y0)/(1-y0), phi = exp(-kap(1/s-1)), xi = graded (logarithmic) variable;
zeta = D^(m+1) E (fractional derivative with base point y0) is only a parametrization; p_zeta^(d-1) = p_1^(d-1) +- zeta at +-y."""
import numpy as np
from math import comb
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
    def __init__(self, coef, d, y0, kap, s0, J=30, ng=110, nq=60):
        self.b = ChebH(coef); self.L = Ends(self.b, d, 60); self.d = d; self.m = m = (d-2)/2; self.y0 = y0; self.kap = kap; self.J = J
        self.s0 = s0; self.a = 2/np.log((1+s0)/s0)
        k = np.arange(ng); self.xi = np.cos(np.pi*(k+.5)/ng)[::-1]; self.g = self.y_of(self.xi)
        self.bw = ((-1.0)**k*np.sin(np.pi*(k+.5)/ng))[::-1]
        Vi = np.linalg.inv(C.chebvander(self.xi, ng-1)); I = np.zeros((ng, ng))
        for j in range(ng):
            e = np.zeros(ng); e[j] = 1; I[:, j] = C.chebval(self.xi, C.chebint(e, lbnd=-1))
        self.Int = (I@Vi)*self.jac(self.xi)[None, :]            # cumulative integral in y from y0
        self.nq = nq; self.gl = np.polynomial.legendre.leggauss(90)
        self.gj = {e: roots_jacobi(nq, e, 0) for e in (m, m-1)}
        al = m+1; nn = int(np.ceil(al-1e-9)); fr = nn-al
        if fr > 1e-9:
            t, w = roots_jacobi(70, fr-1, 0)

            def f(k):
                out = []
                for xk, yk in zip(self.xi, self.g):
                    x1 = -1+(xk+1)*(1+t)/2; y1 = self.y_of(x1); h = (yk-y1)/(xk-x1)
                    out.append(((xk+1)/2)**fr/gamma(fr)*((w*h**(fr-1)*self.jac(x1))@self.fder(y1, k)))
                return np.array(out)
        else: f = lambda k: self.fder(self.g, k)
        self.Phi, self.dPhi = f(nn), f(nn+1)
        self.end = np.ones(J)                                   # E(1) = sum c_j
        self.set(np.zeros(J))

    def y_of(self, xi): return self.y0+(1-self.y0)*self.s0*np.expm1((np.asarray(xi)+1)/self.a)
    def xi_of(self, y): return self.a*np.log1p((np.asarray(y)-self.y0)/(1-self.y0)/self.s0)-1
    def jac(self, xi): return (1-self.y0)*self.s0*np.exp((np.asarray(xi)+1)/self.a)/self.a

    def fder(self, y, k):
        """k-th y-derivative of phi(s) T_j(xi(s)), matrix (len(y), J)"""
        y = np.asarray(y, float); s = (y-self.y0)/(1-self.y0); u = 1/s; kap = self.kap; pol = [np.array([1.0])]
        for i in range(k):
            q = pol[-1]; pol.append(P.polysub(kap*np.concatenate([[0, 0], q]), np.concatenate([[0, 0], P.polyder(q)]) if len(q) > 1 else [0.0]))
        ph = np.exp(-kap*(u-1)); xi = self.xi_of(y); b = self.a/(s+self.s0)
        Cr = [np.array([1.0])]
        for r in range(k):
            c = Cr[-1]; new = np.zeros(r+2); new[:r+1] += -(r/self.a)*c; new[1:] += c; Cr.append(new)
        E = np.eye(self.J); TD = [C.chebval(xi, C.chebder(E, r, axis=0) if r else E).T for r in range(k+1)]
        out = 0
        for i in range(k+1):
            r = k-i; out = out+comb(k, i)*(ph*P.polyval(u, pol[i])*b**r)[:, None]*sum(Cr[r][q]*TD[q] for q in range(r+1))
        return out/(1-self.y0)**k

    def interp(self, y):
        D = self.xi_of(y)[:, None]-self.xi[None, :]; D[np.abs(D) < 1e-15] = 1e-15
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
            i = sg*y > self.y0+1e-12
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

    def nodes(self, x, tau, e):
        """nodes y, weights W with int N^e f dy = sum W f(y); middle part in theta (y=mid+h sin theta), outer parts graded Gauss-Jacobi"""
        yp, ym = self.ends(x, tau); h = (yp+ym)/2; mid = (yp-ym)/2; Y = []; W = []; Z = []
        l = np.arcsin((-self.y0-mid)/h) if ym > self.y0 else -np.pi/2
        r = np.arcsin((self.y0-mid)/h) if yp > self.y0 else np.pi/2
        th = l+(r-l)*(1+self.gl[0])/2; co = np.cos(th); y = mid+h*np.sin(th); p, q, X = self.pqX(y)
        R = (x*(1-y*y)*p*p-(1-x)*(tau-X)**2)/(h*co)**2
        Y.append(y); W.append(self.gl[1]*(r-l)/2*co**(2*e+1)*h**(2*e+1)*R**e); Z.append((p, q, X))
        t, w = self.gj[e]
        for sg, Ye in ((1, yp), (-1, ym)):
            if Ye <= self.y0+1e-12: continue
            xe = float(self.xi_of(Ye)); x1 = -1+(xe+1)*(1+t)/2; y = self.y_of(x1); p, q, X = self.pqX(sg*y)
            R = (x*(1-y*y)*p*p-(1-x)*(tau-X)**2)/(xe-x1)
            Y.append(sg*y); W.append(w*((xe+1)/2)**(e+1)*R**e*self.jac(x1)); Z.append((p, q, X))
        return Y, W, Z

    def D(self, x, tau):
        Y, W, Z = self.nodes(x, tau, self.m-1)
        return sum(np.sum(w*(tau-z[2])*z[1]) for w, z in zip(W, Z))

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
        Y, W, Z = self.nodes(x, tau, self.m)
        return kappa(self.d)*x**((1-self.d)/2)*sum(np.sum(w*z[1]) for w, z in zip(W, Z))

    def row(self, x, tau):
        """derivative of M in the direction of the basis functions (formula of Lemma 2.3); only the outer parts contribute"""
        n = self.d-1; tot = np.zeros(self.J)
        Y, W, Z = self.nodes(x, tau, self.m-1)
        for y, w, (p, q, X) in zip(Y[1:], W[1:], Z[1:]):
            sg = 1 if y[0] > 0 else -1; ay = np.abs(y)
            S = self.Int@(self.Phi/(n*self.tab[sg][4]**(n-1)*self.g**2)[:, None])
            tot += (w*p*q)@(-sg*ay[:, None]*(self.interp(ay)@S))
        return 2*self.m*kappa(self.d)*x**((3-self.d)/2)*tot
