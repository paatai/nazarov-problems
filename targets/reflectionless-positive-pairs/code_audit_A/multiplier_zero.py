# Curated by Paata Ivanisvili
# Independent check of Theorem 1(b): b_l(0) = (1/2pi) int beta_l(t) dt for the kernel K_{alpha,beta} by graded Gauss quadrature,
# and of the plane identity sum_{l != 1} kappa_l |sigma_l|^2 = 0 (s = n, sigma uniform on S^{n-1}), which is what the remark after
# Theorem 1 predicts for a flat measure (u = 0 on the plane, so the energy per scale of every K_{alpha,beta} vanishes).
import numpy as np
from scipy.special import gamma, eval_gegenbauer, gammaln
from math import pi, sqrt
gx, gw = np.polynomial.legendre.leggauss(16)
def graded(a, b, k=40):                       # nodes on (a,b), geometrically graded towards a
    e = a + (b - a)*np.concatenate([[0], 2.0**(-np.arange(k, -1, -1))]); x = []; w = []
    for u, v in zip(e[:-1], e[1:]):
        x.append((u + v)/2 + (v - u)/2*gx); w.append((v - u)/2*gw)
    return np.concatenate(x), np.concatenate(w)
def P(l, d, c):
    if d == 2: return np.cos(l*np.arccos(np.clip(c, -1, 1)))
    lam = (d - 2)/2; return eval_gegenbauer(l, lam, c)/eval_gegenbauer(l, lam, 1.0)
S = lambda k: 2*pi**(k/2)/gamma(k/2)
th, wth = graded(0, pi)
t1, w1 = graded(0, 1); t2, w2 = np.concatenate([1 + 2*np.arange(20)[:, None] + 1 + gx[None, :]], 0).ravel(), np.tile(gw, 20)
T = np.concatenate([t1, t2]); WT = np.concatenate([w1, w2])
def b0(al, be, s, d, l):
    p = np.exp(T/2)[:, None]; q = 1/p; r2 = 4*np.sinh(T/2)[:, None]**2 + 4*np.sin(th/2)[None, :]**2; r = np.sqrt(r2); c = np.cos(th)[None, :]
    Phi = lambda x: -x**(1 - s)/(s - 1)
    ppc = 2*np.sinh(T/2)[:, None]*p + 2*np.sin(th/2)[None, :]**2        # p^2 - c = (p^2 - 1) + (1 - c)
    qqc = -2*np.sinh(T/2)[:, None]*q + 2*np.sin(th/2)[None, :]**2       # q^2 - c
    # Phi(r) - Phi(p) for t >= 1 with expm1/log1p, r^2 = p^2 (1 + q^4 - 2 c q^2) as pq = 1 (cancellation for large t)
    DP = np.where(p > np.exp(0.5), Phi(p)*np.expm1((1 - s)/2*np.log1p(np.maximum(q**4 - 2*c*q**2, -0.9))), Phi(r) - Phi(p))
    k = al*(ppc*p**(-s - 1) + qqc*q**(-s - 1))*r**(-s - 1) + be*(p**(-s - 1)*(Phi(r) - Phi(q)) + q**(-s - 1)*DP) + (al + be)*c
    return 2*np.sum(WT[:, None]*wth[None, :]*k*P(l, d, c)*np.sin(th)[None, :]**(d - 2))*S(d - 1)/(2*pi)
kap = lambda l, s, d: gamma((l + s)/2)*gamma((l - 1)/2)/(gamma((l + d - s)/2)*gamma((l + d + 1)/2))
def formula(al, be, s, d, l):
    return -(al + be)*pi**(d/2)*gamma((d + 1 - s)/2)/gamma((s - 1)/2)/(pi*(s - 1))*kap(l, s, d)
for s, d in ((2, 4), (3, 7), (6, 12), (2.5, 3), (4, 16)):
    for al, be in ((1, 0), (0, 1), (2, -0.7), (s - 1, 1 - s)):
        print((s, d), (al, round(be, 2)), ["l=%d: %.5f / %.5f" % (l, b0(al, be, s, d, l), formula(al, be, s, d, l)) for l in (0, 2, 3, 4)], flush=True)
def plane(n, d, L):
    x, w = np.polynomial.legendre.leggauss(400); a = (x + 1)*pi/2; w = w*np.sin(a)**(n - 2); tot = 0
    for l in range(0, L, 2):
        m = np.sum(w*P(l, d, np.cos(a)))/np.sum(w); N = 1 if l == 0 else (2*l + d - 2)/(l + d - 2)*np.exp(gammaln(l + d - 1) - gammaln(l + 1) - gammaln(d - 1))
        k = kap(l, n, d) if l < 100 else np.exp(gammaln((l + n)/2) + gammaln((l - 1)/2) - gammaln((l + d - n)/2) - gammaln((l + d + 1)/2))
        tot += k*N*m
    return tot/abs(kap(0, n, d))
print("plane identity (partial sums over l < L, divided by |kappa_0|):")
for n, d in ((2, 3), (2, 4), (3, 5), (4, 8), (6, 12)): print(" n=%d d=%d" % (n, d), ["L=%d: %.5f" % (L, plane(n, d, L)) for L in (20, 60, 180)])
