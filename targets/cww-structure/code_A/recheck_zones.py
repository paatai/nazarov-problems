# Curated by Paata Ivanisvili
"""Independent floating point re-check (NOT rigorous) of the inequalities (Z1),(Z2),(Z4)-(Z12) of constructor_A.md in the zones i = 0,1,2,3.
It does not use zonelib.py or cert_zones.py: plain unscaled formulas in double precision, the contact chain with 50 digits, the functions
lambda_i near a_i as polynomials.  Printed are the numerical margins; they are larger than the certified lower bounds in cert_zones_output.txt.
"""
import sys, numpy as np
from math import sqrt, exp, log, pi, erfc, log1p, expm1
from scipy.optimize import brentq
from numpy.polynomial import polynomial as Po
from mpmath import mp, mpf
import mpmath as mm
mp.dps=50
S3=mm.sqrt(3)
def mM(a,b): return (a+b)/mm.sqrt(4+(b-a)**2)
def mR(a,b):
    h=(b-a)/2; d=1+h*h; return mm.log(1-a*h)-mpf(3)/2*mm.log(d)+(b*b-mM(a,b)**2)/2
def mg(a,b): return mR(a,b)-mR(b,a)
def mPhi(x): return mm.sqrt(mm.pi/2)*mm.erfc(x/mm.sqrt(2))
def mpsi(a,b): return (mPhi(a)+mPhi(b))/2-mPhi(mM(a,b))
# contact chain: z_j by backward solution with sweeps
N=9
z=[mpf('1.1227')]+[mpf('0.9117'),mpf('0.8290'),mpf('0.8059'),mpf('0.8008')]+[mpf('0.79975'),mpf('0.79953'),mpf('0.79949'),mpf('0.799483'),mpf('0.7994818')]
for sweep in range(30):
    a=[mpf(1)]
    for j in range(N+1): a.append(mM(a[j],a[j]+2*(S3-a[j])*z[j]))
    ch=0
    for j in range(N-1,-1,-1):
        t=mg(a[j+1],a[j+1]+2*(S3-a[j+1])*z[j+1]); f=lambda zz:mR(a[j],a[j]+2*(S3-a[j])*zz)-t
        new=mm.findroot(f,(z[j],z[j]+mpf('1e-6')),tol=1e-60,verify=False,maxsteps=60); ch=max(ch,abs(new-z[j])); z[j]=new
    if ch<mpf(10)**-20: break
a=[mpf(1)]
for j in range(N+1): a.append(mM(a[j],a[j]+2*(S3-a[j])*z[j]))
b=[a[j]+2*(S3-a[j])*z[j] for j in range(N+1)]
V=[None]*(N+2); V[N]=mpf('0.081973')*mm.exp(mpf(-3)/2)*(S3-a[N])**5
for j in range(N-1,-1,-1): V[j]=2*mpsi(a[j],b[j])+2*V[j+1]
print("sweeps",sweep," T:",[mm.nstr(S3-a[j],12) for j in range(5)]," c_*=",mm.nstr(1/(2*(mPhi(mpf(1))-V[0])),15))
s3=float(S3); ph=lambda x:exp(-x*x/2)
Phi=lambda x: sqrt(pi/2)*erfc(x/sqrt(2))
M=lambda a,b:(a+b)/sqrt(4+(b-a)**2)
def R(a,b):
    h=(b-a)/2; d=h*h; return log1p(-a*h)-1.5*log1p(d)+(b*b-(a+h)**2/(1+d))/2
P=lambda a,b:R(b,a)
g=lambda a,b:R(a,b)-R(b,a)
psi=lambda a,b:(Phi(a)+Phi(b))/2-Phi(M(a,b))
PAR={0:(1.03,1.112,1.0915,0.93,0.0045,1.10,1.10),1:(0.765,0.893,0.838,0.71,0.0022,0.85,0.84),2:(0.685,0.815,0.742,0.635,0.0012,0.76,0.745),3:(0.665,0.795,0.712,0.61,0.0010,0.735,0.715)}
def partner(x,a):
    """b with M(a,b) = x"""
    s=(x-a*sqrt(max(0.0,1+a*a-x*x)))/(1+a*a); return (x+s)/sqrt(1-s*s)
