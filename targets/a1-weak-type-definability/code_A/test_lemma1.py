# Curated by Paata Ivanisvili
# Random test (400 digits) of the crude family (1.1), Lemma 1 of constructor_S.md: concavity in v (hence in u), exactness at u=1, diagonal, jumps.
import random, sys
from mpmath import mp, mpf, log, sqrt
mp.dps=int(sys.argv[2]) if len(sys.argv)>2 else 400
E=int(sys.argv[1]); kap=mpf(2)**(-E); lg2=log(mpf(2))
# Lam: Lam+log2 Lam = E
Lam=mpf(E)
for _ in range(200): Lam=E-log(Lam)/lg2
dl=kap*Lam; l=log(Lam); C0=mpf(sys.argv[3]) if len(sys.argv)>3 else mpf(3); eps=C0*l/Lam; r=kap; K=(1+5*dl)/lg2; L0=log(1/kap); M=2*L0+2; C1=mpf(40)
lam=(1+eps)**6/(1-eps); mu=(1+eps)**3/(1-eps); c=lam/12; b0=eps**2/8
print("E",E,"Lam",mp.nstr(Lam,8),"l",mp.nstr(l,5),"eps",mp.nstr(eps,5),"C0*l",mp.nstr(C0*l,5))
sig=lambda u: min(mpf(1),1-u)
def Gs(u,nu): 
    s=sqrt(2*nu)
    if s<=u: return (u-u**4)/12-u*(1-u)*nu+(1-u)*nu**2
    if s<=1: return u/12*(1-s)**3*(1+3*s)
    return mpf(0)
psi=lambda u: 2/eps*min(u,b0)
def G(u,nu):
    a=max(psi(u)-nu,mpf(0)); return lam*Gs(u,nu/mu)+eps/2*(1-u)*a*a
def h2(u): return eps*u*u/2+(4/eps)*(u*u/2 if u<b0 else b0*u-b0*b0/2)
def h3(u): return h2(u)-eps/2*(1-u)*psi(u)**2
T0=1+(c+h2(mpf(1)))*dl**2
def R(u,v):
    if u<v: u,v=v,u
    if v<=0:
        if u<=0: return mpf(0)
        return G(u,-v/dl)-c*u-h2(u)
    return -c*u**4-h3(u)-h3(v)+u*h3(v)
def B(u,v):
    if u<v: u,v=v,u
    if v>=0: return T0*u*v
    return T0*(u-v)*v/(1-v)
phi=lambda x: x*log(x)-x+1
def Phiw(p2,w):
    x=p2/r**2
    if x>=w: return r**2*phi(x)
    return r**2*(phi(w)+log(w)*(x-w))
def w_of_p(p):
    if p<=0: return mpf(1)
    t=p/((1-C1*kap)*K*r**2)  # w-1-log w = t
    w=1+t+sqrt(2*t)
    for _ in range(300):
        f=w-1-log(w)-t; d=1-1/w; wn=w-f/d
        if wn<=1: wn=(1+w)/2
        if abs(wn-w)<=mpf(10)**(-mp.dps+20)*w: w=wn; break
        w=wn
    return w
def Y(u,v,w):
    up=max(u,mpf(0)); vp=max(v,mpf(0)); return B(u,v)+dl**2*R(u,v)+kap*K*sig(u)*sig(v)*(M*up*vp-Phiw((up+r)*(vp+r),w))
def yb(u,v,w):
    lin=1-T0*abs(u-v)
    if u>=1 or v>=1: return lin
    return min(Y(u,v,w),lin)
rnd=random.Random(1)
def coord(neg=True):
    k=rnd.random()
    if k<0.15: x=mpf(rnd.random())
    elif k<0.3: x=1-mpf(2)**(-rnd.uniform(0,1.3*E))
    elif k<0.75: x=mpf(2)**(-rnd.uniform(0,1.4*E))
    else: x=dl*mpf(2)**(rnd.uniform(-12,12))
    if neg and rnd.random()<0.4: x=-x if x<mpf(3)/4 else -x*rnd.choice([1,1,4,30])
    return x
def level():
    k=rnd.random()
    if k<0.4: return mpf(1)
    p=mpf(2)**(-rnd.uniform(0,2.1*E)); return w_of_p(p)
bad=[0]*5; worst=[mpf(0)]*5; n=int(sys.argv[4]) if len(sys.argv)>4 else 20000
for it in range(n):
    # concavity on three points in v
    u=coord(); a=coord(); b=coord()
    if rnd.random()<0.5: b=a*(1+mpf(2)**(-rnd.uniform(0,30)))
    if a==b or max(a,b)>1 or u>=1: continue
    w=level(); t=mpf(rnd.random()); m=t*a+(1-t)*b; d=yb(u,m,w)-t*yb(u,a,w)-(1-t)*yb(u,b,w)
    if d<-mpf(10)**(-mp.dps+30): bad[0]+=1; worst[0]=min(worst[0],d); 
    # exactness at u=1
    v=coord()
    if v<1:
        d=abs(Y(mpf(1),v,w)-(1-T0*(1-v)))
        if d>mpf(10)**(-mp.dps+30): bad[1]+=1
    # diagonal
    t=coord(); p=mpf(2)**(-rnd.uniform(0,2.1*E)); wp=w_of_p(p)
    if t<1 and Y(t,t,wp)<kap*p: bad[2]+=1; worst[2]=min(worst[2],Y(t,t,wp)-kap*p)
    # jumps on horizontal lines
    v=coord(); up=coord(); um=coord()
    if rnd.random()<0.5: um=up*(1-mpf(2)**(-rnd.uniform(0,20)))
    q=yb(up,v,mpf(1))
    if q>0 and v<1:
        wq=w_of_p(q); d=yb((up+um)/2,v,mpf(1))-(q+yb(um,v,wq))/2
        bad[4]+=1
        if d<-mpf(10)**(-mp.dps+30): bad[3]+=1; worst[3]=min(worst[3],d); print("jump",mp.nstr(up,5),mp.nstr(um,5),mp.nstr(v,5),mp.nstr(d/q,5))
print("violations: concavity %d, u=1 %d, diagonal %d, jumps %d (of %d tested)"%tuple(bad), [mp.nstr(x,5) for x in worst])
