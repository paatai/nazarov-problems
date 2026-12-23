# Curated by Paata Ivanisvili
# Hostile audit A, test 3 (own code): the estimator of Theorem 1 in simulation (n = 7, kappa = 4), inequalities of Theorems 2 and 3, Corollary 2.
import numpy as np
from math import comb, log, log2, exp, ceil, sqrt, lgamma, floor
from decks import deck_table
rng = np.random.default_rng(5)
def ltail(n, p, k):                                                   # log P[Bin(n,p) >= k], stable for tiny values
    a = [lgamma(n+1)-lgamma(j+1)-lgamma(n-j+1)+j*log(p)+(n-j)*log(1-p) for j in range(k, min(n, k+400)+1)]; m = max(a); return m+log(sum(exp(t-m) for t in a))
# (a) estimator of Section 3.3 exactly as described
n, kap, p, delta = 7, 4, .5, .1
Dk = deck_table(n, kap)[kap]; C = comb(n, kap); Dx = Dk/C
sub = {j: deck_table(j, kap)[kap]/comb(j, kap) for j in range(kap, n+1)}
M = ceil(2*C*C*((kap+2)*log(2)+log(1/delta))); pi = exp(ltail(n, p, kap)); T = ceil((2*M+8*log(2/delta))/pi)
pw = 1 << np.arange(n)[::-1]; err = 0; runs = 0; worst = 0
for x in range(2**n):
    bits = (x // pw) % 2
    for rep in range(2):
        S = rng.random((T, n)) < p; L = S.sum(1); keep = np.flatnonzero(L >= kap)
        assert len(keep) >= M; keep = keep[:M]; F = np.zeros(2**kap)
        for j in range(kap, n+1):
            R = S[keep][L[keep] == j]
            if len(R) == 0: continue
            w = np.array([0]*len(R)); 
            idx = np.nonzero(R)[1].reshape(-1, j); w = (bits[idx]*(1 << np.arange(j)[::-1])).sum(1)
            F += sub[j][w].sum(0)
        F /= M; d = np.abs(F-Dx).max(1); ok = np.flatnonzero(d < 1/(2*C)); runs += 1; worst = max(worst, d[x]*2*C)
        if len(ok) != 1 or ok[0] != x: err += 1
print('(a) n = 7, kappa = 4, p = 1/2, delta = 0.1: M = %d, T = %d, bound of Theorem 1 %.3g ; %d runs over all 128 words, %d errors, largest deviation %.2f of the allowed one' % (M, T, 1+16*C*C*(kap+1+log(1/delta))/pi, runs, err, worst))
# (b) Theorem 2: P[Bin(m,p) >= k] <= p^{k/4} for m = ceil(p^{-1/2}), p <= 1/1000 and every k in 1..m
mx = -1e9
for e in np.linspace(3, 9, 61):
    p = 10**-e; m = ceil(p**-.5)
    for k in list(range(1, min(m, 40)+1))+[m]: mx = max(mx, ltail(m, p, k)-k/4*log(p))
print('(b) max of log P[Bin(m,p) >= k] - (k/4) log p over p in [1e-9,1e-3], k: %.3f <= 0' % mx); assert mx <= 0
# (c) Theorem 3(i): p = k/(e^2 n), 8 <= k <= n: P[Bin(n,p) >= k] <= e^{-k}, 1/n < p < 1
mx = -1e9
for nn in (8, 9, 20, 100, 1000, 10000):
    for k in {8, 9, 10, min(nn, 30), int(nn**.5)+8, nn//2+4, nn}:
        if 8 <= k <= nn: p = k/(exp(2)*nn); assert 1/nn < p < 1; mx = max(mx, ltail(nn, p, k)+k)
print('(c) max of log P[Bin(n,p) >= k] + k: %.3f <= 0' % mx); assert mx <= 0
# (d) Theorem 3(ii): m = floor((c/(e^2 p))^{1/(1-g)}), k = ceil(c m^g): P[Bin(m,p) >= k] <= e^{-k} and k >= c 2^{-g} (c/e^2)^{g/(1-g)} p^{-g/(1-g)}
mx = -1e9; mn = 1e9
for c in (1., .5, .1):
    for g in (.1, .3, .5, .7):
        for t in np.linspace(0, 6, 25):
            p = c/(2*exp(2))*10**-t; z = (c/(exp(2)*p))**(1/(1-g)); m = floor(z*(1+1e-12))
            if m > 10**7: continue
            k = max(1, ceil(c*m**g-1e-9)); assert m <= p**(-1/(1-g))*(1+1e-9)
            mx = max(mx, ltail(m, p, k)+k); mn = min(mn, k/(c*2**-g*(c/exp(2))**(g/(1-g))*p**(-g/(1-g))))
print('(d) max of log P[Bin(m,p) >= k] + k: %.3f <= 0 ; min of k / (lower bound in p): %.3f >= 1' % (mx, mn)); assert mx <= 1e-9 and mn >= 1-1e-9
# (e) Corollary 2: the bracket |log T - kappa log(1/p)| <= kappa (log n + 4) + log(2+L) + 3 + log(1/(1-2 delta)) for the two bounds of Theorem 1
S = {1: 2, 2: 4, 3: 7, 4: 12, 5: 16, 6: 30, 7: 48}
worst = 0
for nn in range(2, 48):
    k = min(j for j in S if S[j] > nn)
    for A in (1, 1.5, 3, 10):
        for d in (.49, .2, 1e-3):
            p = nn**-A; L = log(1/d); lp = ltail(nn, p, k); lo = log(1-2*d)-lp; lc = lgamma(nn+1)-lgamma(k+1)-lgamma(nn-k+1)
            up = np.logaddexp(0, log(16)+2*lc+log(k+1+L)-lp); B = k*(log(nn)+4)+log(2+L)+3+log(1/(1-2*d))
            worst = max(worst, abs(lo+k*log(p))/B, abs(up+k*log(p))/B)
print('(e) Corollary 2, n = 2..47 (kappa from S(k) = 2, 4, 7, 12, 16, 30, 48): largest quotient %.3f <= 1' % worst); assert worst <= 1
