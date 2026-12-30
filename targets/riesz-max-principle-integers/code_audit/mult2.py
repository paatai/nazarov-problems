# Curated by Paata Ivanisvili
# Test 1 (second version; the first one failed by a division by zero at t = theta = 0):
# int (q_l - |S| 1_{l=0}) e^{-(a+i xi)t} dt = C_1 k_l(xi), CI Theorem 7(b), by Gauss-Legendre in log-type variables.
import numpy as np
from scipy.special import loggamma, gamma, eval_gegenbauer
from math import pi
x0,w0=np.polynomial.legendre.leggauss(40)
def panels(e):
    e=np.asarray(e,float); a=e[:-1,None]; b=e[1:,None]
    return ((a+b)/2+(b-a)/2*x0).ravel(), ((b-a)/2*w0).ravel()
sph=lambda n: 2*pi**(n/2)/gamma(n/2)
def ql(l,t,d,sp):
    lam=(d-2)/2
    sc=min(max(abs(t),1e-9),1.0)
    e=np.concatenate([[0],sc*2.0**np.arange(-6,60)]); e=np.concatenate([e[e<pi],[pi]])
    th,w=panels(e)
    dist2=(np.expm1(t))**2+4*np.exp(t)*np.sin(th/2)**2
    g=dist2**((1-sp)/2)*eval_gegenbauer(l,lam,np.cos(th))/eval_gegenbauer(l,lam,1.0)*np.sin(th)**(d-2)
    return sph(d-1)*np.sum(g*w)
def test(d,s,k,l,xi):
    sp=s+k;a=1-k/2;sig=s+k/2;S=sph(d) if l==0 else 0.0
    pos=np.concatenate([[0],2.0**np.arange(-34,1),np.arange(2,41,1.0)])
    t,w=panels(pos)
    F=lambda t:np.array([ql(l,v,d,sp)-S for v in t])*np.exp(-(a+1j*xi)*t)
    val=np.sum(w*F(t))+np.sum(w*F(-t))
    if l==0: val-=S*np.exp(-(a+1j*xi)*40)/(a+1j*xi)
    C1=pi**(d/2)*gamma((d+1-sp)/2)/gamma((sp-1)/2)
    kl=np.exp(loggamma((l+sig+1j*xi)/2)-loggamma((l+d-sig-1j*xi)/2)-loggamma((l+d+a+1j*xi)/2))*np.exp(loggamma((l-a-1j*xi)/2+0j) if l>0 else loggamma((2-a-1j*xi)/2)-np.log(-(a+1j*xi)/2+0j))
    return val,C1*kl
for p in [(4,2,1.0,0,0.7),(4,2,1.0,1,0.7),(4,2,1.0,2,1.3),(5,2,1.6,0,0.4),(5,3,1.2,0,1.1),(6,4,1.8,0,0.2),(6,4,1.8,3,2.0)]:
    x,y=test(*p); print(p,np.round(x,7),np.round(y,7),'rel.diff %.1e'%(abs(x-y)/abs(y)),flush=True)
# (10): inf of beta_0/min{xi^2/(a^2+xi^2),xi^-d} over kappa in [1,2)
def beta0(d,s,k,xi):
    sp=s+k;a=1-k/2;sig=s+k/2
    kl=np.exp(loggamma((sig+1j*xi)/2)-loggamma((d-sig-1j*xi)/2)-loggamma((d+a+1j*xi)/2)+loggamma((2-a-1j*xi)/2))*(-2/(a+1j*xi))
    return pi**(d/2-1)*gamma((d+1-sp)/2)/(2*(sp-1)*gamma((sp-1)/2))*xi*kl.imag
xi=np.logspace(-5,2.5,4000)
for (d,s) in [(4,2),(5,2),(5,3),(6,4),(8,4),(11,5),(11,9)]:
    r=[]
    for k in [1,1.3,1.6,1.9,1.99,1.999,1.99999]:
        a=1-k/2; r.append(np.min(beta0(d,s,k,xi)/np.minimum(xi**2/(a*a+xi**2),xi**(-float(d)))))
    print((d,s),'min ratio in (10):',['%.3g'%v for v in r])
