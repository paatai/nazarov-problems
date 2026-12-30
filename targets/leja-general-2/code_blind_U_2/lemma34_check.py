# Curated by Paata Ivanisvili
import numpy as np
rng=np.random.default_rng(1)
for p in (8,32,128,512):
    al=2/np.sqrt(p) if p>4 else 0.9
    al=min(al,0.99)
    b=np.cos(al/2); th=np.pi*(np.arange(p)+.5)/p
    t=2*np.arccos(b*np.cos(th)); L=np.exp(1j*t)
    d=np.sin(th)/(p*np.sin(t/2))
    D=np.abs(L[:,None]-L[None,:]); np.fill_diagonal(D,np.inf)
    M=np.maximum(d[:,None],d[None,:])
    logPp=np.array([np.sum(np.log(np.abs(np.delete(L[k]-L,k)))) for k in range(p)])
    print(p,'sep ratio min',(D/M).min(),'d|P|/b^(p-1)',np.abs(np.log(d)+logPp-(p-1)*np.log(b)).max(), 'd range*p',d.min()*p,d.max()*p)
    # (1.2) and Lemma 1 on random S
    worst=0; worst1=1e9
    for _ in range(300):
        k=rng.integers(1,p); S=rng.choice(p,k,replace=False) if rng.random()<.5 else np.arange(rng.integers(0,p-k+1),0+0+p)[:k]
        S=np.unique(S); R=np.setdiff1d(np.arange(p),S)
        if len(R)==0 or len(S)==0: continue
        lu=np.array([np.sum(np.log(np.abs(L[c]-L[S]))) for c in R]).max()
        lc=np.array([np.log(d[c])+np.sum(np.log(np.abs(L[c]-L[S[S!=c]]))) for c in S]).max()
        worst=max(worst,np.exp(lc-lu))
    print('   (1.2) max ratio (must be <=12):',worst)
