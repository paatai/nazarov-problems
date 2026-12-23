# Curated by Paata Ivanisvili
# Identities used for Statements 3(a) and 4(a), tested on the catenoid in R^3 (n=2, stationary, not flat).
# A: R I'(R) = R^{-n-3}(A(R)+B(R)) and A'(R) = R int s psi(rho/R) g dM, for a test function U(x,s)=s p(x,s) (it vanishes at s=0).
# B: r J_y'(r) = D_y(r) - r^{-n} int phi(|x-y|/r)(x-y).d(delta V) for a piece of the catenoid with boundary circle.
import numpy as np, sympy as sp
from numpy.polynomial.legendre import leggauss
P=np.poly1d; S1=630*P([1,0])**4*P([-1,1])**4; S=S1.integ()          # smooth step of class C^4 on [0,1]
def phi(t): return np.where(t<=.5,1.,np.where(t>=1,0.,1-S(np.clip(2*t-1,0,1))))
def dphi(t): return np.where((t>.5)&(t<1),-2*S1(np.clip(2*t-1,0,1)),0.)
q=(P([.5,.5])**2*S1).integ()                                          # psi(t) = - int_t^1 tau^2 phi'(tau) dtau
def psi(t): return q(1)-q(np.clip(2*t-1,0,1))
gx,gw=leggauss(10)
def pan(a,b,k):
    e=np.linspace(a,b,k+1); return np.concatenate([(p+r)/2+(r-p)/2*gx for p,r in zip(e[:-1],e[1:])]),np.concatenate([(r-p)/2*gw for p,r in zip(e[:-1],e[1:])])
shift=np.array([.3,-.2,.4]); th=np.arange(200)*2*np.pi/200; wt=2*np.pi/200
def cat(v,t):
    c,sn=np.cos(t),np.sin(t); C,Sh=np.cosh(v),np.sinh(v)
    return np.array([C*c,C*sn,v])+shift.reshape(3,*[1]*np.ndim(v)),np.array([c/C,sn/C,-Sh/C])
# --- A
X=sp.symbols('x1:4'); s=sp.symbols('s')
U=s*(sp.Rational(6,5)+sp.sin(X[0]+s/2)*sp.Rational(3,10)+sp.cos(X[1]-sp.Rational(7,10)*X[2])/5+X[0]*X[2]*sp.exp(-(X[0]**2+X[1]**2)/8)/10)
f=sp.lambdify((*X,s),[U]+[sp.diff(U,a) for a in (*X,s)]+[sp.diff(U,s,2)]+[sp.diff(U,a,b) for a in X for b in X],'numpy')
def fields(Rmax):
    v,wv=pan(-3,3,24); ss,ws=pan(0,Rmax,8); V,T,SS=np.meshgrid(v,th,ss,indexing='ij')
    x,nu=cat(V,T); W=(wv*np.cosh(v)**2)[:,None,None]*wt*ws[None,None,:]
    k=[np.broadcast_to(z,V.shape) for z in f(*x,SS)]; H=k[6:]
    trT=sum(H[4*i] for i in range(3))-sum(H[3*i+j]*nu[i]*nu[j] for i in range(3) for j in range(3))
    xn=(x*nu).sum(0); xT=x-xn*nu; rho=np.sqrt((x**2).sum(0)+SS**2)
    return W,SS,k[0],sum(xT[i]*k[1+i] for i in range(3))+SS*k[4],trT+k[5],xn**2,rho
W,SS,u,Xu,g,perp,rho=fields(3.3); n=2
I=lambda R:R**(-n-3)*np.sum(W*phi(rho/R)*SS*u); A=lambda R:np.sum(W*phi(rho/R)*SS*(Xu-u))
B=lambda R:-np.sum(W*SS*u*dphi(rho/R)*perp/(rho*R)); G=lambda R:np.sum(W*SS*psi(rho/R)*g)
der=lambda F,R,h=.02:(8*(F(R+h)-F(R-h))-F(R+2*h)+F(R-2*h))/(12*h)
for R in (1.6,2.2,3.0): print('A: R=%.1f  R I\'=%.7f  R^-5(A+B)=%.7f (B part %.5f) |  A\'=%.6f  R*G=%.6f'%(R,R*der(I,R),R**(-n-3)*(A(R)+B(R)),R**(-n-3)*B(R),der(A,R),R*G(R)))
# --- B
v0=-.4; v,wv=pan(v0,3.5,40); V,T=np.meshgrid(v,th,indexing='ij'); x,nu=cat(V,T); WA=(wv*np.cosh(v)**2)[:,None]*wt
xb,_=cat(np.full_like(th,v0),th); con=-np.array([np.tanh(v0)*np.cos(th),np.tanh(v0)*np.sin(th),np.full_like(th,1/np.cosh(v0))]); wb=np.cosh(v0)*wt
for y,r in ((np.array([1.2,.1,.2]),1.5),(xb[:,17],1.0),(np.array([.3,-.2,.9]),2.5)):
    z=x-y[:,None,None]; a=np.sqrt((z**2).sum(0)); J=lambda r:r**-n*np.sum(WA*phi(a/r)); zb=xb-y[:,None]; ab=np.sqrt((zb**2).sum(0))
    Dy=r**-n*np.sum(WA*-dphi(a/r)*((z*nu).sum(0))**2/(np.maximum(a,1e-12)*r)); bd=r**-n*np.sum(wb*phi(ab/r)*(zb*con).sum(0))
    print('B: r=%.1f  r J\'=%.7f  D - boundary term=%.7f  (D=%.5f, boundary term=%.5f)'%(r,r*der(J,r,.01),Dy-bd,Dy,bd))
