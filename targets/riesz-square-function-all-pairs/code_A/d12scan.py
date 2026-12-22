# Curated by Paata Ivanisvili
# d=12: B0 + eps*B^{(k)} with the one-parameter Q_k (2<k<3, Re Q(k-i tau)=tau^2/2) -- feasible eps interval for each s
import numpy as np, sys
from mult import b0, mult, Qk23
taus=np.concatenate([np.geomspace(1e-4,0.05,10),np.linspace(0.06,10,600),np.linspace(10.05,200,600),np.geomspace(201,1e5,200)])
L=list(range(0,80))+[100,150,200,300,500,1000,3000,10000]
def interval(s,d,k):
    lo,hi=0,np.inf
    for l in L:
        a=b0(l,taus,s,d); b=mult(l,taus,k,Qk23(k),s,d)
        pos=b>0
        if pos.any(): lo=max(lo,(-a[pos]/b[pos]).max())
        if (~pos).any(): hi=min(hi,(a[~pos]/(-b[~pos])).min())
    return lo,hi
d=float(sys.argv[1])
for k in [float(x) for x in sys.argv[2].split(',')]:
    row=[]
    for s in np.arange(float(sys.argv[3]),float(sys.argv[4])+1e-9,0.25):
        lo,hi=interval(s,d,k); row.append((round(s,2),'%.2e'%lo,'%.2e'%hi,'ok' if lo<hi else 'NO'))
    print('k',k,row,flush=True)
