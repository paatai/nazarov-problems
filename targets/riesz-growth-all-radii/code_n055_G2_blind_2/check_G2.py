# Curated by Paata Ivanisvili
# (1) phases of [Ref,(3.4)] for the orders (3/2,2) in R^d; (2) exponents at the end of the proof of Theorem G2.
import numpy as np
from scipy.special import loggamma
eta = np.concatenate([np.logspace(-6, 0, 300), np.linspace(1.01, 60, 1500)])
A = lambda x: loggamma(x+2+1j*eta).imag-np.arctan2(eta, x)-np.arctan2(eta, x+1)
def phase(l, d, s, b):
    a = (l-1+b/2)/2; M = (s-b+1)/2; N = (d+1-s)/2
    return A(a+M)+A(a+N)-A(a)-A(a+M+N)
hi = lo = 9
for d in range(4, 61):
    for l in range(0, 14):
        t = phase(l, d, 2, .5)
        hi = min(hi, ((np.pi-t)*(1+1/eta)).min()); lo = min(lo, (t*(1+eta)/np.minimum(1, eta)).min())
print('orders (3/2,2), 4<=d<=60: min of (pi-theta)(1+1/eta) = %.4f, min of theta(1+eta)/min(1,eta) = %.4f (both must be > 0)' % (hi, lo))
# exponents: T = log-scale 1, t_2 = T^x, M = T^m
for beta in (.02, .1, .3):
    e = min(beta/4, .05)
    first = min(max(2*e/3+4*x/3, 4-4*x) for x in np.linspace(1/3, .95, 200001))
    second = (2-e)*(4/3+beta)/(8/3-beta)
    print('beta', beta, 'eps_*', e, 'first case: min exponent %.6f, claimed %.6f;' % (first, 1+e/2), 'second case: %.6f >= %.6f' % (second, 1+9*beta/8-2*e))
