# Curated by Paata Ivanisvili
# End-to-end numerical test of Proposition 5.7 with the functions of the data file (double precision, not rigorous):
#   gamma Q[m] = int t^a (first line of (5.6)),   0 = int t^a (second line of (5.6)),
# for measures m with Gaussian densities with centres on the axis. The left side is an integral over R^3 computed from (4.15) only,
# the right sides are integrals over the half-space of R^4 (polar coordinates about the pole and about 0, partition of unity).
import sys, numpy as np
from math import gamma as Gam, pi
from multiprocessing import Pool
FN='/tmp/mr/run/cert_S_1333_1400.txt'
L=[l.split() for l in open(FN).read().split('\n')[1:] if l.strip()]
PAR=list(map(int,L[0])); SM,HH=int(L[1][0])/1e6,int(L[1][1])/1e6; T=[(l[0],)+tuple(map(int,l[1:])) for l in L[2:]]
def setup(s):
    d=s-1.4; sp,l,m=[(PAR[1+2*i]+PAR[2+2*i]*d)/1000 for i in range(3)]; E={}
    for t in T: E.setdefault((t[0],t[1]),[]).append(((t[9]+t[10]*(s-SM)/HH)*1e-9,(t[2]+t[3]*d)/1e3,(t[4]+t[5]*d)/1e3,(t[6]+t[7]*d)/2e3,t[8]))
    return sp,l,m,E
def terms(E,lr,lp,lg,h,Pp,p2,g):
    """sum f, P.grad f, p.grad f for the terms c rho^a |p|^b g^e h^k, h=|p|^2-1; Pp=P.p"""
    f=0*lr; a=0*lr; b=0*lr; rho2=np.exp(2*lr)
    for c,x,y,e,k in E:
        v=c*np.exp(x*lr+y*lp+e*lg); w=v*h**k; f+=w; u=y/p2+e/g; dk=2*k*v*h**(k-1) if k>0 else 0.0
        a+=w*(x+u*Pp)+dk*Pp; b+=w*(x*Pp/rho2+u*p2)+dk*p2
    return f,a,b
def grads(E,lr,lp,lg,p2,g):
    """sum f and the coefficients (cP,cp) of grad f = cP P + cp p, k=0"""
    f=0*lr; A=0*lr; B=0*lr; r2=np.exp(2*lr)
    for c,x,y,e,k in E: v=c*np.exp(x*lr+y*lp+e*lg); f+=v; A+=v*x/r2; B+=v*(y/p2+e/g)
    return f,A,B
V=np.arange(-46,78,0.4); EV=np.exp(V)
def pot(sp,G,y1,r,t):
    """U and its derivatives in y1, r, t for m = sum of Gaussians (c,q,tau), from the integral over lambda"""
    U=0*y1; U1=0*y1; Ur=0*y1; Ut=0*y1; k=0.4/((sp-1)*Gam((sp-1)/2))
    for c,q,tau in G:
        S=(y1-q)**2+r*r; lam=EV[None,:]/(S+t*t+tau*tau)[:,None]; D=1/(1+2*lam*tau*tau); w=lam**((sp-1)/2)*D**1.5*np.exp(-lam*(t*t)[:,None]-lam*D*S[:,None])
        U+=c*k*w.sum(1); x=-2*c*k*(w*lam*D).sum(1); U1+=x*(y1-q); Ur+=x*r; Ut+=-2*c*k*t*(w*lam).sum(1)
    return U,U1,Ur,Ut
def funcs(s,sp,l,m,E,lr,lp,lg,h,p2,g,pole):
    """h1, H, hh=h0-n0 rho^{-s-1}, gradients as (P,p) coefficients; |p|^l-1 without cancellation"""
    n0=1-(sp-s)/2; H,HA,HB=grads(E[('H',0)] if ('H',0) in E else E[('H',1)],lr,lp,lg,p2,g)
    # H0(p)=|p|^{l-s-1}H(p/|p|^2): every term rho^x |p|^y g^e becomes rho^x |p|^{-x-y-2e+l-s-1} g^e
    E0=[(c,x,-x-y-2*e+l-s-1,e,k) for c,x,y,e,k in (E[('H',0)] if ('H',0) in E else E[('H',1)])]
    H0,A0,B0=grads(E0,lr,lp,lg,p2,g); r2=np.exp(2*lr); rs=np.exp(-(s+1)*lr); em=np.expm1(l*lp); hh=n0*em*rs+H0; A=-(s+1)*n0*em*rs/r2+A0; B=n0*l*np.exp(l*lp)*rs/p2+B0
    return n0,H,HA,HB,hh,A,B
def coords(center,Lz,om):
    z=np.exp(Lz); C,S=np.cos(om),np.sin(om)
    if center==0: p1=1+z*C; p2_=z*S; h=2*z*C+z*z; pp=1+h; pp=np.maximum(pp,1e-300); lr=Lz; lp=.5*np.where(np.abs(h)<.5,np.log1p(np.maximum(h,-1+1e-300)),np.log(pp)); r2=z*z
    else: p1=z*C; p2_=z*S; pp=z*z; h=pp-1; lp=Lz; e=-2*z*C+z*z; r2=np.maximum(1+e,1e-300); lr=.5*np.where(np.abs(e)<.5,np.log1p(np.maximum(e,-1+1e-300)),np.log(r2))
    return p1,p2_,h,pp,lr,lp,np.log1p(pp)-np.log(2.),(1+pp)/2
