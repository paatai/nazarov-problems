# Curated by Paata Ivanisvili
"""Floating point sanity checks (not used in the proofs of constructor_A4.md).
(i) bodies of revolution in R^n with the meridian |x|^p+|y|^p = 1: the pointwise inequality 1-e^{-d} <= <grad psi, grad phi> of Lemma 7(a) and the
    inequality E[r|grad phi|^2] <= E[r<grad psi,grad phi>]+E[r d(n-1+n|grad phi|^2)] in the proof of Lemma 7(b) (true for all convex bodies).
(ii) Lemma 9: E f >= (1-B/A)(n-1)/(n+2) (pi/2) E f_- for f = |Tw|^{-3}(A w_i^2-B w_j^2), random s_l in [B^(1/2),A^(1/2)], by Monte Carlo.
(iii) Lemma 7(c) with E[ra(1-e^{-d})] in place of P, max d in place of tau: true for every positive even zonal r with r_2 = 0 on S^2 if d := const-log(Rr)-log(r)/2
    with min d = 0; random r.
usage: OPENBLAS_NUM_THREADS=1 python3 sanity.py"""
import numpy as np
b = (np.arange(200000)+.5)/200000*np.pi/2
for n in (3, 4, 7):
    for p in (1.3, 1.7, 3., 8.):
        q = p/(p-1)
        phi = -np.log(np.cos(b)**p+np.sin(b)**p)/p
        psi = np.log(np.cos(b)**q+np.sin(b)**q)/q
        dphi, dpsi = np.gradient(phi, b), np.gradient(psi, b)
        w = np.sin(b)**(n-2); w /= w.sum()
        r = np.exp((n-1)*phi); r /= (w*r).sum()
        d = psi-phi
        gap = (dpsi*dphi-(1-np.exp(-d)))[5:-5].min()
        L = (w*r*dphi**2).sum(); M = (w*r*dpsi*dphi).sum()+(w*r*d*(n-1+n*dphi**2)).sum()
        print("n=%d p=%.1f: min(<grad psi,grad phi>-(1-e^-d)) = %.1e;  E r|grad phi|^2 = %.5f <= %.5f" % (n, p, gap, L, M))
rng = np.random.default_rng(1)
for n in (3, 5, 10):
    worst = 9e9
    for trial in range(12):
        x0 = rng.uniform(.05, 1.2); A, B = np.exp(2*x0), 1.
        s2 = np.exp(rng.uniform(0, 2*x0, n)); s2[0], s2[1] = A, B
        g = rng.standard_normal((400000, n))
        f = (A*g[:, 0]**2-B*g[:, 1]**2)*((g*g)@s2)**-1.5
        worst = min(worst, f.mean()/((1-B/A)*(n-1)/(n+2)*(np.pi/2)*np.maximum(-f, 0).mean()))
    print("n=%d: min over trials of E f/[(1-B/A)(n-1)/(n+2)(pi/2)E f_-] = %.3f (must be >= 1)" % (n, worst))
from numpy.polynomial import legendre as Lg
x, wx = Lg.leggauss(400); wx = wx/2
worst = 9e9
for trial in range(4000):
    amp = 10**rng.uniform(-2, 0)
    c = np.zeros(31); ks = np.arange(4, 31, 2); c[ks] = rng.standard_normal(len(ks))*rng.choice([0, 1], len(ks))
    v = Lg.legval(x, c)
    if abs(v).max() == 0: continue
    c = c*amp/abs(v).max()*0.95; r = 1+Lg.legval(x, c)
    lam = np.array([Lg.legval(0., np.eye(31)[k]) for k in range(31)])
    a = 1+Lg.legval(x, c*lam)
    d = -np.log(a)-np.log(r)/2; d -= d.min(); m, M = r.min(), r.max(); tau = np.log(M/m)/2
    rk2 = c**2/(2*np.arange(31)+1)
    lhs = np.exp(-3*tau)*rk2.sum()
    rhs = -m*2*(lam*rk2).sum()+(1-m)*np.exp(d.max())*2*(wx*r*a*(1-np.exp(-d))).sum()
    worst = min(worst, (rhs-lhs)/rk2.sum())
print("(iii) n=3: min over random r of (right side - left side of 7(c))/||r-1||^2 = %.4f (must be >= 0)" % worst)
