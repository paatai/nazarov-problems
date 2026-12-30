# Curated by Paata Ivanisvili
# Hostile audit of n129_C4, Corollary 2.4: a version that admits small arbitrary blocks (F4).
# c = T(K,delta)-log(K/2); blocks with |B|-1 < theta(n-1) are arbitrary, theta = (log 4-c)/(log 9-c).
import numpy as np
from numpy.polynomial.legendre import leggauss
xg, wg = leggauss(400); u = (xg+1)/2; tau = u**3; wt = wg/2*3*u**2
def T(s, d):
    es = np.linspace(0, 1+3*s/(4*np.pi), 3001); best = -9
    for e in es:
        mu = 1+3*s/(4*np.pi)-e; B = (2.71+mu)/5+3.98*e+1.15*s
        best = max(best, np.sum(wt*np.log(np.sqrt(4*mu*mu/tau**2+d*d*s*s)+d*B)))
    return best
for d in (.1, .3):
    for K in (11, 15, 20, 35, 40, 60, 100, 300):
        c = T(K, d)-np.log(K/2)
        print('delta=%.1f K=%3d c=%.4f theta=%.4f' % (d, K, c, (np.log(4)-c)/(np.log(9)-c)))