def part(center,lr,lp,k=8): x=np.clip(k*(lr-lp),-700,700); return 1/(1+np.exp(x)) if center==0 else 1/(1+np.exp(-x))
def half(a):
    s,G,center,Lz,om,wom,xi,wxi=a; sp,l,m,E=setup(s); aa=sp-3; N=sp+1; c=pot(sp,G,np.array([1.]),np.array([0.]),np.array([0.]))[0][0]
    O,X=np.meshgrid(om,xi,indexing='ij'); W2=np.outer(wom,wxi).ravel(); O=O.ravel(); X=X.ravel(); LL=np.full(O.size,Lz); p1,q,h,pp,lr,lp,lg,g=coords(center,LL,O); v=X**5; t=q*v; r=q*np.sqrt(np.maximum(1-v*v,0))
    U,U1,Ur,Ut=pot(sp,G,p1,r,t); n0,H,HA,HB,hh,A,B=funcs(s,sp,l,m,E,lr,lp,lg,h,pp,g,center==0); rho=np.exp(lr); P1=p1-1
    PU=P1*U1+r*Ur+t*Ut; pU=p1*U1+r*Ur+t*Ut; gU=U1**2+Ur**2+Ut**2; ch=1/np.sqrt(1+rho**2); W=U-c*ch; Pp=pp-p1 if center==1 else np.exp(2*lr)+P1
    PW=PU+c*rho**2*ch**3; pW=pU+c*Pp*ch**3
    q1=(s+1)*np.exp(-(s+1)*lr)*((PU-n0*(U-c))/rho)**2+H*gU+U*(HA*PU+HB*pU)-c*(A*PU+B*pU); q2=0*q1
    for ty in 'ABC':
        fP,aP,_=terms(E.get((ty,1),[]),lr,lp,lg,h,Pp,pp,g); fp,_,bp=terms(E.get((ty,0),[]),lr,lp,lg,h,Pp,pp,g); dv=N*(fP+fp)+aP+bp; FW=fP*PW+fp*pW
        q2+= 2*W*FW+dv*W*W if ty=='A' else 2*c*FW+2*c*dv*W if ty=='B' else c*c*dv
    ms=np.exp(4*Lz)*np.sin(O)**2*2*pi*5*X**4*np.exp(aa*np.log(np.maximum(t,1e-300)))*part(center,lr,lp)*W2
    return (ms*q1).sum(),(ms*q2).sum(),(ms*np.abs(q2)).sum(),(ms*(q1+q2)).min()
def direct(s,G,dl=.05,no=80):
    sp,l,m,E=setup(s); x,w=np.polynomial.legendre.leggauss(no); om=(x+1)*pi/2; w=w*pi/2; c=pot(sp,G,np.array([1.]),np.array([0.]),np.array([0.]))[0][0]; tot=0
    for center in (0,1):
        for Lz in np.arange(-40,6,dl):
            p1,q,h,pp,lr,lp,lg,g=coords(center,np.full(no,Lz),om); u,u1,ur,_=pot(sp,G,p1,q,0*q); n0,H,HA,HB,hh,A,B=funcs(s,sp,l,m,E,lr,lp,lg,h,pp,g,center==0); rs=np.exp(-(s+1)*lr)
            d=sum(cc*(2*pi*tau**2)**-1.5*np.exp(-((p1-q0)**2+q*q)/(2*tau**2)) for cc,q0,tau in G)
            f=-rs*((p1-1)*u1+q*ur)+n0*rs*(u-c)+H*u-hh*c; tot+=(np.exp(3*Lz)*2*pi*np.sin(om)*d*f*part(center,lr,lp)*w).sum()*dl
    return tot,c
if __name__=='__main__':
    dl=float(sys.argv[1]) if len(sys.argv)>1 else .1; no=int(sys.argv[2]) if len(sys.argv)>2 else 48; nx=int(sys.argv[3]) if len(sys.argv)>3 else 24
    x,w=np.polynomial.legendre.leggauss(no); om=(x+1)*pi/2; wom=w*pi/2; x,w=np.polynomial.legendre.leggauss(nx); xi=(x+1)/2; wxi=w/2
    tests=[(1.37,[(1.,-1.,.5)]),(1.4,[(1.,2.,.6),(.5,-.7,.4)]),(1.333,[(1.,.3,.7),(-.8,1.6,.5)]),(1.36,[(1.,1.,.5)]),(1.39,[(1.,.5,3.)])]
    with Pool(8) as pool:
        for s,G in tests:
            Q,c=direct(s,G); sp=setup(s)[0]; ga=pi**1.5*Gam((sp-2)/2)/Gam((sp+1)/2); jobs=[(s,G,ce,Lz,om,wom,xi,wxi) for ce in (0,1) for Lz in np.arange(-32,100,dl)]
            R=np.array(pool.map(half,jobs,chunksize=8)); I1,I2,I2a=R[:,:3].sum(0)*dl
            print('s=%.3f'%s,G,'c=%.5f'%c,'gamma*Q=%.9g'%(ga*Q),'first line %.9g'%I1,'second line %.2e (absolute integral %.3g)'%(I2,I2a),'rel.diff %.1e'%(I1/(ga*Q)-1),'Q/c^2=%.4g'%(Q/c**2),flush=True)
