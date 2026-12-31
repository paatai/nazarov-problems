# Curated by Paata Ivanisvili
# Evidence only: phases theta_l of [Ref, (3.4)] for the orders (s-b,s), b close to 2, non-integer s > 5, 12 <= d <= 15, s < d-3 (used in 4.1).
import numpy as np
from scipy.special import loggamma
eta = np.exp(np.linspace(np.log(1e-4), np.log(1e4), 2500))
A = lambda a: np.imag(loggamma(a+1j*eta))
for d in range(12, 16):
    for b in (1.8, 1.9, 1.95, 1.99):
        lo, hi, arg = 9., -9., None
        for s in np.arange(5.05, d-3, .1):
            for l in range(0, 16):
                a = (l-1+b/2)/2; M = (s-b+1)/2; N = (d+1-s)/2
                th = A(a+M)+A(a+N)-A(a)-A(a+M+N)
                if (th/np.minimum(1, eta)*np.maximum(1, eta)).min() < lo: lo = (th/np.minimum(1, eta)*np.maximum(1, eta)).min()
                if th.max() > hi: hi, arg = th.max(), (round(s, 2), l)
                gap = (np.pi-th)/np.minimum(1, eta)
                if l == 0 and s == 5.05: g0 = gap.min()
                g0 = min(g0, gap.min()) if (l or s > 5.05) else gap.min()
        print("d=%d b=%.2f: min of theta_l*max(1,eta)/min(1,eta) = %.3f, min of (pi-theta_l)/min(1,eta) = %.3f, max theta_l/pi = %.6f at (s,l)=%s" % (d, b, lo, g0, hi/np.pi, arg))
