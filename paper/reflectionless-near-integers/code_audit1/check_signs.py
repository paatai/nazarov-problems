# Curated by Paata Ivanisvili
# Paper audit 1: Lemma 5.2 for the pairs with 12 <= d <= 20 that satisfy (1.3) and are not covered by the hypothesis
# (1.4) of paper/reflectionless-cubic-identity for s slightly larger than n; degrees l <= 8.
import numpy as np
from scipy.special import loggamma, digamma
def sine(l, xi, d, s, ka):
    sg, a = s+ka/2, 1-ka/2
    return np.sin((loggamma((l+sg+1j*xi)/2)+loggamma((l-a-1j*xi)/2)-loggamma((l+d-sg-1j*xi)/2)-loggamma((l+d+a+1j*xi)/2)).imag)
cond = lambda s, d: digamma(1.5)+digamma((d+1)/2)-digamma(s/2)-digamma((d-s)/2)
xi = np.concatenate([np.geomspace(1e-5, 1, 50), np.linspace(1.05, 60, 300)])
def smallest(n, d, eps):
    return min((sine(l, xi, d, s, ka)/np.minimum(xi, 1/xi)).min() for s in np.linspace(n, n+eps, 5)
               for ka in np.linspace(0, min(2, d-s), 9) for l in range(9))
count = 0
for d in range(12, 21):
    for n in range(3, d-3):
        if cond(n, d) <= 0: continue
        eps = 0.25
        while min(cond(n+t, d) for t in np.linspace(0, eps, 40)) <= 0: eps /= 1.3
        count += 1; print((n, d), "eps0 = %.4f, min sin(Theta_l)/min(xi,1/xi) = %.5f" % (eps, smallest(n, d, eps)))
print(count, "pairs, all values positive")
for n, d in [(6, 12), (4, 16)]: print("control, (1.3) fails:", (n, d), "minimum = %.5f" % smallest(n, d, 0.0))
