# Curated by Paata Ivanisvili. d=3: P_K-M_K versus (1/2)V_f for h_K=1+f, f=delta*phi (Lemma 18 of A4, k=0), and osc V for random phi in H_l (Lemma 17).
import numpy as np
from scipy.optimize import brentq
from scipy.special import sph_harm_y
Phi=lambda p: p[0]*p[1]*p[2]+0.3*p[2]**3+0.2*p[0]**2*p[1]-0.1*p[0]**3   # odd cubic
gPhi=lambda p: np.array([p[1]*p[2]+0.4*p[0]*p[1]-0.3*p[0]**2, p[0]*p[2]+0.2*p[0]**2, p[0]*p[1]+0.9*p[2]**2])
n=512; th=2*np.pi*np.arange(n)/n; k=np.fft.fftfreq(n,1/n)
def area(q): dq=np.fft.ifft(1j*k*np.fft.fft(q)).real; return 0.5*np.mean(q*q-dq*dq)*2*np.pi
def frame(u):
    a=np.array([1.,0,0]) if abs(u[0])<.9 else np.array([0,1.,0]); e1=np.cross(u,a); e1/=np.linalg.norm(e1); return e1,np.cross(u,e1)
def PM(u,dl):
    e1,e2=frame(u); X=np.outer(np.cos(th),e1)+np.outer(np.sin(th),e2)
    h=lambda lam:(lambda p,r: r+dl*Phi(p.T)/r**2)((X+lam[:,None]*u),np.sqrt(1+lam**2))
    def dh(lam):  # d/dlam of h(x+lam u), exact
        p=X+lam[:,None]*u; r=np.sqrt(1+lam**2); return lam/r+dl*((gPhi(p.T).T @ u)/r**2-2*Phi(p.T)*lam/r**4)
    def A(s):
        lam=np.full(n,s)
        for _ in range(60):
            g=dh(lam)-s; e=1e-6; H=(dh(lam+e)-dh(lam-e))/(2*e); lam=lam-g/H
            if np.abs(g).max()<1e-14: break
        return area(h(lam)-lam*s)
    dA=lambda s:(A(s+1e-4)-A(s-1e-4))/2e-4
    s=brentq(dA,-.2,.2,xtol=1e-13); return area(h(np.zeros(n))),A(s)
def V(u):
    e1,e2=frame(u); X=np.outer(np.cos(th),e1)+np.outer(np.sin(th),e2); F=gPhi(X.T).T @ u
    return 2*np.pi*(np.mean(F**2)-np.mean(F)**2)
rng=np.random.default_rng(0)
for t in range(3):
    u=rng.normal(size=3); u/=np.linalg.norm(u); r=[]
    for dl in (2e-2,1e-2,5e-3):
        P,M=PM(u,dl); r.append((P-M)/dl**2-0.5*V(u))
    print("V/2=%.6f  (P-M)/d^2-V/2 at d=.02,.01,.005: %.2e %.2e %.2e"%(0.5*V(u),*r))
def rand_phi(l,rng):
    a=rng.normal(size=2*l+1)
    def ev(p):
        t=np.arccos(np.clip(p[...,2],-1,1)); f=np.arctan2(p[...,1],p[...,0]); s=0
        for m in range(l+1):
            Y=sph_harm_y(l,m,t,f)
            s=s+(a[0]*Y.real if m==0 else np.sqrt(2)*(a[2*m-1]*Y.real+a[2*m]*Y.imag))
        return s*np.sqrt(4*np.pi/(2*l+1))
    return ev
for l in (11,31,101):
    best=9; vl=2*np.pi*(l*(l+1)/2-0)  # leading part of v_l
    for trial in range(6 if l<100 else 2):
        ev=rand_phi(l,rng); U=rng.normal(size=(60,3)); U/=np.linalg.norm(U,axis=1)[:,None]; m=2*l+9; b=2*np.pi*np.arange(m)/m; vv=[]
        for u in U:
            e1,e2=frame(u); X=np.outer(np.cos(b),e1)+np.outer(np.sin(b),e2); e=1e-4
            F=(ev(np.cos(e)*X+np.sin(e)*u)-ev(np.cos(e)*X-np.sin(e)*u))/(2*e); vv.append(2*np.pi*(np.mean(F**2)-np.mean(F)**2))
        vv=np.array(vv); best=min(best,(vv.max()-vv.min())/vv.mean()); mean=vv.mean()
    print("l=%d mean V/(pi l(l+1)) %.3f  min over samples osc/mean %.3f  l^-1/2 %.3f"%(l,mean/(np.pi*l*(l+1)),best,l**-.5))
