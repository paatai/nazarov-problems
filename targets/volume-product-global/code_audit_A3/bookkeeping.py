# Curated by Paata Ivanisvili
"""Elementary facts and exponents used in constructor_A3.md.
(1) mu-1-log mu >= (sqrt mu-1)^2, and ||W1||^2 <= 9Y, ||W2|| <= 3Y for eigenvalues with product 1 (random test, n = 2..40).
(2) |lam_k| by the Gamma formula; 1/|lam_k| >= (k/n)^((n-2)/2) for k >= n; max of dim(H_k) lam_k^2/(1+k/n); E_k^2 lam_k^2 largest at k = 4: smallest n for which this holds.
(3) 5.4: log of Ck1^2 (Cn/k1)^(n-2) n^n C n^2 S^(1/4) minus log(n^-10 S), k1 = max(n^4, S^(-4/n)), C = 10, on a grid of S from n^-(Q/2) to n^(-n^2), Q = 400: must be < 0 for large n.
(4) 5.5: log of n^(4C+1) S^(1/5) etc. as in (iii), (iv) with k1^C, C = 12: S^(1/4-4C/n) n (n^(4C)+...) <= n^-3 and n^6.5 S^(1/2) k1^C <= 1; smallest exponent Q for which both hold for all S <= n^(-Q/2) (n = 10^3, 10^4, 10^6)."""
import numpy as np
from math import lgamma, log, pi
rng = np.random.default_rng(1); bad = 0
for _ in range(200000):
    n = rng.integers(2, 41); l = rng.normal(size=n)*10**rng.uniform(-3, 1); l -= l.mean(); m = np.exp(np.clip(l, -300, 300)); Y = ((np.sqrt(m)-1)**2).sum(); H = np.sqrt(((m-1)**2).sum()); bad += not ((m-1).sum() >= Y*(1-1e-9) and (H*H <= 9*Y*(1+1e-9) if Y <= 1 else H <= 3*Y*(1+1e-9)))
print("(1) violations:", bad)
ll = lambda k, n: lgamma((k+1)/2)+lgamma((n-1)/2)-lgamma(.5)-lgamma((n-1+k)/2)               # log |lam_k|
dim = lambda k, n: log(2*k+n-2)+lgamma(k+n-2)-lgamma(k+1)-lgamma(n-1)                          # log dim H_k
ok = all(-ll(k, n) >= (n-2)/2*log(k/n)-1e-9 for n in range(4, 200, 7) for k in list(range(n+n%2, 6*n, 2))+[10**4, 10**6]); mx = max((np.exp(dim(k, n)+2*ll(k, n))/(1+k/n), n, k) for n in range(3, 200, 5) for k in list(range(0, 400, 2))+[10**3, 10**4, 10**6])
E = lambda k, n: k*(k+n-2); nn = [n for n in range(3, 60) if all(2*log(E(k, n))+2*ll(k, n) <= 2*log(E(4, n))+2*ll(4, n)+1e-12 for k in range(4, 4000, 2))]
print("(2) lower bound for 1/|lam_k|:", ok, "| max dim lam^2/(1+k/n) = %.3f at n=%d k=%d" % mx, "| E_k^2 lam_k^2 maximal at k=4 for n >=", min(m for m in nn if all(j in nn for j in range(m, 60))))
def high(n, s, C=10.0, Q=400):                                                                 # s = -log S
    k1 = max(4*log(n), 4*s/n); return log(C)+2*k1+(n-2)*(log(C*n)-k1)+n*log(n)+log(C)+2*log(n)-s/4+10*log(n)+s
for n in (50, 100, 200, 1000, 10**5): S = np.exp(np.linspace(log(200*log(n)), log(n*n*log(n)), 4000)); print("(3) n=%d: max of the logarithm %.1f" % (n, max(high(n, s) for s in S)))
def need(n, C=12):
    for Q in range(20, 4000, 10):
        S = np.exp(np.linspace(log(Q/2*log(n)), log(n**3*log(n)), 3000)); k1 = np.maximum(4*log(n), 4*S/n)
        if (log(n)-S/4+C*k1 <= -3*log(n)).all() and (6.5*log(n)-S/2+C*k1 <= 0).all(): return Q
print("(4) sufficient Q for C = 12:", {n: need(n) for n in (10**3, 10**4, 10**6)}, " (necessary at S = n^(-Q/2): Q >= 32(C+1) = 416)")
