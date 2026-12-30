# Curated by Paata Ivanisvili
# Hostile audit of n045_D6: independent check of Theorem A.
# Parametrization of the ideal triangle: u=(1-cos phi)/2, v=(sin phi/2)/tau, 0<phi<pi, 0<tau<1; then dA=dphi dtau.
import numpy as np, sys
from scipy.special import beta as Beta
rng=np.random.default_rng(12345)
def gl(n):
    x,w=np.polynomial.legendre.leggauss(n); return 0.5*(x+1),0.5*w
# tanh-sinh nodes on (0,1): good for algebraic end point singularities
def ts(h=0.05,M=80):
    k=np.arange(-M,M+1)*h
    g=0.5*np.pi*np.sinh(k)
    x=1/(1+np.exp(-2*g)); xc=1/(1+np.exp(2*g))
    w=h*np.pi*np.cosh(k)*x*xc
    ok=(x>1e-300)&(xc>1e-300)&(w>1e-300)
    return x[ok],xc[ok],w[ok]
X,XC,W=ts()
def rhs(s,x,y):
    a=x @ x; b=x @ y; c=y @ y; A2=a*c-b*b
    ph=np.pi*X; phc=np.pi*XC
    # near phi=pi use the complement for accuracy
    sn=np.where(X<0.5,np.sin(ph),np.sin(phc))
    u=np.where(X<0.5,np.sin(ph/2)**2,np.cos(phc/2)**2)
    U,T=np.meshgrid(u,X,indexing='ij'); S,_=np.meshgrid(sn,X,indexing='ij')
    V=0.5*S/T
    num=np.einsum('ijk->ij',(U[...,None]*x-y)**2)
    N=num/V+V*a
    f=4*s*(s+1)*A2*N**(-s-2)-s*(s-1)*N**(-s)
    f=np.where(np.isfinite(f),f,0)
    I=np.pi*np.einsum('i,j,ij->',W,W,f)
    cs=0.5*Beta((s+1)/2,(s+1)/2)   # int_0^oo (t+1/t)^(-s-1) dt/t
    return I/(2*s*cs)
def lhs(s,x,y):
    K=lambda z: z*np.linalg.norm(z)**(-s-1)
    return K(x) @ K(x-y)+K(y) @ K(y-x)+K(x) @ K(y)
# check c_s
from scipy.integrate import quad
for s in (0.3,1,2.5,7):
    q=quad(lambda t:(t+1/t)**(-s-1)/t,0,1)[0]*2
    print('c_s',s,q,0.5*Beta((s+1)/2,(s+1)/2))
worst=0
for trial in range(400):
    d=rng.integers(1,5)
    s=float(rng.choice([rng.uniform(0.02,1),1.0,2.0,3.0,rng.uniform(1,5),rng.uniform(5,20)]))
    x=rng.normal(size=d); y=rng.normal(size=d)
    if trial%5==0: y=x*rng.uniform(-3,3)       # collinear triples
    if trial%7==0: y=x+rng.normal(size=d)*0.05 # two close points
    scale=np.linalg.norm(x)**-s*np.linalg.norm(y)**-s+np.linalg.norm(x-y)**-s*(np.linalg.norm(x)**-s+np.linalg.norm(y)**-s)
    e=abs(lhs(s,x,y)-rhs(s,x,y))/scale
    if e>worst: worst=e; print('trial',trial,'d',d,'s %.4f'%s,'rel.err %.3e'%e,'lhs',lhs(s,x,y),'rhs',rhs(s,x,y))
print('worst relative error over 400 trials:',worst)
