# Curated by Paata Ivanisvili
# numerical test (no part of the proof) of the lemmas of Section 9 on random finite unions S, |S|=1: three-point inequality; d >= 8 min(r,1/10) u(y)^2; far masses; two levels
import numpy as np, sys, time
from hS import heights
a=lambda D: np.where(D>0,2*np.sqrt(np.maximum(D,0)*(1+np.maximum(D,0)))/(1+2*np.maximum(D,0)),0.)
at=lambda x: a(np.minimum(x,3.)-.02)
def test(rng):
    M=rng.integers(2,8); mode=rng.integers(3); L=10**rng.uniform(-5 if mode else -1,0,M)
    if mode==2: L[rng.integers(M)]=rng.uniform(5,200)*L.sum()
    L/=L.sum(); g=10**rng.uniform(-4,.7,M-1); S=[];x=0.
    for i in range(M): S.append((x,x+L[i])); x+=L[i]+(g[i] if i<M-1 else 0)
    h=np.array(heights(S)); i0=int(h.argmax()); d=1-2*h[i0]; cg=np.concatenate([[0],np.cumsum(g)]); r=cg-cg[i0]   # signed gap distance
    R=[i for i in range(M) if r[i]>0]; Lf=[i for i in range(M) if r[i]<0]; out=[9.]*4
    v=[0.]+[float(a(r[i]))*h[i] for i in R if r[i]>=.1]; w=[0.]+[float(a(-r[i]))*h[i] for i in Lf if -r[i]>=.1]; s=max(v)+max(w); out[0]=d/2/s if s>0 else 9.
    q=[8*min(abs(r[i]),.1)*h[i]**2 for i in range(M) if i!=i0]; out[1]=d/max(q)
    if d<=1/21:
        far=sum(L[i] for i in range(M) if abs(r[i])>=.1); out[2]=d/((1-2.6*d)*far) if far>0 else 9.
        Lo=1-2.6*d-20*d*d; hs=sorted(set(h[[i for i in range(M) if i!=i0]]),reverse=True)
        for l1 in hs:
            for l2 in hs:
                if l2>=l1: continue
                r1=max([0]+[r[i] for i in R if h[i]>=l1]); r2=max([0]+[r[i] for i in R if h[i]>=l2]); m1=max([0]+[-r[i] for i in Lf if h[i]>=l1]); m2=max([0]+[-r[i] for i in Lf if h[i]>=l2])
                s=2*Lo*float(l1*(at(r1-.1)+at(m1-.1))+l2*(at(r2-r1-.1)+at(m2-m1-.1)))
                if s>0: out[3]=min(out[3],d/s)
    return out,d,S
if __name__=='__main__':
    rng=np.random.default_rng(int(sys.argv[1])); t0=time.time(); best=[9.]*4; n=0; small=0
    while time.time()-t0<float(sys.argv[2]):
        try: o,d,S=test(rng)
        except Exception: continue
        n+=1; small+=d<=1/21
        for i in range(4): best[i]=min(best[i],o[i])
    print(n,'sets,',small,'with d<=1/21; smallest ratios (must be >=1): three points %.4f, quadratic %.4f, far masses %.4f, two levels %.4f'%tuple(best))
