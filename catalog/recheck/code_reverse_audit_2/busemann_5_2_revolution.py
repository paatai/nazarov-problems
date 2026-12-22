# Curated by Paata Ivanisvili
"""Quick look for reverse_audit_2.md, N118, (n,k) = (5,2), bodies of revolution in R^5 (evidence only).

ratio = int_S |Lambda f|^(n/k) for f = rho_K^(n-k), int_S rho_K^n = 1 (normalized measure). The conjecture says ratio <= 1,
with equality for ellipsoids. Lambda has the eigenvalue (-1)^i prod_{l<i} (k+2l)/(n-k+2l) on harmonics of degree 2i.
Second number: the same with half of the harmonics (check of the resolution)."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import eval_gegenbauer

n, k = 5, 2
x, w = leggauss(600)
W = w*(1 - x**2)**((n - 3)/2)
W /= W.sum()

def ratio(rho, top):
    f = rho(x)/((rho(x)**n*W).sum())**(1/n)
    f = f**(n - k)
    g, lam = 0*x, 1.
    for i in range(top + 1):
        C = eval_gegenbauer(2*i, (n - 2)/2, x)
        C = C/np.sqrt((C**2*W).sum())
        g += lam*(C*W*f).sum()*C
        lam *= -(k + 2*i)/(n - k + 2*i)
    return (np.abs(g)**(n/k)*W).sum()

def lp(p, h):
    return lambda t: (np.abs(t/h)**p + np.maximum(1 - t**2, 0)**(p/2))**(-1/p)

def c4(t):
    return eval_gegenbauer(4, 1.5, t)/eval_gegenbauer(4, 1.5, 1.)

tests = {'ball': lambda t: 1 + 0*t, 'ellipsoid 1.5': lp(2, 1.5), 'ellipsoid 3': lp(2, 3.)}
for p in (1.2, 1.5, 3, 6, 20):
    tests['l_p sum, p = %s' % p] = lp(p, 1.)
for e in (.1, .2, .4, -.2):
    tests['1 + %s C_4' % e] = lambda t, e=e: 1 + e*c4(t)
for h in (1.5, 2, 3):
    tests['union of two ellipsoids, %s' % h] = lambda t, h=h: np.maximum(lp(2, h)(t)*h**-.2, lp(2, 1/h)(t)*h**.2)
for name, rho in tests.items():
    print('%-30s %.5f %.5f' % (name, ratio(rho, 100), ratio(rho, 50)))
