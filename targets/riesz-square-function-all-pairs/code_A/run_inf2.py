import numpy as np, sys
from lpgen import *
taus=np.concatenate([[1e-3,1e-2,3e-2,0.1],np.linspace(0.2,20,80),np.geomspace(21,1e4,30)])
Ls=list(range(0,16))+[18,20,24,30,40,60,100,200,1000]
def go(fams,s,d,method='highs-ds'):
    A=build(fams,s,d,Ls,taus)
    n=A.shape[1]; colsc=np.abs(A).max(axis=0)+1e-300; A=A/colsc
    Lrep=np.repeat(np.array(Ls),len(taus)); trep=np.tile(taus,len(Ls))
    W=np.where(Lrep==1,(1+trep)**-6.0,0.0)
    c=np.zeros(n+1);c[-1]=-1
    r=linprog(c,A_ub=np.hstack([-A,W[:,None]]),b_ub=np.zeros(len(A)),bounds=[(-1,1)]*n+[(None,1)],method=method,options=dict(time_limit=250))
    x=None if r.x is None else r.x
    mn=(A@x[:-1]).min() if x is not None else None
    print(f"  s={s} d={d} ncol={n} nrow={len(A)} status={r.status} delta={None if x is None else x[-1]} minrow={mn}",flush=True)
    return r,A,x
for s in [float(a) for a in sys.argv[1].split(',')]:
    ks=[k for k in np.arange(2.3,s+2.01,0.5) if abs((s-k)/2-round((s-k)/2))>0.02]
    ks=[k if abs(k-round(k))>0.04 else k+0.07 for k in ks]
    print('s',s,'poly only, ks',np.round(ks,2))
    go([Family(1.0)]+[Family(k) for k in ks],s,np.inf)
    lams=[0.6,0.8,1.2,2.0]
    print(' + atoms',lams)
    go([Family(1.0)]+[Family(k,lams=lams) for k in ks[:6]],s,np.inf)
