# damped Newton solver for F - MF = lam on I, F = h on B, and graph families
from core import *
import time
def M_all(g,f,p):
    y=np.zeros(g.n); W=np.zeros((g.n,g.n))
    for u in g.I:
        v=f[g.N[u]]; m=pmean(v,p); y[u]=m; d=abs(m-v)
        if p==2 or len(v)<=2 : w=np.ones(len(v))
        elif p>2: w=d**(p-2); 
        else: w=np.maximum(d,1e-13)**(p-2)
        if w.sum()<=0: w=np.ones(len(v))
        W[u,g.N[u]]=w/w.sum()
    return y,W
def newton(g,p,bv,lam,start,tol=1e-11,it=400):
    f=start.copy(); I=np.array(g.I)
    for b in g.B: f[b]=bv[b]
    y,W=M_all(g,f,p); r=(f-y-lam)[I]; nr=abs(r).max()
    for k in range(it):
        if nr<=tol*max(lam,1e-9): return f,nr
        J=np.eye(len(I))-W[np.ix_(I,I)]
        try: s=np.linalg.solve(J+1e-15*np.eye(len(I)),r)
        except np.linalg.LinAlgError: s=r
        a=1.0; done=False
        while a>1e-4:
            h=f.copy(); h[I]-=a*s; y2,W2=M_all(g,h,p); r2=(h-y2-lam)[I]
            if abs(r2).max()<nr*(1-0.1*a): f,W,r,nr,done=h,W2,r2,abs(r2).max(),True; break
            a/=2
        if not done:
            for _ in range(30):            # a few monotone sweeps
                for u in g.I: f[u]=g.M(f,u,p)+lam
            y,W=M_all(g,f,p); r=(f-y-lam)[I]; nr=abs(r).max()
    return f,nr
def path(L): return G(L+1,[0],[(j,j+1) for j in range(L)])
def cliqpath(m,L):
    e=[(a,b) for a in range(m) for b in range(a)]+[(0,m)]+[(j,j+1) for j in range(m,m+L-1)]; return G(m+L,[m+L-1],e)
def manycl(d,k,L):
    e=[(j,j+1) for j in range(L)]
    for c in range(k):
        o=L+1+c*d; e+=[(L,o+a) for a in range(d)]+[(o+a,o+b) for a in range(d) for b in range(a)]
    return G(L+1+k*d,[0],e)
def accordion(m,d,L):   # chain of 2m+1 anticliques, a path of length L from the last one to B
    e=[]; K=2*m+1
    for k in range(K-1): e+=[(k*d+a,(k+1)*d+b) for a in range(d) for b in range(d)]
    o=K*d; e+=[((K-1)*d+a,o) for a in range(d)]+[(o+j,o+j+1) for j in range(L)]; return G(o+L+1,[o+L],e)
def rnd(rng):
    nI=int(rng.integers(3,16)); nB=int(rng.integers(1,7)); q=rng.random()**2; e=[(u,int(rng.integers(0,u))) for u in range(nB,nB+nI)]
    e+=[(a,b) for a in range(nB,nB+nI) for b in range(a) if rng.random()<q]; return G(nB+nI,range(nB),e)
