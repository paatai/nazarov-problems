# Curated by Paata Ivanisvili
# Notes on T_5: conditional Bethe entropy of the free 3-colouring when random vertices are revealed (population dynamics).
import numpy as np
# Free proper 3-colouring of T_d (broadcast chain); every vertex colour is revealed independently with probability r.
# Per-vertex conditional Bethe entropy  Phi(r) = (d/2) H(c_u,c_v | obs) - (d-1) H(c_v | obs)  and overlap
# alpha(r) = E sum_i P(c_v=i | obs)^2.  Population dynamics; true colour is always relabelled to 0.
rng=np.random.default_rng(3)
def ent(p): return -(np.where(p>0,p*np.log(np.where(p>0,p,1)),0)).sum(axis=-1)
def child_msgs(pop,n):
    # for a vertex with true colour 0: one child with true colour 1 or 2; its message is a population member (true colour 0)
    # with colours permuted so that its true colour becomes t.  Returns lambda(c) = sum_{c' != c} m(c') / 2 (likelihood of parent colour c)
    m=pop[rng.integers(0,len(pop),n)]; t=rng.integers(1,3,n); other=3-t
    out=np.empty((n,3)); out[np.arange(n),t]=m[:,0]; out[np.arange(n),0]=m[:,1]; out[np.arange(n),other]=m[:,2]
    flip=rng.random(n)<0.5; a=out[flip,0].copy(); out[flip,0]=out[flip,other[flip]]; out[flip,other[flip]]=a
    return (out.sum(1,keepdims=True)-out)/2
def run(d,r,N=100000,it=60):
    pop=np.tile(np.array([1/3,1/3,1/3]),(N,1))
    for _ in range(it):
        L=np.ones((N,3))
        for _ in range(d-1): L*=child_msgs(pop,N)
        L/=L.sum(1,keepdims=True); rev=rng.random(N)<r; L[rev]=[1,0,0]; pop=L
    # vertex posterior with d neighbours
    L=np.ones((N,3))
    for _ in range(d): L*=child_msgs(pop,N)
    L/=L.sum(1,keepdims=True); rev=rng.random(N)<r; L[rev]=[1,0,0]
    Hv=ent(L).mean(); alpha=(L**2).sum(1).mean()
    # edge posterior: u true 0, v true t in {1,2}; both messages without the other
    mu=pop[rng.integers(0,N,N)]; t=rng.integers(1,3,N); mv0=pop[rng.integers(0,N,N)]; mv=np.empty((N,3)); o=3-t
    mv[np.arange(N),t]=mv0[:,0]; mv[np.arange(N),0]=mv0[:,1]; mv[np.arange(N),o]=mv0[:,2]
    flip=rng.random(N)<0.5; a=mv[flip,0].copy(); mv[flip,0]=mv[flip,o[flip]]; mv[flip,o[flip]]=a
    J=mu[:,:,None]*mv[:,None,:]*(1-np.eye(3))[None]; J/=J.sum((1,2),keepdims=True)
    He=ent(J.reshape(N,9)).mean()
    return d/2*He-(d-1)*Hv,alpha,Hv
for d in (5,4,6):
    print("d=%d"%d)
    for r in (0.0,0.02,0.05,0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9):
        v=[run(d,r) for _ in range(2)]; v=np.array(v).mean(0)
        print("  r=%.2f  alpha=%.4f  Phi=%.5f  H(v|obs)=%.4f"%(r,v[1],v[0],v[2]),flush=True)
