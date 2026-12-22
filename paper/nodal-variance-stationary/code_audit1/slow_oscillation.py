# Curated by Paata Ivanisvili
# Paper audit 1: numerical check of the leading term in Remark 4.2 of optional.diff (slow oscillation)
# R^{-m} V_R for m=2, unit disc, rho = 2+cos(log(1+log(1/|xi|))) for |xi|<=1/2, 0 otherwise.
# kappa_1(z) = 2 pi J_1(|z|)/|z|;  int kappa_1^2 = (2 pi)^2 pi.  Compare with (2pi)^2 pi (2+cos log(1+log R)).
import numpy as np
from scipy.special import j1
def lead(R): return 2+np.cos(np.log(1+np.log(R)))
def ratio(R):
    # variable s = |zeta| in (0, R/2); integrate kappa_1^2 rho(s/R) 2 pi s ds / ((2pi)^2 pi) = 2 int J_1(s)^2/s rho ds
    smax=R/2
    a=np.linspace(-40,np.log(min(smax,1.0)),20001); s=np.exp(a)
    f=2*j1(s)**2*(2+np.cos(np.log(1+np.log(R)-a))); I=np.trapezoid(f,a)
    if smax>1:
        top=min(smax,4000.0); s=np.arange(1.0,top+0.005,0.01)
        f=2*j1(s)**2/s*(2+np.cos(np.log(1+np.log(R/s)))); I+=np.trapezoid(f,s)
        if smax>top:   # J_1^2 averages to 1/(pi s)
            b=np.linspace(np.log(top),np.log(smax),4001); u=np.exp(b)
            I+=np.trapezoid(2/(np.pi*u)*(2+np.cos(np.log(1+np.log(R)-b))),b)
    return I
print("log10 R    R^-2 V_R/((2pi)^2 |W|)    2+cos log(1+log R)")
for e in (1,2,4,8,16,32,64,128,200,300): 
    R=10.0**e; print("%7d    %.4f                    %.4f"%(e,ratio(R),lead(R)))
