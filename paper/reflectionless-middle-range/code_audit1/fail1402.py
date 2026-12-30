# Curated by Paata Ivanisvili
# Where does the matrix fail at s = 1.402? Smallest eigenvalue of the scaled matrix near infinity over the angle, for many |p| (not rigorous, own formulas of own_M.py).
import mpmath as mp
from own_M import Cert
mp.mp.dps=50; c=Cert('/tmp/mr/run/cert_S_1333_1400.txt')
def low(R,s,na=25):
    best=(9,0)
    for k in range(na):
        om=mp.pi*k/(na-1); M,H=c.hat(2,1/mp.mpf(R),om,s); e=min(mp.eigsy(mp.matrix(M),eigvals_only=True)); best=min(best,(float(e),float(om)))
    return best
for s in ('1.402','1.401','1.4'):
    print('s =',s,' '.join('|p|=%s: %.2e (%.2f)'%((R,)+low(R,s)) for R in ('1.6','1.8','2','2.1','2.2','2.5','3','4','6','8','8.3','8.5','9','10','20','100','1000','1e6')),flush=True)
