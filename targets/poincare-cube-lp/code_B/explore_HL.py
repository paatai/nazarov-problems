"""Exploration (numerical evidence only).
K_p = sup_t (|1+t|^p - 1 - p t)/|t|^p  (Bregman remainder of |.|^p at 1 relative to |t|^p)
lam_p = inf_{u(0)=0} int_0^inf |u'|^p phi / int_0^inf |u|^p phi  (half-line Dirichlet, Gaussian weight)
"""
import numpy as np
from scipy.optimize import minimize_scalar, minimize
import sys

def K(p):
    f = lambda t: (abs(1+t)**p - 1 - p*t)/abs(t)**p
    best = (-1, None)
    for t in np.concatenate([-np.logspace(-3, 3, 4000), np.logspace(-3, 3, 4000)]):
        v = f(t)
        if v > best[0]:
            best = (v, t)
    # refine
    t0 = best[1]
    r = minimize_scalar(lambda t: -f(t), bracket=(t0*1.01, t0, t0*0.99) if t0 < 0 else None,
                        bounds=(t0-0.5, t0+0.5) if True else None, method='bounded')
    return -r.fun, r.x

def lam(p, L=9.0, N=1500):
    # piecewise linear u on [0,L], u(0)=0, graded grid; minimize Rayleigh quotient
    x = L*(np.linspace(0, 1, N+1))**1.0
    phi = np.exp(-x**2/2)/np.sqrt(2*np.pi)
    xm = 0.5*(x[1:]+x[:-1]); h = np.diff(x)
    # Gauss-Legendre 3-pt per cell for |u|^p phi, midpoint for derivative weight (phi integrated exactly-ish)
    gl, gw = np.polynomial.legendre.leggauss(4)
    Xq = xm[:, None] + 0.5*h[:, None]*gl[None, :]
    Wq = 0.5*h[:, None]*gw[None, :]*np.exp(-Xq**2/2)/np.sqrt(2*np.pi)
    wcell = Wq.sum(axis=1)
    lamq = 0.5*(gl+1)  # local coordinate in [0,1]
    def R(v):
        u = np.concatenate([[0.0], v])
        du = np.diff(u)/h
        num = np.sum(wcell*np.abs(du)**p)
        uq = u[:-1, None]*(1-lamq[None, :]) + u[1:, None]*lamq[None, :]
        den = np.sum(Wq*np.abs(uq)**p)
        return num/den
    def grad(v, eps=1e-7):
        u = np.concatenate([[0.0], v])
        du = np.diff(u)/h
        num = np.sum(wcell*np.abs(du)**p)
        uq = u[:-1, None]*(1-lamq[None, :]) + u[1:, None]*lamq[None, :]
        den = np.sum(Wq*np.abs(uq)**p)
        dnum_ddu = wcell*p*np.abs(du)**(p-1)*np.sign(du)/h
        gnum = np.zeros(N+1); gnum[1:] += dnum_ddu; gnum[:-1] -= dnum_ddu
        a = Wq*p*np.abs(uq)**(p-1)*np.sign(uq)
        gden = np.zeros(N+1)
        gden[:-1] += (a*(1-lamq[None, :])).sum(axis=1)
        gden[1:] += (a*lamq[None, :]).sum(axis=1)
        g = (gnum*den - num*gden)/den**2
        return g[1:]
    v0 = x[1:].copy()
    res = minimize(R, v0, jac=grad, method='L-BFGS-B', options={'maxiter': 20000, 'gtol': 1e-12, 'ftol': 1e-15})
    return res.fun, res.x, x

if __name__ == '__main__':
    for p in [1.99, 1.95, 1.9, 1.8, 1.7, 1.6, 1.5, 1.4, 1.3, 1.2]:
        k, tk = K(p)
        l, v, x = lam(p)
        EZp = 2**(p/2)*__import__('math').gamma((p+1)/2)/np.sqrt(np.pi)
        print(f"p={p}: K_p={k:.6f} at t={tk:.4f}; lam_p(num)={l:.6f}; 1/E|Z|^p={1/EZp:.6f}; lam-K={l-k:+.5f}; (K-1)/delta={(k-1)/(2-p):.4f} (lam-1)/delta={(l-1)/(2-p):.4f}", flush=True)
