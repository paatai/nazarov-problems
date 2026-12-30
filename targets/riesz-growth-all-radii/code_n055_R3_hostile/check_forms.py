# Curated by Paata Ivanisvili
# own tests for the audit of R3. (1) formula (2.2) of [R2] for the radial mode: Fourier transform of the angular mean of k(w,t) against
#   2 c0 b_0(xi)/((s-1)|S^{d-1}|). (2) Lemma 5.2(a): phases for the exponents k-|kappa|, k in R^(k+1), |kappa| up to 1.999.
import numpy as np
from scipy.special import gamma,loggamma
from scipy.integrate import quad
from check_phases import th,eta
def kbar(w,s,d):
    lam=(s-1)/2; c,s_=np.cosh((lam-1)*w),np.cosh(lam*w); W=quad(lambda p:np.sin(p)**(d-2),0,np.pi)[0]
    f=lambda p:2*(2*np.cosh(w)-2*np.cos(p))**(-lam-1)*(c-np.cos(p)*s_)*np.sin(p)**(d-2)
    return (quad(f,0,.05,epsabs=1e-12,limit=200)[0]+quad(f,.05,.5,limit=200)[0]+quad(f,.5,np.pi,limit=200)[0])/W
def b0(xi,s,d):
    z=s-1+1j*xi; G=np.exp(loggamma(z/2)+loggamma((s-1-z)/2)-loggamma((d-z)/2)-loggamma((d+1-s+z)/2)); return (-1j*xi*G).real
print('(1) quotient of the two sides (must be 1)')
for s,d in ((5,7),(5,12),(6,9),(7,12),(8,13),(4.5,9)):
    u=np.concatenate([[0],np.logspace(-4,np.log10(30),260)]); kb=np.array([kbar(max(x,1e-6),s,d) for x in u]); c0=np.pi**(d/2)*gamma((d+1-s)/2)/gamma((s-1)/2); Sd=2*np.pi**(d/2)/gamma(d/2); out=[]
    from scipy.interpolate import PchipInterpolator
    P=PchipInterpolator(u,kb)
    for xi in (.5,2.,5.):
        val=2*sum(quad(lambda x:P(x)*np.cos(xi*x),a,b,limit=400)[0] for a,b in ((0,.01),(.01,.1),(.1,1),(1,5),(5,30))); out.append(val/(2*c0*b0(xi,s,d)/((s-1)*Sd)))
    print('   s=%.1f d=%d, xi=0.5, 2, 5:'%(s,d),np.round(out,4))
print('(2) smallest (l+1)th_l/min(eta/(l+1),(l+1)/eta) and (pi-th_l)/min(1,eta) for |kappa| in [0.01,1.999], l<=40')
for k in range(4,13):
    r=[]
    for kap in np.linspace(.01,1.999,30):
        for l in range(41):
            t=th(l,k,kap,k+1); r.append(((t*(l+1)/np.minimum(eta/(l+1),(l+1)/eta)).min(),((np.pi-t)/np.minimum(1,eta)).min()))
    r=np.array(r); print('   k=%d: %.3f, %.3f'%(k,r[:,0].min(),r[:,1].min()))
