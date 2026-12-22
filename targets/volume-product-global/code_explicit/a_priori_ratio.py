# Curated by Paata Ivanisvili
"""A priori bound for solutions of Problem 5 (floating point).  In isotropic position h(u)^2 = const/m2(u), m2(u) = second moment of the normalized marginal F_u on [-1,1]:
F even, F^(1/(n-1)) concave, integral 1, F(0) = c0 the same for all u.  For given c0 the extremal second moments are attained by
min: F^(1/(n-1)) constant on [0,s], then linear to 0 at 1;   max: F^(1/(n-1)) linear on [0,1].
Prints sup over c0 of (m_max/m_min)^(1/2) >= max h/min h, and its value at c0 = kappa_{n-1}/kappa_n."""
import numpy as np
from math import gamma, sqrt, pi
from scipy.optimize import brentq
from scipy.integrate import quad
def mm(n, c0):
    s = (n/(2*c0)-1)/(n-1)
    lo = 2*c0*(s**3/3+quad(lambda t: t*t*((1-t)/(1-s))**(n-1), s, 1)[0])
    f = lambda b: c0*(1-(1-b)**n)/(n*b)-.5
    b = brentq(f, 1e-12, 1) if f(1) < 0 else 1.
    hi = 2*c0*quad(lambda t: t*t*(1-b*t)**(n-1), 0, 1)[0]
    return lo, hi
for n in (3, 4, 5, 6, 7, 8, 10, 15, 20, 50, 100):
    cb = gamma(n/2+1)/(sqrt(pi)*gamma((n+1)/2))
    cs = np.linspace(.501, n/2-.001, 1500)
    q = [sqrt(mm(n, c)[1]/mm(n, c)[0]) for c in cs]
    i = int(np.argmax(q)); l, h = mm(n, cb)
    print("n = %3d: sup ratio %.3f (at c0 = %.3f);  at the constant of the ellipsoids c0 = %.4f: %.3f" % (n, q[i], cs[i], cb, sqrt(h/l)))
