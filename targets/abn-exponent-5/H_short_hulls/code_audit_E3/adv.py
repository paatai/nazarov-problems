# Curated by Paata Ivanisvili : adversarial search for a failing set T (|T|=1, 2-4 components): maximize min{H*M_T, |J|M+H*omega(J)}; Theorem 1 says it is <=1
import ctypes,numpy as np,sys
D=ctypes.c_double; so=ctypes.CDLL('./their/lib3all.so').lva
def levels(L,G):
    n=len(L); w=(D*4)(); so(n,(D*n)(*L),(D*max(1,n-1))(*G),w); return [w[i] for i in range(n)]
def val(L,G,M,H):
    n=len(L); w=levels(L,G); v=H*max(w); pos=np.cumsum([0]+[L[i]+(G[i] if i<n-1 else 0) for i in range(n)]); 
    for i in range(n):
        for j in range(i,n):
            J=pos[j]+L[j]-pos[i]; om=max([w[k] for k in range(n) if k<i or k>j] or [0.]); v=min(v,J*M+H*om)
    return v
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 1)
for M,H in ((.92,1.03),(.91,1.05),(.87,1.10),(.84,1.15),(.81,1.20),(.76,1.25),(.72,1.30),(.68,1.35),(.61,1.40),(.89,1.08)):
    best=0;arg=None
    for n in (2,3,4):
        for rs in range(6):
            x=np.concatenate([rng.normal(0,1.5,n),rng.normal(-3,1.5,n-1)]); f=lambda x:(lambda L:val(L/L.sum(),np.exp(x[n:]),M,H))(np.exp(x[:n]-x[:n].max())); b=max((f(np.concatenate([rng.normal(0,1.5,n),rng.normal(-3,1.5,n-1)])),0) for _ in range(5))[0]; c=f(x); s=.8
            for it in range(900):
                y=x+rng.normal(0,s,len(x))*(rng.random(len(x))<.6); v=f(y)
                if v>c: x,c=y,v; s*=1.15
                else: s=max(s*.985,1e-3)
            if c>best: L=np.exp(x[:n]-x[:n].max()); best=c;arg=(np.round(L/L.sum(),4),np.round(np.exp(x[n:]),4))
    print('(M,H)=(%.2f,%.2f): largest min of the tests found %.4f at'%(M,H,best),arg[0].tolist(),arg[1].tolist(),flush=True)
