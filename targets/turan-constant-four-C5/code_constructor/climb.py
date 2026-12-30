# Curated by Paata Ivanisvili
# hill climbing for sup of min_lambda LHS/RHS in (UB') (mode u) or of the pointwise sum (mode p); E=[0,1] or K components with all zeros in E
import numpy as np, sys, time
from rkl import *
def val(lam,T,E,mode,N=24):
    X,W,cap=eq(E,N); lam=np.sort(lam); m=len(T); leb=sum(b-a for a,b in E); X2=np.concatenate([X,[1e-7]]) ; res=[]
    for top in (True,False):
        h,lq=hk(lam,T,X2,top); l=lam[-1] if top else lam[0]; A=np.sqrt(m*m+(l-lq[-1].imag)**2)
        res.append((np.exp(W @ np.log(np.abs(h[:-1])))).sum()/(4*cap/leb)/A if mode=='u' else np.abs(h).sum(1).max()/A)
    return min(res)
def dec(v,m,s,K):
    g=np.exp(3*np.tanh(v[:m]/3)*2); lam=np.concatenate([[0],np.cumsum(g)]); lam=(lam/lam[-1]-.5)*s*m
    c=np.exp(np.clip(v[m:m+2*K-1],-3,3)); c=c/c.sum(); e=np.concatenate([[0],np.cumsum(c)]); E=[(e[2*i],e[2*i+1]) for i in range(K)]
    u=1/(1+np.exp(-v[m+2*K-1:2*m+2*K-1])); L=np.array([b-a for a,b in E]); cum=np.concatenate([[0],np.cumsum(L)]); T=[]
    for x in u*cum[-1]:
        i=min(K-1,np.searchsorted(cum,x,side='right')-1); T.append(E[i][0]+x-cum[i])
    T=np.sort(np.array(T)); T=np.clip(T,1e-5,1-1e-5)
    for i in range(1,m):
        if T[i]-T[i-1]<1e-5: T[i]=T[i-1]+1e-5
    return lam,T,E
if __name__=="__main__":
    seed,m,s,K,mode,TT=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),sys.argv[5],float(sys.argv[6]); rng=np.random.default_rng(seed); setprec(900); best=0; t0=time.time(); nst=0
    while time.time()-t0<TT:
        v=np.concatenate([rng.normal(size=m)*rng.choice([.3,2,4]),rng.normal(size=2*K-1),rng.normal(size=m)*rng.choice([.5,3,8])]); 
        if rng.random()<.5: v[m+2*K-1:]=np.where(rng.random(m)<rng.random(),-7,7)+rng.normal(size=m)*.3
        try: f=val(*dec(v,m,s,K),mode)
        except Exception: continue
        step=1.; fail=0; nst+=1
        while fail<60 and time.time()-t0<TT:
            w=v+step*rng.normal(size=len(v))*(rng.random(len(v))<rng.choice([.15,.5,1])) 
            try: g=val(*dec(w,m,s,K),mode)
            except Exception: g=-1
            if g>f: v,f=w,g; fail=0; step=min(2.5,step*1.3)
            else: fail+=1; step=max(.02,step*.9)
        if f>best: best=f; lam,T,E=dec(v,m,s,K); keep=(np.round(lam/(s*m),3).tolist(),np.round(T,3).tolist(),np.round(E,3).tolist())
    print("m=%d s=%.2f K=%d mode %s: sup found %.5f (starts %d)  lam/S %s  T %s  E %s"%(m,s,K,mode,best,nst,*keep),flush=True)
