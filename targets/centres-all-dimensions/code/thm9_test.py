# Curated by Paata Ivanisvili
"""Tests for Section 9: (1) the lower bound J (max over kappa, max(A,D)) against M(conv(P+q)) for random contact sets P and q=(c-part); (2) inequality (9.3) on random polytopes."""
import numpy as np
from math import sqrt,pi
from scipy.optimize import nnls
from scipy.spatial import ConvexHull
rng=np.random.default_rng(5); N=2000; ph=(np.arange(N)+.5)/N*pi/2; S=np.sin(ph); C=np.cos(ph)
def Jb(c,t,y,m,n):
    th=t*y; lo=-1
    for k in np.linspace(0,1,21):
        V=max(0,th-k*th*(y-t)-(k*th)**2); R2=1-th+k*th*(y-t)-(k*m)**2; Z=np.sqrt(np.maximum(0,R2*S*S-V*C*C)); lo=max(lo,.5*np.maximum(t*C,k*th*C+Z).mean()*pi/2)
    A=.5*np.maximum(c*C,np.sqrt(np.maximum(0,S*S-th))).mean()*pi/2
    D=.5*np.maximum(np.maximum(c*C,np.sqrt(np.maximum(0,(m*m/th if th>0 else 0)*S*S-th*C*C))),.5*((c+y)*C+((m/t if t>0 else 0)-sqrt(1-t*t)/n)*S)).mean()*pi/2
    return lo+max(A,D)
def contact(d,k,kind):
    # random unit vectors with 0 in the convex hull: returns P, lam
    while True:
        if kind==0: P=rng.normal(size=(k,d))
        elif kind==1: P=rng.normal(size=(k,d)); P[:,1:]*=rng.choice([.05,.2,.5]); P[::2,0]=abs(P[::2,0]); P[1::2,0]=-abs(P[1::2,0])
        else: P=rng.normal(size=(k,d)); P[:,rng.integers(1,d):]*=.02
        P/=np.linalg.norm(P,axis=1)[:,None]; A=np.vstack([P.T,np.ones(k)]); lam,r=nnls(A,np.r_[np.zeros(d),1])
        if r<1e-9: return P[lam>1e-12],lam[lam>1e-12]
worst=9
for it in range(1500):
    d=rng.integers(3,9); n=d-1; k=rng.integers(2,d+3); 
    if k==2: e=rng.normal(size=d); e/=np.linalg.norm(e); P=np.array([e,-e]); lam=np.array([.5,.5])
    else: P,lam=contact(d,rng.integers(d+1,2*d+3) if rng.random()<.7 else d+1,rng.integers(0,3))
    v=rng.normal(size=d); 
    if rng.random()<.6: v=v-.9*P[0]*(v @ P[0]); v=v-rng.random()*(P.T @ (lam*(P @ v)))*2
    v/=np.linalg.norm(v); tau=P @ v; t=-tau.min(); 
    if t<1e-6: continue
    F=np.where(tau<-t+1e-9)[0]; pbar=P[F[0]]; a=rng.uniform(.6,1)*n; z=(a-t)*v; q=(z-pbar)/n; c=q @ v
    th=lam @ tau**2; m=np.linalg.norm((lam*tau) @ (P-tau[:,None]*v)); y=th/t
    G=rng.normal(size=(40000,d)); h=np.maximum((G @ P.T).max(1),G @ q); M=sqrt(pi/2)*h.mean(); se=sqrt(pi/2)*h.std()/200
    J=Jb(c,t,y,m,n); assert y<=1+1e-9 and m<=t*sqrt(max(0,1-y*y))+1e-9
    if (M-J)/1<worst: worst=M-J; print('it %d d=%d k=%d t=%.3f y=%.3f m/mm=%.2f c=%.3f: M=%.4f(+-%.4f) J=%.4f diff %.4f'%(it,d,len(P),t,y,m/(t*sqrt(max(1e-12,1-y*y))),c,M,se,J,M-J),flush=True)
# (2) (n+2)E u >= 1-b.p-E[(x.nu)((x-p).nu)], |b|^2<=1-mu^2-2/(d+1)(1-mu-b.p) for p in the hull of contact points
w2=9;w1=9
for it in range(300):
    d=rng.integers(3,6); n=d-1; P,lam=contact(d,d+2,rng.integers(0,3)); X=np.vstack([P,rng.normal(size=(rng.integers(0,25),d))*rng.choice([.1,.3])]); nr=np.linalg.norm(X,axis=1); X=X/np.maximum(1,nr)[:,None]
    try: H=ConvexHull(X)
    except Exception: continue
    from math import factorial
    ar=[];ce=[];Exx=[];nu=[];off=[]
    for s,eq in zip(H.simplices,H.equations):
        Y=X[s]; B=(Y[1:]-Y[0]); a=sqrt(max(0,np.linalg.det(B @ B.T)))/factorial(n); ar.append(a); cc=Y.mean(0); ce.append(cc); Exx.append((np.sum(Y*Y)+np.sum(Y.sum(0)**2))/((n+1)*(n+2))); nu.append(eq[:-1]); off.append(-eq[-1])
    ar=np.array(ar);w=ar/ar.sum();ce=np.array(ce);nu=np.array(nu);off=np.array(off);Exx=np.array(Exx); b=w @ ce; Eu=.5*(1-w @ Exx); mu=w @ off
    lam2=rng.dirichlet(np.ones(len(P))*.4); p=lam2 @ P; D=off-nu @ p
    w1=min(w1,(n+2)*Eu-1+b @ p+w @ (off*D)); w2=min(w2,1-mu**2-2/(d+1)*(1-mu-b @ p)-b @ b)
print('minimum of the two differences in (9.3): %.3e %.3e'%(w1,w2))
