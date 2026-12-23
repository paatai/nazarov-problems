# Curated by Paata Ivanisvili
# As ratio_search.py, but with both measures on a fixed m x m grid (cancellation is easier there); only the masses are optimized. Evidence only.
import sys, numpy as np, time
from ratio_search import Conf
rng=np.random.default_rng(5)
tm=float(sys.argv[1])
for m in (4,5,6):
    g=np.arange(m)/(m-1.0); P=np.array([(a,b) for a in g for b in g])+0.0
    for name in ('riesz','beurling','rot7','spiral','riesz1'):
        C=Conf(P,name,2.0); M=len(P); best=0; t0=time.time()
        while time.time()-t0<tm:
            ls=rng.normal(size=M)*rng.uniform(0,3); lw=rng.normal(size=M)*rng.uniform(0,3)
            half=rng.random()<0.5
            if half: ls=ls-8*(P[:,0]>0.5); lw=lw-8*(P[:,0]<=0.5)
            r=C.ratio(ls,lw); fail=0; st=1.0
            while fail<400 and time.time()-t0<tm:
                k=rng.random(M)<rng.uniform(0.05,0.5); s=st*np.exp(rng.uniform(-3,0.7))
                l2=ls+rng.normal(size=M)*k*s*(rng.random()<0.7); w2=lw+rng.normal(size=M)*k*s*(rng.random()<0.7); r2=C.ratio(l2,w2)
                if r2>r*1.00001: ls,lw,r,fail=l2,w2,r2,0
                else: fail+=1
            best=max(best,r)
        print('grid %dx%d'%(m,m),name,'squares',len(C.B),'best ratio %.3g'%best,flush=True)
