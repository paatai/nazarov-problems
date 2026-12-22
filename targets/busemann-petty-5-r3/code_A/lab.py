# Curated by Paata Ivanisvili
# General tester: origin-symmetric polytopes given by normals N (unit, up to sign) and distances c: K={|<x,n_i>|<=c_i}, vertices V (up to sign).
import numpy as np
from scipy.spatial import HalfspaceIntersection, ConvexHull
def fib(n):
    i=np.arange(n)+.5; z=1-i/n; p=np.pi*(1+5**.5)*i           # upper half sphere, equal area
    s=np.sqrt(1-z*z); return np.stack([s*np.cos(p),s*np.sin(p),z],1)
class Body:
    def __init__(s,N,c):
        L=np.linalg.norm(N,axis=1); s.N=N/L[:,None]; s.c=c/L
        H=np.concatenate([np.c_[s.N,-s.c],np.c_[-s.N,-s.c]]); hs=HalfspaceIntersection(H,np.zeros(3)); V=hs.intersections
        V=np.unique(np.round(V,10),axis=0); s.V=V
    @staticmethod
    def hull(P):
        P=np.concatenate([P,-P]); h=ConvexHull(P); eq=np.unique(np.round(h.equations,9),axis=0); n,d=eq[:,:3],-eq[:,3]
        k=(n@np.array([1,.1234,.01357]))>0; return Body(n[k],d[k])
    def lin(s,T):   # T K
        Ti=np.linalg.inv(T).T; N=s.N@Ti.T; return Body(N,s.c.copy())
    def rad(s,w):   # rho, normal index
        t=np.abs(w@s.N.T)/s.c; i=t.argmax(-1); r=1/np.take_along_axis(t,i[...,None],-1)[...,0]
        n=s.N[i]; sg=np.sign(np.sum(n*w,-1)); return r,n*sg[...,None]
    def sup(s,u):
        t=u@s.V.T; i=t.argmax(-1); return np.take_along_axis(t,i[...,None],-1)[...,0],s.V[i]
U=None
def data(K,nu=1500,M=360,rot=None):
    u=fib(nu)
    if rot is not None: u=u@rot.T
    r,n=K.rad(u); h,x=K.sup(u)
    a=np.where(np.abs(u[:,:1])<.7,[[1.,0,0]],[[0,1.,0]]); e1=np.cross(u,a); e1/=np.linalg.norm(e1,axis=1)[:,None]; e2=np.cross(u,e1)
    th=(np.arange(M)+.5)*np.pi/M; A=np.zeros(nu); gA=np.zeros((nu,3))
    for i in range(0,nu,250):
        w=e1[i:i+250,None]*np.cos(th)[None,:,None]+e2[i:i+250,None]*np.sin(th)[None,:,None]
        rr,nn=K.rad(w); A[i:i+250]=(rr**2).mean(1)                      # mean of rho^2, = A/pi
        b=-np.einsum('aij,aj->ai',nn,u[i:i+250])/np.einsum('aij,aij->ai',nn,w)   # d_u log rho at w
        gA[i:i+250]=-2*np.einsum('ai,aij->aj',b*rr**2,w)/M              # gradient of mean rho^2
    gphi=-(n/np.sum(n*u,1)[:,None]-u); gpsi=x/h[:,None]-u
    return dict(u=u,r=r,h=h,A=A,gphi=gphi,gpsi=gpsi,ga=gA/A[:,None])
def pos(K,f=lambda r:r**2,it=12):
    u=fib(4000)
    for _ in range(it):
        r,_n=K.rad(u); g=f(r); Q=np.einsum('i,ij,ik->jk',g,u,u)/len(u); Q=Q/np.trace(Q)*3; D=Q-np.eye(3)
        if np.abs(D).max()<2e-4: break
        w,V=np.linalg.eigh(D); K=K.lin(V@np.diag(np.exp(-w*POS))@V.T)
    r,_n=K.rad(u); s=np.mean(r**2)**-.5; return Body(K.N,K.c*s)
POS=1.2
