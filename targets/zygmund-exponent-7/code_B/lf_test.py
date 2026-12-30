# Curated by Paata Ivanisvili
# (LF') test: n-term sums f on 5W'=[-2.5,2.5], W'=[-0.5,0.5]; maximize int_{W'}|f|^2 / int_{5W'\H}|f|^2 over f and |H|<=5 rho (alternating maximization).
import numpy as np, sys
rng=np.random.default_rng(1)
def run(lam,rho,iters=40,starts=3,m=None):
    lam=np.asarray(lam,float); n=len(lam); F=max(lam.max()-lam.min(),1.0)
    m=m or int(max(4000,40*5*F)); x=(np.arange(m)+.5)/m*5-2.5; dx=5/m
    Phi=np.exp(2j*np.pi*np.outer(x,lam))
    U,S,Vh=np.linalg.svd(Phi*np.sqrt(dx),full_matrices=False)
    keep=S>1e-11*S[0]; Q=U[:,keep]/np.sqrt(dx)   # orthonormal basis of V in L2(5W')
    mid=np.abs(x)<=.5; k=int(np.floor(rho*m)); best=0
    A=(Q[mid].conj().T @ Q[mid])*dx
    for s in range(starts):
        if s==0: H=np.zeros(m,bool)
        else:
            H=np.zeros(m,bool); c=rng.uniform(-.5,.5,size=max(1,s)); w=rho*5/len(c)
            for ci in c: H|=np.abs(x-ci)<w/2
        old=-1
        for it in range(iters):
            E=~H; B=(Q[E].conj().T @ Q[E])*dx
            wB,VB=np.linalg.eigh(B); wB=np.maximum(wB,1e-15); T=VB/np.sqrt(wB)
            w,V=np.linalg.eigh(T.conj().T @ A @ T); r=w[-1]; f=np.abs(Q @ (T @ V[:,-1]))**2
            H=np.zeros(m,bool); H[np.argsort(-f)[:k]]=True
            if abs(r-old)<1e-6*abs(r): break
            old=r
        best=max(best,r)
    return np.log(best), keep.sum()
if __name__=="__main__":
    n=32
    sets={
     'periodic 0..31':np.arange(n),
     'periodic/4 (cluster)':np.arange(n)/4,
     '2-scale 4x8, 1&16':[i+16*j for i in range(4) for j in range(8)],
     '2-scale 8x4, 1&32':[i+32*j for i in range(8) for j in range(4)],
     '3-scale 2x4x4':[i+8*j+64*k for i in range(2) for j in range(4) for k in range(4)],
     '5-scale 2^5, 4^k':[sum(((e>>k)&1)*4.0**k for k in range(5)) for e in range(32)],
     'random [0,64]':np.sort(rng.uniform(0,64,n)),
     'random [0,16]':np.sort(rng.uniform(0,16,n)),
     'geometric 1.15^j':1.15**np.arange(n),
     'squares/8':np.arange(n)**2/8.0,
    }
    for rho in (0.02,0.05,0.1):
        for name,l in sets.items():
            v,d=run(l,rho)
            print(f"rho={rho:.3f} n*rho={n*rho:5.2f} {name:24s} effdim={d:3d} log-ratio={v:7.3f}  /(n rho)={v/(n*rho):6.3f}",flush=True)
