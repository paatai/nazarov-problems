# Curated by Paata Ivanisvili
# limit value of R(f) for f = sum of n tiny bumps at x_i (weights w_i), minimised over the bump shapes (Gaussians, Brascamp-Lieb)
import numpy as np, sys, itertools
from scipy.optimize import minimize
def tylerlog(n,c,it=2000):
    # min over S>0 of 1/2 sum c_j log(n_j' S n_j) - 1/2 log det S  ; sum c_j = 2, n_j in R^2
    S=np.eye(2)
    for _ in range(it):
        q=np.einsum('ij,jk,ik->i',n,S,n); T=np.einsum('i,ij,ik->jk',c/q,n,n); Sn=np.linalg.inv(T); Sn/=np.sqrt(np.linalg.det(Sn))
        if np.abs(Sn-S).max()<1e-13*np.abs(Sn).max(): S=Sn; break
        S=Sn
    q=np.einsum('ij,jk,ik->i',n,S,n); return .5*np.sum(c*np.log(q))-.5*np.log(np.linalg.det(S))
def Ratom(X,w,parts=False):
    n=len(w); C=np.cross(X[:,None,:],X[None,:,:]); s=np.linalg.norm(C,axis=2)
    D=np.abs(np.einsum('ijk,lk->ijl',C,X))
    P=D*w[:,None,None]*w[None,:,None]*w[None,None,:]; Z=P.sum(); P=P/Z
    m=P.sum((1,2)); mp=P.sum(2)                     # ordered pairs: sum mp =1
    hh=np.einsum('ijk,j,k->i',D,w,w)                # prop. to h_{Pi L}(x_i)
    K=np.abs(np.einsum('ijk,lk->ijl',C,X)) @ w        # prop. to k(x_i x x_j)
    # N2: sum over triples of facets
    iu=[(i,j) for i in range(n) for j in range(i+1,n)]; A=np.array([C[i,j]*w[i]*w[j] for i,j in iu])   # area vectors
    CA=np.cross(A[:,None,:],A[None,:,:]); N2=np.abs(np.einsum('ijk,lk->ijl',CA,A)).sum()
    off=~np.eye(n,dtype=bool)
    val=np.sum(m*np.log(w*hh**4)); lv=np.zeros((n,n)); 
    khat=np.where(off,K/np.where(off,s,1),1.)
    lv[off]=np.log((w[:,None]*w[None,:]*s**2*khat**4)[off]); val-=np.sum(mp*lv)
    sh=0
    for i in range(n):
        js=[j for j in range(n) if j!=i and mp[i,j]>0]; e=np.linalg.svd(X[i][None])[2][1:]   # basis of x_i^perp
        nn=np.array([e @ (C[i,j]/s[i,j]) for j in js]); c=np.array([2*mp[i,j]/m[i] for j in js]); sh+=m[i]*tylerlog(nn,c)
    return val+sh-np.log(N2/Z)
X3=np.eye(3); c0=Ratom(X3,np.ones(3))
if __name__=="__main__":
    print('cube const',c0, 'check affine inv:',Ratom((lambda Y:Y/np.linalg.norm(Y,axis=1)[:,None])(np.random.default_rng(5).normal(size=(3,3))),np.array([1.,2.,.3]))-c0)
    rng=np.random.default_rng(int(sys.argv[1])); T=int(sys.argv[2])
    for n in (4,5,6,7,9,12):
        v=[]
        for t in range(T):
            X=rng.normal(size=(n,3))*(np.exp(rng.normal(size=3)*(t%3))); w=np.linalg.norm(X,axis=1); X=X/w[:,None]; w=w*np.exp(rng.normal(size=n)*(t%4))
            v.append(Ratom(X,w)-c0)
        print('n=%d: R_atom min %.6f mean %.4f max %.4f'%(n,min(v),np.mean(v),max(v)),flush=True)
