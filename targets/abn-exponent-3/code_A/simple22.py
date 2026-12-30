# Curated by Paata Ivanisvili
# (2,2): minimum of the simple proved bounds (hull, M2, lattice) against 1/2; |S| = |Sigma| = 1
import numpy as np, trop22 as T
gam=lambda q: 2*np.arctanh(np.sin(np.pi*q/2))/np.pi
def maxu(a1,h,a2,n0=40):
    ed,x,s,gap=T.setup(a1,h,a2,n0); K,q=T.gen(ed); I,u=T.uP(K,q,s,np.ones(s.sum())); return u.max()
ref=maxu(1,0,0); rng=np.random.default_rng(1); W=[]
for k in range(4000):
    a=10**rng.uniform(-2.5,-.30103); b=10**rng.uniform(-2.5,-.30103); h=10**rng.uniform(-2.5,.5); g=10**rng.uniform(-2.5,.5)
    uS=maxu(a,h,1-a)*.5/ref; uG=maxu(b,g,1-b)*.5/ref
    B=[(1+g)*uS,(1+h)*uG,1-a,1-b,.5*(1-b+g)*gam((1-b)/(1-b+g)),.5*(1-a+h)*gam((1-a)/(1-a+h))]
    W.append((min(B)*2,a,h,b,g))
W=np.array(W); print('share with ratio > 1:',(W[:,0]>1).mean(),' max',W[:,0].max()); o=np.argsort(-W[:,0])[:8]; print(np.round(W[o],4))
for lo,hi in ((.003,.01),(.01,.03),(.03,.1),(.1,.3),(.3,.5)):
    m=(W[:,1]>lo)&(W[:,1]<hi)&(W[:,3]>lo)&(W[:,3]<hi); print('a,b in',lo,hi,'max ratio',W[m,0].max() if m.any() else None)
