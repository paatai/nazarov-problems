# Curated by Paata Ivanisvili
# hill climbing for a violation of the phase condition (P') at given s : minimise max_lam min_{k,x} [cos arg h_k(x) - t_k cos^+ arg h_k(0)]
import sys; sys.path.insert(0,'.')
import numpy as np, time, mpmath as mp
from phase import Hall
mp.mp.dps=50
rng=np.random.default_rng(int(sys.argv[1])); T0=float(sys.argv[2]); S0=float(sys.argv[3]); ms=[int(a) for a in sys.argv[4].split(',')]
def val(lam,T):
    m=len(T); xs=np.concatenate([[0.],np.linspace(.0513,.99987,9)])
    try: H=Hall([mp.mpf(float(a)) for a in lam],[mp.mpf(float(a)) for a in T],[mp.mpf(float(x)) for x in xs])
    except ZeroDivisionError: return 9
    b=-9
    for h in H:
        co=np.cos(np.angle(h)); b=max(b,min((co[k,1:]-T[k]*max(co[k,0],0)).min() for k in range(m)))
    return b
def norm(lam,T,m):
    lam=np.sort(lam); lam=(lam-lam[0])/(lam[-1]-lam[0])*S0*m; T=np.sort(np.clip(T,.01,1.))
    for i in range(1,m+1):
        if lam[i]-lam[i-1]<2e-3: lam[i]=lam[i-1]+2e-3
    for i in range(1,m):
        if T[i]-T[i-1]<2e-3: T[i]=T[i-1]+2e-3
    return lam,T/max(1.,T[-1])
best={}; t0=time.time()
while time.time()-t0<T0:
    m=int(rng.choice(ms)); lam=rng.random(m+1) if rng.random()<.5 else np.append(.05*rng.random(m),1.); 
    if rng.random()<.5: lam=1-lam
    T=np.where(rng.random(m)<.5,rng.random()*.6,.98)+.02*rng.random(m) if rng.random()<.6 else rng.random(m)
    lam,T=norm(lam,T,m); v=val(lam,T); st=.2; fails=0
    while st>.004 and time.time()-t0<T0:
        l2,T2=norm(lam/(S0*m)+st*rng.normal(size=m+1)*(rng.random(m+1)<.5),T+st*rng.normal(size=m)*(rng.random(m)<.5),m); w=val(l2,T2)
        if w<v: lam,T,v=l2,T2,w; fails=0
        else:
            fails+=1
            if fails>12: st*=.6; fails=0
        if v<-.02: break
    if v<best.get(m,(9,))[0]: best[m]=(v,np.round(T,3).tolist(),np.round(lam,2).tolist()); print('s=%.2f m=%d v=%.4f'%(S0,m,v),*best[m][1:],flush=True)
