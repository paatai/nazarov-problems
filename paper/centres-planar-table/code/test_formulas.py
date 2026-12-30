# Curated by Paata Ivanisvili
# Finite difference tests of (J1), (J2) in the lemma on two lower edges, and of R1 = A1 cos eps + A2 sin eps.
import numpy as np
from scipy.integrate import quad
from scipy.optimize import fsolve
rng=np.random.default_rng(1)
def J(n0,l1,l2,p1,p2):   # 1/2 int (n(psi)-psi)^2 cos psi
    f=lambda a,b,n:quad(lambda x:(n-x)**2*np.cos(x),a,b,epsabs=1e-14,epsrel=1e-14)[0]
    return .5*(f(-np.pi/2,p1,n0)+f(p1,p2,n0+l1)+f(p2,np.pi/2,n0+l1+l2))
mx=0
for _ in range(20):
    p1,p2=np.sort(rng.uniform(-1.4,1.4,2)); 
    if p2-p1<.15: continue
    l1,l2=rng.uniform(.5,3,2); n0=rng.uniform(-3,0); u=lambda p:np.array([np.sin(p),np.cos(p)]); V=l1*u(p1)+l2*u(p2)
    def conf(w):
        s=fsolve(lambda z:(l1+w)*u(z[0])+(l2-w)*u(z[1])-V,[p1,p2],xtol=1e-14); return J(n0,l1+w,l2-w,*s)
    h=2e-3; j0,jp,jm,jpp,jmm=conf(0),conf(h),conf(-h),conf(2*h),conf(-2*h)
    d1=(8*(jp-jm)-(jpp-jmm))/(12*h); d2=(-jpp+16*jp-30*j0+16*jm-jmm)/(12*h*h)
    d=p2-p1; b=(p1+p2)/2; sg=d-np.sin(d); T=np.tan(d/2); l=l1+l2
    J1=.5*(l1-l2)*np.cos(b)*np.sin(d/2)+.5*l*np.sin(b)*np.sin(d/2)**2/np.cos(d/2)-sg*np.sin(b)/np.cos(d/2)
    J2=(l*(l-2*sg)*np.cos(b)+(l1-l2)*T*(l-2*sg-4*np.sin(d))*np.sin(b))*T/(4*l1*l2*np.cos(d/2))
    mx=max(mx,abs(J1-d1),abs(J2-d2)/(1+abs(J2)))
print('J1,J2 max error',mx)
mx=0
for _ in range(200):
    ch=rng.uniform(.2,3.0); T=(ch-np.sin(ch))/(1-np.cos(ch)); ep=rng.uniform(0,min(np.arctan(T),ch)); 
    if ep<=0: continue
    q=np.pi/2-(ch-ep); 
    if np.cos(q)<=1e-3: continue
    lam=np.sin(ch-ep)*(T*np.cos(ep)-np.sin(ep)); B=-lam
    R=quad(lambda t:t*np.sin(q+t)+np.cos(q+t)-np.cos(q)+B*(1-np.cos(t))/np.cos(q),0,ch)[0]
    A1=2*(1-np.cos(ch))-ch*np.sin(ch)-T*(ch-np.sin(ch)); A2=ch*(2+np.cos(ch))-3*np.sin(ch)
    e=ch*np.sin(q+ch)+np.cos(q+ch)-np.cos(q)+B*(1-np.cos(ch))/np.cos(q); mx=max(mx,abs(R-A1*np.cos(ep)-A2*np.sin(ep)),abs(e))
print('R1 max error',mx); ch=1.6; T=(ch-np.sin(ch))/(1-np.cos(ch)); print(2*(1-np.cos(ch))-ch*np.sin(ch)-T*(ch-np.sin(ch)),ch*(2+np.cos(ch))-3*np.sin(ch),T)
