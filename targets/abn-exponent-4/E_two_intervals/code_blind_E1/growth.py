# Curated by Paata Ivanisvili
# numerical check of (C2.2),(C2.3) and of the Growth lemma for main bodies with 1..4 components
import numpy as np
from k4test_f import mart
rng=np.random.default_rng(3); a=lambda D:2*np.sqrt(D*(1+D))/(1+2*D); worst=9; err=0
for _ in range(3000):
    N=rng.integers(2,6); ln=10**rng.uniform(-2,0,N); gp=10**rng.uniform(-2.5,.5,N-1); H,xi,Lf,Rt=mart(list(ln),list(gp))
    x=xi[-1]; e=np.sort(np.r_[Lf,Rt]); ka=np.prod(np.abs(x-xi[:-1]))/np.sqrt(np.prod(np.abs(x-e))); L=ln.sum()
    rate=((1/(Rt-x))-(1/(Lf-x))).sum()/ka; worst=min(worst,rate/(2*a(gp[-1]/L)))
    if _<200:
        h=1e-5*ln[-1]; r=[]
        for sg in (1,-1):
            de=sg*h/(ka*(e-x)); e2=e+de; H2,_x,_a,_b=mart(list(e2[1::2]-e2[0::2]),list(e2[2::2]-e2[1:-1:2])); r.append(H2)
        dH=(r[0]-r[1])/(2*h); err=max(err,abs(dH[:-1]).max(),abs(dH[-1]-1))
print('max deviation of dh_i/d eta from (0,..,0,1):',err,'| min (dL/d eta)/(2a(g/L)):',worst)
