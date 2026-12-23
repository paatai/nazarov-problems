# Curated by Paata Ivanisvili
# K = {k}.  Notation: delta = delta_{M mubar}, d_j = delta^(j), S_k = sum_{j<k}|d_j|^2, so cost^2 = S_{k+1}/S_k and X says |d_k|^2 <= 4 M^2 S_k.
# (A) Laguerre identity for point masses: A(x) = int_0^oo e^{-s} L_n(x+s)^2 ds = S_{n+1}(M=x/2), n A'(x) = x L_n'(x)^2 + e^x int_x^oo (t-1)e^{-t}L_n'(t)^2 dt >= 0.
# (B) equality in X for K = k{1..n} and equal masses at the k-th roots of unity.
# (C) (P'): int |(1-theta/k) delta_{<k}|^2 dmubar <= S_k (it implies X for K={k}); scan over two atoms, M <= 400, k <= 30, and random search with r <= 4 atoms.
import numpy as np, sys
from numpy.polynomial import laguerre as La
from scipy.integrate import quad
from lib import *
def partA():
    worst = 0
    for n in range(1, 9):
        L = La.Laguerre.basis(n); dL = L.deriv()
        for x in (0.0, 0.3, 0.9, 1.5, 4.0, 10.0, 25.0):
            A = lambda y: quad(lambda s: np.exp(-s)*L(y+s)**2, 0, 60+20*n, limit=400)[0]
            lhs = n*(A(x)-L(x)**2)                                     # A' = A - L_n^2
            rhs = x*dL(x)**2+quad(lambda t: (t-1)*np.exp(x-t)*dL(t)**2, x, x+60+20*n, limit=400)[0]
            ell = [La.Laguerre.basis(j)(x)-(La.Laguerre.basis(j-1)(x) if j else 0) for j in range(n+1)]
            worst = max(worst, abs(lhs-rhs)/(1+abs(lhs)), abs(A(x)-sum(e*e for e in ell))/A(x)); assert lhs > -1e-6*(1+A(x))
    print('(A) max relative error of the identities: %.1e; n A\' >= 0 in all cases' % worst)
def partB():
    out = []
    for k in (2, 3):
        for n in (1, 2, 3):
            for M in (0.5, 2.0, 5.0):
                th = 2*np.pi*np.arange(k)/k+0.3; d = expser(M*muhat(th, np.ones(k)/k, k*n), -1)
                v, c = solve(d, [k*j for j in range(1, n+1)]); out.append(c/D2(M, n))
    print('(B) cost^2/D^2 for K = k{1..n}, equal masses at rotated k-th roots of unity: min %.12f, max %.12f' % (min(out), max(out)))
def partC(kmax=30):
    phis = np.linspace(0.02, np.pi, 80); ws = np.linspace(0.02, 0.98, 25); Ms = np.exp(np.linspace(np.log(0.05), np.log(400), 100))
    P, W, MM = [a.ravel().astype(np.longdouble) for a in np.meshgrid(phis, ws, Ms, indexing='ij')]
    a = [None]+[2*MM*(W+(1-W)*np.exp(-1j*q*P)) for q in range(1, kmax+1)]; d = [np.ones_like(P)+0j]
    for j in range(1, kmax+1): d.append(-sum(q*a[q]*d[j-q] for q in range(1, j+1))/j)
    mp_, mx = [], []
    for k in range(2, kmax+1):
        S = sum(abs(d[j])**2 for j in range(k)); Q0 = sum((1-j/k)*d[j] for j in range(k)); Q1 = sum((1-j/k)*d[j]*np.exp(1j*j*P) for j in range(k))
        mp_.append(float(np.max((W*abs(Q0)**2+(1-W)*abs(Q1)**2)/S))); mx.append(float(np.max(abs(d[k])**2/(4*MM**2*S))))
    print('(C) two atoms, k=2..%d: max of the (P\') quotient per k: %s' % (kmax, ' '.join('%.3f' % x for x in mp_)))
    print('    max of |d_k|^2/(4M^2 S_k) per k: %s' % ' '.join('%.3f' % x for x in mx)); assert max(mp_) < 1+1e-9 and max(mx) < 1+1e-9
partA(); partB(); partC()
