# Curated by Paata Ivanisvili
# d=3, zonal f: MC test of Theorem 1.2(a) with an information computed directly from conditional densities
import numpy as np
from numpy.polynomial.legendre import leggauss, legval, legfit
rng=np.random.default_rng(2)
L=40
zg,wg=leggauss(200)
def F(z): return np.exp(2.2*z**2)*(1+0.8*np.cos(5*z**2))+0.15     # even, positive
P=np.array([legval(zg,[0]*l+[1]) for l in range(L+1)])
def coef(vals): return np.array([(2*l+1)/2*np.sum(wg*vals*P[l]) for l in range(L+1)])
tg,twg=leggauss(400); th=(tg+1)/2; tw=twg/2
cl=np.array([ (1/2)*2*np.pi*2*np.sum(tw*th*legval(th,[0]*l+[1])) if l%2==0 else 0 for l in range(L+1)])
cf=coef(F(zg))
def f(z): return F(z)
hLc=cf*cl
hL=lambda z: legval(z,hLc)
ns=256; s=np.arange(ns)*2*np.pi/ns
def g(z):
    z=np.atleast_1d(z); sn=np.sqrt(np.maximum(0,1-z**2))
    x3=np.sin(s)[None,:]*sn[:,None]
    fv=F(x3); ds=2*np.pi/ns
    return (fv*np.cos(s)**2).sum(1)*ds*(fv*np.sin(s)**2).sum(1)*ds
zz=np.linspace(-1,1,4001); gg=g(zz)
gi=lambda z: np.interp(z,zz,gg)
gc=coef(g(zg)); hPL=lambda z: legval(z,gc*cl)
vol=2*np.pi*np.sum(wg*hL(zg)*g(zg))/3
print('volume L',vol,' check int f h_PL /3 =',2*np.pi*np.sum(wg*F(zg)*hPL(zg))/3)
M=400000
def samp(M):
    X=rng.normal(size=(M,3,3)); X/=np.linalg.norm(X,axis=2,keepdims=True); return X
X=samp(M)
det=np.abs(np.linalg.det(X)); w=det*F(X[:,0,2])*F(X[:,1,2])*F(X[:,2,2]); 
Zest=w.mean()*(4*np.pi)**3; print('Z est',Zest,' 6|L|=',6*vol)
w/=w.sum()
# resample
idx=rng.choice(M,size=60000,p=w); X=X[idx]
det=np.abs(np.linalg.det(X))
inv=np.linalg.inv(X); A=np.transpose(inv,(0,2,1)); na=np.linalg.norm(A,axis=2); A=A/na[:,:,None]
deta=np.abs(np.linalg.det(A)); aX=1/na[:,0]
x1=X[:,0];x2=X[:,1];a1=A[:,0]
wed=np.sqrt(1-np.einsum('ij,ij->i',x1,x2)**2)
pX=F(x1[:,2])*hPL(x1[:,2])/(3*vol); pa=gi(a1[:,2])*hL(a1[:,2])/(3*vol)
Delta=np.mean(-np.log(pa)+np.log(pX))
# p(X2|a1)
def circ(a):
    # orthonormal basis of a^perp
    t=np.where(np.abs(a[:,[0]])<0.9,np.array([[1.,0,0]]),np.array([[0,1.,0]]))
    u=np.cross(a,t); u/=np.linalg.norm(u,axis=1,keepdims=True); v=np.cross(a,u); return u,v
def cond_x2(a,x2):
    u,v=circ(a); z=u[:,[2]]*np.cos(s)+v[:,[2]]*np.sin(s)
    c=np.einsum('ij,ij->i',u,x2)[:,None]*np.cos(s)+np.einsum('ij,ij->i',v,x2)[:,None]*np.sin(s)
    I1=(F(z)*(1-c**2)).sum(1)*2*np.pi/ns
    return F(x2[:,2])*I1/(2*gi(a[:,2]))
p2=cond_x2(a1,x2)
pl_joint=p2*wed**2/aX
# p(l|X1): vertex law of N_{X1} on the circle
thg,thw=leggauss(60); tt=(thg+1)*np.pi/2; tww=thw*np.pi/2   # theta in (0,pi): direction cos(t) x1 + sin(t) l
def Fq(x1z,lz): # density of N_{x1} at l : int_0^pi f(cos t x1+ sin t l) sin^2 t dt
    return (F(x1z[...,None]*np.cos(tt)+lz[...,None]*np.sin(tt))*np.sin(tt)**2*tww).sum(-1)
nl=128; sl=np.arange(nl)*2*np.pi/nl
l=x2-np.einsum('ij,ij->i',x1,x2)[:,None]*x1; l/=np.linalg.norm(l,axis=1,keepdims=True)
info=np.empty(len(x1))
B=2000
for k in range(0,len(x1),B):
    xx=x1[k:k+B]; ll=l[k:k+B]
    u,v=circ(xx)
    lz=u[:,[2]]*np.cos(sl)+v[:,[2]]*np.sin(sl)
    FF=Fq(np.repeat(xx[:,[2]],nl,1),lz)
    D=np.abs(np.sin(sl[:,None]-sl[None,:]))*2*np.pi/nl
    Z=(FF @ D*FF).sum(1)*2*np.pi/nl
    c=np.einsum('ij,ij->i',ll,u)[:,None]*np.cos(sl)+np.einsum('ij,ij->i',ll,v)[:,None]*np.sin(sl)
    Fl=Fq(xx[:,2],ll[:,2])
    p=Fl*(FF*np.sqrt(np.maximum(0,1-c**2))).sum(1)*2*np.pi/nl/Z
    info[k:k+B]=np.log(pl_joint[k:k+B]/p)
I=info.mean(); se=info.std()/np.sqrt(len(info))
rhs=I+np.mean(np.log(deta))-np.mean(np.log(det))
dd=(-np.log(pa)+np.log(pX))-(info+np.log(deta)-np.log(det))
print('Delta=%.5f  I=%.5f  rhs=%.5f  diff=%.5f +- %.5f'%(Delta,I,rhs,dd.mean(),dd.std()/np.sqrt(len(dd))))
