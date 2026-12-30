# Curated by Paata Ivanisvili
# positivity of m_l and the two bounds for the argument (l=0), 1<s<=3, b=kappa/2 in (-b0,0)
import numpy as np
from scipy.special import loggamma
rng=np.random.default_rng(55); worst=1e9; wl=None; bad=0; r0=1e9
for d in (2,3,4,5,7,10,30,200,2000):
    b0=np.arctan(2/(d+2))/64
    for s in list(np.linspace(1.02,min(3,d-.02),12))+[min(3,d-1e-3)]:
        for b in -b0*np.array([1,.3,1e-3]):
            if s+2*b<=1: continue
            for l in (0,1,2,3,5,20,300):
                y=np.concatenate([np.geomspace(1e-7,1e5,600)])
                q=loggamma((l+s+b)/2+1j*y)+loggamma((l-1+b)/2-1j*y)-loggamma((l+d-s-b)/2-1j*y)-loggamma((l+d+1-b)/2+1j*y)
                A=np.mod(q.imag,2*np.pi)
                ok=(A>0)&(A<np.pi); bad+=np.sum(~ok&(y<3e3))     # for y>3e3 rounding of log Gamma dominates
                if l==0:
                    e=(d+1-b)/2; lo=np.arctan((1-b)/2/y); up=np.pi-.5*np.arctan(y/e); m=y<3e3
                    bad+=np.sum((A<lo-1e-7)&m)+np.sum((A>up+1e-7)&m)
                    r0=min(r0,np.min(np.sin(A[m])/np.minimum(y,1/y)[m]))
print('violations:',bad,'; min of sin(Arg)/min(y,1/y) for l=0:',r0)
