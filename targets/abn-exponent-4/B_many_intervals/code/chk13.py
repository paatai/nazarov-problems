# Curated by Paata Ivanisvili
# checks for Part VIII: r(t), crossing; Lemma S' with the threshold rule on random near-interval Sigma (|Sigma|=1)
import numpy as np
from scipy.optimize import brentq
from comb2 import comb
r=lambda t:(1+2*t)/np.pi*np.log(1/np.tan(np.pi*t/(2*(1+2*t))))
print('r(.0366)=%.5f'%r(.0366),' 1+h=3/4+r/2 at h=%.5f'%brentq(lambda h:1+h-.75-r(h)/2,.05,.3))
rng=np.random.default_rng(3); 
for h,s,v in ((.0366,.193,.055),(.02,.164,.048)):
    worst=-9;cnt=0;arg=None
    for t in range(5000):
        n=int(rng.integers(1,5)); w=np.exp(rng.uniform(np.log(1e-4),np.log(.15),n)); g=np.exp(rng.uniform(np.log(1e-4),np.log(.6),n)); side=rng.integers(0,2,n)
        L=[];R=[];main=1-w.sum()
        if main<.6: continue
        x=main;S=[(0.,main)]
        for i in range(n):
            if side[i]: a=S[-1][1]+g[i];S.append((a,a+w[i]))
            else: b=S[0][0]-g[i];S.insert(0,(b-w[i],b))
        try: H=comb(S)[0]
        except Exception: continue
        if not np.all(np.isfinite(H)): continue
        if 2*H.max()<=1/(1+h) or 2*H.max()>1.0005: continue
        cnt+=1; T=[j for j in range(len(S)) if H[j]>v]; J=S[T[-1]][1]-S[T[0]][0]; out=[H[j] for j in range(len(S)) if j<T[0] or j>T[-1]]; c=(1-s)*J+2*(1+h)*(max(out) if out else 0)
        if c>worst: worst=c;arg=[tuple(np.round(q,4)) for q in S]
    print('h',h,'sigma',s,'v',v,'tested',cnt,'max of (1-s)|J|+2(1+h)sup u = %.4f'%worst,arg)
