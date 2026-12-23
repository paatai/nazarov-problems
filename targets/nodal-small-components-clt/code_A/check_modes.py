# Curated by Paata Ivanisvili
# numerical check of (3.2), (3.3), Lemma 3.3 with explicit spherical harmonics
import numpy as np
from math import factorial, lgamma
from numpy.polynomial import legendre as L
n=9; nu=np.sqrt(n*(n+1))
def lam(k,th):
    s=1
    if k<0: k=-k; s=(-1)**k
    c=np.zeros(n+1); c[n]=1
    d=L.legder(c,k) if k>0 else c
    return s*np.exp(0.5*(lgamma(n-k+1)-lgamma(n+k+1)))*np.sin(th)**k*L.legval(np.cos(th),d)
# quadrature on sphere
gx,gw=L.leggauss(40); ph=np.arange(80)*2*np.pi/80
T=np.arccos(gx)
Z=np.array([[np.sin(t)*np.cos(p),np.sin(t)*np.sin(p),np.cos(t)] for t in T for p in ph]); W=np.repeat(gw,80)*2*np.pi/80
def frame(x,e):
    ep=np.cross(x,e)
    c=np.clip(Z@x,-1,1); th=np.arccos(c); phi=np.arctan2(Z@ep,Z@e); return th,phi
rng=np.random.default_rng(0)
x=rng.normal(size=3); x/=np.linalg.norm(x); e=rng.normal(size=3); e-=x*(e@x); e/=np.linalg.norm(e)
theta=1.1
y=np.cos(theta)*x+np.sin(theta)*e; e2=-np.sin(theta)*x+np.cos(theta)*e
tx,px=frame(x,e); ty,py=frame(y,e2)
def E(k,t,p): return lam(k,t)*np.exp(1j*k*p)
norm=(2*n+1)/(4*np.pi)
t=np.array([[norm*np.sum(W*E(l,ty,py)*np.conj(E(k,tx,px))) for l in range(-n,n+1)] for k in range(-n,n+1)])
print('unitary',abs(t@t.conj().T-np.eye(2*n+1)).max(),'imag',abs(t.imag).max())
t=t.real; al=lambda k: np.sqrt(max((n+k)*(n-k+1),0))
g=lambda k,l: t[k+n,l+n] if abs(k)<=n and abs(l)<=n else 0.0
e1=max(abs(.5*(al(k+1)*g(k+1,l)+al(k)*g(k-1,l))-(k*np.cos(theta)-l)/np.sin(theta)*g(k,l)) for k in range(-n,n+1) for l in range(-n,n+1))
e2_=max(abs(.5*(al(l+1)*g(k,l+1)+al(l)*g(k,l-1))-(k-l*np.cos(theta))/np.sin(theta)*g(k,l)) for k in range(-n,n+1) for l in range(-n,n+1))
print('rec',e1,e2_)
l0,l1=lam(0,theta),lam(1,theta)
print(g(0,0)-l0,g(1,0)-l1,g(0,1)+l1,g(1,1)-(l0+(1-np.cos(theta))/(nu*np.sin(theta))*l1))
