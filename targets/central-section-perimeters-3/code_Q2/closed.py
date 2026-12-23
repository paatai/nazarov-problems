# Curated by Paata Ivanisvili
# closed form for the planar upper bound: Sigma(lam,x)=lam*int_0^pi e^{lam sin}sin + 2 int_0^x sinh(lam t/sqrt(1+t^2))dt
import numpy as np
from scipy.integrate import quad
from scipy.optimize import minimize_scalar, brentq
def Sig(l,x):
    a=l*quad(lambda m:np.exp(l*np.sin(m))*np.sin(m),0,np.pi)[0]
    return a+2*quad(lambda t:np.sinh(l*t/np.hypot(1,t)),0,abs(x))[0]
def u(l,r,x): return l*np.pi-2*r*np.log(Sig(l,x))
def note(l,r,x,mp):
    xh=x/np.hypot(1,x); I=lambda a,b:quad(lambda m:np.exp(l*np.sin(m))*np.sin(m),a,b)[0]
    Kp=l*np.exp(l*xh)*I(-np.arctan(x),mp); Km=l*np.exp(-l*xh)*I(np.arctan(x),np.pi-mp)
    return (l*np.pi-r*np.log(2*(Kp-x))-r*np.log(2*(Km+x)) if Kp>x and Km>0 else np.inf)
_B=[2.,np.pi/2]
for _k in range(2,60): _B.append(_B[_k-2]*_k/(_k+1))
_l=np.linspace(.35,3.2,571)
def _s0(l):
    t=np.ones_like(l); q=0*l
    for k in range(50): q=q+t*_B[k]; t=t*l/(k+1)
    return l*q
def _s1(l,x):
    P=np.hypot(1,x); q=x*x/P/P; A=P-1; r=l*A; t=l*1.; qj=1.
    for j in range(1,22): qj=qj*q; A=(2*j*A-P*qj)/(2*j-1); t=t*l*l/(2*j)/(2*j+1); r=r+t*A
    return 2*r
_S0=_s0(_l)
def sigf_v(r,x):
    'min over the list of lambda with condition (C) of u'
    x=np.abs(np.asarray(x,float)); S=_S0[:,None]+_s1(_l[:,None],x[None,:]); D=S-2*x*np.exp(_l[:,None]*x/np.hypot(1,x))
    v=_l[:,None]*np.pi-2*r*np.log(S); v=np.where(D>=0,v,np.inf); return v.min(0)
if __name__=='__main__':
  for r,x in [(.6,0),(.7,0),(.8,0),(.9,0),(1,0),(1.1,0),(1.19,0),(.7,.5),(.9,1.),(1.1,1.5),(1.2,1.9)]:
    o=minimize_scalar(lambda l:u(l,r,x),bounds=(.2,4),method='bounded',options=dict(xatol=1e-10)); l=o.x
    mm=min(note(l,r,x,mp) for mp in np.linspace(.05,np.pi-.05,801))
    cond=Sig(l,x)-2*x*np.exp(l*x/np.hypot(1,x))
    print("rho %.2f x %.2f  lam %.4f  U %.5f  note's formula minimized over m+: %.5f  condition %.3f"%(r,x,l,o.fun,mm,cond))