zones={}
lamp=None; Vp=None; K=None; eps=0.0
for i in range(4):
    zm,zL,zrho,zc,zeta,yh,yq=PAR[i]
    ai=float(a[i]); T=float(S3-a[i]); T1=float(S3-a[i+1]); ai1=float(a[i+1]); Vs=float(V[i]); zs=float(z[i])
    u4=T**4; u5=ph(s3)*T**5; Lam=float(mg(a[i],b[i]))/u4; rat=T1/T
    lam_i=(lambda x:Po.polyval(x-ai,lamp)) if i else None
    def Vi(x):
        if i==0: return Vs
        t,w=np.polynomial.legendre.leggauss(12); x_=ai+(x-ai)*(t+1)/2
        return Vs-(x-ai)/2*sum(ww*ph(xx)*(-expm1(-lam_i(xx))) for xx,ww in zip(x_,w))
    B=lambda zz: s3-T*(1-2*zz)
    def curve(zz):
        bb=B(zz)
        aa=1.0 if i==0 else brentq(lambda x:lam_i(x)-g(x,bb),ai-1.6*eps*T,ai+1.6*eps*T,xtol=1e-15)
        return aa,bb,M(aa,bb),R(aa,bb),0.5*Vi(aa)-psi(aa,bb)
    def kap(zz,e=2e-5):
        c1=curve(zz-e); c2=curve(zz+e); return (c1[3]-c2[3])/(c2[2]-c1[2])
    kk=[(zz,kap(zz)/T**3) for zz in np.linspace(zm+3e-5,zs+zeta-3e-5,160)]
    k0=min(k for _,k in kk)
    Kn=min(kap(zz)/T1**3 for zz in np.linspace(zs-zeta,zs+zeta,15)); Kx=max(kap(zz)/T1**3 for zz in np.linspace(zs-zeta,zs+zeta,15)); en=0.47/Kn
    print("--- zone %d: T=%.8f Lambda=%.6f V*=%.6f | k0=%.4f K_next in [%.2f,%.2f]"%(i,T,Lam,Vs/u5,k0,Kn,Kx))
    cm,cL,cr=curve(zm),curve(zL),curve(zrho); th=lambda x:(s3-x)/T
    print("  theta,lam: J^- %.4f %.4f | rho %.4f %.4f V %.5f | J^L+ %.4f %.4f"%(th(cm[2]),cm[3]/u4,th(cr[2]),cr[3]/u4,cr[4]/u5,th(cL[2]),cL[3]/u4))
    l=lambda lam:-expm1(-lam)
    def Sl(q,r):
        s=0;m=q;f=2.
        for j in range(12): s+=f*psi(r,m); f*=2; m=M(r,m)
        return s
    def S(x):
        s=0;m=ai;f=2.
        for j in range(12): s+=f*psi(m,x); f*=2; m=M(m,x)
        return s
    Lp=0
    for zz in np.linspace(zm,zL,60):
        c=curve(zz)
        for r in ([1.0] if i==0 else np.linspace(ai,ai+eps*T,8)):
            v=(Vs-c[4]+Sl(c[2],r)+(0 if i==0 else 0.02*u5/K))/(Phi(r)-Phi(c[2])); Lp=max(Lp,-log(1-v)/u4)
    W=(-Vs+cm[4]+l(cm[3])*(Phi(ai)-Phi(cm[2]))+exp(-cm[3])*S(cm[2]))/u5
    best=9
    zz_=np.array([q for q,_ in kk]); k_=np.array([q for _,q in kk])
    for zz in np.linspace(zrho,zL,80):
        c=curve(zz); x=c[2]; kb=k_[(zz_>=zz-(zL-zrho)/40)&(zz_<=zL+(zL-zrho)/40)].min()*exp(-cr[3])*T**3
        gain=0;m=ai;f=2.
        for j in range(10):
            ds=np.linspace(0,cL[2]-x,120)
            gain+=f*max(psi(m,x+d)-psi(m,x)-0.25*kb*d*d*ph(s3) for d in ds); f*=2; m=M(m,x)
        corr=0 if i==0 else (Lam-c[3]/u4)**2/(2*K)*u5*ph(ai)/ph(s3)
        Xi=(Vs-corr-c[4]-S(x)-gain-l(c[3])*(Phi(ai)-Phi(x)))/u5
        if Xi<best: best=Xi; zb=zz
    print("  (Z4) %.6f at z=%.4f   (Z5) Lambda'=%.5f   (Z6) %.5f   (Z7) %.4f<%.4f"%(best,zb,Lp,W,cL[3]/u4+max(R(s3-T*t,cL[2]) for t in np.linspace(th(cL[2]),1+eps,200))/u4,cr[3]/u4))
    pts=[]
    for q in range(9):
        c=curve(zL+(zm-zL)*q/8); pts.append((c[2],c[4]))
    xh=curve(yh); p12=M(ai,xh[2]); v12=(Vs+xh[4])/2-psi(ai,xh[2]); xq=curve(yq); p34=M(p12,xq[2]); v34=(v12+xq[4])/2-psi(p12,xq[2]); p14=M(ai,p12); v14=(Vs+v12)/2-psi(ai,p12)
    pts+=[(p34,v34),(p12,v12),(p14,v14),(ai,Vs)]
    X_=np.array([p[0] for p in pts]); F_=np.array([Phi(p[0]) for p in pts]); V_=np.array([p[1] for p in pts])
    def Vup(x):
        f=Phi(x); r=1e9
        for k in range(len(pts)):
            if X_[k]<=x: r=min(r,V_[k])
            for q in range(k+1,len(pts)):
                if X_[q]<=x<=X_[k]: r=min(r,V_[k]+(V_[q]-V_[k])*(f-F_[k])/(F_[q]-F_[k]))
        return r
    cor=0 if i==0 else Lam**2/(2*K)*u5*ph(ai)/ph(s3)
    Vlow=lambda x:Vs-cor-l(Lp*u4)*(Phi(ai)-Phi(max(x,ai)))
    w8=9
    for zz in np.linspace(zc,zm,150):
        c=curve(zz); tan=cr[4]+l(cr[3])*(Phi(c[2])-Phi(cr[2]))
        bd=min((v0-tan)/(Phi(x0)-Phi(c[2])) for x0,v0 in pts[-4:-1] if (c[2]-x0)/T>0.02)
        q=(l(c[3])-bd)/u4
        if q<w8: w8=q; z8=zz
    w9=9
    for zz in np.linspace(0.5,zc,150):
        c=curve(zz); q=(Vi(c[0])-2*Vup(c[2])-2*psi(c[0],c[1]))/u5
        if q<w9: w9=q; z9=zz
    print("  (Z8) %.6f at %.4f   (Z9) %.6f at %.4f   (Z8b) %s"%(w8,z8,w9,z9,all(curve(q)[3]<0 for q in np.linspace(zs+zeta,zs+0.05,40)) and R(ai+eps*T,B(zs+0.05))<0 and R(ai-eps*T,B(zs+0.05))<0))
    w10=9;cnt=0
    for t in np.linspace(th(cr[2]),1,160):
        x=s3-T*t
        for zz in np.linspace(0.5,1.15 if i==0 else 1.02,260):
            bb=s3-T*t*(1-2*zz); r=R(x,bb)/u4
            if r<0: break
            G=g(x,bb)/u4
            if G<cr[3]/u4 or G>Lp: continue
            m=M(x,bb)
            if m>s3: continue
            cnt+=1; q=(Vlow(x)-2*Vup(m)-2*psi(x,bb))/u5
            if q<w10: w10=q; ab=(t,zz)
    w11=9;bad=0
    for t in np.linspace(th(cr[2]),1+eps,120):
        x=s3-T*t
        for tb in np.linspace(0,th(cL[2]),60):
            y=s3-T*tb; lb=(float(mg(a[i+1],b[i+1]))/u4 if tb<rat else cL[3]/u4); m=M(x,y)
            c1=cr[3]/u4-g(x,y)/u4-lb if (i or t<1) else -1; c2=(cr[3]/u4-R(x,y)/u4-lb) if m<cr[2] else -1
            c3=(Vlow(x)-2*Vup(m)-2*psi(x,y))/u5 if m<cr[2] else -1
            q=max(c1,c2,10*c3); bad+=(q<=0)
            if q<w11: w11=q; cd=(t,tb)
    w12=9
    for zz in np.linspace(zrho,zs-zeta/2,200):
        c=curve(zz)
        if th(c[2])<rat*(1+en): continue
        G=max(g(c[2],s3-(s3-c[2])*(1-2*q)) for q in np.linspace(0.02,1.02,120)); w12=min(w12,(c[3]-G)/u4-0.16*rat**4)
    print("  (Z10) %.6f at (%.3f,%.3f), %d points   (Z11) violations %d, weakest %.5f at (%.3f,%.3f)   (Z12) %.6f"%(w10,*ab,cnt,bad,w11,*cd,w12))
    xa=[1.0,1.0+1e-13] if i==0 else np.linspace(ai-eps*T,ai+eps*T,200)
    cb=[curve(q) for q in np.linspace(zm,zL,400)]
    zones[i]=dict(T=T,A=(np.array(xa),np.array([0.0,0.0]) if i==0 else np.array([lam_i(x) for x in xa])),B=(np.array([c[2] for c in cb]),np.array([c[3] for c in cb])))
    # next zone: lambda_{i+1} on its window as a polynomial
    hw=1.8*en*T1; no=np.cos(np.pi*(2*np.arange(11)+1)/22)*hw; L=[]
    for t in no:
        zz=brentq(lambda q:curve(q)[2]-(ai1+t),zs-2.5*zeta,zs+2.5*zeta,xtol=1e-15); L.append(curve(zz)[3])
    lamp=Po.polyfit(no/hw,np.array(L),8)/hw**np.arange(9); K=Kn; eps=en
