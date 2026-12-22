# Curated by Paata Ivanisvili
# first test: B0 + eps * B^{(k)}, 2<k<3
import numpy as np
from mult import *
taus=np.concatenate([np.linspace(1e-3,2,200),np.linspace(2,30,300)[1:],np.geomspace(30,3000,100)[1:]])
L=list(range(0,40))+[50,70,100,200,400,1000]
def scan(s,d,k):
    lo,hi=0,np.inf
    for l in L:
        a=b0(l,taus,s,d); b=mult(l,taus,k,Qk23(k),s,d)
        # need a+eps b>=0
        pos=b>0
        # where b>0: eps>=-a/b ; where b<0: eps<= a/(-b)
        if pos.any():
            v=(-a[pos]/b[pos]); lo=max(lo,v.max())
        if (~pos).any():
            v=(a[~pos]/(-b[~pos])); hi=min(hi,v.min())
    return lo,hi
if __name__=="__main__":
    for (s,d) in [(6,12),(6.5,13),(6,13),(7,14),(7.5,15),(8,16),(9,18),(10,20)]:
        for k in (2.02,2.1,2.2,2.3,2.5,2.7,2.9):
            lo,hi=scan(s,d,k)
            print(s,d,k,'eps in [%.3e, %.3e]'%(lo,hi),'FEASIBLE' if lo<hi else '')
