"""Section 7.3: X_pm = int F(x) psi(x) (1 pm cos<x,w0>) dx = Y0 pm Y1, where psi >= 0 has the Fourier transform
Psi = self-convolution of the indicator of the disc of radius eps/2.  {X_+>0} and {X_->0} are increasing events of probability 1/2.
The program prints Var Y1/Var Y0, the correlation r of X_+ and X_-, and P(X_+>0, X_->0) = 1/4 + arcsin(r)/(2 pi)."""
import numpy as np
n=400; t=(np.arange(n)+.5)/n; a=2*np.pi*(np.arange(n)+.5)/n; T,A=np.meshgrid(t,a); U,V=T*np.cos(A),T*np.sin(A)
Psi2=(.5*np.arccos(T)-.5*T*np.sqrt(1-T*T))**2*T            # Psi^2 in the rescaled variable u=w/eps, with the Jacobian
g=lambda b:(lambda x,y:(b-2+x*x+y*y)*np.exp(-(x*x+y*y)/2))
def sing(x,y):
    d1,d2=np.hypot(x-4,y),np.hypot(x+4,y); return (np.hypot(x,y)<1)*1.+(d1<1)/d1+(d2<1)/d2
for name,f,w0 in (("(S) with singularities at +-w0",sing,4.),("b=2 (vanishes at 0)",g(2.),2**.5),("b=2.5 (comparable)",g(2.5),1.5**.5)):
    print(name)
    for eps in (.5,.1,.01,.001,.0001):
        v0=(Psi2*f(eps*U,eps*V)).sum(); v1=.5*(Psi2*f(w0+eps*U,eps*V)).sum(); r=(v0-v1)/(v0+v1)
        print("   eps=%-7g Var Y1/Var Y0=%.3e  r=%+.6f  P=%.6f"%(eps,v1/v0,r,.25+np.arcsin(r)/(2*np.pi)))
