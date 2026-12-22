# Curated by Paata Ivanisvili
"""constructor_A4.md, 5.2: the trace identity  sum_{l even} dim(l) b_l M_l(0) = 0  for the forms of constructor_A5.md.
b_l = |S^{d-2}| int_{-1}^1 (1-t^2)^{-th/2} P_l(t) (1-t^2)^{(d-3)/2} dt, th = d-sigma (Funk-Hecke, P_l(1)=1), M_l from ../code_A5/multipliers.py.
Second part: the same identity in the limit d -> infinity, sum_k w_k M_{2k}(0) = 0, w_k = (1+tau/2)_k/k!, M_n = coefficient of t^n (elementary integrals)."""
import os, sys
import numpy as np
from scipy.special import roots_gegenbauer, gammaln, gamma, beta as Beta, comb
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'code_A5'))
from multipliers import Mult
def b_coef(d, th, Lmax):
    lam = (d-2)/2; t, w = roots_gegenbauer(Lmax//2+20, lam-th/2); S = 2*np.pi**((d-1)/2)/gamma((d-1)/2)
    P0, P1 = np.ones_like(t), t.copy(); out = [S*np.sum(w*P0), S*np.sum(w*P1)]
    for l in range(2, Lmax+1): P0, P1 = P1, ((2*l+2*lam-2)*t*P1-(l-1)*P0)/(l+2*lam-1); out.append(S*np.sum(w*P1))
    return np.array(out)
def dim(d, l): return comb(l+d-1, d-1, exact=False)-(comb(l+d-3, d-1, exact=False) if l >= 2 else 0)
print('d, s, kappa: M_0-term; sum over even l>=2; relative defect of the identity; signs of b_l (l even) and M_l(0) (l>=2 even)')
for d, s, k in ((3, 1.4, 1.5), (3, 1.4, 1.1), (3, 1.45, 1.5), (3, 1.2, 1.7), (4, 1.4, 1.5), (5, 1.45, 1.3), (8, 1.4, 1.5)):
    A = Mult(s, k, 2); th = d-A.sig; L = 400; b = b_coef(d, th, L); ls = np.arange(0, L+1, 2)
    M = np.array([A.M(int(l), 0., d)[0].real for l in ls]); T = np.array([dim(d, int(l)) for l in ls])*b[ls]*M
    # tail: T ~ C (l+lam)^{-m}, with C, m fitted at the end
    x = ls+(d-2)/2; m = -np.log(T[-1]/T[-51])/np.log(x[-1]/x[-51]); tail = T[-1]*x[-1]/(2*(m-1))-0.5*T[-1]
    s2 = T[1:].sum()+tail; print('d=%d s=%.2f k=%.2f: %.8e  %.8e  %.1e  b_l>0: %s  M_l(0)>0: %s  (decay exponent %.2f, tail %.1e)' % (d, s, k, T[0], s2, abs(T[0]+s2)/abs(T[0]), bool((b[ls] > 0).all()), bool((M[1:] > 0).all()), m, tail/abs(T[0])), flush=True)
print('limit d -> infinity: M_0(0); sum over even n>=2 with weights w_k')
for s, k in ((1.4, 1.5), (1.4, 1.1), (1.45, 1.5), (1.2, 1.7)):
    sig = s+k/2; tau = sig-2; e = 1-s-k; ze = -e/2; v = np.linspace(-45, 80, 6251); y = np.exp(v); L = np.log1p(y)
    V = tau/(-e*Beta(sig-ze, ze))*np.exp((sig-ze-1)*v)*np.tanh(tau*L/2)*y*(v[1]-v[0]); ys = np.exp(-sig/2*v)
    ns = np.unique(np.concatenate([np.arange(0, 60, 2), 2*np.round(np.exp(np.linspace(np.log(30), np.log(3e5), 160))).astype(int)]))
    M = np.array([np.sum(V*(np.exp(-(sig+n)/2*L) if n else np.where(v > 12, -sig/2*ys/y, np.exp(-sig/2*L)-ys))) for n in ns])
    kk = ns/2; T = np.exp(gammaln(1+tau/2+kk)-gammaln(1+tau/2)-gammaln(kk+1))*M; i = int(np.searchsorted(ns, 58))
    s2 = T[1:i+1].sum()+np.trapezoid(T[i:]*kk[i:], np.log(kk[i:]))-0.5*T[i]
    print('s=%.2f k=%.2f: %.8f  %.8f' % (s, k, T[0], s2), flush=True)
