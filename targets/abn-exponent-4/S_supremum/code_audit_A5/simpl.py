# Curated by Paata Ivanisvili : (G1) without the second inequality is enough: random check of u+theta*E <= theta/2-(theta-1)c0
import numpy as np
from table import Pex
rng=np.random.default_rng(0); worst=-9; used=0; viol2=0
for _ in range(20000):
    L=rng.uniform(.05,1.); r=rng.uniform(.01,2.); c0=rng.uniform(.001,.25); beta=rng.uniform(0,.5-c0); th=rng.uniform(1.0001,1.77)
    xs=L/2+L/2*np.sin(np.linspace(-1.55,1.55,25)); u=np.sqrt(xs*(L-xs)); E=np.array([beta*Pex(x,L,r) for x in xs])
    if np.max(u+E)>.5: continue
    used+=1; worst=max(worst,np.max(u+th*E)-(th/2-(th-1)*c0)); viol2+=np.any((u+E>.5-c0)&(u<=c0))
print('cases with first inequality:',used,' of these violating the second inequality:',viol2,' max of (u+theta E)-(theta/2-(theta-1)c0) = %.4f (must be <=0)'%worst)
