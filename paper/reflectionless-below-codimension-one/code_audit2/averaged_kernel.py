# Curated by Paata Ivanisvili
"""Paper audit 2 (N052): averaged kernel of Lemma 5.1, |K_rho(v)| <= |v|^{-s} and |K_rho-K| <= C rho^2 |v|^{-s-2}; |D^2 phi| <= phi; -eps^{-1}S(X) for the model."""
import numpy as np
from numpy.polynomial.legendre import leggauss
x,w=leggauss(400)
for d in(3,4,6):
    for eps in(0.,.05,.3,.5):
        s=d-1-eps; m1=0;m2=0
        W=w*(1-x*x)**((d-3)/2); W/=W.sum()
        for v in np.concatenate([np.linspace(.05,.98,25),np.linspace(1.02,6,40)]):     # rho=1, v on the first axis, omega.e1 = x
            r2=v*v+2*v*x+1; k=((v+x)*r2**(-(s+1)/2)*W).sum(); m1=max(m1,k*v**s,-k*v**s); 
            if v>=2: m2=max(m2,abs(k-v**(-s))*v**(s+2))
        print("d=%d eps=%.2f  max |K_1(v)| |v|^s = %.4f (<=1)   max |K_1-K| |v|^(s+2), |v|>=2: %.3f"%(d,eps,m1,m2))
a=np.linspace(1,50,100001); print("|D^2 phi|/phi: max %.4f (<=1)"%max(abs(1-1/a**2-1/a**3).max(),(1/a).max()))
