# Curated by Paata Ivanisvili
"""Random test of Theorem 1: K = conv(contact simplex P u points of the unit ball), v orthogonal to P. Floating point."""
import numpy as np
from scipy.spatial import ConvexHull, Delaunay
from math import factorial
rng=np.random.default_rng(3); H={3:0.298541,4:0.344821,5:0.3925}
def simplex(n,d):
    if n==1: return np.hstack([np.array([[1.],[-1.]]),np.zeros((2,d-1))])
    while True:
        P=rng.normal(size=(n+1,n)); P/=np.linalg.norm(P,axis=1)[:,None]; A=np.vstack([P.T,np.ones(n+1)]); mu=np.linalg.solve(A,np.r_[np.zeros(n),1])
        if mu.min()>0.02: return np.hstack([P,np.zeros((n+1,d-n))])
def cen(X):
    T=Delaunay(X); S=X[T.simplices]; V=np.abs(np.linalg.det(S[:,1:]-S[:,:1])); return (V[:,None]*S.mean(1)).sum(0)/V.sum()
for d in (3,4,5):
    best=0
    for it in range(1500 if d<5 else 300):
        n=rng.integers(1,d); P=simplex(n,d); e=np.zeros(d); e[-1]=1; k=rng.integers(d+1,30); X=rng.normal(size=(k,d))*np.r_[np.ones(d-1)*rng.choice([.1,.3,.6]),0]+e; X/=np.maximum(1,np.linalg.norm(X,axis=1))[:,None]
        K=np.vstack([P,X])
        try: g=cen(K)
        except Exception: continue
        D=max(np.linalg.norm(K[:,None]-K[None],axis=2).ravel()); q=np.linalg.norm(g[n:])/D; best=max(best,q)
    print("d=%d largest |projection of g|/diam = %.4f   h* = %.4f"%(d,best,H[d]))
