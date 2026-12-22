# Re-computation of the numbers quoted in constructor_A.md, section 8, item 7, and two direct tests of Lemma 3.
import numpy as np
from bracket import logdetGamma
from scipy.special import gamma, hyp2f1
r = 400.
print("r = 400: s, argmax M, max_M(2Ms+log det Gamma_M)/((16/3) r s^1.5)")
for s in (5., 20., 80., 320.):
    M0 = 4*r*np.sqrt(s); best = (-1e99, 0)
    for M in np.unique(np.linspace(0.3*M0, 1.4*M0, 111).astype(int)):
        v = 2*M*s + logdetGamma(r, int(M))
        if v > best[0]: best = (v, M)
    print(s, best[1], round(best[0]/(16/3*r*s**1.5), 4))
# Lemma 3, M = 1 and M = 2: exact moments versus the bound (1+2/(2-tau))^M / det Gamma
print("tau, M=1: exact/bound ; M=2, |rho|^2 = 0, .5, .9, .99: exact/bound (must be <= 1)")
for tau in (1.0, 1.5, 1.8, 1.95, 1.99, 1.999):
    a = 1 + 2/(2-tau)
    e1 = gamma(1-tau/2)
    row = [e1**2*hyp2f1(tau/2, tau/2, 1, x)*(1-x)/a**2 for x in (0., .5, .9, .99)]
    print(tau, round(e1/a, 5), [round(float(x), 5) for x in row])
