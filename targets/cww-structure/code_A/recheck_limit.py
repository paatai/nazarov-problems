# Curated by Paata Ivanisvili
"""Independent floating point re-check (NOT rigorous) of the inequalities (Z1),(Z2),(Z4)-(Z12) of constructor_A.md in the limit i -> infinity.
For T -> 0, in the coordinate theta = (sqrt3-x)/T: M(a,b) = (a+b)/2, R/T^4 = (a-b)^3(3a+5b)/32, P/T^4 = -(a-b)^3(5a+3b)/32, g/T^4 = (a-b)^3(a+b)/4,
psi/(phi(sqrt3)T^5) = (a+b)(a-b)^4/64, and lambda_{i+1}(theta) near a_{i+1} is lambda_i up to scaling (fixed point of a recursion).
The certified lower bounds for all zones i >= 10 (cert_zones_output.txt) are printed for comparison.
"""
import numpy as np
from scipy.optimize import brentq
R=lambda a,b:(a-b)**3*(3*a+5*b)/32
P=lambda a,b:-(a-b)**3*(5*a+3*b)/32
g=lambda a,b:(a-b)**3*(a+b)/4
psi=lambda a,b:(a+b)*(a-b)**4/64
M=lambda a,b:(a+b)/2
zs=brentq(lambda z:(4-5*z)-8*(1-z)**5,0.79,0.8)
rat=1-zs; Lam=g(1,1-2*zs); Vs=2*psi(1,1-2*zs)/(1-2*rat**5)
print("z_inf %.10f ratio %.8f Lambda %.8f V* %.8f"%(zs,rat,Lam,Vs))
# self-similar function lambda_i near a_i: lam(theta), V(theta) for theta near 1: lam_i(theta)= [R(a(b),b)]/rat^4 with theta_x=rat*theta
# iterate: represent lam as Taylor polynomial around theta=1 in t=theta-1
from numpy.polynomial import polynomial as Po
eps=0.0045
nodes=np.cos(np.pi*(2*np.arange(12)+1)/24)*eps
cl=np.array([Lam,156.0]); cv=np.array([Vs,Lam])
def lamf(t): return Po.polyval(t,cl)
def Vf(t): return Po.polyval(t,cv)
def solve_a(z):
    b=1-2*z
    return brentq(lambda t:lamf(t)-g(1+t,b),-0.02,0.02,xtol=1e-15)
def curve(z):
    t=solve_a(z); a=1+t; b=1-2*z
    return a,b,M(a,b),R(a,b),0.5*Vf(t)-psi(a,b)
for it in range(12):
    L=[];VV=[]
    for t in nodes:
        z=brentq(lambda z:curve(z)[2]-rat*(1+t),0.78,0.82,xtol=1e-15)
        c=curve(z); L.append(c[3]/rat**4); VV.append(c[4]/rat**5)
    cl2=Po.polyfit(nodes/eps,L,8)/eps**np.arange(9); cv2=Po.polyint(cl2); cv2[0]=Vs
    d=abs(lamf(nodes)-np.array(L)).max(); cl,cv=cl2,cv2
    if d<1e-12: break
print("it",it,"K(1)=",cl[1]," lam(1)=",cl[0],"V(1)=",cv[0], "dV/dtheta=",cv[1])
K=156.0; epsn=0.47/K
print("min curvature on window +-0.001: ", min((curve(z)[3]-curve(z+1e-5)[3])/(curve(z)[2]-curve(z+1e-5)[2])/rat**3 for z in np.linspace(zs-0.001,zs+0.001,21)))
zm,zL,zrho,zc,zeta,yh,yq=0.662,0.79,0.706,0.605,0.0010,0.73,0.71
ks=[(z,(curve(z)[3]-curve(z+1e-5)[3])/(curve(z)[2]-curve(z+1e-5)[2])) for z in np.linspace(zm,zs+zeta-1e-4,200)]
print("k0 = min kappa on J_{i+1}: %.4f at z=%.4f"%min((k,z) for z,k in ks))
cm,cL,cr=curve(zm),curve(zL),curve(zrho)
print("theta,lam: J^- %.4f %.4f  rho %.4f %.4f V %.5f  J^L+ %.4f %.4f"%(cm[2],cm[3],cr[2],cr[3],cr[4],cL[2],cL[3]))
lamr=cr[3]; Vr=cr[4]; thr=cr[2]
# (Z5)
def Sl(q,r):   # S'(r,q)=sum 2^j psi(r,m_{j-1}), m_0=q
    s=0;m=q;f=2.
    for j in range(40):
        s+=f*psi(r,m); f*=2; m=M(r,m)
    return s
Lp=0
for z in np.linspace(zm,zL,200):
    c=curve(z)
    for tr in np.linspace(1-epsn,1,15):
        val=(Vs-c[4]+Sl(c[2],tr)+0.02/K)/(tr-c[2]); Lp=max(Lp,val)
print("(Z5) Lambda' = %.5f   (log: 0.12962)"%Lp)
def S(x):
    s=0;m=1.0;f=2.
    for j in range(40):
        s+=f*psi(m,x); f*=2; m=M(m,x)
    return s
