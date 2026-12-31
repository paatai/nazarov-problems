# Curated by Paata Ivanisvili
# Hostile audit of N129-C: Corollary Z1. For random lists with gaps <= h and random functions of the span the zeros in the open strip
# 0<Re z<1 are counted with the argument principle (rectangle |Im z|<=Y). Claim: at most n-1 zeros if h<=pi. The coefficients are chosen
# at random, or such that n-1 zeros are prescribed in the strip, or near the extremal pattern (all terms of equal size, random signs).
import numpy as np, sys, time
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
def count(lam,c,Y,eps=1e-6,N=3000):
    def seg(z0,z1): return z0+(z1-z0)*np.linspace(0,1,N)
    zs=np.concatenate([seg(eps-1j*Y,1-eps-1j*Y),seg(1-eps-1j*Y,1-eps+1j*Y),seg(1-eps+1j*Y,eps+1j*Y),seg(eps+1j*Y,eps-1j*Y)])
    e=1j*np.outer(zs,lam)+np.log(c)[None,:]; mx=e.real.max(1,keepdims=True); p=np.exp(e-mx).sum(1)
    d=np.angle(p[1:]/p[:-1]); 
    if np.abs(d).max()>1.2 or np.abs(p).min()<1e-7: return None
    ph=np.exp(1j*0)*0; 
    return int(round(d.sum()/(2*np.pi)))
for h in (np.pi,1.15*np.pi,1.4*np.pi,2*np.pi):
    ex={}; tot=0; t0=time.time()
    while time.time()-t0<25:
        n=int(rng.integers(3,7)); g=h*np.where(rng.random(n-1)<.7,1,rng.uniform(.05,1,n-1)); lam=np.concatenate([[0],np.cumsum(g)]); lam-=lam.mean()
        mode=rng.integers(0,3)
        if mode==0: c=np.exp(rng.normal(0,1.5,n)+2j*np.pi*rng.random(n))
        elif mode==1:
            T=rng.random(n-1)+1j*rng.normal(0,.3,n-1); c=np.linalg.svd(np.exp(1j*np.outer(T,lam)))[2][-1].conj()
            if np.abs(c).min()<1e-10: continue
        else: c=np.exp(1j*np.pi*(rng.integers(0,2,n)+rng.normal(0,.08,n)))*np.exp(rng.normal(0,.3,n)); c=c*np.exp(-1j*lam*.5)
        k=count(lam,c.astype(complex),6/g.min() if g.min()>.6 else 10/g.min())
        if k is None: continue
        tot+=1; ex[k-(n-1)]=ex.get(k-(n-1),0)+1
    print("h/pi=%.2f"%(h/np.pi)," functions",tot,"  distribution of N-(n-1):",dict(sorted(ex.items())),flush=True)
