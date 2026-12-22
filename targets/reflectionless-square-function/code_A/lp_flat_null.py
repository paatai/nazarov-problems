# Curated by Paata Ivanisvili
"""Numerical experiment of Section 10.4 (inconclusive, not used in any proof).  Linear program: is there a combination
M_l(xi) = xi Im n_l(c1;xi)/(s'-1) + sum_c gamma_c Re n_l(c;xi) >= 0 (all l, xi), c in (0,1), c1=1-kappa/2,
of the multiplier of Q_x and of zero-sum terms (v_b(y)-v_b(x))|x-y|^{-(2 sigma-b)}, b=sigma-c, for which flat k-planes
through x are null (one linear constraint on gamma)?  Result: infeasible for most kappa>kappa_c=2(k-s)."""
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
from scipy.special import gammaln, gammasgn, loggamma
from scipy.optimize import linprog


def n_l(c, l, xi, sig, d):
    pref = np.pi**(d/2)*np.exp(gammaln((d-sig+c)/2)-gammaln((sig-c)/2))*gammasgn((sig-c)/2)
    z = (loggamma((l+sig+1j*xi)/2)+loggamma((l-c-1j*xi)/2)-loggamma((l+d-sig-1j*xi)/2)-loggamma((l+d+c+1j*xi)/2))
    return pref*np.exp(z)


LS = np.concatenate([np.arange(0, 12), np.array([14, 17, 21, 26, 32, 40, 60, 100, 200, 1e3, 1e4, 1e6, 1e8])])
XS = np.concatenate([np.linspace(1e-6, 0.3, 61), np.linspace(0.32, 4, 80), np.geomspace(4.2, 400, 50), np.geomspace(1e3,1e8,8)])


def G(x):
    return gammasgn(x)*np.exp(gammaln(x))


def Zflat(c, sig, k):
    return np.pi**(k/2)*G((k-sig+c)/2)*G((k-sig-c)/2)*G(sig-k/2)/(G((sig-c)/2)*G((sig+c)/2)*G(k-sig))


def solve(d, s, kap, k, cs, tmin=1e-3, flat=True):
    cp = kap/2
    sig = s+cp
    sp = s+kap
    c1 = 1-cp
    dl = sig-k
    lg, xg = np.meshgrid(LS, XS, indexing='ij')
    lg, xg = lg.ravel().astype(float), xg.ravel()
    B = xg*np.imag(n_l(c1, lg, xg, sig, d))/(sp-1)
    Z = np.array([np.real(n_l(c, lg, xg, sig, d)) for c in cs])
    sc = (1+lg**2+xg**2)**(-(sp-1-d)/2)
    m = len(cs)
    A = np.hstack([-Z.T, Z.T])*sc[:, None]
    b = (B-tmin*np.minimum(1, xg**2)/sc)*sc
    kw = {}
    if flat:
        zc = np.array([Zflat(c, sig, k) for c in cs])
        kw = dict(A_eq=np.concatenate([zc, -zc])[None, :], b_eq=[dl/(sp-1)*Zflat(c1, sig, k)])
    r = linprog(np.ones(2*m), A_ub=A, b_ub=b, bounds=[(0, None)]*(2*m), method='highs', **kw)
    if r.status != 0:
        return None
    g = r.x[:m]-r.x[m:]
    return g, ((B+g@Z)*sc).reshape(len(LS), len(XS))


if __name__ == "__main__":
    cs = np.round(np.arange(0.0437, 0.985, 0.0391), 4)
    for d, s, k in [(3, 1.5, 2), (3, 1.4, 2), (3, 1.7, 2), (4, 1.51, 2), (6, 1.51, 2)]:
        kp = 2*(k-s)
        for kap in [kp+0.05, kp+0.2, kp+0.4, kp+0.6, kp+0.8, kp+1.0]:
            if kap >= 1.99:
                continue
            r = solve(d, s, kap, k, cs)
            if r is None:
                print("d=%d s=%.2f k=%d kappa=%.2f (kappa'=%.2f) infeasible" % (d, s, k, kap, kp), flush=True)
                continue
            g, M = r
            idx = np.where(np.abs(g) > 1e-7)[0]
            print("d=%d s=%.2f k=%d kappa=%.2f (kappa'=%.2f) ok" % (d, s, k, kap, kp), [(float(cs[i]), float('%.3g' % g[i])) for i in idx], "min by l", np.round(M.min(1)[:4], 5), flush=True)
