# Curated by Paata Ivanisvili
"""Chart identity for zonal bodies in R^5, k=2.  F(x1,x')=|x1|^{-3} g(|x'|/|x1|), g radial on R^4, s=r^2:
   W(tau)= 2[ int_0^oo r g dr - tau int_0^tau r g(r)/sqrt(tau^2-r^2) dr ]   ( = FT of |t| g^_4(t) )
   int_{S^4} |T_2 f|^{5/2} = 2 pi^2 int_0^oo |W(tau)|^{5/2} dtau  (up to the power of 2pi in |D|),  int_{S^4} f^{5/3} = 2 pi^2 int g^{5/3} r^3 dr.
   Check the ratio R from the chart against the zonal harmonic expansion used in check_52.py."""
import numpy as np
from scipy.integrate import quad
from scipy.special import roots_jacobi
import importlib.util, sys, os
from numpy.polynomial.legendre import leggauss
gx,gw=leggauss(200)
def quad_log(fun,lo,hi,m=200):
    x,w=leggauss(m); u=0.5*(hi-lo)*x+0.5*(hi+lo); return 0.5*(hi-lo)*np.sum(w*fun(np.exp(u))*np.exp(u))
def chart_ratio(rho):
    # rho(t), t=cos(angle to e1).  f=rho^3.  g(r)=F(1,r)= (1+r^2)^{-3/2} f(1/sqrt(1+r^2))
    g=lambda r:(1+r*r)**-1.5*rho(1/np.sqrt(1+r*r))**3
    Rg=lambda T: quad_log(lambda r:r*g(r),-14,14,400)
    G0=Rg(None)
    x,w=leggauss(400)
    def W(tau):
        # r=tau sin(a): int_0^tau r g/sqrt(tau^2-r^2) dr = int_0^{pi/2} tau sin(a) g(tau sin a) da
        a=0.25*np.pi*(x+1); return 2*(G0-tau*0.25*np.pi*np.sum(w*tau*np.sin(a)*g(tau*np.sin(a))))
    num=2*np.pi**2*quad_log(np.vectorize(lambda t:abs(W(t))**2.5),-14,7,1500)
    den=2*np.pi**2*quad_log(lambda r:g(r)**(5/3)*r**3,-14,14,400)
    # T_2 1 = lambda = pi^{1/2} Gamma(1)/Gamma(3/2) = 2;  chart: hat F(1,zeta)=rho^-2 W(1/rho)
    area=8*np.pi**2/3
    return (num/area)**(2/5)/2/((den/area)**(3/5)),W
def harm_ratio(rho,n=5,k=2):
    spec=importlib.util.spec_from_file_location('c',os.path.join(os.path.dirname(os.path.abspath(__file__)),'check_52.py'))
    src=open(spec.origin).read().split('for n,k in ((5,2)')[0]; ns={}; exec(src,ns)
    t,w,P,N=ns['setup'](n,60,400); mk=ns['mult'](n,k,60); f=rho(np.abs(t))**(n-k)
    U=((P*f*w).sum(1)/N*mk)@P
    return ((np.abs(U)**(n/k))@w)**(k/n)/((f**(n/(n-k)))@w)**((n-k)/n)
for name,rho in (('ball',lambda t:np.ones_like(np.asarray(t,float))),('ellipsoid q=2',lambda t:(t**2+(1-t**2)/4)**-.5),
                 ('bump a',lambda t:1+.4*np.exp(-20*(1-t))),('bump b',lambda t:1+.5*np.exp(-8*t**2)),('wavy',lambda t:np.exp(.3*np.cos(6*np.arccos(np.clip(t,0,1)))))):
    c,W=chart_ratio(rho); h=harm_ratio(rho); print('%-14s chart R=%.6f   harmonics R=%.6f   W(0)=%.4f W(1)=%.4f W(5)=%.5f'%(name,c,h,W(1e-6),W(1.),W(5.)))
