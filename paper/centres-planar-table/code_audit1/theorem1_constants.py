# Curated by Paata Ivanisvili
# paper audit 1, N121: constants of Theorem 1 from the definitions (own code), and the hulls in the remark
from mpmath import *
mp.dps=30
U=lambda k:2*sqrt(1-k*k)-2*k*acos(k)
def eta(k): return findroot(lambda e:1-sqrt(1-e*e)-e*(k-e)*(acosh(k/(e*(k-e)))-acosh(1/e)),(k*0.52,k*0.98),solver='anderson',tol=1e-25)
def C0(k):
    e=eta(k); c=e*(k-e); F=lambda s:(s*sqrt(s*s-c*c)+c*c*acosh(s/c))/2  # int s^2/sqrt(s^2-c^2)
    G=lambda y:k*asin(y)+sqrt(1-y*y); return F(k)-F(k-e)+G(k)-G(e)
def L(k):
    e=eta(k); c=e*(k-e); S=lambda s:sqrt(s*s-c*c); return 2+2*(S(k)-S(k-e))+2*(pi/2-asin(e))
m=lambda k:U(k)-2*k-2*C0(k)
kR=findroot(m,(mpf('.3889'),mpf('.3892')),solver='anderson'); kw=findroot(lambda k:m(k)+k*L(k)/2,(mpf('.77'),mpf('.779')),solver='anderson')
print("kR",nstr(kR,12),"kw",nstr(kw,12),"Cw",nstr(pi*kw/(2*L(kw)),12)); print("U(.3368)",nstr(U(mpf('.3368')),7),"U(.3889)",nstr(U(mpf('.3889')),7),"U(.39)",nstr(U(mpf('.39')),7),"acos(.3368)",nstr(acos(mpf('.3368')),7))
import numpy as np
tt=np.linspace(1e-4,1.55,200001); l=2*np.sin((np.pi/2-tt)/2); per=2+2*l+2*tt; I=l*np.cos(tt)+2*np.sin(tt)
print("hulls: R %.7f  mean width %.7f"%((I/per).max(),(np.pi*I/per**2).max()))
# minimality of k^2 pi/(4|m|) at kw
print([nstr(pi*k*k/(4*abs(m(k)))-pi*kw/(2*L(kw)),3) for k in (kw-mpf('.01'),kw,mpf('.78'))])
