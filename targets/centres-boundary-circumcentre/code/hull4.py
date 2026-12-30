# Curated by Paata Ivanisvili
# d=4: maximize the height of the boundary centroid over polytopes in the unit ball of R^4 with given contact points
import numpy as np, sys, time
from scipy.spatial import ConvexHull
E=np.eye(4)
def val_grad(X):
    H=ConvexHull(X); T=H.simplices; P=X[T]            # (F,4,4)
    A=P[:,0]; U=P[:,1]-A; V=P[:,2]-A; W=P[:,3]-A
    # volume of 3-simplex in R^4 via Gram determinant
    G=np.stack([U,V,W],1); Gr=G @ G.transpose(0,2,1); D=np.linalg.det(Gr); ok=D>1e-22
    T,P,G,Gr,D=T[ok],P[ok],G[ok],Gr[ok],D[ok]
    vol=np.sqrt(D)/6; inv=np.linalg.inv(Gr)
    dG=vol[:,None,None]*(inv @ G)                       # d vol / d(U,V,W)
    g=np.concatenate([-dG.sum(1,keepdims=True),dG],1) # (F,4 verts,4)
    m=P[:,:,1].mean(1); S=vol.sum(); M=(vol*m).sum(); b=M/S
    Gd=np.zeros_like(X); contrib=(m-b)[:,None,None]*g; contrib[:,:,1]+=(vol/4)[:,None]
    np.add.at(Gd,T.ravel(),contrib.reshape(-1,4))
    return b,S,Gd/S,H
def run(P,N=400,it=1500,lr=0.01,seed=0,verbose=True):
    rng=np.random.default_rng(seed); n=len(P); X=rng.normal(size=(N,4)); X/=np.linalg.norm(X,axis=1)[:,None]; X[:,1]=np.abs(X[:,1]); X=np.vstack([P,X])
    m=np.zeros_like(X); v=0; best=(-1,None)
    for t in range(1,it+1):
        b,S,G,H=val_grad(X)
        if b>best[0]: best=(b,X.copy())
        G[:n]=0; r=np.linalg.norm(X,axis=1); gr=(G*X).sum(1); pos=(r>1-1e-9)&(gr>0); G[pos]-=(gr[pos]/r[pos]**2)[:,None]*X[pos]
        m=0.9*m+0.1*G; v=0.999*v+0.001*(G**2).sum(1).mean(); l=lr*0.5*(1+np.cos(np.pi*t/it))+1e-5
        X=X+l*m/(1-0.9**t)/np.sqrt(v/(1-0.999**t)); r=np.linalg.norm(X,axis=1); X/=np.maximum(r,1)[:,None]; X[:n]=P
        if verbose and t%300==0: print(t,b,len(H.vertices),flush=True)
    return best
if __name__=='__main__':
    t0=time.time()
    P=np.array([[1,0,0,0],[-1,0,0,0.]]); b,X=run(P); print('two antipodal',b,time.time()-t0,flush=True); np.save('h4.npy',X)
    a=2*np.pi/3; P=np.array([[1,0,0,0],[np.cos(a),0,np.sin(a),0],[np.cos(a),0,-np.sin(a),0]]); b,X=run(P,it=900,N=300,verbose=False); print('triangle',b,time.time()-t0,flush=True)
