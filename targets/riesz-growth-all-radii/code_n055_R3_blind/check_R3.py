# Curated by Paata Ivanisvili
# Phase theta_l of [Ref,(3.4)] for the orders (s-b,s), b close to 2: must stay in (0,pi).
import numpy as np
from scipy.special import loggamma
eta = np.concatenate([np.logspace(-6, 0, 300), np.linspace(1.01, 60, 1500)])
def A(x): return loggamma(x+2+1j*eta).imag-np.arctan2(eta, x)-np.arctan2(eta, x+1)
def phase(l, d, s, b):
    a = (l-1+b/2)/2; M = (s-b+1)/2; N = (d+1-s)/2
    return A(a+M)+A(a+N)-A(a)-A(a+M+N)
def ok(d, s, b):
    hi = 9; lo = 9
    for l in range(0, 14):
        t = phase(l, d, s, b)
        hi = min(hi, ((np.pi-t)*(1+1/eta)).min()); lo = min(lo, (t*(1+eta)/np.minimum(1, eta)).min())
    return hi, lo
bs = [1.0, 1.5, 1.8, 1.9, 1.96, 1.99, 1.999]
for d in list(range(5, 21))+[24, 30, 40]:
    for s in range(3, d-1):
        good = [b for b in bs if s-b > 1 and min(ok(d, s, b)) > 0]
        inR = s <= 5 or s >= d-3 or d <= 19
        if inR and not good: print('PROBLEM', d, s)
        if (inR and (not good or good[0] > 1.0)) or (not inR and good): print('d', d, 's', s, 'in (R):', inR, 'admissible b in list:', good)
print('done')
