# Curated by Paata Ivanisvili
# (a) table of LEMMA_29_30.md, (b) true B against the bound for even one-dimensional laws exp(-|x|^p) and for the interval; floating point, only a plausibility test
import numpy as np
from scipy.special import gamma, gammaincinv, erf
from scipy.optimize import brentq
L=[(2.248888,.01164),(1.4593433,.049138),(1.1307598,.074723),(.6137284,.12409),(0,.2)]
g=lambda d:min(a*d+b for a,b in L); psi=lambda d:d+.5*np.log(1+g(d)/3)
def bound(e):
    d=brentq(lambda x:psi(x)-e,0,5) if psi(0)<=e else 0.; return max(np.exp(d-e),np.sqrt(15)/4)
print('table',[ '%.2f: %.4f (old %.4f)'%(e,bound(e),1-.35*e) for e in (.02,.03,.05,.08,.10,.12,.14,.15,.16,.2)], 'psi(0)=%.5f'%psi(0))
z=np.linspace(1e-6,9,400001); w=np.exp(-z*z/2)/np.sqrt(2*np.pi)*2; u=erf(z/np.sqrt(2))
for p in (1,1.1,1.3,1.6,2,2.5,3,5,10,40,None):
    if p is None: x=u*np.sqrt(3); h=np.log(2*np.sqrt(3))
    else:
        s=np.sqrt(gamma(3/p)/gamma(1/p)); x=gammaincinv(1/p,np.clip(u,0,1-1e-16))**(1/p)/s; h=np.log(2*gamma(1+1/p))+1/p-np.log(s)
    B=np.trapezoid(x*z*w,z); e=.5*np.log(2*np.pi*np.e)-h; print('p=%s e=%.5f B=%.5f bound %.5f %s'%(p,e,B,bound(e),'ok' if B>=bound(e)-1e-6 else 'VIOLATION'))
