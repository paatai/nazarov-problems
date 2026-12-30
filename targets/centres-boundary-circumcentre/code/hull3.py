# Curated by Paata Ivanisvili
# d=3: maximize height of the boundary centroid over convex hulls of points in the unit ball that contain given contact points.
import numpy as np, sys, time
from scipy.spatial import ConvexHull
def val_grad(X):
    H=ConvexHull(X); T=H.simplices
    A,B,C=X[T[:,0]],X[T[:,1]],X[T[:,2]]
    n=np.cross(B-A,C-A); L=np.linalg.norm(n,axis=1); ok=L>1e-15
    T,A,B,C,n,L=T[ok],A[ok],B[ok],C[ok],n[ok],L[ok]
    a=L/2; m=(A[:,1]+B[:,1]+C[:,1])/3; S=a.sum(); M=(a*m).sum(); b=M/S
    nh=n/L[:,None]
    gA=0.5*np.cross(B-C,nh)*-1; gB=0.5*np.cross(C-A,nh)*-1; gC=0.5*np.cross(A-B,nh)*-1
    # d area/dA = 0.5 * nh x (C-B)
    gA=0.5*np.cross(nh,C-B); gB=0.5*np.cross(nh,A-C); gC=0.5*np.cross(nh,B-A)
    w=(m-b)[:,None]
    G=np.zeros_like(X)
    ey=np.zeros(3); ey[1]=1
    for k,g in enumerate((gA,gB,gC)):
        np.add.at(G,T[:,k],w*g+(a/3)[:,None]*ey)
    return b,S,G/S,H
def proj(X):
    r=np.linalg.norm(X,axis=1); s=np.maximum(r,1); return X/s[:,None]
def run(P,N=600,it=3000,lr=0.02,seed=0,X0=None,verbose=False):
    rng=np.random.default_rng(seed); nP=len(P)
    if X0 is None:
        X=rng.normal(size=(N,3)); X/=np.linalg.norm(X,axis=1)[:,None]; X[:,1]=np.abs(X[:,1])
    else: X=X0.copy()
    X=np.vstack([P,X]); m=np.zeros_like(X); v=np.zeros_like(X); best=(-1,None)
    for t in range(1,it+1):
        b,S,G,H=val_grad(X)
        if b>best[0]: best=(b,X.copy())
        G[:nP]=0
        # remove outward normal component on the sphere
        r=np.linalg.norm(X,axis=1); on=r>1-1e-9; gr=(G*X).sum(1); pos=on&(gr>0); G[pos]-=(gr[pos]/r[pos]**2)[:,None]*X[pos]
        m=0.9*m+0.1*G; v=0.999*v+0.001*(G**2).sum(1)[:,None].mean()  # common scale
        l=lr*(0.5*(1+np.cos(np.pi*t/it)))+1e-5
        step=l*m/(1-0.9**t)/np.sqrt(v/(1-0.999**t)+1e-30)
        X=X+step; X=proj(X); X[:nP]=P
        if t%50==0:
            # reseed interior points near random faces
            Hs=ConvexHull(X); inn=np.setdiff1d(np.arange(len(X)),Hs.vertices); inn=inn[inn>=nP]
            if len(inn):
                f=Hs.simplices[rng.integers(0,len(Hs.simplices),len(inn))]; w=rng.dirichlet(np.ones(3),len(inn))
                X[inn]=(X[f]*w[:,:,None]).sum(1)*1.0; m[inn]=0
                X[inn]=proj(X[inn]*1.0005)
        if verbose and t%500==0: print(t,b,len(H.vertices),flush=True)
    return best
if __name__=='__main__':
    P=np.array([[1,0,0],[-1,0,0.]])
    t0=time.time()
    for N in (300,800):
        b,X=run(P,N=N,it=4000,lr=0.01,verbose=True); print('N',N,'best',b,'time',time.time()-t0)
        np.save('two_%d.npy'%N,X)
