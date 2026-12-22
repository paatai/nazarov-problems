# Curated by Paata Ivanisvili
"""Checks for Section 3.3 (case d<=11): theta_l in (0,pi) for all s in (1,d), 0<=kappa<2, s+kappa<d, d<=11,
and the inequality Psi(p)+Psi(q)-Psi(sigma1)-Psi(sigma2) >= g(d) = Psi(3/2)+Psi((d+1)/2)-2 Psi(d/4) >= g(11) > 0
with p=3/2+kappa/4, q=(d+1)/2-kappa/4, sigma1=min(sigma,d-sigma)/2, sigma2=d/2-sigma1."""
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
from scipy.special import loggamma, digamma

g = lambda d: digamma(1.5)+digamma((d+1)/2)-2*digamma(d/4)
print("g(11) = %.12f, 4 log 2 - pi + 199/420 = %.12f" % (g(11), 4*np.log(2)-np.pi+199/420))
xi = np.concatenate([np.geomspace(1e-5, 1, 80), np.linspace(1.05, 80, 160)])
e = xi/2
worst = (9, None)
worst_case2 = 9
for d in range(3, 12):
    for s in np.arange(1.01, d-0.005, 0.1):
        for kap in np.arange(0, 2, 0.1):
            if s+kap >= d-1e-9 or kap >= 1.9999:
                continue
            sig = s+kap/2
            a = lambda l: (l-1+kap/2)/2
            M, N = (s+1)/2, (d+1-s-kap)/2
            A = lambda x: np.imag(loggamma(x+1j*e))
            for l in range(0, 10):
                al = a(l)
                th = A(al+M)+A(al+N)-A(al)-A(al+M+N)
                v = min(th.min(), (np.pi-th).min())
                if v < worst[0]:
                    worst = (v, (d, round(s, 3), round(kap, 3), l))
            s1 = min(sig, d-sig)/2
            p, q = 1.5+kap/4, (d+1)/2-kap/4
            if s1 > p:
                worst_case2 = min(worst_case2, digamma(p)+digamma(q)-digamma(s1)-digamma(d/2-s1)-g(d))
print("min over the grid of min(theta_l, pi-theta_l) = %.3e at (d,s,kappa,l) =" % worst[0], worst[1])
print("min over case 2 of [Psi(p)+Psi(q)-Psi(sigma1)-Psi(sigma2)] - g(d) = %.4f (should be >= 0)" % worst_case2)
