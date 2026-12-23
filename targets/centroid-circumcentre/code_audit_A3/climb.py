# Curated by Paata Ivanisvili
# Local search for bodies K (d = 3, 4) with large <g,v>, started near the extremal bodies: polytopes in the unit ball, exact centroids; a contact set P with 0 in conv P is part of the vertices.
# No proof uses this file.
import numpy as np, time, sys
from cells_exact import const, moments
def value(P,C,v):
    try: vol,mom,H=moments(np.vstack([P,C]),v)
    except Exception: return -9
    return mom/vol if vol>1e-9 else -9
def run(d,starts,steps,seed,thick):
    rng=np.random.default_rng(seed); h,g,eps,kap=const(d); best=-9; info=None
    for st in range(starts):
        k=rng.integers(2,d+2); v=np.eye(d)[-1]; e=np.eye(d)[0]
        Y=np.vstack([e*rng.choice([-1,1])+0.15*rng.normal(size=d) for _ in range(k-1)]); lam=rng.dirichlet(np.ones(k-1)) if k>2 else np.ones(1)
        ang=rng.uniform(-1.0,1.0,size=12); ang[:2]=[-np.arccos(h)*1.1,np.arccos(h)*1.1]; Z=np.c_[np.sin(ang),np.zeros((12,d-2)),np.cos(ang)]; Z=Z+thick*rng.normal(size=Z.shape)*np.r_[0,np.ones(d-2),0]
        cur=None; sig=0.05
        for it in range(steps):
            Y2=Y+sig*rng.normal(size=Y.shape)*(rng.random()<.7); l2=np.abs(lam+sig*rng.normal(size=lam.shape)*(rng.random()<.5))+1e-9; Z2=Z+sig*rng.normal(size=Z.shape)*np.r_[1,np.ones(d-2)*max(thick,.02),1]*(rng.random()<.8)
            A=Y2/np.linalg.norm(Y2,axis=1)[:,None]; q=-(l2@A); 
            if np.linalg.norm(q)<1e-9: continue
            P=np.vstack([A,q/np.linalg.norm(q)]); C=Z2/np.linalg.norm(Z2,axis=1)[:,None]; f=value(P,C,v)
            if cur is None or f>cur: cur=f; Y,lam,Z=Y2,l2,Z2; sig=min(sig*1.2,.2)
            else: sig=max(sig*.985,2e-4)
        if cur>best: best=cur; info=(k,P[:, -1])
    print('d',d,'thickness %.3f'%thick,'best <g,v> %.6f'%best,'c_d %.6f'%g,'difference %.6f'%(best-g),'contact points',info[0],flush=True)
t0=time.time()
for thick in (0.3,0.1,0.03,0.01): run(3,16,3000,int(thick*1000),thick)
for thick in (0.3,0.1,0.02): run(4,8,2000,int(thick*1000)+1,thick)
print('%.0f s'%(time.time()-t0))
