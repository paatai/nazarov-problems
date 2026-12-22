# check that the Gegenbauer-Mellin multiplier of B_x equals 2 tau C Im k_l(tau)
import numpy as np
from scipy.special import loggamma, gamma, eval_gegenbauer
from scipy.integrate import quad, dblquad
import math
def k(l,tau,s,d):
    z=(loggamma((l+s+1j*tau)/2)+loggamma((l-1-1j*tau)/2)-loggamma((l+d-s-1j*tau)/2)-loggamma((l+d+1+1j*tau)/2))
    return np.exp(z)
def Bx(p,q,c,s):
    r2=p*p+q*q-2*p*q*c; r=math.sqrt(r2)
    return p**(-s-1)*(r**(1-s)-q**(1-s))+q**(-s-1)*(r**(1-s)-p**(1-s))+0.5*(s-1)*((p*p+r2-q*q)/(p**(s+1)*r**(s+1))+(q*q+r2-p*p)/(q**(s+1)*r**(s+1)))
def Pl(l,c,d):
    if d==2: return math.cos(l*math.acos(max(-1,min(1,c))))
    lam=(d-2)/2
    return eval_gegenbauer(l,lam,c)/eval_gegenbauer(l,lam,1.0)
def beta_l(l,t,s,d):
    p,q=math.exp(t/2),math.exp(-t/2)
    # integrate over angle phi in (0,pi)
    f=lambda ph: Bx(p,q,math.cos(ph),s)*Pl(l,math.cos(ph),d)*math.sin(ph)**(d-2)
    Sd2=2*math.pi**((d-1)/2)/gamma((d-1)/2)
    a=min(abs(t),1.0)
    v=quad(f,0,a,limit=200)[0]+quad(f,a,math.pi,limit=200)[0]
    return Sd2*v
def mult(l,tau,s,d):
    g=lambda t: beta_l(l,t,s,d)*math.cos(tau*t)
    v=0
    for (a,b) in [(1e-6,0.05),(0.05,0.5),(0.5,2),(2,6),(6,14)]:
        v+=quad(g,a,b,limit=100,epsabs=1e-7,epsrel=1e-6)[0]
    return 2*v
if __name__=="__main__":
    for (d,s) in [(3,1.5),(4,2.0),(4,2.5),(5,1.7)]:
        C=math.pi**(d/2)*gamma((d-s+1)/2)/gamma((s-1)/2)
        for l in (0,1,2,3):
            for tau in (0.5,2.0):
                m=mult(l,tau,s,d); ex=2*tau*C*k(l,tau,s,d).imag
                print(d,s,l,tau,round(m,6),round(ex,6),round(m/ex,6),flush=True)
