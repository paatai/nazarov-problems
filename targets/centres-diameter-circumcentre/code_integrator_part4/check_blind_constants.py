# Curated by Paata Ivanisvili
# Integrator's check of the explicit numbers in Sections 5 and 6 of blind_reconstruction_part4.md, and an independent numerical test (no proof) of (F1), (F2), (F3), (C3):
# Lam(eps,a,eta,kap) = supremum of the means of a s+eta r for the density r^2 over convex sets L with [-1,kap]x{0} in L in {r>=0, s^2+r^2<=1+2 eps r}, computed with Lemma P.
import numpy as np
from math import *
c4=.689641; bad=[]
def ck(name,ok):
    if not ok: bad.append(name)
def Phi(c0,eps,a,eta,kap):
    rho=sqrt(1+eps*eps); lq,lp=-a,a*kap; gq,gp=1.25*c0-lq/4,1.25*c0-lp/4; t0=atan2(a,eta); N=rho*hypot(a,eta); f=lambda g:acos(min(1,max(-1,(g-eta*eps)/N))) if (g-eta*eps)<N else None
    A,B=f(gq),f(gp)
    if A is None or B is None: return -1.
    lim=acos(-eps/rho); t1,t2=max(t0-A,-lim),min(t0+B,lim)              # the arc from the side of q to the side of p, angle from the r-axis
    if t1>t2: return -1.
    t=np.linspace(t1,t2,1201); Y=np.c_[rho*np.sin(t),eps+rho*np.cos(t)]; Q=np.array([-1.,0]); P=np.array([kap,0.])
    b=np.vstack([Y[1:],P]); c=Y; r=np.stack([np.zeros(len(c)),c[:,1],b[:,1]],1); w=np.stack([np.full(len(c),-a-c0),a*c[:,0]+eta*c[:,1]-c0,a*b[:,0]+eta*b[:,1]-c0],1); ar=np.abs((c[:,0]-Q[0])*(b[:,1]-Q[1])-(b[:,0]-Q[0])*(c[:,1]-Q[1]))/2
    S=r.sum(1); I=0                                                      # exact integral of (linear)*(linear)^2 over a triangle
    for i in range(3): I=I+w[:,i]*(S*S+(r*r).sum(1)+2*r[:,i]*S+2*r[:,i]**2)
    return float((ar*I/60).sum())
def Lam(eps,a,eta,kap=1.):
    lo,hi=.2,1.1
    for _ in range(45):
        m=.5*(lo+hi); lo,hi=(m,hi) if Phi(m,eps,a,eta,kap)>0 else (lo,m)
    return hi
print('c_4 from Lemma P:',round(Lam(0,0,1),6))
F1=min((c4-(.1 if a<=.5 else .085)*a*a)-Lam(0,a,sqrt(1-a*a)) for a in np.r_[np.linspace(.07,.5,87),np.linspace(.5001,.9999,60)]); print('(F1) smallest reserve %.2e'%F1); ck('F1',F1>0)
F2=min(.68877-Lam(0,a,sqrt(1-a*a),k) for a in np.r_[np.linspace(.15,.9999,60),-np.linspace(.15,.9999,60)] for k in (.99499,1.)); print('(F2) smallest reserve %.2e'%F2); ck('F2',F2>0)
F3=min(.6896-Lam(.0200027,a,sqrt(1-a*a)) for a in np.linspace(.43,.9999,80)); print('(F3) smallest reserve %.2e'%F3); ck('F3',F3>0)
rng=np.random.default_rng(3); C3=9
for _ in range(1500):
    x=tan(rng.uniform(.02,.05)); a=rng.uniform(-.2,.2)*(1 if rng.random()<.7 else 0); W=sqrt(1-a*a); ph=radians(rng.uniform(0,63) if rng.random()<.5 else 63); ps=min(pi,max(0,ph+rng.normal()*.15)); C3=min(C3,.68964-(Lam(x*cos(ps),a,W*cos(ps-ph))-x*W*cos(ph)))
print('(C3) smallest reserve %.2e in 1500 random cases'%C3); ck('C3',C3>0)
# 5.4 (C2)
x=.02001; A=2*x/.77; y0=(A+sqrt(A*A+4*A))/2; ka=1/(1-A*(1+y0)); ck('5.4 h1',.1*sqrt(1+2*x*.77-.77**2)+.77<1.25*c4-.025); ck('5.4 A',A<=.05198); ck('5.4 y0',y0<=.2555); ck('5.4 kappa',ka<=1.0699); q=c4*ka/.77; ck('5.4 q',q<=.9583); ck('5.4 z',.9583*(.30+.0130)<.30 and x/1.54<=.0130)
# 6.1 to 6.4
ck('6.1 lambda',c4*cos(.05)>=.68877); ck('6.1 delta',all((1-cos((s+t)/2)/cos((t-s)/2))<=.5007*s*t for t in np.linspace(1e-3,.1,60) for s in np.linspace(1e-3,t,30)))
cot=min((cos(.05)*sqrt(1-a*a)*cos(p)-sin(.05)*abs(a))/(sqrt(1-a*a)*sin(p)) for a in np.linspace(0,.15,31) for p in np.radians(np.linspace(1,62,100))); ck('6.3',cot>=.522 and degrees(atan(1/.522))<=62.5)
lam=.68877; ck('6.4 h1',.15*sqrt(1-.72**2)+.72*sqrt(1-.15**2)<1.25*lam-.0375); ck('6.4 .0427',c4/8*pi/8+(c4+.15)*.5007/48<=.0427); X=c4/8+(c4+.15)*.5007/(8*.72**3); ck('6.4 .2271',X<=.2271); ck('6.4 .823',asin(sqrt(2*X/(c4*(1-.15**2)))*.1)/.1<.823)
# 6.5, 6.6
ck('6.5 47.2',degrees(acos(sqrt((lam**2-.15**2)/(1-.15**2))))<47.2); ck('6.5 .57',sqrt(1-.15**2)*.57+.15*sqrt(1-.57**2)<lam); k=(2-.0051)/12*(.4*lam-.2*.15*.0051); ck('6.5 .04577',k>=.04577); ck('6.5 .00742',.04577*sin(.1)/.1*.57**2/2>=.00742); ck('6.6 .1737',.00742/.0427>=.1737)
ck('6.6 a',1.737*sin(radians(42.8))**2>.165); ck('6.6 b',1.737*min(sin(p)-cos(p)*tan(radians(47.2)) for p in np.radians(np.linspace(62,90,57)))**2>.165)
print('explicit numbers of 5.4 and 6:','all right' if not [b for b in bad if b[0] in '56'] else bad)
