# Curated by Paata Ivanisvili
# Phase theta_l of [Ref, (3.4)] for (d,s) with (P'), all kappa in [0,2(k-s)]: must stay in (0,pi).
import numpy as np
from math import ceil
from scipy.special import loggamma, digamma
from scipy.optimize import brentq
xi = np.concatenate([np.logspace(-5, 0, 150), np.linspace(1.01, 80, 1500)])
eta = xi/2
def lgam(x):                      # arg Gamma(x+i eta), continuous branch, x > -1
    return loggamma(x+2+1j*eta).imag-np.arctan2(eta, x)-np.arctan2(eta, x+1)
def th(l, d, s, kap):
    a = (l-1+kap/2)/2; M = (s+1)/2; N = (d+1-s-kap)/2
    return lgam(a+M)+lgam(a+N)-lgam(a)-lgam(a+M+N)
worst = 1e9
for d in list(range(12, 26))+[30, 40]:
    F = lambda s: digamma(s/2)+digamma((d-s)/2)-digamma(1.5)-digamma((d+1)/2)
    s0 = brentq(F, 3.0, d/2)
    S = [x for x in np.concatenate([np.linspace(3.02, s0-0.01, 12), np.linspace(d-s0+0.01, d-3.02, 12)]) if abs(x-round(x)) > 1e-3 and x < d-1]
    m = (9, None); lo = 9
    for s in S:
        k = ceil(s)
        for kap in np.linspace(0, 2*(k-s), 7):
            for l in range(0, 16):
                t = th(l, d, s, kap)
                g = ((np.pi-t)*(1+1/eta)).min()          # expected size ~ eta for eta -> 0
                if g < m[0]: m = (g, (round(float(s), 3), round(float(kap), 3), l))
                lo = min(lo, (t*(1+eta)/np.minimum(1, eta)).min())
    print('d', d, 's_0 %.4f' % s0, 'min (pi-theta)(1+1/eta) = %.4f at %s;' % m, 'min theta(1+eta)/min(1,eta) = %.4f' % lo, flush=True)
for s in (5.5, 6.0, 6.5):
    print('d 12, s', s, 'kappa 0: min (pi-theta)(1+1/eta) =', ((np.pi-th(0, 12, s, 0.0))*(1+1/eta)).min(), '(must be < 0 for s in (5.355,6.645))')
