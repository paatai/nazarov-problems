# Curated by Paata Ivanisvili
# random test of the case bounds in Part I (boundary centroid and circumcentre)
import numpy as np
from check_helper import rnd, feats, Cfun
rng=np.random.default_rng(5)
A=lambda k:2*np.sqrt(1-k*k)-2*k*np.arccos(k)
worst={}
cnt={}
def lowest_pair(C):
    # contact points C on the circle; lowest point of the y axis in conv C, on segment P1P2 (P1 right, P2 left)
    R=[p for p in C if p[0]>=-1e-12]; Lf=[p for p in C if p[0]<=1e-12]
    best=None
    for p in R:
        for q in Lf:
            d=p[0]-q[0]
            y=min(p[1],q[1]) if d<1e-12 else (p[1]*(-q[0])+q[1]*p[0])/d
            if best is None or y<best[0]: best=(y,p,q)
    return best
for it in range(40000):
    r=rnd(rng)
    if r is None: continue
    V,C=r
    L,Ar,g,b,s=feats(V)
    y0,p,q=lowest_pair(C)
    s1,s2=-p[1],-q[1]
    if s1>s2: s1,s2=s2,s1
    t1,t2=np.arcsin(np.clip(s1,-1,1)),np.arcsin(np.clip(s2,-1,1)); tau=(t1+t2)/2; de=(t2-t1)/2
    assert tau>-1e-7
    hp=V[:,1].max()
    for k in (0.2,0.337,0.389,0.6,0.7772):
        F=(b[1]-k)*L
        if hp<=k: name='a'; bd=-k*k-2*k
        elif s2>=k and s1<=-k: name='b1'; bd=A(k)-2*k*s2/np.sin(de)-(k+s2)**2/2
        elif s2>=k: name='b2'; bd=A(k)-2*np.cos(tau)*(k+np.sin(tau)*np.cos(de))-(k+s1)**2/2-(k+s2)**2/2
        else: name='c'; bd=A(k)-Cfun(k,t1)-Cfun(k,t2)-(2*k+s1+s2)*np.cos(tau)
        key=(name,k); cnt[key]=cnt.get(key,0)+1
        worst[key]=max(worst.get(key,-9),F-bd)
for key in sorted(worst): print(key,cnt[key],'max(F-bound)=',round(worst[key],5))
