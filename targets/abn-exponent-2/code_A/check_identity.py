# Curated by Paata Ivanisvili
# Numerical check of the identity (4.1) of section_M2.md: S = two intervals of length 1/2 with a gap, Sigma = three intervals.
import numpy as np
from numpy.polynomial.legendre import leggauss
c=.5
L=np.array([0.,.9,2.1]); Rr=np.array([.7,1.5,2.8]); B=(Rr-L).sum(); beta=B/2
A=np.poly(L);Bp=np.poly(Rr); mu=np.sort(np.roots((A-Bp)[1:]).real)
dAB=np.polyval(np.polyder(A-Bp),mu); ck=-2*beta*np.polyval(A,mu)/dAB
# prolate function
t,w=leggauss(60); t=c*t; w=c*w
K=np.sqrt(w)[:,None]*B*np.sinc(B*(t[:,None]-t[None,:]))*np.sqrt(w)[None,:]
lam,V=np.linalg.eigh(K); lam=lam[-1]; ps=V[:,-1]/np.sqrt(w); ps*=np.sign(ps.sum())
psi=lambda s:(B*np.sinc(B*(s[:,None]-t[None,:])) @ (w*ps))/lam
u,v=leggauss(500); u=c/2+c/2*u; v=c/2*v; pu=psi(u)
yy,ww=leggauss(300); yy=beta*yy; ww=beta*ww
Psi=lambda s: np.cos(2*np.pi*np.outer(s,t)) @ (w*ps); P=Psi(yy)
def Dth(y):
    C=np.cos(2*np.pi*np.outer(y,u)) @ (v*pu); S=np.sin(2*np.pi*np.outer(y,u)) @ (v*pu); Py=Psi(y)
    d=yy[None,:]-y[:,None]; d=np.where(np.abs(d)<1e-13,1e-13,d)
    R=((P[None,:]-Py[:,None])/d) @ ww+Py*np.log(np.abs((beta-y)/(beta+y)))
    T=-R/(2*np.pi*lam)-S
    I=(np.abs(y)<beta).astype(float)
    b=C-1j*S; bt=((I-lam)/lam)*C-1j*T
    return lam-I+2*lam*np.real(bt/b), np.conj(b)/b
x1=0.;x2=.37
a,q=leggauss(260); t1=x1-c/2+c/2*a; t2=x2+c/2+c/2*a; wt=c/2*q
f1=np.sin(np.pi*(t1-x1)/c)**2*(1+.5j*t1); f2=np.sin(np.pi*(t2-x2)/c)**2*(.7-1.1*t2+.3j)
g=np.concatenate([[0],2.0**-np.arange(22,0,-1)]); xg,wg=leggauss(10)
def graded(p0,p1,h):
    pts=np.unique(np.concatenate([p0+(p1-p0)*g*.999999999,p1-(p1-p0)*g*.5])); X=[];W=[]
    for p,r in zip(pts[:-1],pts[1:]):
        k=int(np.ceil((r-p)/h)); e=np.linspace(p,r,k+1)
        for i in range(k): X.append((e[i]+e[i+1])/2+(e[i+1]-e[i])/2*xg); W.append((e[i+1]-e[i])/2*wg)
    return np.concatenate(X),np.concatenate(W)
def F(f,tt,x): return np.exp(-2j*np.pi*np.outer(x,tt)) @ (wt*f)
Y=120.; tot=0; mn=9
for p0,p1 in [(-Y,-beta),(-beta,0.),(0.,beta),(beta,Y)]:
    y,wy=graded(p0,p1,.2); D,th=Dth(y); mn=min(mn,D.min())
    xi=np.array([np.sort(np.roots(beta*(A+Bp)-s*(A-Bp)).real) for s in y])
    for j in range(3):
        x=xi[:,j]; mp=1+sum(ck[k]/(x-mu[k])**2 for k in range(2))
        tot+=np.sum(wy*D*np.abs(F(f1,t1,x)-th*F(f2,t2,x))**2/mp)
nf=np.sum(wt*np.abs(f1)**2)+np.sum(wt*np.abs(f2)**2)
lhs=lam*nf
for l,r in zip(L,Rr):
    x=(l+r)/2+(r-l)/2*yy/beta; lhs-=np.sum(ww*(r-l)/2/beta*np.abs(F(f1,t1,x)+F(f2,t2,x))**2)
rat=psi(np.array([c]))[0]/psi(np.array([0.]))[0]
print("min D",mn,"1-lam",1-lam); print("LHS",lhs,"RHS |y|<Y",tot,"tail ~",sum(2*ck[k]/Y*lam*(abs(F(f1,t1,mu[k:k+1])[0])**2+abs(F(f2,t2,mu[k:k+1])[0])**2) for k in range(2)))
