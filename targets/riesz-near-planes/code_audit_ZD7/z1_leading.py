# Curated by Paata Ivanisvili
# nu=c|x|^{-delta}H^k on a k-plane (s=k-delta, density maximum at the vertex, not a zero field): the value I=int tau^{(delta-1)/2}J_tau dtau
# must be (1-delta)P(1+O(delta)), P=int tau^{(delta-3)/2}(1-(1+tau)^{-delta/2})dtau.  J_tau is computed on a radial grid for tau>=tau_min,
# for tau<tau_min by J_tau~(1/2)tau^{-0}int (k-|x|^2)rho^2 e^{-|x|^2/2}dF (first term of its expansion).
import numpy as np
from scipy.special import ive, gammaln
from scipy.integrate import quad
def example(k,de,n=620,lmin=-5.0):
    g=lambda p:quad(lambda r:r**p*np.exp(-r*r/2),0,60,limit=200)[0]
    c=g(k-1)/g(k-1-de); nu=k/2-1
    r=np.exp(np.linspace(np.log(2e-3),np.log(150),n)); dl=np.log(r[1]/r[0]); cF=1/(2**(k/2-1)*np.exp(gammaln(k/2)))
    m=r**(k-de)*dl*c*cF; R=r[:,None];Y=r[None,:]; tot=0; h=0.25
    for l in np.arange(lmin+h/2,16,h):
        tau=np.exp(l); z=R*Y/tau; av=np.exp(gammaln(k/2)+nu*np.log(2/z)-(R-Y)**2/(2*tau))
        J=tau**(-k/2-1)*np.sum((m*np.exp(-r*r/2))[:,None]*m[None,:]*(R*R*av*ive(nu,z)-R*Y*av*ive(nu+1,z)))
        tot+=tau**((de+1)/2)*J*h
    J0=0.5*c*c*cF*(k*g(k-1-2*de)-g(k+1-2*de)); tot+=J0*np.exp(lmin*(1+de)/2)*2/(1+de)
    f=lambda u:2*u**(de-2)*(1-(1+u*u)**(-de/2)); P=quad(f,0,1)[0]+quad(f,1,np.inf)[0]
    return tot,(1-de)*P
# The grid ends at r=150; for delta=0 the exact value is 0, so the value at delta=1e-6 is the truncation error and is subtracted.
for k in (2,3):
    off=example(k,1e-6)[0]; print('k',k,'offset %.5f'%off)
    for de in (0.1,0.05,0.025): a,b=example(k,de); print('  delta',de,'I %.6f (1-delta)P %.6f ratio %.4f'%(a-off,b,(a-off)/b),flush=True)
