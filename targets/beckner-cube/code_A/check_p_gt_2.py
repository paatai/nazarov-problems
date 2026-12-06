"""For p>2 (k=1/(p-1) in (0,1)) the convexity hypothesis (iii) fails. Check the n=1 cube inequality
   (1/2)[M(1+a, a) + M(1-a, a)] <= 1   for p in (2, 9/4): Taylor predicts LHS-1 ~ p(p-1)(2-p)(8p-18)/24 * a^4 > 0.
Evidence only (mpmath, 30 digits)."""
import mpmath as mp
from hermite_M import Mfun

mp.mp.dps = 30
for p in ['2.1', '2.2', '2.4', '1.3', '1.7']:
    M = Mfun(p)
    P = mp.mpf(p)
    pred = P * (P - 1) * (2 - P) * (8 * P - 18) / 24
    for a in ['0.05', '0.1', '0.3']:
        a = mp.mpf(a)
        lhs = (M(1 + a, a) + M(1 - a, a)) / 2
        print('p=%s a=%s  LHS-1 = %s   (LHS-1)/a^4 = %s   Taylor coeff = %s' % (p, mp.nstr(a, 3), mp.nstr(lhs - 1, 8),
                                                                              mp.nstr((lhs - 1) / a ** 4, 8), mp.nstr(pred, 8)))
