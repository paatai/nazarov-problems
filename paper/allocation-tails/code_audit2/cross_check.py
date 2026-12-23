# Section 4.7, Steps 4-7: the cross for the main terms (chi=delta_h, r_1=r_2=e_0=0). Evidence only.
import numpy as np
from scipy.special import erfc
from scipy.optimize import brentq
Phi5=lambda z:0.5*erfc(-np.asarray(z,complex)/np.sqrt(10)); phi5=lambda z:np.exp(-np.asarray(z,complex)**2/10)/np.sqrt(10*np.pi)
def setup(kap,h,G1=1.0,G2=1.0):
    n=int(np.ceil(4*np.log(1/kap))); beta=1/(8*n); k1=kap/G1; k2=kap**1.5/G2
    m=lambda v:Phi5(v-2)+Phi5(-v-2)-2*Phi5(-2); mp=lambda v:phi5(v-2)-phi5(v+2)
    def grad(z):
        z=np.asarray(z,complex); zeta=n*(h+z*z)
        a=zeta.real
        Th=np.where(a>=0,1/(1+np.exp(np.where(a>=0,-zeta,0))),np.exp(np.where(a<0,zeta,0))/(1+np.exp(np.where(a<0,zeta,0))))
        omTh=np.where(a>=0,np.exp(np.where(a>=0,-zeta,0))/(1+np.exp(np.where(a>=0,-zeta,0))),1/(1+np.exp(np.where(a<0,zeta,0))))
        lq1=np.where(a>=0,-np.log1p(np.exp(np.where(a>=0,-zeta,0)))/n,(zeta-np.log1p(np.exp(np.where(a<0,zeta,0))))/n)
        lq2=lq1-zeta/n
        q1,q2=np.exp(lq1),np.exp(lq2)
        g1=-k1*(Phi5(z)-0.5); g2=-k2*m(-1j*z)
        E=q1*g1+q2*g2
        dE=2*z*q1*omTh*g1-k1*q1*phi5(z)-2*z*q2*Th*g2+1j*k2*q2*mp(-1j*z)
        W=dE/(1+E)
        Ux=-2*z.real*omTh.real-2*z.imag*Th.imag+W.real; Uy=-2*z.imag*Th.real-2*z.real*Th.imag-W.imag
        return Ux,Uy,abs(E),(1+abs(z))*abs(W)
    return n,beta,grad
R=12.0
for kap in (1e-3,1e-4,1e-5,1e-6):
  for h in (1.0,2.0,3.0):
    n,beta,grad=setup(kap,h)
    # hyperbolic boundary
    t=np.exp(np.linspace(np.log(beta/R),np.log(R),20001)); worst=-9
    for sx in (1,-1):
        for sy in (1,-1):
            z=sx*t+1j*sy*beta/t; Ux,Uy,_,_=grad(z); worst=max(worst,np.max((abs(z.imag)*sx*Ux+abs(z.real)*sy*Uy)))
    # critical points: on Uy=0 near the real axis Ux<0 ; on Ux=0 near the imaginary axis sgn(y)Uy<0
    bad=0; mr=9; mi=9
    for x in np.linspace(-R,R,1201):
        yb=min(beta/max(abs(x),1e-9),0.9)
        f=lambda y:float(grad(x+1j*y)[1])
        if f(-yb)*f(yb)<0:
            y=brentq(f,-yb,yb,xtol=1e-15); u=float(grad(x+1j*y)[0]); mr=min(mr,-u/(kap*np.exp(-x*x/10)/np.sqrt(10*np.pi))); bad+=u>=0
        else: bad+=1
    for y in np.concatenate([-np.linspace(np.sqrt(h)+1e-9,R,900),np.linspace(np.sqrt(h)+1e-9,R,900)]):
        xb=beta/abs(y); f=lambda x:float(grad(x+1j*y)[0])
        if f(-xb)*f(xb)<0:
            x=brentq(f,-xb,xb,xtol=1e-15); u=float(grad(x+1j*y)[1])*np.sign(y); mi=min(mi,-u/(kap**1.5*np.exp(-(abs(y)-2)**2/10)/np.sqrt(10*np.pi))); bad+=u>=0
        else: bad+=1
    # sup of (1+|z|)|W| on the cross
    xs=np.linspace(-R,R,801); ss=np.linspace(-1,1,41); Z=np.concatenate([(xs[:,None]+1j*ss[None,:]*np.minimum(R,beta/np.maximum(abs(xs[:,None]),1e-9))).ravel(),(1j*xs[:,None]+ss[None,:]*np.minimum(R,beta/np.maximum(abs(xs[:,None]),1e-9))).ravel()])
    _,_,E,WW=grad(Z)
    print(f"kappa={kap:g} n={n} h={h}: max outward flux*{'':s}={worst:.3e} (-2beta={-2*beta:.3e}) bad={bad} min(-Ux)/(kappa phi5(x))={mr:.3f} min(-sgn(y)Uy)/(kappa' phi5(|y|-2))={mi:.3f} sup(1+|z|)|W|/kappa={np.max(WW)/kap:.2f} sup|E|/kappa={np.max(E)/kap:.2f}")
