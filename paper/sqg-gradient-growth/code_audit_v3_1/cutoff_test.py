# Curated by Paata Ivanisvili
# Paper audit v3_1, new version: numerical test of Lemma 6.2 (evidence only).  Model: psi = sin(ax) sin(y) (s, b -> 0), u = u_c + v with
# |v|, |v.grad psi| <= beta (beta plays the role of C b log(1/kappa)), v_2 = 0 on y in 2 pi Z.  Separation of scales as in the paper:
# beta << a0/L, beta << Y0, x_1(T_1) << 1.  D_t chi is evaluated with the most harmful v at every point.
import numpy as np
import sys
speed=float(sys.argv[1]) if len(sys.argv)>1 else 1.05        # factor of lam0 in y_1, x_1: 1+eps in the paper; < 1 is the control
a=0.75; lam0=a; eps=speed-1; L=60.0; r1=0.02; s=1.0                    # s only fixes a_2; psi<=s/16 is the support of chi_out
beta=1e-10; Y0=3e-8; a0=1e-7; C2=60.0
def sm(t): t=np.clip(t,0,1); return t**3*(10-15*t+6*t*t)
def dsm(t): m=(t>0)&(t<1); return np.where(m,30*t**2*(1-t)**2,0.0)
c0=lambda r:1-sm(np.abs(r)-1); dc0=lambda r:-np.sign(r)*dsm(np.abs(r)-1)   # chi^0: 1 on [-1,1], 0 outside [-2,2]
c1=sm; dc1=dsm
t1=np.log(r1/(2*Y0))/((1+eps)*lam0); T1=min(L,t1+np.log(0.05*r1/(C2*a0))/((1+eps)*lam0)); print('t1=%.2f T1=%.2f x1(T1)=%.4f'%(t1,T1,C2*a0/r1*np.exp((1+eps)*lam0*(T1-t1))))
per=2*np.pi/a
def terms(x,y,t):
    xr=(x+per/2)%per-per/2; psi=np.sin(a*x)*np.sin(y); px=a*np.cos(a*x)*np.sin(y); py=np.sin(a*x)*np.cos(y)
    uc=(py,-px); d2=np.minimum(y,2*np.pi-y); sd=np.where(y<np.pi,1.0,-1.0)
    dX=(xr%per)-per/2; X=np.abs(dX); sX=np.sign(dX)
    a1=(1+t/L)*a0; a2=(2-t/L)*s/64; y1=Y0*np.exp((1+eps)*lam0*t); x1=C2*a0/r1*np.exp((1+eps)*lam0*np.maximum(t-t1,0)); x1p=np.where(t>t1,(1+eps)*lam0*x1,0)
    eta=1-sm(t-t1); etap=-dsm(t-t1)
    # each chi_i as value, time derivative at fixed z, gradient
    r=psi/a1; ch1=1-c0(r); g=-dc0(r)/a1; C1=(ch1,-g*r*a0/L,g*px,g*py)
    q=2*d2/y1-1; C2_=(eta*c1(q),etap*c1(q)+eta*dc1(q)*(-2*d2/y1)*(1+eps)*lam0,0*x,eta*dc1(q)*2/y1*sd)
    q1=2*X/x1-1; q2=2*d2/r1-1; C3=(c1(q1)*c1(q2),dc1(q1)*(-2*X/x1**2*x1p)*c1(q2),dc1(q1)*2/x1*sX*c1(q2),c1(q1)*dc1(q2)*2/r1*sd)
    A=c0(xr/r1); B=c1(2*y/Y0-1); D=c0(y/r1); C4=(A*B*D,0*x,dc0(xr/r1)/r1*B*D,A*(dc1(2*y/Y0-1)*2/Y0*D+B*dc0(y/r1)/r1))
    ro=psi/a2; Co=(c0(ro),dc0(ro)*ro*(s/64/L)/a2,dc0(ro)/a2*px,dc0(ro)/a2*py)
    prod=np.ones_like(x); 
    for c in (C1,C2_,C3,C4): prod=prod*(1-c[0])
    tot=[ (1-prod)*Co[k] for k in (1,2,3)]
    for i,c in enumerate((C1,C2_,C3,C4)):
        o=np.ones_like(x)
        for j,e in enumerate((C1,C2_,C3,C4)):
            if j!=i: o=o*(1-e[0])
        for k in range(3): tot[k]=tot[k]+Co[0]*c[k+1]*o
    chi=Co[0]*(1-prod); Dc=tot[0]+uc[0]*tot[1]+uc[1]*tot[2]
    # worst v: |v|<=beta, |v.grad psi|<=beta/ (nothing else): sup of v.grad chi <= beta*|grad chi| (over-estimate)
    return chi,Dc,beta*np.hypot(tot[1],tot[2]),psi
rng=np.random.default_rng(1); worst=-1e9; tested=0; bad=0; Z=[]
for block in range(60 if speed>1 else 6):
    n=400000; t=rng.uniform(0,T1,n); lg=lambda lo,hi:10**rng.uniform(np.log10(lo),np.log10(hi),n)
    dx=lg(1e-9,per/4); dy=lg(1e-9,np.pi/2); ix=rng.integers(0,2,n); iy=rng.integers(0,3,n); sg=rng.choice([-1,1],n); sh=rng.choice([-1,1],n)
    x=ix*per/2+sg*dx; y=iy*np.pi+sh*dy; m=(y>1e-10)&(y<2*np.pi-1e-10); x,y,t=x[m],y[m],t[m]
    if block%3==0:                                                   # aim at the transition zones
        k=rng.integers(0,5,len(x)); y1=Y0*np.exp((1+eps)*lam0*t); x1=C2*a0/r1*np.exp((1+eps)*lam0*np.maximum(t-t1,0)); u=rng.uniform(.4,2.1,len(x))
        y=np.where(k==0,np.minimum(u*y1,3),np.where(k==1,u*r1,np.where(k==2,u*Y0,y))); x=np.where(k==3,per/2+rng.choice([-1,1],len(x))*np.minimum(u*x1,1),np.where(k==4,rng.choice([-1,1],len(x))*u*r1,x))
    chi,Dc,pert,psi=terms(x,y,t); w=Dc+pert; tested+=len(x); i=np.argmax(w)
    b_=w>1e-9; bad+=int(b_.sum()); worst=max(worst,float(w.max()))
    if b_.any(): Z.append((x[i],y[i],float(t[i]),float(Dc[i]),float(pert[i])))
print('points',tested,' max of D_t chi (worst v):',worst,' number > 1e-9:',bad)
for z in Z[:5]: print('  at',z)
# the set where chi=1 must contain |x|<=r1, Y0<=y<=2pi-r1
x=rng.uniform(-r1,r1,400000); y=np.where(rng.random(400000)<.5,10**rng.uniform(np.log10(Y0),np.log10(1.0),400000),rng.uniform(1,2*np.pi-r1,400000)); t=rng.uniform(0,T1,400000)
print('min chi on |x|<=r1, Y0<=y<=2pi-r1:',float(terms(x,y,t)[0].min()))
