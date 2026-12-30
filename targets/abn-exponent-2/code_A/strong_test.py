# Curated by Paata Ivanisvili
# Sigma fixed; compare S = interval with S = two components of the same total length.
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from conv_test import delta, build
for c,g in [([.5,.5],[.05]),([.7,.3],[.05]),([.5,.5],[.2]),([.7,.3],[.2]),([.8,.2],[.1])]:
    for r in [1.6,2.0]:
        Sig=build(np.array(c)*r,np.array(g)*r)
        L0=-np.log(delta([(0,2*r)],Sig)); LI=-np.log(delta([(0,2*r)],[(0,r)]))
        out=[]
        for frac in [.5,.6,.7,.8,.9,.95]:
            for h in [.02,.05,.1,.2,.4,.8]:
                d=delta(build(np.array([frac,1-frac])*2*r,np.array([h])*r),Sig); out.append((round(-np.log(max(d,1e-17)),3),frac,h))
        out.sort(reverse=True)
        print("Sigma",c,g,"r",r,"L(interval,interval)",round(LI,3),"L(S interval,Sigma)",round(L0,3),"best two-component S:",out[:4],flush=True)
