"""Curated by Paata Ivanisvili.  Evidence only.  Proposition 3(c) for the cube K=[-1,1]^3 and F(x)=|x|^(-alpha).
Part 1: is F in S_K?  By scaling this is A_1F(b) <= F(b) for all b.   Part 2: E(lam) = sup over b and |a|_inf<=lam of A_1(F^theta)(b+a)/F(b)^theta - 1."""
import numpy as np
g, w = np.polynomial.legendre.leggauss(14); g, w = (g+1)/2, w/2
def nodes(c):                                                    # nodes of [c-1,c+1], graded towards 0 (the singular coordinate plane)
    X, W = [], []
    def piece(L):                                                # integral over [0,L] or [L,0], substitution x=L u^3
        X.append(L*g**3); W.append(abs(L)*3*g*g*w)
    lo, hi = c-1, c+1
    if lo < 0 < hi: piece(lo); piece(hi)
    else:
        for k in range(2): X.append(lo+(hi-lo)*(k+g)/2); W.append((hi-lo)/2*w)
    return np.concatenate(X), np.concatenate(W)
def avg(b, s):
    (x, u), (y, v), (z, t) = (nodes(c) for c in b); return np.einsum('ijk,i,j,k->', (x[:, None, None]**2+y[None, :, None]**2+z[None, None, :]**2)**(-s/2), u, v, t)/8
D = np.array([[1, 0, 0], [1, 1, 0], [1, 1, 1], [1, .5, 0], [1, .5, .5], [1, 1, .5], [1, .2, .1]], float); D /= np.linalg.norm(D, axis=1)[:, None]; R = np.concatenate([np.linspace(.02, 3, 90), np.geomspace(3, 60, 25)])
for al in (.3, .5, .8): print("alpha=%.1f: largest A_1F(b)/F(b) = %.6f (F in S_K iff <= 1)" % (al, max(avg(r*d, al)*r**al for d in D for r in R)))
from scipy.optimize import minimize
al, rng = .5, np.random.default_rng(1)
for th in (.6, .9, 1.0):
    out = []
    for lam in (.1, .05, .025):
        f = lambda p: -avg(p[:3]+lam*np.tanh(p[3:]), al*th)*np.linalg.norm(p[:3])**(al*th); best = 0
        for d in D[:4]:
            for r in (.6, 1.1, 2., 5.):
                m = minimize(f, np.concatenate([r*d, -2*np.sign(d)*(d > 0)]), method='Nelder-Mead', options={'maxiter': 500, 'xatol': 1e-6, 'fatol': 1e-12}); best = max(best, -m.fun-1)
        out.append(best)
    print("alpha=0.5 theta=%.1f:" % th, "  ".join("lam=%.3f E=%.3e E/lam^2=%.3f E/lam=%.3f" % (l, e, e/l**2, e/l) for l, e in zip((.1, .05, .025), out)))
