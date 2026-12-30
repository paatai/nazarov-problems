# Curated by Paata Ivanisvili
# real s in [2 n2-1, 2 n2], d=4 n2: H^{2 n2} on E^{n2} with E as in verify_max_3060.py, (a,b) adapted to s; T<0 and (2.1) verified by branch and bound.
import numpy as np
from zero_and_noninteger import *
for n2 in (22,24):
    out=[]
    for s in (2*n2-0.02,2*n2-0.25,2*n2-0.5,2*n2-0.75,2*n2-1.0):
        m=s/(2*n2); best=None
        for a in np.arange(0.33,0.28,-0.005):
            b,g=setup(a,m)
            if b is None: continue
            T,b,F0=Tval(a,n2,s)
            if T>=0: continue
            ok=bnb(a,b,th=(2*n2-s)/(2*n2))
            if ok[0]: best=(T,a,b,F0); break
        out.append((s,best))
    print('n2',n2,'d',4*n2,' '.join('s=%.2f:%s'%(s,('T=%.4f(a=%.3f)'%(q[0],q[1]) if q else '--')) for s,q in out),flush=True)
