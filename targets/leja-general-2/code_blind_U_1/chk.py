# Curated by Paata Ivanisvili
import numpy as np
rng=np.random.default_rng(1)
def layer(p):
    al=2/np.sqrt(p); b=np.cos(al/2); th=np.pi*(np.arange(p)+.5)/p
    t=2*np.arccos(b*np.cos(th)); d=np.sin(th)/(p*np.sin(t/2))
    return al,b,th,t,d,np.exp(1j*t)
for p in (8,20,60,200):
    al,b,th,t,d,L=layer(p)
    D=np.abs(L[:,None]-L[None,:])
    np.fill_diagonal(D,1); dP=np.exp(np.log(D).sum(1))
    np.fill_diagonal(D,9)
    print(p,"P' err",np.max(np.abs(dP/(p*b**(p-1)*np.sin(t/2)/np.sin(th))-1)),"sep",(D/np.maximum.outer(d,d)).min(),"b^(p-1)",b**(p-1))
    # gain: min over S, omega of max_R|u_S| |v_S(X w)|
    w=np.exp(1j*np.linspace(0,2*np.pi,2001))
    for P0 in (5,20,80):
        X=1+P0/p; best=1e9
        lz=np.log(np.abs(X*w[:,None]-L[None,:]))
        np.fill_diagonal(D,1); lD=np.log(D)
        cand=[]
        for _ in range(400):
            k=rng.integers(1,p+1); R=np.zeros(p,bool); R[rng.permutation(p)[:k]]=True; cand.append(R)
        for s in (2,3,4):
            R=np.zeros(p,bool); R[::s]=True; cand.append(R); cand.append(~R)
        for j in range(p):
            R=np.zeros(p,bool); R[j]=True; cand.append(R)
        for R in cand:
            S=~R
            u=lD[R][:,S].sum(1).max(); v=lz[:,R].sum(1).min()
            best=min(best,u+v)
        print("   P0",P0,"min log gain",round(best,3))
