# Curated by Paata Ivanisvili
# optional shorter proof of (5.3): delta = lambda R-(1-lambda)S, N(s)=lambda L(s)-(1-lambda) int_0^c psi e^(-st)
import numpy as np
from functions import Pro,gl
for c,be in ((.7,.9),(.2,.3),(.5,1.2)):
    P=Pro(c,be); om=2*np.pi*be; M=np.sum(P.wp*P.tp**2*P.pp)/np.sum(P.wp*P.pp); p0=P.psi(np.array([0.]))[0]
    N=lambda s:(P.lam*P.bt(-1j*np.atleast_1d(s)/(2*np.pi))-(1-P.lam)*P.b(-1j*np.atleast_1d(s)/(2*np.pi))).real
    s=np.array([.3,1.,2.5,6.,15.]); h=1e-3; q=lambda x:(om**2+x*x)*(N(x+h/2)-N(x-h/2))/h; lhs=(q(s+h/2)-q(s-h/2))/h; rhs=(c*c*s*s+om**2*M)*N(s)+(1-P.lam)*c*c*p0*s
    y=np.linspace(.02,.98,25)*be; bt,b=P.bt(y),P.b(y); de=P.lam*(-bt.imag)-(1-P.lam)*(-b.imag); X=b.real
    g=np.linspace(1e-3,40,400); d0=(P.lam*(-P.bt(np.array([1e-4])).imag)-(1-P.lam)*(-P.b(np.array([1e-4])).imag))[0]/1e-4
    print('c=%.1f beta=%.1f: ODE for N rel. error %.1e; max N on (0,40] = %.2e; N\'(0)=%.6f, -delta\'(0)/2pi=%.6f; delta/X increasing: %s, min delta %.2e'%(c,be,np.abs((lhs-rhs)/rhs).max(),N(g).max(),(N(1e-4)/1e-4)[0],-d0/(2*np.pi),bool(np.all(np.diff(de/X)>0)),de.min()))
