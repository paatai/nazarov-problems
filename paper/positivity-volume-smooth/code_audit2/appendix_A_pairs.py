# Curated by Paata Ivanisvili
# Appendix A, change of variables for pairs of directions: d theta d theta' = 2^{n-1} eta^{n-2} (1-eta^2)^{(n-3)/2} d eta d omega d e
import numpy as np
from math import gamma,pi
from scipy.integrate import quad
rng=np.random.default_rng(2)
S=lambda d: 2*pi**((d+1)/2)/gamma((d+1)/2)   # |S^d|
for n in (3,4,5,6):
    m=400000
    a=rng.normal(size=(m,n));a/=np.linalg.norm(a,axis=1)[:,None];b=rng.normal(size=(m,n));b/=np.linalg.norm(b,axis=1)[:,None]
    eta=np.linalg.norm(a-b,axis=1)/2
    f=lambda e:2**(n-1)*e**(n-2)*(1-e*e)**((n-3)/2)
    tot=quad(f,0,1)[0]*S(n-1)*S(n-2)
    print(n,'total mass ratio',tot/S(n-1)**2,' P(eta<0.4): MC',np.mean(eta<.4),' formula',quad(f,0,.4)[0]*S(n-1)*S(n-2)/S(n-1)**2)
