# Curated by Paata Ivanisvili
# check of the key implication in Theorem 1 (E one interval, w_E = arcsine law): (Ph2) for k and cost_{k,lam} >= l  ==>  Re h_k(b) < int Re h_k dw_E ; and of formula (1.3) for D_E
import sys; sys.path.insert(0,'.')
import numpy as np, time, mpmath as mp
from phase import Hall
mp.mp.dps=50
rng=np.random.default_rng(4); t0=time.time(); n=[0,0,0,0]; worst=9; derr=0
while time.time()-t0<60:
    m=int(rng.integers(1,5)); s=rng.uniform(.1,1.6); d=rng.uniform(.2,.95); lam=np.sort(rng.random(m+1)); lam=(lam-lam[0])/(lam[-1]-lam[0])*s*m
    for i in range(1,m+1):
        if lam[i]-lam[i-1]<1e-3: lam[i]=lam[i-1]+1e-3
    T=np.sort(1-d+d*rng.random(m)**rng.choice([.05,.3,1.])); 
    if m>1 and np.min(np.diff(T))<1e-3: continue
    th=(np.arange(24)+.5)*np.pi/24; xE=1-d/2+d/2*np.cos(th); xs=np.concatenate([[0.],xE])
    H=Hall([mp.mpf(float(a)) for a in lam],[mp.mpf(float(a)) for a in T],[mp.mpf(float(x)) for x in xs]); l=np.log(4/d)
    A=np.array([(h[:,0].real-h[:,1:].real.mean(1)).sum() for h in H]); derr=max(derr,np.ptp(A)/m)
    for h in H:
        for k in range(m):
            co=np.cos(np.angle(h[k])); ph=(co[1:]>=T[k]*max(co[0],0)-1e-12).all(); n[0]+=1; n[1]+=ph
            cost=-np.log(abs(h[k,0]))+np.log(T[k])+np.log(abs(h[k,1:])).mean()+l
            if ph and cost>=l: n[2]+=1; g=h[k,1:].real.mean()-h[k,0].real; worst=min(worst,g); n[3]+=(g<=0)
print('pairs (k,lam)',n[0],' with (Ph2)',n[1],' with cost>=l',n[2],' violations',n[3],' smallest int Re h - Re h(b) = %.2e'%worst,' spread of A over lam (should be 0): %.1e'%derr)
