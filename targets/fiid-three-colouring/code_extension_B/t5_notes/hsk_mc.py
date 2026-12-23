# Curated by Paata Ivanisvili
# Notes on T_5: Monte Carlo of H(S_k) for the free proper 3-colouring (inequality (7) of Backhausz-Gerencser-Harangi).
import numpy as np, math, sys
# Monte Carlo of H(S_k) = E[-ln P(S_k)] for the free 3-colouring of T_d (tree-indexed chain), P(S_k) by upward messages.
rng=np.random.default_rng(1)
def sample(d,k,n):
    # colours level by level; returns colours at level k as array (n, d(d-1)^(k-1)) and structure
    root=rng.integers(0,3,n)
    lev=[root[:,None]]
    for j in range(1,k+1):
        par=lev[-1]; m=par.shape[1]; b=d if j==1 else d-1
        ch=np.repeat(par,b,axis=1); ch=(ch+rng.integers(1,3,ch.shape))%3; lev.append(ch)
    return lev[-1]
def lnP(d,k,leaves):
    n=leaves.shape[0]
    # message from leaf w to its parent: m(c) = (1/2) 1{w != c}, kept in logs with normalisation
    m=np.zeros((n,leaves.shape[1],3)); 
    for c in range(3): m[:,:,c]=0.5*(leaves!=c)
    logs=np.zeros(n)
    width=leaves.shape[1]
    for j in range(k-1,0,-1):
        b=d-1; width//=b
        lam=m.reshape(n,width,b,3).prod(axis=2)      # likelihood of parent colour (parent at level j)
        s=lam.sum(axis=2); logs+=np.log(s).sum(axis=1); lam/=s[:,:,None]
        # message to grandparent: (1/2) sum_{w != c} lam(w)
        m=np.stack([0.5*(lam.sum(axis=2)-lam[:,:,c]) for c in range(3)],axis=2)
    lam=m.reshape(n,1,d,3).prod(axis=2)[:,0]        # root
    p=lam.sum(axis=1)/3
    return logs+np.log(p)
d=int(sys.argv[1]); kmax=int(sys.argv[2]); N=int(sys.argv[3])
for k in range(1,kmax+1):
    size=d*(d-1)**(k-1); batch=max(1,min(N,int(4e7//size))); vals=[]
    done=0
    while done<N:
        b=min(batch,N-done); L=sample(d,k,b); vals.append(-lnP(d,k,L)); done+=b
    v=np.concatenate(vals); H=v.mean(); se=v.std()/math.sqrt(len(v)); R=(d-1)**k*math.log(3)
    print("d=%d k=%d: H(S_k)=%.5f +- %.5f   (d-1)^k ln3=%.5f   ratio %.5f +- %.5f"%(d,k,H,se,R,H/R,se/R),flush=True)
