# Curated by Paata Ivanisvili
# is Im R_{k,lam_j}(x) decreasing in lam_j in Lambda (the differences do not depend on x) ?  real T, real Lambda
import sys; sys.path.insert(0,'.')
import numpy as np, time, mpmath as mp
from phase import Hall
mp.mp.dps=60
rng=np.random.default_rng(int(sys.argv[1])); T0=float(sys.argv[2]); t0=time.time(); st={}
while time.time()-t0<T0:
    m=int(rng.integers(2,8)); s=rng.uniform(.1,2.); S=s*m; k0=int(rng.integers(0,4))
    lam=[rng.random(m+1),np.concatenate([rng.random((m+1)//2)*.05,1-.05*rng.random(m+1-(m+1)//2)]),np.append(.05*rng.random(m),1.),np.append(1-.05*rng.random(m),0.)][k0]
    lam=np.sort(lam); lam=(lam-lam[0])/(lam[-1]-lam[0])*S
    for i in range(1,m+1):
        if lam[i]-lam[i-1]<1e-2: lam[i]=lam[i-1]+1e-2
    c=rng.random(); T=np.sort(np.clip(c+rng.choice([.02,.3,1.])*(rng.random(m)-.5),.01,1))
    if rng.random()<.4: T=np.sort(np.where(rng.random(m)<.5,rng.random()*.6,.98)+.02*rng.random(m))
    for i in range(1,m):
        if T[i]-T[i-1]<2e-3: T[i]=T[i-1]+2e-3
    T=T/max(1,T[-1]); xs=np.array([-.0317]); H=Hall([mp.mpf(float(a)) for a in lam],[mp.mpf(float(a)) for a in T],[mp.mpf(float(x)) for x in xs])
    R=np.array([h[:,0]/(xs[0]-T) for h in H]); q=np.diff(R,axis=0)/(-1j*np.diff(lam)[:,None])*m   # normalised kernel, = 1 for s -> 0
    key=round(s*4)/4; a=st.setdefault(key,[0,9,0,None]); a[0]+=1; 
    if q.real.min()<a[1]: a[1]=q.real.min(); a[3]=(m,np.round(T,3).tolist(),np.round(lam,2).tolist())
    a[2]=max(a[2],abs(np.angle(q)).max())
for k in sorted(st): print('s~%.2f'%k,'cases',st[k][0],'min Re Q %.4f'%st[k][1],'max |arg Q| %.3f'%st[k][2],st[k][3])
