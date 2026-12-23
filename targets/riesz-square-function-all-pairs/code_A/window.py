# Curated by Paata Ivanisvili
import numpy as np, sys
from mult import b0, mult, Qk23
taus=np.concatenate([np.geomspace(1e-4,0.05,10),np.linspace(0.06,10,600),np.linspace(10.05,200,800),np.geomspace(201,1e5,200)])
L=list(range(0,80))+[100,150,200,300,500,1000,3000,10000]
d=float(sys.argv[1]); k=float(sys.argv[2])
glo,ghi=0,1e9
for s in np.arange(3.0,d-3+1e-9,0.125):
    lo,hi,alo,ahi=0,np.inf,None,None
    for l in L:
        a=b0(l,taus,s,d); b=mult(l,taus,k,Qk23(k),s,d)
        pos=b>0
        if pos.any():
            v=-a[pos]/b[pos]; i=np.argmax(v)
            if v[i]>lo: lo=v[i]; alo=(l,round(taus[pos][i],3))
        if (~pos).any():
            v=a[~pos]/(-b[~pos]); i=np.argmin(v)
            if v[i]<hi: hi=v[i]; ahi=(l,round(taus[~pos][i],3))
    glo=max(glo,lo); ghi=min(ghi,hi)
    print('s %.3f lo %.4f at %s  hi %.4f at %s'%(s,lo,alo,hi,ahi),flush=True)
print('GLOBAL window',glo,ghi,'geometric mean',np.sqrt(glo*ghi))
