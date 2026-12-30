# Curated by Paata Ivanisvili
# Paper audit, N130 square root paper: numerical attacks on Lemmas 2.1, 2.2, 2.3 and 3.3 with rational functions of H^2.
import numpy as np
rng=np.random.default_rng(11)
t=np.concatenate([-np.geomspace(1e4,1e-6,60000),np.geomspace(1e-6,1e4,60000)]); w=np.gradient(t)
yy=np.geomspace(1e-6,1e4,4000); wy=np.gradient(yy)
def rat():
    n=rng.integers(1,5); p=rng.uniform(-6,3,n)-1j*np.exp(rng.uniform(-4,1.5,n)); c=rng.normal(size=n)+1j*rng.normal(size=n)
    return lambda z: sum(ci/(z-pi) for ci,pi in zip(c,p))
def sparse():                                   # E in R_-, |E cap (-s,0)| <= s/16
    iv=[]; pos=np.exp(rng.uniform(-5,0)); tot=0
    for _ in range(rng.integers(1,9)):
        L=pos*rng.uniform(0,1); r=pos; L=min(L,(r-16*tot)/15.0) if r>16*tot else 0      # (r+L)/16>=tot+L
        if L>0: iv.append((-(r+L),-r)); tot+=L; pos=(r+L)*(1+rng.exponential(1.5))
        else: pos*=2
    return iv
ind=lambda E: np.any([(t>a)&(t<b) for a,b in E],axis=0) if E else np.zeros_like(t,bool)
nrm=lambda f: np.sqrt(np.sum(np.abs(f)**2*w))
m1=m2=m3=0; bad=0
for tr in range(400):
    A=rat(); At=A(t); E=sparse(); e=ind(E)
    s=np.array([0]+[-x for x,_ in E]); 
    for x,_ in E: assert sum(max(0,b-max(a,x)) for a,b in E)<=-x/16*(1+1e-9)
    B=nrm(At); I=np.sqrt(np.sum(np.abs(A(1j*yy))**2*wy))
    ka=nrm(At*((t<0)&~e)); kb=nrm(At*~e); m1=max(m1,I/(2*ka**(7/16)*B**(9/16))); m2=max(m2,I/(2*kb**(31/32)*B**(1/32)))
    x,y=rng.uniform(-5,5),np.exp(rng.uniform(-3,2)); P=y/np.pi/((x-t)**2+y*y); S=ind([tuple(sorted(rng.uniform(-8,8,2))) for _ in range(3)])
    om=np.sum(P*S*w); p=np.sum(P*S*np.abs(At)*w); r=np.sum(P*~S*np.abs(At)*w)
    for th in (om,om/2,om/7): m3=max(m3,abs(A(x+1j*y))/(2*p**th*(p+r)**(1-th)))
print('Lemma 2.2: largest left/right: (a) %.3f, (b) %.3f; Lemma 2.1: %.3f  (400 cases, must be <= 1)'%(m1,m2,m3))
err=0
for tr in range(60):                             # Lemma 2.3 (a), k = e^{-2 pi i s z}, and (b), k = e^{2 pi eta z}
    A,G=rat(),rat(); s0=rng.uniform(0,.4); y0=rng.uniform(.2,2); k=lambda z: np.exp(-2j*np.pi*s0*z); F=lambda z:k(z)*A(z)*G(z)
    tm=t[t<0]; wm=np.gradient(tm); tt=np.linspace(0,1,20001); q=y0*tt**2; wq=np.gradient(q)
    lhs=np.sum(F(tm)*wm); rhs=np.sum(F(tm+1j*y0)*wm)-1j*np.sum(F(1j*q)*wq); err=max(err,abs(lhs-rhs)/(nrm(A(t))*nrm(G(t))))
    et=rng.uniform(0,1); F2=lambda z: np.exp(2*np.pi*et*z)*A(z)*G(z); err=max(err,abs(np.sum(F2(tm)*wm)+1j*np.sum(F2(1j*yy)*wy))/(nrm(A(t))*nrm(G(t))))
print('Lemma 2.3 (a), (b): largest error of the identity %.1e'%err)
