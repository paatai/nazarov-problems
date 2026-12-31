# Curated by Paata Ivanisvili : numerical test of the formulas of Lemma lem:crude
import gmpy2, random, sys, time
from gmpy2 import mpfr, log, sqrt, exp
Lam=int(sys.argv[1]); C0=float(sys.argv[2]); C1=float(sys.argv[3]); NT=int(sys.argv[4]); random.seed(int(sys.argv[5]))
gmpy2.get_context().precision=9*Lam; gmpy2.get_context().emin=-2**40; gmpy2.get_context().emax=2**40
R=mpfr; l2=log(R(2)); two=R(2)
de=two**(-Lam); ka=de/Lam; ell=log(R(Lam)); eps=C0*ell/Lam; rho=ka; b=(1+5*de)/l2; L0=log(1/ka); M=2*L0+2
las=(1+eps)**6/(1-eps); mus=(1+eps)**3/(1-eps); cs=las/12; us=eps**2/8
psi=lambda u: 2/eps*min(u,us)
g1=lambda u:(u-u**4)/12
A=lambda u:u*(1-u)
def Gs(u,nu):
    s=sqrt(2*nu)
    if s<=u: return g1(u)-A(u)*nu+(1-u)*nu*nu
    if s<=1: return u/12*(1-s)**3*(1+3*s)
    return R(0)
def G(u,nu):
    r=las*Gs(u,nu/mus); d=psi(u)-nu
    if d>0: r+=eps/2*(1-u)*d*d
    return r
def h2(u): return eps*u*u/2+4/eps*(u*u/2 if u<us else us*u-us*us/2)
def h3(u): return h2(u)-eps/2*(1-u)*psi(u)**2
taus=(cs+h2(R(1)))*de**2; T0=1+taus
def RR(u,v):
    if u<=0 and v<=0: return R(0)
    if v>u: u,v=v,u
    if v<=0: return G(u,-v/de)-cs*u-h2(u)
    return -cs*u**4-h3(u)-h3(v)+u*h3(v)
phi=lambda x:x*log(x)-x+1
phs=lambda x:x-1-log(x)
def xi(p):
    if p<=0: return R(1)
    P=p/((1-C1*ka)*b*rho**2); x=1+sqrt(2*P) if P<1 else P+1+log(P+1)
    for _ in range(200):
        d=(phs(x)-P)/(1-1/x); x2=x-d
        if x2<=1: x2=(x+1)/2
        if abs(x2-x)<=abs(x)*two**(-8*Lam): x=x2; break
        x=x2
    return x
def Ph(w,x): # Phi_xi
    y=w/rho**2
    return rho**2*(phi(y) if y>=x else phi(x)+log(x)*(y-x))
iota=lambda u:min(R(1),1-u)
def BB(u,v):
    if u>=0 and v>=0: return T0*u*v
    if v>u: u,v=v,u
    return T0*(u-v)*v/(1-v)
def Y(u,v,x):
    up=max(u,R(0)); vp=max(v,R(0))
    return BB(u,v)+de**2*RR(u,v)+ka*b*iota(u)*iota(v)*(M*up*vp-Ph((up+rho)*(vp+rho),x))
def Yb(u,v,x):
    t=1-T0*abs(u-v)
    if max(u,v)>=1: return t
    return min(t,Y(u,v,x))
def rnd():
    k=random.random()
    if k<.25: return R(random.random())
    if k<.35: return R(1)-two**(-random.random()*2*Lam)
    if k<.75: return two**(-random.random()*2.6*Lam)
    if k<.85: return de*R(random.random()*3)
    if k<.95: return two**(-random.random()*12)
    return 1+R(random.random())
def rs():
    x=rnd(); return -x if random.random()<.45 else x
bad=0; mn=None; t0=time.time(); nj=0
one=R(1)
# diagonal, concavity, jumps
for t in range(NT):
    # diagonal
    p=min(one,rnd()) ; x=xi(p); w=rnd(); w=min(w,one)
    if random.random()<.3: w=-w
    d=Yb(w,w,x)-ka*p
    if d<0: bad+=1; print('diag',float(w) if abs(w)>1e-300 else w.__format__('.3e'),float(log(p)/l2) if p>0 else 0,d.__format__('.3e'))
    # concavity on a random segment
    a,c=rs(),rs(); s=R(random.random()) if random.random()<.5 else R(.5); e=rs()
    m=s*a+(1-s)*c; d=Yb(m,e,x)-s*Yb(a,e,x)-(1-s)*Yb(c,e,x)
    if d<-abs(two**(-8*Lam)): bad+=1; print('conc',a.__format__('.4e'),c.__format__('.4e'),e.__format__('.4e'),'p',p.__format__('.3e'),d.__format__('.3e'))
    # jump
    e,zp=abs(rnd()),abs(rnd())
    zm=rs() if random.random()<.6 else zp*R(random.random()*1.2)
    x0=one; q=Yb(zp,e,x0)
    if q>0:
        nj+=1; d=Yb((zp+zm)/2,e,x0)-q/2-Yb(zm,e,xi(q))/2
        if d<-abs(two**(-7*Lam)): bad+=1; print('jump',zp.__format__('.4e'),zm.__format__('.4e'),e.__format__('.4e'),'q',q.__format__('.3e'),d.__format__('.3e'))
    if bad>12: break
print('Lam',Lam,'eps',float(eps),'tests',t+1,'jumps',nj,'bad',bad,'time',round(time.time()-t0,1))
