# Curated by Paata Ivanisvili
# Heuristic values T=J+MF (d=60) for conical pieces with unit density, exact radial densities in the mean field term.
import numpy as np, sys
from cone_mc import Jself, radial, capfrac
from mf_check import MFg
s=int(sys.argv[1]); d=int(sys.argv[2])
for deg in (40,50):
    for a in (np.sqrt(s)-2.5,np.sqrt(s)-1.8):
        rr=radial(s,1.0,a,a+1e-9)
        if rr is None: continue
        b,m=rr; th0=np.deg2rad(deg); e=np.linspace(a,b,81); rm=0.5*(e[1:]+e[:-1]); q=np.exp((s-1)*np.log(rm)-s/2*np.log(s)+s/2); q/=np.sum(q*np.exp(-rm**2/2))
        J,er,_=Jself(s,th0,1.0,a,a+1e-9,b,n=60000); M=MFg(s,d,rm,q,L=np.arange(-3,7,0.1))
        print('s',s,'d',d,'angle',deg,'a %.2f b %.2f'%(a,b),'J %.3f +- %.3f MF %.3f T %.3f pieces %.2g'%(J,er,M,J+M,1/(m*capfrac(s,th0))),flush=True)
