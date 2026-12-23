"""Hostile audit A of constructor_A2.md, Section 9: independent estimate of the decay exponent alpha(K) of the cylinder
K = {|y| <= sqrt(d+2), |t| <= sqrt 3} in R^n, d = n-1 (isotropic position).  Evidence only.

h(x) = |x|^{-alpha} chi(theta), x = (cos theta, sin theta) in the (|y|,|t|) quarter plane.  Jump: y' uniform in B(y,c), tau uniform in
[t-w,t+w], w = c sqrt(3/(d+2)), c proportional to |x| (homogeneity).  For fixed alpha the max-linear map
      (L chi)(theta) = max_c E[ |x'|^{-alpha} chi(theta') ]
is iterated; lam(alpha) = its growth factor.  lam(alpha) >= 1 gives (up to discretisation) a strategy with v_K(x) >= c|x|^{-alpha}, that is
alpha(K) <= alpha.  The critical alpha is found by bisection.  Gap criterion of Theorem 4: n-2-alpha > 2/(n-1).
Differences to the program of the constructor: jumps are scaled with |x| and not with |y|, other grids, Gauss-Legendre in tau.
"""
import sys
import numpy as np
from scipy.special import betainc

def cap(s, d):
    s = np.clip(s, -1, 1)
    v = 0.5*betainc((d-1)/2, 0.5, 1 - s*s)
    return np.where(s >= 0, v, 1 - v)

def setup(n, cs, nth=81, nr=240, nt=12, ball=False):
    d = n-1
    # grid concentrated near theta = 0 (|t| ~ |y| n^{-1/2})
    th = np.concatenate([np.linspace(0, 6/np.sqrt(d), nth)[:-1], np.linspace(6/np.sqrt(d), np.pi/2, 16)]) if 6/np.sqrt(d) < 1.45 else np.linspace(0, np.pi/2, nth+15)
    gx, gw = np.polynomial.legendre.leggauss(nt)
    rows = []
    for t0 in th:
        a, t = np.cos(t0), np.sin(t0)
        for c in cs:
            if ball:             # control: uniform point of B(x, c) in R^n, slice by slice
                q, qw = np.polynomial.legendre.leggauss(6*nt)
                q = q*min(1.0, 9/np.sqrt(d)) if d > 81 else q
                dens = (1 - q*q)**(d/2)*qw; dens /= dens.sum()
                XX, TT, WW = [], [], []
                for s_, m_ in zip(q, dens):
                    cc = c*np.sqrt(1 - s_*s_); u = (np.arange(nr//2) + 0.5)/(nr//2)
                    lo, hi = max(a - cc, 0.0), a + cc
                    rho = lo + (hi - lo)*u**1.5; drho = (hi - lo)*1.5*u**0.5/(nr//2)
                    P = cap((rho**2 + a*a - cc*cc)/(2*rho*a), d) if a > 1e-9 else (rho <= cc)*1.0
                    ww = P*drho*np.exp(np.log(d) + (d-1)*np.log(rho) - d*np.log(cc)); ww *= m_/ww.sum()
                    tau = np.abs(t + c*s_)
                    XX.append(np.sqrt(rho**2 + tau**2)); TT.append(np.arctan2(tau, rho)); WW.append(ww)
                rows.append((np.zeros(len(q)), np.array(XX), np.array(TT), np.array(WW)))
                continue
            w = c*np.sqrt(3/(d+2))
            lo, hi = max(a - c, 0.0), a + c
            # rho = |y'|: density d rho^{d-1} P(cap) / c^d ; midpoint rule in rho (fine near 0)
            u = (np.arange(nr) + 0.5)/nr
            rho = lo + (hi - lo)*u**1.5; drho = (hi - lo)*1.5*u**0.5/nr
            if a > 1e-9:
                P = cap((rho**2 + a*a - c*c)/(2*rho*a), d)
            else:
                P = (rho <= c)*1.0
            lp = np.log(d) + (d-1)*np.log(rho) - d*np.log(c)
            tau = np.abs(t + w*gx)
            X = np.sqrt(rho[:, None]**2 + tau[None, :]**2)
            TH = np.arctan2(tau[None, :], rho[:, None])
            wt = (P*drho)[:, None]*gw[None, :]/2
            rows.append((lp, X, TH, wt))
    return th, rows

def lam(alpha, th, rows, nc, iters=250):
    m = len(th); L = np.zeros((m*nc, m))
    for q, (lp, X, TH, wt) in enumerate(rows):
        W = wt*np.exp(lp[:, None] - alpha*np.log(X))
        k = np.clip(np.searchsorted(th, TH) - 1, 0, m-2)
        f = (TH - th[k])/(th[k+1] - th[k])
        L[q] = np.bincount(k.ravel(), (W*(1-f)).ravel(), m) + np.bincount((k+1).ravel(), (W*f).ravel(), m)
    chi = np.ones(m); g = 1.0
    for _ in range(iters):
        new = (L @ chi).reshape(m, nc).max(1); g = new.max(); chi = new/g
    return g

def critical(n, cs, ball=False):
    th, rows = setup(n, cs, ball=ball)
    a, b = n-3.2, n-2+0.05
    if lam(b, th, rows, len(cs)) < 1: return np.nan
    for _ in range(14):
        m = (a+b)/2
        if lam(m, th, rows, len(cs)) >= 1: b = m
        else: a = m
    return b

if __name__ == "__main__":
    ns = [int(q) for q in sys.argv[1].split(",")] if len(sys.argv) > 1 else [5, 10, 11, 12, 13, 15, 20]
    print("control: one small jump size only (c = 0.25), critical alpha should be n-2:", {n: round(float(critical(n, [0.25])), 4) for n in (5, 13)}, flush=True)
    print("control: ball instead of cylinder, maximum over 6 jump sizes, critical alpha should be n-2 (bias of the method):",
          {n: round(float(critical(n, [0.2, 0.4, 0.6, 0.8, 0.95, 1.0], ball=True)), 4) for n in (5, 13, 20)}, flush=True)
    for n in ns:
        cs = list(np.linspace(0.2, 1.1, 13)) + [0.94, 0.97, 0.99, 1.0]
        al = critical(n, cs)
        print(f"n={n:3d}  alpha(K) <~ {al:.4f}   n-2-alpha = {n-2-al:.4f}   2/(n-1) = {2/(n-1):.4f}   {'gap p_0 < q_0' if n-2-al > 2/(n-1) else 'no gap seen'}", flush=True)
