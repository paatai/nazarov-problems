# random test of the moment lemma: mean mu, |a/mu-1| <= sqrt2-1  =>  (E a^4)^3 <= (1+(7+2 sqrt2) s^2)(E a^3)^4
import numpy as np
rng=np.random.default_rng(3); be=np.sqrt(2)-1; kap=7+2*np.sqrt(2); worst=-1e9; wr=0
for _ in range(400000):
    m=rng.integers(2,6); x=1+be*rng.uniform(-1,1,m) if rng.random()<.5 else 1+be*rng.choice([-1,1,1],m)*rng.uniform(.7,1,m)
    w=rng.dirichlet(np.full(m,rng.choice([.1,.5,1.]))); mu=w@x; b=x/mu-1
    if np.abs(b).max()>be: continue
    s=w@b**2; h=(w@(1+b)**4)**3/(w@(1+b)**3)**4
    if s>1e-7: worst=max(worst,h-1-kap*s); wr=max(wr,(h-1)/s)
print('max of H-1-kappa s^2 (must be <=0):',worst,' largest (H-1)/s^2 found:',wr,' kappa =',kap)
