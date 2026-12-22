"""Size of the constants of Theorem 1 and Corollary 3 (only to see where the statement is not trivial), and comparison with the plank bound L(K) <= sqrt(m)/d(K)."""
import numpy as np
from scipy.optimize import brentq
for c in (1., .5, .1):
    rho = 2+16/c**2; gam = 2*np.log(rho)/np.log(1.5); lam = np.log2(24/c); lG = gam*np.log(1.5*lam)
    f = lambda u: np.log(4)-2*u+gam*np.log(1+u-np.log(2))+np.log(16)+lG         # u = ln(1/eps): 4 eps^2 (1+ln(1/(2eps)))^gamma * 16 Gamma <= 1
    u = brentq(f, gam, 1e5) if f(gam) > 0 else gam; lC = np.log(6/c)+u
    h = lambda v: np.log(2)-2*v+gam*np.log(1+v+gam/2); v = brentq(h, gam, 1e5) if h(gam) > 0 else gam          # v = ln(1/theta_1)
    lC3 = lC+v; w = brentq(lambda s: s/2-np.log(c)-lC3-gam/2*np.log(1+s), 10*gam, 1e6)
    print('c=%.1f: rho=%.0f gamma=%.2f  C(c)=10^%.1f  C\'(c)=10^%.1f; the bound C\'(ln em)^{gamma/2} is smaller than sqrt(m)/c only for m > 10^%.0f' % (c, rho, gam, lC/np.log(10), lC3/np.log(10), w/np.log(10)))
