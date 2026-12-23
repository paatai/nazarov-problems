# Phi(K) for isotropic bodies in dimensions 3..6 (Monte Carlo on great spheres; evidence for the sentence in Section 1.6). Own program.
import numpy as np, sys
from scipy.spatial import ConvexHull
from math import gamma, pi
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
kap=lambda n: pi**(n/2)/gamma(n/2+1)
def unit(X): return X/np.linalg.norm(X,axis=1)[:,None]
def run(name,V,n,NU,NW):
    V=np.vstack([V,-V])
    for _ in range(4):                                           # isotropic position by moments of a sample on the sphere
        H=ConvexHull(V); E=np.unique(np.round(H.equations,10),axis=0); eq,off=E[:,:n],-E[:,n]
        W=unit(rng.normal(size=(60000,n))); r=1/np.max(W@(eq/off[:,None]).T,axis=1); M=(W*(r**(n+2))[:,None]).T@W/len(W); w,O=np.linalg.eigh(M); V=V@(O@np.diag((w/w.mean())**-.5)@O.T); V=V/np.linalg.norm(V,axis=1).max()
    H=ConvexHull(V); E=np.unique(np.round(H.equations,10),axis=0); G=E[:,:n]/(-E[:,n])[:,None]
    s=H.area/(n*kap(n)); v=H.volume/kap(n); U=unit(rng.normal(size=(NU,n))); Z=unit(rng.normal(size=(NW,n-1))); Z=np.vstack([Z,-Z])[:NW]; a=[]
    for u in U:
        B=np.linalg.svd(u[None,:])[2][1:]; W=Z@B; a.append(np.mean((1/np.max(W@G.T,axis=1))**(n-1)))
    a=np.array(a); return s**n*np.mean(a**n)**(n+1)/(v**(n-1)*np.mean(a**(n+1))**n)
for n in (3,4,5,6):
    e=np.eye(n); cube=np.array(np.meshgrid(*[[-1,1]]*n)).reshape(n,-1).T.astype(float)
    out=[('cube',run('cube',cube,n,700,4000)),('cross-polytope',run('cross',e,n,700,4000))]
    for k in range(6): m=int(rng.integers(n+1,4*n)); out.append((f'random {m}',run('r',rng.normal(size=(m,n)) if k%2 else unit(rng.normal(size=(m,n))),n,250,2000)))
    print(n,' '.join(f'{a}: {b:.3f}' for a,b in out),flush=True)
