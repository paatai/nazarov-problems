# Curated by Paata Ivanisvili
# paper audit 1, N121: the digits printed in Section 7.1 (own formulas, 34 digits), and the best hull of a diameter and a cap for g, o and the mean width
from mpmath import mp, mpf, findroot, sqrt, acosh, asin, acos, pi, sin, cos, atanh, quad, nstr
mp.dps=34
def eta(k): return findroot(lambda e:1-sqrt(1-e*e)-e*(k-e)*(acosh(1/(e*(k-e))*k)-acosh(1/e)),(k*mpf('.6'),k*mpf('.75')))
def mL(k):
    e=eta(k); c=e*(k-e); r=sqrt(1-e*e); q=sqrt(k*k-c*c)
    C0=(k*q-(k-e)**2*r+c*c*(acosh(k/c)-acosh(1/e)))/2+k*(asin(k)-asin(e))+sqrt(1-k*k)-r
    return 2*sqrt(1-k*k)-2*k*acos(k)-2*k-2*C0,2+2*(q-(k-e)*r+pi/2-asin(e)),C0,e
kR=findroot(lambda k:mL(k)[0],(mpf('.3889'),mpf('.3891'))); kw=findroot(lambda k:mL(k)[0]+k*mL(k)[1]/2,(mpf('.777'),mpf('.778')))
f=findroot(lambda p:p+2*sin(p)+cos(p)*atanh(sin(p))-pi,mpf('.908')); J=(2-cos(f))*(pi-f)-3*sin(f)
print("k_R ",nstr(kR,26)); print("k_w ",nstr(kw,26)); print("C_w ",nstr(pi*kw/2/mL(kw)[1],22)); print("phi_w",nstr(f,26)); print("C_w'",nstr(J/4/pi,26))
k=kw; e=mL(k)[3]; c=e*(k-e); C0=quad(lambda y:(k-y)**2/sqrt((k-y)**2-c*c),[0,e/2,e])+quad(lambda y:(k-y)/sqrt(1-y*y),[e,k]); print("C(0) by quadrature minus closed form",nstr(C0-mL(k)[2],3), "eta>k/2:",e>k/2)
# hulls of the diameter and a cap {y>=h} for g,o relative to the mean width
import numpy as np
h=np.linspace(.3,.999,200001); r=np.sqrt(1-h*h); seg=np.arccos(h)-h*r; A=h*(1+r)+seg; M=h*h*(1+2*r)/3+2*r**3/3; L=2+2*np.hypot(1-r,h)+2*np.arccos(h); print("g,o mean width, best hull of diameter and cap: %.6f"%((M/A*np.pi/L).max()))
