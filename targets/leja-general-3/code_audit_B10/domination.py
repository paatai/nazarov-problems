# Curated by Paata Ivanisvili
# Domination principle on the finite comb K = {|z|<=e^{-a/n}} u teeth [e^{-a/n},1]omega_j: for EVERY proper non-empty set E of visited tips, is max_K |P_E| attained only at unvisited tips?
# Reported: max over E of  max_{K minus tips} log|P_E| - max_{unvisited tips} log|P_E|  (teeth: depth s>=0.02), separately for the body and the teeth.
import numpy as np, itertools, sys
def setup(n,a):
    om=np.exp(2j*np.pi*np.arange(n)/n); body=np.exp(-a/n)*np.exp(2j*np.pi*np.arange(12*n)/(12*n)); s=np.unique(np.concatenate([[.02,.05,.1,.2,.4,.7],np.linspace(1,a,max(2,int(4*a)))])); s=s[s<=a] ; teeth=(np.exp(-s/n)[:,None]*om[None,:]).ravel()
    L=lambda z: np.log(np.abs(z[:,None]-om[None,:])+1e-300); return L(om)+0*1,L(body),L(teeth)
def val(E,T,B,H): t=T[:,E].sum(1)[~E].max(); return B[:,E].sum(1).max()-t,H[:,E].sum(1).max()-t
for a in [0.1,0.5,1,2,4,8]:
    out=[]
    for n in [3,4,6,8,10,11]:
        T,B,H=setup(n,a); b=[-9,-9]
        for mask in range(1,2**(n-1)): E=np.array([mask>>i&1 for i in range(n)],bool); v=val(E,T,B,H); b=[max(b[0],v[0]),max(b[1],v[1])]
        out.append("n=%d: %.4f/%.5f"%(n,*b))
    print("a=%4.1f exhaustive (body/teeth): "%a+"  ".join(out),flush=True)
rng=np.random.default_rng(4)
for a in [0.5,2,6]:
    out=[]
    for n in [24,60,150]:
        T,B,H=setup(n,a); best=[-9,-9]
        for start in range(10):
            E=rng.random(n)<rng.choice([.1,.5,.9]); 
            if start<4: E=np.zeros(n,bool); E[:[1,n//2,n-1,n-3][start]]=True
            if not E.any() or E.all(): continue
            for part in (0,1):
                F=E.copy(); v=val(F,T,B,H)[part]
                for it in range(250 if n<100 else 120):
                    G=F.copy(); G[rng.integers(n)]^=True
                    if rng.random()<.5: G[rng.integers(n)]^=True
                    if not G.any() or G.all(): continue
                    w=val(G,T,B,H)[part]
                    if w>=v: F,v=G,w
                best[part]=max(best[part],v)
        out.append("n=%d: %.4f/%.5f"%(n,*best))
    print("a=%4.1f hill climbing (body/teeth): "%a+"  ".join(out),flush=True)
