# Curated by Paata Ivanisvili
# condition (14.2) of [PG] for kappa close to s-1, for pairs with S_l < pi, inside and outside of (2.3)
import numpy as np
from scipy.special import loggamma
G=lambda x,e: np.imag(loggamma(x+1j*e))
eta=np.concatenate([np.logspace(-7,0,1500),np.linspace(1,80,4000)])
for d,s in ((19,10.5),(20,9.0),(21,8.0),(24,7.5),(30,6.5),(20,11.0)):
    sig=(d+1-s)/2; tau=(s-1)/2; res=[]
    for g in (0.1,0.01,0.001):
        b=tau-g; x0=g/2
        m=min((np.pi/2+np.arctan(eta/x0)-(G(x0+l/2+sig,eta)+G(x0+l/2+b,eta)-G(x0+l/2,eta)-G(x0+l/2+sig+b,eta))).min() for l in range(0,8))
        res.append((g,round(float(m),4)))
    print(d,s,'min over l<8, eta of the gap in (14.2):',res)
