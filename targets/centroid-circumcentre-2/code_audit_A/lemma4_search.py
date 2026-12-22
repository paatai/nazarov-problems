# Local search for the maximum of |Cov(L,m)|/E L - D in Lemma 4, including thin L (floating point, attack only).
import numpy as np
from needle_tests import M, DD
rng=np.random.default_rng(11)
def build(z,p):
    lam=min(max(z[0],0),1); k=3; a=np.clip(z[1:1+k],0,3); b=np.clip(z[1+k:1+2*k],0,3); c=np.clip(z[1+2*k:1+3*k],-3,1); e=np.clip(z[1+3*k:1+4*k],-3,1)
    br=[]
    for (u,v) in ((a,b),(c,e)):
        for i in range(k):
            for j in range(i):
                den=(u[i]-u[j])-(v[i]-v[j])
                if abs(den)>1e-13: br.append((u[i]-u[j])/den)
            if abs(u[i]-v[i])>1e-13: br.append(u[i]/(u[i]-v[i]))
            if abs(u[i]-v[i])>1e-13: br.append((u[i]-1)/(u[i]-v[i]))
    m=M(p,lam,np.array(br)); t=m.t
    h2=np.minimum(1,np.min(a[:,None]*(1-t)+b[:,None]*t,axis=0)); h1=np.maximum(0,np.max(c[:,None]*(1-t)+e[:,None]*t,axis=0))
    q=np.unique(np.concatenate([[0,1],np.clip(np.array(br),0,1)]))
    l2=np.minimum(1,np.min(a[:,None]*(1-q)+b[:,None]*q,axis=0)); l1=np.maximum(0,np.max(c[:,None]*(1-q)+e[:,None]*q,axis=0))
    return m,h1,h2,(l2-l1).min()
def obj(z,p):
    m,h1,h2,lm=build(z,p); L=h2-h1          # lm = min of L over all break points: the condition h1<=h2 is tested exactly
    if lm<0 or m.E(L)<1e-6: return -9
    return abs(m.C(L,(h1+h2)/2))/m.E(L)-DD[p]
for p in (0,1,2,6,20):
    res=-9
    for rep in range(30):
        k=3; z=np.concatenate([[rng.random()],rng.random(2*k)*1.5,rng.random(2*k)*1.2-1])
        if rep%2:      # thin start: h1 = s(1-eps), h2 = s
            z=np.concatenate([[rng.random()],[0,1,1],[1,1,1.5],[0,0,-1],[1-10.0**(-rng.integers(1,5)),-1,-1]])
        best=obj(z,p); sc=.2
        for i in range(1500):
            y=z+sc*rng.normal(size=len(z))*(rng.random(len(z))<.4); v=obj(y,p)
            if v>best: best,z=v,y
            elif i%50==49: sc=max(sc*.8,1e-6)
        res=max(res,best)
    print('d=%d: max of |Cov(L,m)|/E L - D_d = %.3e'%(p+2,res),flush=True)
