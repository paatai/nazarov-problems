# Curated by Paata Ivanisvili
# Sanity check (not a proof) of the known inequality  int_K h_{Pi (IK)^o} <= 1  in R^3, by the formula
#   int_K h_{Pi L} = (1/8) int_{S^2} rho^4(x) int_{S^2 cap x^perp} (phi^2 - phi'^2) ds dx ,  h_L = phi = 1/|K cap u^perp| .
import numpy as np
def quad(nt,nf):
    z,w=np.polynomial.legendre.leggauss(nt); f=2*np.pi*np.arange(nf)/nf; Z,F=np.meshgrid(z,f,indexing='ij'); s=np.sqrt(1-Z**2)
    return np.stack([s*np.cos(F),s*np.sin(F),Z],-1).reshape(-1,3),np.repeat(w,nf)*2*np.pi/nf
def frame(x):
    e=np.where(np.abs(x[...,:1])<.6,np.array([1.,0,0]),np.array([0,1.,0])); a=np.cross(x,e); a/=np.linalg.norm(a,axis=-1)[...,None]; return a,np.cross(x,a)
def area(rho,u,n=256):
    a,b=frame(u); t=np.pi*np.arange(n)/n; p=a[...,None,:]*np.cos(t)[:,None]+b[...,None,:]*np.sin(t)[:,None]
    return (rho(p)**2).sum(-1)*np.pi/n
def value(rho,nt=24,nf=48,ns=128):
    X,W=quad(nt,nf); a,b=frame(X); s=2*np.pi*np.arange(ns)/ns; tot=0
    u=a[:,None,:]*np.cos(s)[None,:,None]+b[:,None,:]*np.sin(s)[None,:,None]
    phi=1/np.stack([area(rho,u[i]) for i in range(len(X))]); k=np.fft.fftfreq(ns,1/ns); k[ns//2]=0
    dphi=np.real(np.fft.ifft(1j*k*np.fft.fft(phi,axis=1),axis=1))
    return (W*rho(X)**4*((phi**2-dphi**2).sum(1)*2*np.pi/ns)).sum()/8
lp=lambda p,s=(1,1,1):(lambda x:(sum(np.abs(x[...,i]/s[i])**p for i in range(3)))**(-1/p))
print('ball',value(lp(2)),' ellipsoid',value(lp(2,(1,1.3,.8))))
for p in (1.5,2.5,3,4,6): print('l_p, p =',p,value(lp(p)))
print('(|x|^4+...) mixed',value(lambda x:((x**2)@np.array([1,.8,1.2])+.6*(x[...,0]**4+x[...,1]**4+x[...,2]**4)**.5)**-.5))
