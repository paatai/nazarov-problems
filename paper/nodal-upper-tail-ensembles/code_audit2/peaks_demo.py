# (K), m=2: direct check of Lemma 4.3 as a statement on point sets: for given Y and G(y):=max over (x,rho) with y among the "low half" the lemma's
# conclusion avg G >= c avg-omega K^{1/m} must hold for every point set; we minimise avg G / (K^{1/m} avg omega) over nested cluster configurations.
import numpy as np, math
rng=np.random.default_rng(7)
def G_lower(Y,q=1,CH=1e-3*0+4.0,m=2):
    # smallest non-negative G allowed by Lemma 4.2 greedily: every ball B(x,rho_t) with lambda>=1 needs half of its points >= n^{1/m}lambda/16
    K=len(Y); d=np.linalg.norm(Y[:,None]-Y[None],axis=2); G=np.zeros(K); T=int(np.log2(2/max(1e-12,d[d>0].min())))+2
    req=[]
    for t in range(T):
        rho=2.0**(1-t); n=(d<=rho).sum(1)
        for x in range(K):
            if n[x]>=2:
                lam=math.log(n[x]**(1/m)/(CH*rho**q))
                if lam>=1: req.append((n[x]**(1/m)*lam/16,x,rho))
    req.sort(reverse=True)
    for v,x,rho in req:
        idx=np.where(d[x]<=rho)[0]; need=math.ceil(len(idx)/2)-(G[idx]>=v).sum()
        if need>0:
            c=[i for i in idx[np.argsort(-G[idx])] if G[i]<v][:need]; G[c]=np.maximum(G[c],v)
    iu=np.triu_indices(K,1); om=np.log(2/np.maximum(d[iu],1e-300))
    return G.mean(),om.mean(),K
res=[]
for trial in range(400):
    K=int(2**rng.integers(8,10)); lev=rng.integers(1,6); Y=(rng.random((K,2))-.5)
    ids=np.arange(K); cen=Y.copy(); scale=1.0; frac=1.0
    for l in range(lev):
        frac*=rng.uniform(.2,1); k=max(2,int(K*frac)); scale*=10**(-rng.uniform(0.2,3)); c0=(rng.random(2)-.5)*.2
        Y[ids[:k]]=Y[ids[0]]+scale*(rng.random((k,2))-.5)
    g,o,K=G_lower(Y); res.append(g/(math.sqrt(K)*o))
print('min of avg G/(K^{1/2} avg omega) over',len(res),'clustered sets:',min(res))
