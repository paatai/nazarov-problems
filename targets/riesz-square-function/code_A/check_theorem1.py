# Curated by Paata Ivanisvili
"""Numerical sanity check of Theorem 1 (constructor_A.md).

Claim: Im k_l(tau) > 0 for all integers l >= 0 and all tau > 0   <=>
       psi(s/2) + psi((d-s)/2) <= psi(3/2) + psi((d+1)/2)            (G)

theta_l(tau) = A((l+s)/2) + A((l+d-s)/2) - A((l-1)/2) - A((l+d+1)/2),
A(a) = continuous argument of Gamma(a + i tau/2).
The script samples (s,d) (d real as well), l and tau, and compares sup theta_l with pi.
It is a plausibility check only; the proof in the report does not use it.
"""
import numpy as np
from scipy.special import loggamma, digamma
from scipy.optimize import brentq

def A(a, eta):
    # continuous argument of Gamma(a+i eta), eta>0; scipy's loggamma is analytic off (-inf,0]
    return np.imag(loggamma(a + 1j*eta))

def theta(l, s, d, tau):
    e = tau/2
    return A((l+s)/2, e) + A((l+d-s)/2, e) - A((l-1)/2, e) - A((l+d+1)/2, e)

def G(s, d):
    return digamma(1.5) + digamma((d+1)/2) - digamma(s/2) - digamma((d-s)/2)

taus = np.concatenate([np.logspace(-3, 0, 40), np.logspace(0, 3.0, 80)])
rng = np.random.default_rng(1)
bad = 0; minmargin = 1e9; n = 0
for trial in range(1500):
    d = rng.uniform(2, 40) if trial % 2 else float(rng.integers(2, 41))
    s = rng.uniform(1, d)
    g = G(s, d)
    if abs(g) < 1e-3:
        continue
    n += 1
    m = -1e9; mn = 1e9
    for l in list(range(0, 8)) + [25, 100]:
        th = theta(l, s, d, taus)
        m = max(m, th.max()); mn = min(mn, th.min())
    good_num = m < np.pi
    if good_num != (g > 0):
        # near the boundary the violation can sit below the smallest tau
        print("MISMATCH", d, s, g, m - np.pi); bad += 1
    if mn <= 0:
        print("theta not positive", d, s, mn); bad += 1
print("pairs tested", n, " mismatches", bad)

# reduction l=0 => all l : check pi - theta_l >= E_l > 0 on the critical curve
def sd(d):
    if G(d/2, d) >= 0:
        return None
    return brentq(lambda s: G(s, d), 3.0, d/2, xtol=1e-13)

print("closed form at d=11, s=5.5: G = %.12f ; 4 ln2 - pi + 199/420 = %.12f" %
      (G(5.5, 11), 4*np.log(2) - np.pi + 199/420))
print("real threshold d* with G(d/2,d)=0:", brentq(lambda d: G(d/2, d), 11, 12))
for d in list(range(12, 21)) + [25, 30, 40, 60, 100, 1000]:
    s0 = sd(d)
    m = max(theta(l, s0, d, taus).max() for l in range(0, 25))
    ints = [n for n in range(2, d) if G(n, d) >= 0 and 3 < n < d-3]
    print("d=%4d  s_d=%.6f  3+8/(d(pi^2/2-4))=%.4f  max theta at s_d minus pi = %.2e  extra integer n: %s" %
          (d, s0, 3 + 8/(d*(np.pi**2/2-4)), m-np.pi, ints))
