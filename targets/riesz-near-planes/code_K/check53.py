# Curated by Paata Ivanisvili
# Check of (5.3) and of (2.7) with g=alpha in constructor_E_K.md, n=1 (the algebra does not depend on n or on s>1): U=-|y|^al+P[V], lambda=dx+mu'.
import numpy as np
from scipy.special import gamma
from scipy.integrate import quad
al=1.5; a=1-al; k=1; c0=2*al
cP=gamma((k+al)/2)/(np.pi**(k/2)*gamma(al/2))
eps=0.6
V=lambda x: eps*np.exp(-x*x)*np.cos(1.3*x)
dV=lambda x: eps*np.exp(-x*x)*(-2*x*np.cos(1.3*x)-1.3*np.sin(1.3*x))
gl,gw=np.polynomial.legendre.leggauss(400)
def ext(x,y):
    # int (1+t^2)^{-(1+al)/2} f(x+y t) dt over |x+yt|<7, substitution by pieces
    x=np.atleast_1d(x);y=np.atleast_1d(y); v=np.zeros_like(x);vx=np.zeros_like(x);vy=np.zeros_like(x)
    for i,(xx,yy) in enumerate(zip(x,y)):
        # variable u=x+y t in (-7,7), refine near u=x
        ed=np.unique(np.concatenate([[-7,7],xx+yy*np.array([-400,-80,-20,-5,-1.5,0,1.5,5,20,80,400])])); ed=ed[(ed>=-7)&(ed<=7)]
        for p,q in zip(ed[:-1],ed[1:]):
            m=60; g,w=np.polynomial.legendre.leggauss(m); u=0.5*(q-p)*g+0.5*(p+q); w=0.5*(q-p)*w/yy; t=(u-xx)/yy; K=cP*(1+t*t)**(-(1+al)/2)
            v[i]+=np.sum(w*K*V(u));vx[i]+=np.sum(w*K*dV(u));vy[i]+=np.sum(w*K*t*dV(u))
    return v,vx,vy
def Lim(x): # lim y^a d_y P[V]
    f=lambda u: u**(-al)*(dV(x+u)-dV(x-u)); return cP*(quad(f,0,1,limit=200)[0]+quad(f,1,9,limit=200)[0])
mu=lambda x: -(2/c0)*Lim(x)
g,w=np.polynomial.legendre.leggauss(48)
def angular(z,r):
    # upper half circle, theta in (0,pi), y=r sin; weight |y|^a: substitution to resolve the end points
    th=[];wt=[]
    for (p,q) in ((0,np.pi/2),):
        s=0.5*(g+1); ws=0.5*w; pw=1/(1+a)
        t=(np.pi/2)*s**pw; dt=(np.pi/2)*pw*s**(pw-1)*ws
        th=np.concatenate([t,np.pi-t]); wt=np.concatenate([dt,dt])
    x=z+r*np.cos(th); y=r*np.sin(th); v,vx,vy=ext(x,y); vr=vx*np.cos(th)+vy*np.sin(th); gr=vx**2+vy**2
    return y,wt*r,v,vr,vx,vy
def parts(z,r):
    y,W,v,vr,vx,vy=angular(z,r); sn=y/r
    A=2*np.sum(W*y**a*(v-V(z))**2); U=-y**al+v; Ur=-al*y**(al-1)*sn+vr
    H=2*np.sum(W*y**a*(U-V(z))**2); G2=2*np.sum(W*y**a*(vx**2+(vy-al*y**(al-1))**2)); I=2*np.sum(W*y**a*(Ur-al*(U-V(z))/r)**2)
    return A,H,G2,I
z=0.3
rr,rw=np.polynomial.legendre.leggauss(24)
def E(r):
    s=0.5*(rr+1); return sum(0.5*b*r*parts(z,q*r)[2] for q,b in zip(s,rw))
def Wal(r): return r**(-k-al)*E(r)-al*r**(-k-1-al)*parts(z,r)[1]
def bulk(r,extra):
    f=lambda x:(V(x)-V(z))*(extra+1+mu(x)); return quad(f,z-r,z+r,limit=100)[0]
for r in (0.7,1.6):
    h=1e-3*r; Ht=lambda q:q**(-k-1-al)*parts(z,q)[0]
    rhs=(r/2)*(Ht(r+h)-Ht(r-h))/(2*h)+c0*r**(-k-al)*bulk(r,1.0)
    lhs=Wal(r); print("r=%.2f  (5.3): W=%.6f  right side=%.6f"%(r,lhs,rhs))
    d=(Wal(r+5*h)-Wal(r-5*h))/(10*h); rh=2*r**(-k-al)*parts(z,r)[3]-2*al*c0*r**(-k-1-al)*bulk(r,0.0)
    print("        (2.7): dW/dr=%.6f  right side=%.6f"%(d,rh))
