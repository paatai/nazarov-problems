# Curated by Paata Ivanisvili
# Evidence only (N029, addendum A2). Ratio lambda*|{c in U: average of phi over the maximal inscribed body centred at c > lambda}| / int phi,
# U = complement of a finite set Z, phi = sum of point masses. The measure is computed exactly along the rays from the points of Z
# (variable v = volume of the body); only the direction is sampled (cone measure). Usage: python3 weaktype_rays.py ball|cube seed
import numpy as np, sys
kind=sys.argv[1]; rng=np.random.default_rng(int(sys.argv[2]))
def directions(n,S):
    if kind=='ball':
        w=rng.normal(size=(S,n)); return w/np.linalg.norm(w,axis=1)[:,None]
    w=rng.uniform(-1,1,(S,n)); f=rng.integers(0,n,S); w[np.arange(S),f]=rng.choice([-1,1],S); return w
def catch(w,d):       # first tau with |d_j - tau w| < tau, for every direction w and every row d_j
    with np.errstate(divide='ignore',invalid='ignore'):
        if kind=='ball':
            s=w@d.T; return np.where(s>0,(d**2).sum(1)[None]/(2*s),np.inf)
        dd=d[None]; q=np.where(dd>0,dd/(1+w[:,None,:]),np.where(dd<0,-dd/(1-w[:,None,:]),0.0)); return q.max(-1)
def ratio(n,Z,P,logm,S):   # volumes normalized: body of radius tau has volume tau^n
    tot=0.0; m=np.exp(logm)
    for i in range(len(Z)):
        w=directions(n,S); o=np.delete(Z,i,0)-Z[i]
        T=catch(w,o).min(1) if len(o) else np.full(S,np.inf)
        tp=catch(w,P-Z[i]); idx=np.argsort(tp,axis=1); ts=np.take_along_axis(tp,idx,1); ms=m[idx]
        with np.errstate(over='ignore'): vs=ts**n; vT=T**n
        cum=np.cumsum(ms,axis=1); nxt=np.concatenate([vs[:,1:],np.full((S,1),np.inf)],1)
        hi=np.minimum(np.minimum(nxt,vT[:,None]),cum); fin=np.isfinite(vs)
        tot+=np.where(fin,np.maximum(0,hi-np.where(fin,vs,0)),0).sum(1).mean()
    return tot/m.sum()
for n in [1,2,3,5,10,20,40]:
    mx=0
    for trial in range(300):
        nz=rng.integers(1,15); npp=rng.integers(1,12); s=10**rng.uniform(-2,0.3)
        sc=1/np.sqrt(n) if kind=='ball' else (1 if rng.uniform()<0.5 else 1/n)
        Z=rng.normal(size=(nz,n))*sc
        P=(Z[rng.integers(0,nz,npp)]+s*rng.normal(size=(npp,n))*sc) if rng.uniform()<0.6 else rng.normal(size=(npp,n))*sc
        logm=n*rng.uniform(-1.5,1.0)+rng.uniform(-3,3,npp)
        mx=max(mx,ratio(n,Z,P,logm,300))
    print(kind,"n",n,"largest ratio found %.3f"%mx,flush=True)
