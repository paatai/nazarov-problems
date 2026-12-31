# Curated by Paata Ivanisvili
# first-phase lemma for the star with N rays: is max over the star of |prod_{y in V}(z-y)| attained at a missing tip, for every V?
import numpy as np, itertools
rng=np.random.default_rng(0)
def test(N,V,r):
    y=np.exp(2j*np.pi*np.array(V)/N); mis=[l for l in range(N) if l not in set(V)]
    tips=np.exp(2j*np.pi*np.array(mis)/N)
    a=np.log(np.abs(tips[:,None]-y[None,:])).sum(1).max()
    z=(r[:,None]*np.exp(2j*np.pi*np.arange(N)/N)[None,:]).ravel()
    with np.errstate(divide='ignore'): b=np.log(np.abs(z[:,None]-y[None,:])).sum(1)
    k=int(np.argmax(b)); return a-b[k],z[k]
r=np.concatenate([np.linspace(0,0.9,60),1-np.geomspace(0.1,1e-3,80)])
worst=(9,None)
for N in range(3,13):
    w=9
    for m in range(1,N):
        for V in itertools.combinations(range(N),m):
            if V[0]!=0: break
            g,z=test(N,V,r)
            if g<w: w=g; best=(V,z)
    print(N,"min gain (exhaustive)",round(w,5),best)
for N in (20,40,80):
    w=9
    for _ in range(4000):
        m=rng.integers(1,N); kind=rng.integers(3)
        if kind==0: V=rng.permutation(N)[:m]
        elif kind==1: V=np.arange(m)
        else: V=np.unique(np.concatenate([np.arange(0,N,rng.integers(1,5)),rng.integers(0,N,rng.integers(0,6))])); 
        if len(V)>=N: continue
        g,z=test(N,list(V),r)
        if g<w: w=g; best=(len(V),z)
    print(N,"min gain (random)",round(w,5),best)
