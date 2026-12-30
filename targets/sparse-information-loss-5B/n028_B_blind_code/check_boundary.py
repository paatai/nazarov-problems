# Curated by Paata Ivanisvili
# Independent floating point checks of the identities used in Section 16 (not part of the rigorous proof).
import numpy as np
from flint import arb, acb
import verify_potential as vp
b=-0.3; cp=np.pi*(1+(1+b)/np.sqrt(2))
def F(Y):
    K2=1-Y; Pn=np.sqrt(2-3*Y+1.25*Y*Y+0j); A=np.sqrt(2*K2+1+2*Pn)/Pn
    rho=np.where(Y.real>0,(1+Y)/(K2+Y*Y/2+Y*Pn),(K2+Y*Y/2-Y*Pn)/K2**3)
    return (A+b*K2*np.sqrt(rho)/Pn)/(1+(1+b)/np.sqrt(2))
def Av(Y):
    cf=lambda k,l,i: float(vp.coef(k,l,i))
    out=[[sum(cf(k,l,i)*Y**k for k in range(0,140)) for i in range((vp.J if l==0 else vp.J5)+2)] for l in (0,1)]
    return out
n=1200; u=(np.arange(n)+0.5)*np.pi/n; eta=0.2
def H(v,w,t,which='H'):
    R=np.hypot(v,w); om=np.arctan2(w,v); uc=u-1j*eta*np.sin(u); du=(1-1j*eta*np.cos(u))*np.pi/n
    Y=-np.sin(2*(om+uc)); S=R*np.cos(uc)
    key=(round(om,12),)
    if key not in cache: cache[key]=Av(Y)
    A=cache[key]; tot=0
    for l,lam in ((0,1.0),(1,5.0)):
        for i in range((vp.J if l==0 else vp.J5)+1):
            if which=='H': tot=tot+A[l][i]*(t**i)/(lam*t-1j*S)**(i+1)
            else: tot=tot+(lam*A[l][i]-A[l][i+1])*(i+1)*t**i/(lam*t-1j*S)**(i+2)
    return 2*np.real((tot*du).sum())/(4*np.pi**2)*cp
cache={}
Q=lambda v,w:2*v*v-2*v*w+w*w
def H0(v,w):
    d=v-w; return 0.5*(Q(v,w)**-0.5+Q(w,v)**-0.5)+b/2*(v/np.sqrt(v*v+d*d)-w/np.sqrt(w*w+d*d))/d
rng=np.random.default_rng(3)
print("H(v,w,0) against h_A+(b/2)h_B:")
for _ in range(4):
    v,w=rng.normal(size=2); print(round(v,3),round(w,3),H(v,w,0.0),H0(v,w))
print("P against -dH/dt:")
for _ in range(3):
    v,w=rng.normal(size=2); t=rng.uniform(0.2,1.5); h=1e-4; print(H(v,w,t,'P'),-(H(v,w,t+h)-H(v,w,t-h))/(2*h))
print("kernel d/dx H0 against sym[(-1.3 v+0.3 w)Q^{-3/2}]:")
v,w=0.7,-0.4; h=1e-5; k=lambda v,w:(-v+b*(v-w))*Q(v,w)**-1.5
print((H0(v+h,w+h)-H0(v-h,w-h))/(2*h),0.5*(k(v,w)+k(w,v)))
# E form on random atomic f: x=0, t=1
def E(v,w,t):
    h=2e-3
    return (H(v+h,w+h,t)-2*H(v,w,t)+H(v-h,w-h,t))/h**2+(H(v,w,t+h)-2*H(v,w,t)+H(v,w,t-h))/h**2
y=np.array([-2.0,-0.7,0.3,1.1,2.6]); M=np.array([[E(p,q,1.0) for q in y] for p in y]); M=(M+M.T)/2
print("eigenvalues of (E(v_i,v_j,1)):",np.linalg.eigvalsh(M))
print("one diagonal entry against the series:",M[0,0])
