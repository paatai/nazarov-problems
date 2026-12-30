# Curated by Paata Ivanisvili
# capacity inequality D_E(q_T;x*) <= m log(L/cap E), x* in I = [0,1], T in E^m, larger s, random lists and random two/three component sets; also the slope bound |d/ds log(I(x*,s,T')/I(x,s,T'))| <= 1/L for s <= .44
import numpy as np, sys, time
from rkl import *
rng=np.random.default_rng(int(sys.argv[1])); setprec(900); t0=time.time(); best={}
while time.time()-t0<float(sys.argv[2]):
    m=int(rng.integers(2,9)); s=float(rng.choice([.44,1.,2.,3.,4.,5.,6.])); n=m+1; t=rng.integers(0,4)
    lam=np.sort(rng.random(n)) if t==0 else np.sort(np.where(np.arange(n)<rng.integers(1,n),0,1)+1e-3*rng.random(n)) if t==1 else np.arange(n)+0. if t==2 else np.sort(np.round(rng.random(n)*3)+1e-3*rng.random(n))
    if lam[-1]-lam[0]<.1: continue
    lam=(lam-lam[0])/(lam[-1]-lam[0])*s*m; K=int(rng.integers(1,4)); c=np.sort(rng.random(2*K)); c[0]=0 if rng.random()<.6 else c[0]; c[-1]=1 if rng.random()<.6 else c[-1]
    if np.min(np.diff(c))<.01: continue
    E=[(c[2*i],c[2*i+1]) for i in range(K)]; X,w,cap=eq(E,17); Q=np.linspace(-1e-6,1+1e-6,21)
    w0=rng.random(K); w0=w0/w0.sum() if rng.random()<.5 else (w0==w0.max())*1.; T=np.array([E[j][0]+(E[j][1]-E[j][0])*rng.beta(.5,.5) for j in rng.choice(K,m,p=w0)])
    if min(np.min(np.abs(X[:,None]-T[None,:])),np.min(np.diff(np.sort(T))) if m>1 else 1)<1e-7: continue
    try: _,_,a=hk(lam,T,np.concatenate([X,Q]),True,True)
    except Exception: continue
    U=a[:len(X)]-np.log(np.abs(X[:,None]-T[None,:])).sum(1); v=((a[len(X):]-w @ U)/m-np.log(cap)).max()+np.log(cap); b=best.setdefault(s,[0,-9,None]); b[0]+=1
    if v>b[1]: b[1]=v; b[2]=(m,int(t),np.round(c,2).tolist(),np.round(np.sort(T),2).tolist())
for s in sorted(best): print("s=%.2f: %d cases, max D_E/m-log(L/cap E) = %.4f %s"%(s,best[s][0],best[s][1],best[s][2]))
