# Curated by Paata Ivanisvili
# Splitting of  Q(K)/(4 pi) = avg J - 2AB  into local and nonlocal parts; A = avg ||.||_K, B = avg per_K/(2 pi), D = avg |grad log rho|^2.
import numpy as np
from energy_test import *
psi=(np.arange(200)+.5)*2*np.pi/200
def E02(x):
    r=np.sqrt(1+x[:,None]**2*np.cos(psi)**2); return r.mean(1),2*(r*np.cos(2*psi)).mean(1)
def LqH(V,q,eps=0.0):
    V=np.array(V,float)
    def H(x):   # norm, gradient, Hessian at unit vectors x
        s=x@V.T; T=(np.abs(s)**q).sum(-1)+eps; p=T**(1/q); g1=(np.sign(s)*np.abs(s)**(q-1))@V+eps*x
        g=g1*(p**(1-q))[:,None]
        h=(q-1)*np.einsum('ij,jk,jl->ikl',np.abs(s)**(q-2),V,V)+eps*(np.eye(3)[None]+(q-2)*x[:,:,None]*x[:,None,:])
        h=h*(p**(1-q))[:,None,None]-(q-1)*np.einsum('ij,ik->ijk',g,g)/p[:,None,None]
        return p,g,h
    return H
def parts(V,q,eps=0.0):
    tot=Q(Lq(V,q,eps))[0]
    p,g,h=LqH(V,q,eps)(U); avg=lambda f:(f*W).sum()/(4*np.pi)
    gt=g-(g*U).sum(1)[:,None]*U; n=np.linalg.norm(gt,axis=1); e1=np.where(n[:,None]>1e-12,gt/np.maximum(n,1e-12)[:,None],E1); e2=np.cross(U,e1)
    q11=np.einsum('ij,ijk,ik->i',e1,h,e1); q22=np.einsum('ij,ijk,ik->i',e2,h,e2); x=n/p; E0,E2=E02(x)
    A=avg(p); B=avg(E0/p); D=avg(x**2); Jl=avg((q11*(E0-E2)+q22*(E0+E2))/p)
    return dict(A=A,B=B,D=D,AB=A*B,Zstar=1+D/2-A*B,loc=Jl/2-A*B,nonloc=(tot-(Jl-2*A*B))/2,total=tot/2,xmax=x.max(),ratio=p.max()/p.min())
if __name__=="__main__":
    I=np.eye(3)
    T=[("ellipsoid 1,1,2",np.diag([1,1,.5]),2),("ellipsoid 1,1,1.3",np.diag([1,1,1/1.3]),2),("ellipsoid 1,1,1/1.3",np.diag([1,1,1.3]),2),("ellipsoid 1,1,1/2",np.diag([1,1,2.]),2),("ellipsoid 1,1.5,3",np.diag([1,1/1.5,1/3.]),2),("l4",I,4),("l8",I,8),("l1.5",I,1.5),
       ("octa q=8",[[1,1,1],[1,1,-1],[1,-1,1],[-1,1,1]],8),("cubocta",[[1,1,0],[1,-1,0],[1,0,1],[1,0,-1],[0,1,1],[0,1,-1]],8),("prism",[[1,0,0],[.5,.8660254,0],[-.5,.8660254,0],[0,0,1]],8),("flat box",np.diag([1,1,2.5]),8),("long box",np.diag([1,1,.4]),8)]
    rng=np.random.default_rng(5)
    for i in range(8):
        m=rng.integers(3,9); V=rng.normal(size=(m,3)); V/=np.linalg.norm(V,axis=1,keepdims=True); T.append((f"random m={m}",V*rng.uniform(.7,1.2,size=(m,1)),int(rng.choice([4,6,8]))))
    for n,V,q in T:
        r=parts(np.array(V,float),q,0.0 if q==1.5 or n[0]!='r' else .02); print(f"{n:20s} "+" ".join(f"{k}={v:.4f}" for k,v in r.items()),flush=True)
