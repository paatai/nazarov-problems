# floating-point check of (8.6) for an even polynomial f and zonal harmonics phi of degree 2,4,6
import numpy as np
from numpy.polynomial.legendre import leggauss, Legendre
rng=np.random.default_rng(3)
T,W=leggauss(40); nph=80; ph=2*np.pi*np.arange(nph)/nph
X=np.array([[np.sqrt(1-t*t)*np.cos(p),np.sqrt(1-t*t)*np.sin(p),t] for t in T for p in ph]); w=np.repeat(W,nph)*2*np.pi/nph
A=rng.normal(size=(3,3)); A=A+A.T; B4=rng.normal(size=(4,3))
def grad(x):  # Euclidean gradient of f(x)=x'Ax/2+sum (b.x)^4/4
    return x@A+((x@B4.T)**3)@B4
def tg(x): g=grad(x); return g-(g*x).sum(-1,keepdims=True)*x
nt=64; th=2*np.pi*np.arange(nt)/nt
def RH(u):
    a=np.array([1.,0,0]) if abs(u[0])<.8 else np.array([0,1.,0]); e1=np.cross(u,a); e1/=np.linalg.norm(e1); e2=np.cross(u,e1)
    x=np.cos(th)[:,None]*e1+np.sin(th)[:,None]*e2; tau=-np.sin(th)[:,None]*e1+np.cos(th)[:,None]*e2
    return .5*np.sum((grad(x)*tau).sum(1)**2)*2*np.pi/nt
R=np.array([RH(u) for u in X])
e=rng.normal(size=3); e/=np.linalg.norm(e)
g=tg(X); s=X@e; ge=(g@e)       # <grad f, e>, e_tan=e-s x
for l in (2,4,6,8):
    P=Legendre.basis(l); p,dp,ddp=P(s),P.deriv(1)(s),P.deriv(2)(s)
    lhs=(2-l*(l+1))/(2*np.pi*P(0.))*np.sum(w*R*p)
    n2=(g**2).sum(1); lap=-l*(l+1)*p; hess=ddp*ge**2-dp*s*n2
    rhs=.5*np.sum(w*(n2*(lap+p)-hess)); print(l,lhs,rhs)
