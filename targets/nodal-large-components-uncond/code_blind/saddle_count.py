# Curated by Paata Ivanisvili
# mean number of zero critical points (x,theta) of cos(theta) f+sin(theta) g on the sphere, theta in [0,pi): claimed (n-1)(n+2)
import numpy as np
from math import lgamma,pi,sqrt,exp
rng=np.random.default_rng(5)
def harmonics(n):
    # real orthogonal basis as homogeneous polynomials: use random plane-wave type representation: f(x)=sum_j a_j P_n(<x,p_j>) with 2n+1 random poles, whitened
    m=2*n+1; p=rng.normal(size=(m,3)); p/=np.linalg.norm(p,axis=1)[:,None]
    G=np.polynomial.legendre.Legendre.basis(n)(np.clip(p @ p.T,-1,1)); w,V=np.linalg.eigh(G); return p,V/np.sqrt(w)
def run(n,starts):
    p,T=harmonics(n); P=np.polynomial.legendre.Legendre.basis(n); P1=P.deriv(); P2=P1.deriv()
    A=T @ rng.normal(size=2*n+1); B=T @ rng.normal(size=2*n+1)
    x=rng.normal(size=(starts,3)); x/=np.linalg.norm(x,axis=1)[:,None]; th=rng.uniform(0,pi,starts)
    alive=np.ones(starts,bool)
    for it in range(60):
        t=x @ p.T; c=np.cos(th)[:,None]*A+np.sin(th)[:,None]*B; d=-np.sin(th)[:,None]*A+np.cos(th)[:,None]*B
        e=np.where(np.abs(x[:,:1])<.9,np.array([[1.,0,0]]),np.array([[0,1.,0]])); u=np.cross(x,e); u/=np.linalg.norm(u,axis=1)[:,None]; v=np.cross(x,u)
        pu=u @ p.T; pv=v @ p.T; p0=P(t); p1=P1(t); p2=P2(t)
        F=np.stack([(c*p0).sum(1),(c*p1*pu).sum(1),(c*p1*pv).sum(1)],1)
        fr=-(c*p1*t).sum(1)
        J=np.empty((starts,3,3)); J[:,0,0]=F[:,1]; J[:,0,1]=F[:,2]; J[:,0,2]=(d*p0).sum(1)
        J[:,1,0]=(c*p2*pu*pu).sum(1)+fr; J[:,1,1]=J[:,2,0]=(c*p2*pu*pv).sum(1); J[:,2,1]=(c*p2*pv*pv).sum(1)+fr
        J[:,1,2]=(d*p1*pu).sum(1); J[:,2,2]=(d*p1*pv).sum(1)
        det=np.linalg.det(J); ok=np.abs(det)>1e-12; J[~ok]=np.eye(3)
        s=-np.linalg.solve(J,F[:,:,None])[:,:,0]; r=np.linalg.norm(s,axis=1); s*=np.minimum(1,0.3/np.maximum(r,1e-300))[:,None]
        x=x+s[:,:1]*u+s[:,1:2]*v; x/=np.linalg.norm(x,axis=1)[:,None]; th=th+s[:,2]
    good=(r<1e-9)&(np.linalg.norm(F,axis=1)<1e-8); k=np.floor(th/pi); th=th-k*pi
    pts=np.concatenate([x,np.stack([np.cos(2*th),np.sin(2*th)],1)],1)[good]; uniq=[]
    for q in pts:
        if all(np.linalg.norm(q-z)>1e-5 for z in uniq): uniq.append(q)
    return len(uniq)
for n,st,rep in ((3,3000,60),(4,5000,60),(6,9000,30)):
    a=[run(n,st) for _ in range(rep)]; print('n=%d mean %.2f +- %.2f, claimed %d; min %d; parity even n: all even %s'%(n,np.mean(a),np.std(a)/sqrt(rep),(n-1)*(n+2),min(a),all(z%2==0 for z in a)))
