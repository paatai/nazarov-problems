# Curated by Paata Ivanisvili
# merge check: int_I|h|^2/n and int_I|u|^2/n for alpha=1/2 (b=1/(2k), n=4k, L=2^k); only the periods m<=400 of y are summed (lower bounds)
import numpy as np
from math import pi
x,w=np.polynomial.legendre.leggauss(24)
def f(L,n,b,M=400):
    P=L+1-b; e=np.unique(np.concatenate([[-.5],-np.geomspace(.5,.01/n,40),[0],np.geomspace(.01/n,.5,40),[.5]]))
    z=((e[:-1,None]+e[1:,None])/2+(e[1:]-e[:-1])[:,None]/2*x).ravel(); W=((e[1:]-e[:-1])[:,None]/2*w).ravel()
    s=np.sin(pi*z); D=np.where(np.abs(s)<1e-14,n,(np.sin(pi*n*z)/np.where(np.abs(s)<1e-14,1,s))**4/n**3)
    H=U=0.
    for m in range(0,M+1):
        tau=(m+z-b/2)/P; ok=(tau>=0)&(tau<=.5); t=np.where(ok,tau,.25)
        # sin(pi L tau) from y to keep accuracy: L tau = y-b/2-(1-b)tau
        E=np.abs(np.sin(pi*(z-b/2-(1-b)*t)))/np.sin(pi*t) if m>0 else np.where(t*L<1e-9,L,np.abs(np.sin(pi*L*t))/np.maximum(np.sin(pi*t),1e-300))
        H+=2*np.sum(np.where(ok,(D*E)**2,0)*W)/P; U+=2*np.sum(np.where(ok,(D*np.minimum(E,pi/2))**2,0)*W)/P
    return H/n,U/n
for k in (10,14,18,20): 
    r=f(2**k,4*k,1/(2*k)); print("k=%d int|h|^2/n >= %.2f  (0.105*2^k/k^2 = %.2f)"%(k,r[0],0.105*2**k/k**2))
