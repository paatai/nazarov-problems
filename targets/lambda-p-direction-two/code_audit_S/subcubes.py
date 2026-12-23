# Curated by Paata Ivanisvili
# Attack (i): could a subcube C of {0,1}^r contain more than K(4/sqrt6)^dim(C) points of the random set F of density (2/3)^{r/2}?
# (Then lambda_4(F)^2 >= |F cap C| (6^{1/4}/2)^{2 dim C} > K.)  Union bound over all 3^r subcubes, P(Bin(M,p)>=t) <= (e M p/t)^t.
from math import lgamma, log, e
def lC(r, d): return lgamma(r+1)-lgamma(d+1)-lgamma(r-d+1)
def bound(r, K):
    worst = (-1e300, None)
    for d in range(r+1):
        t = K*(4/6**.5)**d if d < 600 else float('inf')
        if t > 2.0**d: continue                       # impossible event
        lE = d*log(2)-r/2*log(1.5)
        v = lC(r, d)+(r-d)*log(2)+t*(1+lE-log(t))
        worst = max(worst, (v, d))
    return worst
for K in (4, 8, 12, 20):
    print('K=%2d ' % K, '  '.join('r=%d: log bound %.1f (d=%d)' % (r, *bound(r, K)) for r in (50, 100, 200, 400)))
