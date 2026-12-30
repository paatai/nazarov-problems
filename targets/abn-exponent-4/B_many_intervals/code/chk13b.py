# Curated by Paata Ivanisvili
# two components: check 1-2H >= 2 v (1-(H/(H+g))^2)^(1/2) (1-arctan(tau v/(x(x-H)))/pi), v = height of the smaller slit, g = gap, |Sigma|=1
import numpy as np
from comb2 import comb
rng=np.random.default_rng(11); m=9;arg=None;n=0
for t in range(4000):
    w=np.exp(rng.uniform(np.log(1e-3),np.log(.5))); g=np.exp(rng.uniform(np.log(1e-3),np.log(1.))); H=comb([(0.,1-w),(1-w+g,1+g)])[0]
    if not np.all(np.isfinite(H)): continue
    hh=H.max();v=H.min(); tau=np.sqrt((hh+g)**2-hh*hh)
    if tau<=v: continue
    x=np.sqrt(tau**2+hh**2-v*v); D=2*v*tau/(hh+g)*(1-np.arctan(tau*v/(x*(x-hh)))/np.pi); r=(1-2*hh)/D; n+=1
    if r<m: m=r;arg=(round(w,4),round(g,4),round(hh,4),round(v,4))
print('tested',n,'min of (1-2H)/D =',m,arg)
