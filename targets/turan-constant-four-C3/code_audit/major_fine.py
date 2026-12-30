# Curated by Paata Ivanisvili
# (6.7) again on finer and finer grids, |E| >= 0.5: the negative part of (right - left)/|E| must go to 0 like the grid step. No proof.
import numpy as np
for N in (40000,160000,640000):
    rng=np.random.default_rng(3); mn=9
    for tr in range(400):
        M1=rng.integers(1,8); w=rng.uniform(-.3,1.3,M1)+1j*rng.choice([0,1],M1)*rng.exponential(.3,M1); S=10**rng.uniform(-1.5,1.5); be=rng.choice([0,rng.exponential(3)]); off=rng.random()
        x=-6+(np.arange(N)+off)*13/N; dx=13/N; f=np.zeros(N,complex)+1j*S
        for wk in w: f+=1/(x-wk)
        f=np.sort(np.abs(f))[::-1]; de=rng.uniform(.5,3); k=int(de/dx); de=k*dx; t=(np.arange(400000)+.5)/400000; t=t*t; rhs=(np.log(np.hypot(2*M1/(t*de),S)+be)*2*np.sqrt(t)).mean(); lhs=np.log(f[:k]+be).mean(); mn=min(mn,rhs-lhs)
    print("grid points",N,"step %.1e"%dx,"min (right-left)/|E| = %.2e"%mn,flush=True)
