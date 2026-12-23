"""Curated by Paata Ivanisvili.  Evidence only.  Proposition 3(b) for the unit ball of R^3 and F(x)=1/|x-b| (superharmonic, so in S_K).
E(lam) = sup over b of A_1(F^theta)(a)/F(0)^theta - 1 with a = lam*b/|b| (the best direction).  theta<1: E ~ lam^2.  theta=1: E ~ lam."""
import numpy as np
from scipy.optimize import minimize_scalar
x, w = np.polynomial.legendre.leggauss(400)
def avg(D, s):                      # average of |x|^(-s) over the unit ball with centre at distance D from 0
    def part(lo, hi, f):
        # substitution rho = lo+(hi-lo)*u^2 is harmless and improves the point rho=0
        u = (x+1)/2; r = lo+(hi-lo)*u*u; return (w/2*2*u*(hi-lo)*f(r)).sum()
    tot = 0.0
    if D < 1: tot += part(0, 1-D, lambda r: 4*np.pi*r**(2-s))
    lo, hi = abs(1-D), 1+D
    if D > 0: tot += part(lo, hi, lambda r: 2*np.pi*r**(2-s)*(1-np.clip((r*r+D*D-1)/(2*r*D), -1, 1)))
    return tot/(4*np.pi/3)
for th in (.5, .8, .95, 1.0):
    out = []
    for lam in (.1, .05, .025, .0125):
        g = np.concatenate([np.linspace(lam, 3, 400), np.geomspace(3, 400, 200)]); val = [avg(d-lam, th)*d**th for d in g]; i = int(np.argmax(val)); lo, hi = g[max(i-1, 0)], g[min(i+1, len(g)-1)]
        m = minimize_scalar(lambda d: -avg(d-lam, th)*d**th, bounds=(lo, hi), method='bounded', options={'xatol': 1e-10}); out.append((-m.fun-1, m.x))
    print("theta=%.2f:" % th, "  ".join("lam=%.4f E=%.3e E/lam^2=%.3f (|b|=%.2f)" % (l, e, e/l**2, b) for l, (e, b) in zip((.1, .05, .025, .0125), out)))