W=-Vs+cm[4]+cm[3]*(1-cm[2])+S(cm[2]); print("(Z6) W = %.5f"%W)
# (Z4)
kz=np.array([z for z,k in ks]); kk=np.array([k for z,k in ks])
best=9
for z in np.linspace(zrho,zL,240):
    c=curve(z); x=c[2]
    kb=kk[(kz>=z-0.003)&(kz<=zL+0.003)].min()
    gain=0;m=1.0;f=2.
    for j in range(25):
        d=np.linspace(0,x-cL[2],400)
        v=psi(m,x-d)-psi(m,x)-0.25*kb*d*d
        gain+=f*max(0,v.max()); f*=2; m=M(m,x)
    Xi=Vs-(Lam-c[3])**2/(2*K)-c[4]-S(x)-gain-c[3]*(1-x)
    if Xi<best: best=Xi; zb=z
print("(Z4) min Xi = %.6f at z=%.4f   (log: 0.001812)"%(best,zb))
print("(Z7) %.4f + %.5f < %.4f"%(cL[3],max(R(t,cL[2]) for t in np.linspace(cL[2],1+epsn,400)),lamr))
# V upper bounds
pts=[]
for q in range(9):
    c=curve(zL+(zm-zL)*q/8); pts.append((c[2],c[4]))
c=curve(yh); th=M(1,c[2]); vh=(Vs+c[4])/2-psi(1,c[2])
c=curve(yq); tq=M(th,c[2]); vq=(vh+c[4])/2-psi(th,c[2])
t4=M(1,th); v4=(Vs+vh)/2-psi(1,th)
pts+= [(tq,vq),(th,vh),(t4,v4),(1.0,Vs)]
T_=np.array([p[0] for p in pts]); V_=np.array([p[1] for p in pts])
def Vup(t):
    b=1e9
    for k in range(len(pts)):
        if T_[k]>=t: b=min(b,V_[k])
        for l in range(k+1,len(pts)):
            if T_[k]<=t<=T_[l]: b=min(b,V_[k]+(V_[l]-V_[k])*(t-T_[k])/(T_[l]-T_[k]))
    return b
def Vlow(a): return Vs-Lam**2/(2*K)-Lp*(1-min(a,1))
w=9
for z in np.linspace(zc,zm,400):
    c=curve(z); tan=Vr+lamr*(c[2]-thr)
    bd=min((v0-tan)/(t0-c[2]) for t0,v0 in pts[-4:-1] if t0>c[2]+0.02)
    if c[3]-bd<w: w=c[3]-bd; zb=z
print("(Z8) margin %.6f at z=%.4f (log: 0.0001466)"%(w,zb))
w=9
for z in np.linspace(0.5,zc,400):
    t=solve_a(z); c=curve(z); m=Vf(t)-2*Vup(c[2])-2*psi(c[0],c[1])
    if m<w: w=m; zb=z
print("(Z9) margin %.6f at z=%.4f (log: 0.0003740)"%(w,zb))
# (Z8b)
print("(Z8b) R<0 beyond the window:", all(curve(z)[3]<0 for z in np.linspace(zs+zeta,zs+0.05,100)), R(1+epsn,1-2*(zs+0.05))<0)
# (Z10)
w=9;cnt=0
for a in np.linspace(thr,1,400):
    for z in np.linspace(0.5,1.02,600):
        b=a*(1-2*z); G=g(a,b); r=R(a,b)
        if G<lamr or G>Lp or r<0 or M(a,b)<0: continue
        cnt+=1
        m=Vlow(a)-2*Vup(M(a,b))-2*psi(a,b)
        if m<w: w=m; ab=(a,z)
print("(Z10) min of the lower bound of E on the critical set: %.6f at theta_a=%.4f z=%.4f, points %d"%(w,*ab,cnt))
# (Z11)
w=9;bad=0
for a in np.linspace(thr,1+epsn,300):
    for b in np.linspace(0,cL[2],150):
        lb=Lam*rat**4 if b<rat else cL[3]
        m=M(a,b); c1=lamr-(g(a,b)+lb); c2=(lamr-(R(a,b)+lb)) if m>thr else -1; c3=(Vlow(a)-2*Vup(m)-2*psi(a,b)) if m>thr else -1
        q=max(c1,c2,c3*10)
        if q<=0: bad+=1
        if q<w: w=q; ab=(a,b)
print("(Z11) violations %d, weakest point value %.5f at theta_a=%.4f theta_b=%.4f"%(bad,w,*ab))
# (Z12)
Gm=max(g(1,1-2*z) for z in np.linspace(0,1.02,2000)); w=9
for z in np.linspace(zrho,zs-zeta/2,2000):
    c=curve(z)
    if c[2]<rat*(1+epsn): continue
    w=min(w,c[3]-Gm*c[2]**4-0.16*rat**4)
print("(Z12) sup g=%.5f margin %.6f  (log: 0.4393, 0.000310)"%(Gm,w))
hm=(thr-rat)/2+rat*epsn
print("      k0 > 2.6 hm^2: %.4f > %.4f"%(min(kk),2.6*hm*hm))

ta=np.linspace(1+epsn,1-epsn,200); cb=[curve(q) for q in np.linspace(zm,zL,400)]
arcs_limit=((-ta,np.array([lamf(t-1) for t in ta])),(np.array([-c[2] for c in cb]),np.array([c[3] for c in cb])))
