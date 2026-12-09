"""kappa*(lambda) for lambda -> 1+ (expect -> 1 + beta/2, the exponent of R1 in the continuum limit)."""
import mpmath as mp
from check_R4 import D
mp.mp.dps = 25
for b in [mp.mpf('0.3'), mp.mpf('0.5'), mp.mpf('0.8')]:
    out = []
    for lam in ['1.1', '1.05', '1.02']:
        lam = mp.mpf(lam)
        ks = mp.findroot(lambda x: D(x, lam, b), (1 + b/2 - mp.mpf('0.05'), 1 + b/2 + mp.mpf('0.05')), solver='anderson')
        out.append((mp.nstr(lam, 4), mp.nstr(ks, 10)))
    print("beta =", mp.nstr(b, 2), " 1+beta/2 =", mp.nstr(1 + b/2, 4), " kappa*:", out)
