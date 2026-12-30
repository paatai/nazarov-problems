# Curated by Paata Ivanisvili
import numpy as np
from scipy.integrate import quad
for d in (0.5,1,3,10):
    for eps in (0.05,0.02,0.01):
        L=np.log(1/eps); b=8*L/eps; N1=4*b*b/d; a=eps/2
        f=lambda u: d/2*np.log1p(u*u)+N1*np.log1p(b*u/N1)
        # substitute u=-v/b
        F0=quad(lambda v:np.exp(f(-v/b)),0,a*b,epsabs=1e-15,epsrel=1e-13,limit=400)[0]
        print("d=%g eps=%g N-1=%.3g  bF(0)-1=%.3e  lower bound %.3e"%(d,eps,N1,F0-1,d*eps**2/(256*L*L)-eps**4))
