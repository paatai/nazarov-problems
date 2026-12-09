"""D(kappa) = W(lambda)-W(1) for small kappa (R3 consistency: D>0 on (beta/2, beta])."""
import mpmath as mp
from check_R4 import D
mp.mp.dps = 25
for b in [mp.mpf('0.3'), mp.mpf('0.8')]:
    for lam in [mp.mpf('1.25'), mp.mpf(2), mp.mpf(30)]:
        ks = [b*f for f in [mp.mpf(x) for x in ['0.02','0.1','0.25','0.5','0.5001','0.6','0.75','0.9','1']]]
        print(mp.nstr(b,2), mp.nstr(lam,3), [(mp.nstr(kk/b,4), mp.nstr(D(kk,lam,b),6)) for kk in ks])
