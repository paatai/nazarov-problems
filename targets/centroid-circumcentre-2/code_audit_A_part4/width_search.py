# Curated by Paata Ivanisvili
# Numerical attack on Theorems 7 and 8 (a) of constructor_A_part4.md (N121), d=3,4,5: local search over polytopes in the unit ball with o=0 (contact points with 0 in their convex hull are part of the vertices).
# Maximized: <c(dK),u>/w and <g,u>/w, u=e_d.  Claimed suprema: (2d-3)/(2d-2) and (d-1)/d.
import numpy as np, sys, time
from math import factorial
from scipy.spatial import ConvexHull
def val(X,f):
    d=X.shape[1]
    try: H=ConvexHull(X)
    except Exception: return -9
    if H.volume<1e-13: return -9
    V=X[H.simplices]; w=np.ptp(X[:,-1])
    if f==0:
        M=V[:,1:]-V[:,:1]; G=M@M.transpose(0,2,1); ar=np.sqrt(np.maximum(np.linalg.det(G),0)); return (ar*V[:,:,-1].mean(1)).sum()/ar.sum()/w
    c=X.mean(0); det=np.abs(np.linalg.det(V-c)); return (det*(V[:,:,-1].sum(1)+c[-1])/(d+1)).sum()/det.sum()/w
def build(P,l,Q):
    P=P/np.linalg.norm(P,axis=1)[:,None]; q=-(np.abs(l)@P); n=np.linalg.norm(q)
    if n<1e-9: return None
    r=np.linalg.norm(Q,axis=1); return np.vstack([P,q/n,Q/np.maximum(r,1)[:,None]])
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0); t0=time.time()
for d,starts,steps in ((3,16,5000),(4,10,4000),(5,6,2500)):
    for f,nm,cl in ((0,'<c(dK),u>/w',(2*d-3)/(2*d-2)),(1,'<g,u>/w',(d-1)/d)):
        top=-9
        for st in range(starts):
            k=rng.integers(1,d+1); sc=np.ones(d); sc[-1]=10**-rng.uniform(0,3); 
            if d>2: sc[1:-1]=10**-rng.uniform(0,1.5,size=d-2)
            P=rng.normal(size=(k,d))*sc; P[:,0]+=1; l=rng.uniform(.2,1,size=k); m=rng.integers(d,3*d+2); Q=rng.uniform(-1,1,size=(m,d))*sc; Q[:,-1]=np.abs(Q[:,-1]); cur=-9; sg=.3
            for it in range(steps):
                s=sg*rng.choice([1,.3,.05]); P2=P+s*rng.normal(size=P.shape)*sc*(rng.random()<.4); l2=np.abs(l+s*rng.normal(size=k)*(rng.random()<.4)); Q2=Q+s*rng.normal(size=Q.shape)*sc*(rng.random(size=(m,1))<.4)
                X=build(P2,l2,Q2)
                if X is None: continue
                v=val(X,f)
                if v>cur: cur=v;P,l,Q=P2,l2,Q2;sg=min(sg*1.25,.5)
                else: sg=max(sg*.993,1e-4)
            top=max(top,cur)
        print('d=%d %-12s largest value found %.5f, claimed supremum %.5f%s  (%.0f s)'%(d,nm,top,cl,'  VIOLATION' if top>cl+1e-9 else '',time.time()-t0),flush=True)
