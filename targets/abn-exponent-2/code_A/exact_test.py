# Curated by Paata Ivanisvili
# Search for a violation of the exact inequality lambda_max(S,Sigma) <= lambda_max(J,I), |S||Sigma| = |I||J| = a.
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np, sys, time
from numpy.polynomial.legendre import leggauss
from scipy.optimize import minimize
G = {n: leggauss(n) for n in range(4, 60)}
def nodes(iv, scale):
    xs=[]; ws=[]
    for a,b in iv:
        l=b-a
        if l<=1e-12: continue
        n=int(min(59,max(6, 8+6*l*scale)))
        t,w=G[n]; xs.append((a+b)/2+l/2*t); ws.append(l/2*w)
    return np.concatenate(xs),np.concatenate(ws)
def build(l,g):
    p=0;o=[]
    for i in range(len(l)):
        o.append((p,p+l[i])); p+=l[i]+(g[i] if i<len(g) else 0)
    return o
def lam(S,Sig):
    hs=S[-1][1]-S[0][0]; hf=Sig[-1][1]-Sig[0][0]
    x,w=nodes(S,hf); y,v=nodes(Sig,hs)
    x=x-(S[0][0]+S[-1][1])/2; y=y-(Sig[0][0]+Sig[-1][1])/2
    A=np.sqrt(w)[:,None]*np.exp(2j*np.pi*np.outer(x,y))*np.sqrt(v)[None,:]
    return np.linalg.norm(A,2)**2
def par(p,M,N,a):
    p=np.clip(p,-12,3.5)
    l=np.exp(p[:M]-np.max(p[:M])); l=l/l.sum(); g=np.exp(p[M:2*M-1])
    c=np.exp(p[2*M-1:2*M-1+N]-np.max(p[2*M-1:2*M-1+N])); c=c/c.sum()*a; h=np.exp(p[2*M-1+N:])
    return build(l,g),build(c,h)
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
t0=time.time(); worst={}
for a in [0.3,0.7,1.0,1.5,2.0,3.0]:
    l0=lam([(0,1.0)],[(0,a)]); best=-9;rec=None
    for tr in range(14):
        M=int(rng.integers(2,4)); N=int(rng.integers(2,4))
        p0=np.concatenate([rng.normal(0,.7,M),rng.normal(-.5,1,M-1),rng.normal(0,.7,N),rng.normal(-.5,1,N-1)])
        f=lambda p:-lam(*par(p,M,N,a))
        v0=-f(p0)
        # random screening then a short local search
        for _ in range(25):
            q=np.concatenate([rng.normal(0,.7,M),rng.normal(-.5,1.2,M-1),rng.normal(0,.7,N),rng.normal(-.5,1.2,N-1)])
            v=-f(q)
            if v>v0: v0,p0=v,q
        r=minimize(f,p0,method="Nelder-Mead",options=dict(maxiter=250,xatol=1e-3,fatol=1e-9))
        val=-r.fun-l0
        if val>best: best=val;rec=(M,N,[ (round(u,3),round(w,3)) for u,w in par(r.x,M,N,a)[0]],[ (round(u,3),round(w,3)) for u,w in par(r.x,M,N,a)[1]])
        if time.time()-t0>900: break
    print("a",a,"lambda_0",round(l0,6),"best excess",best,rec,flush=True)
