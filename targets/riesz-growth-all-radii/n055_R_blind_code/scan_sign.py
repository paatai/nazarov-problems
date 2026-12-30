# Curated by Paata Ivanisvili
# Sign of m_l(xi): phase Phi_l must stay in (-pi/2, pi/2).  kappa = s-1-2g, beta = s-1-g.
import numpy as np
from scipy.special import loggamma

def phase(l, xi, d, s, g):
    beta = s-1-g
    eta = xi/2
    A = lambda a: loggamma(a+1j*eta).imag
    return (-np.arctan(xi/g)+A((l+beta)/2)-A((l+g)/2)+A((l+d-beta)/2)-A((l+d-g)/2))

xi = np.concatenate([np.logspace(-6, 0, 200), np.linspace(1, 60, 1200), np.logspace(np.log10(60), 4, 300)])
ls = np.arange(0, 41)
def scan(ds, srange, gs):
    worst = {}
    for d in ds:
        lo = 9; hi = 9; arg = None
        for s in srange(d):
            for g in gs:
                if s-1-2*g <= 0: continue
                for l in ls:
                    ph = phase(l, xi, d, s, g)
                    # distance to +-pi/2 multiplied by (1+xi): expected decay 1/xi
                    m1 = ((np.pi/2-ph)*(1+xi)).min(); m2 = ((np.pi/2+ph)*(1+xi)).min()
                    if m1 < hi: hi = m1; arg = (s, g, l)
                    lo = min(lo, m2)
        worst[d] = (hi, lo, arg)
    return worst
gs = [1e-3, 1e-2, 0.05, 0.25]
print('range s in (3,5), kappa<4:')
for d, v in scan(range(5, 24), lambda d: np.arange(3.05, min(5.0, d-1), 0.1), gs).items(): print(d, v)
print('range s in (1.6,d-1), d<=11:')
for d, v in scan(range(3, 12), lambda d: np.arange(1.6, d-1, 0.1), gs).items(): print(d, v)
