# Curated by Paata Ivanisvili
# Reality (R3) for larger t: D_t(x) = (1/2 pi t) log sup_v p_x(conj v)/p_x(v); two configurations, N = 3 and N = 4.
import math, sys
from reality_lib import Kmat, ratio, conj
from flint import acb_mat
conf={'N=3':([(0.0,1.0),(1.12,1.25)],[(0.0,.5),(.62,.95),(1.15,1.7)],[.1,.5,.8,.9,.97,1.03,1.2,1.32]),
      'N=4':([(0.0,1.0),(1.1,1.3)],[(0.0,.3),(.4,.6),(.75,1.0),(1.2,1.5)],[.1,.3,.5,.8,.9,.97,1.05,1.2,1.35])}
for name,(S,Sig,xs) in conf.items():
    print(name,'x =',xs)
    for t in [float(a) for a in sys.argv[1:]]:
        K=Kmat(S,Sig,t,xs,prec=int(200+12*t)); f=1/(2*math.pi*t)
        r=[ratio(conj(k),k) for k in K]
        print(' t=%5.1f D_t:'%t,' '.join('%.4f'%(f*v) for v in r),'  max of log ratio %.2f'%max(r),flush=True)
