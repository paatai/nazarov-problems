# Curated by Paata Ivanisvili
# Paper audit 2, own tests (evidence only). Nothing here uses the scripts of the paper or of the target.
# 1. first variation of the perimeter (Lemma 2.1): finite difference of polygon lengths against -T_omega g
# 2. Lemma 4.1: 3D integral over a great circle against 4(1+P^2)cos(j beta) T_{G,j}a(P)
# 3. Lemma 8.2: orthogonality at a spherical end, for random continuous a
# 4. infinite cylinder: null space of the equation (1.5) by collocation in a rational basis (not by a Volterra solver); A_*, its zero
import numpy as np
from numpy.polynomial.legendre import leggauss
rng=np.random.default_rng(3)
def frame(u):
    u=u/np.linalg.norm(u); v=np.cross(u,[.3,.5,.81]); v/=np.linalg.norm(v); return v,np.cross(u,v)
# a non-rotational smooth even gauge function and a perturbation, homogeneous of degree 1
Gam=lambda x: np.sqrt((x**2*[1.,1.3,.4]).sum(-1))+.05*(x[...,0]*x[...,2])**2/(x**2).sum(-1)**1.5
gfun=lambda x: (x[...,0]**3*x[...,1]-.7*x[...,2]**2*x[...,0]*x[...,1]+.2*x[...,2]**4)/(x**2).sum(-1)**1.5
def poly_len(f,e1,e2,n):
    t=2*np.pi*np.arange(n)/n; th=np.cos(t)[:,None]*e1+np.sin(t)[:,None]*e2; p=th/f(th)[:,None]; return np.linalg.norm(np.roll(p,-1,0)-p,axis=1).sum()
def per(f,u):
    e1,e2=frame(u); L=[poly_len(f,e1,e2,n) for n in (400,800,1600,3200)]
    for k in (4,16,64): L=[(k*b-a)/(k-1) for a,b in zip(L,L[1:])]
    return L[0]
def omega_num(f,th,et,h=2e-3):
    s=np.arange(-3,4)*h; F=np.array([f(th+q*et) for q in s]); d2=(2*F[0]-27*F[1]+270*F[2]-490*F[3]+270*F[4]-27*F[5]+2*F[6])/(180*h*h); d1=(-F[0]+9*F[1]-45*F[2]+45*F[4]-9*F[5]+F[6])/(60*h)
    return d2/(F[3]**2+d1**2)**1.5
mx=0
for _ in range(6):
    u=rng.normal(size=3); e1,e2=frame(u); n=600; t=2*np.pi*np.arange(n)/n; th=np.cos(t)[:,None]*e1+np.sin(t)[:,None]*e2; et=-np.sin(t)[:,None]*e1+np.cos(t)[:,None]*e2
    T=(omega_num(Gam,th,et)*gfun(th)).sum()*2*np.pi/n; h=1e-3; D=(8*(per(lambda x:Gam(x)+h*gfun(x),u)-per(lambda x:Gam(x)-h*gfun(x),u))-(per(lambda x:Gam(x)+2*h*gfun(x),u)-per(lambda x:Gam(x)-2*h*gfun(x),u)))/(12*h)
    mx=max(mx,abs(D+T)/abs(T))
print("1. first variation: largest relative difference %.1e"%mx)
# 2.
G=lambda v: np.sqrt(1+.3*v**2)+.1*np.sqrt(4+v**2); G1=lambda v:.3*v/np.sqrt(1+.3*v**2)+.1*v/np.sqrt(4+v**2); G2=lambda v:.3/(1+.3*v**2)**1.5+.4/(4+v**2)**1.5
a=lambda v:(1-.3*v**2)/(1+v**2)**2
def kG(r,v): N=G(v)-v*G1(v); return (N+r*G2(v))/(G(v)**2+r*(N**2+G1(v)**2))**1.5
GG=lambda x: np.hypot(x[...,0],x[...,1])*G(x[...,2]/np.hypot(x[...,0],x[...,1]))
mx=0
for j in (0,2,4,8):
    for P,beta in ((.4,.3),(1.7,.11),(5.,.2)):
        u=np.array([P*np.cos(beta),P*np.sin(beta),-1.])/np.hypot(1,P); e1,e2=frame(u); n=4000; t=2*np.pi*(np.arange(n)+.37)/n; th=np.cos(t)[:,None]*e1+np.sin(t)[:,None]*e2; et=-np.sin(t)[:,None]*e1+np.cos(t)[:,None]*e2
        rho=np.hypot(th[:,0],th[:,1]); ch=np.arctan2(th[:,1],th[:,0]); L=(omega_num(GG,th,et,1e-3)*rho*a(th[:,2]/rho)*np.cos(j*ch)).sum()*2*np.pi/n
        c=(np.arange(2000)+.5)*np.pi/4000; v=P*np.cos(c); R=4*(1+P*P)*np.cos(j*beta)*(kG(P*P-v*v,v)*a(v)*np.cos(j*c)).sum()*np.pi/4000; mx=max(mx,abs(L-R)/max(abs(R),1e-2))
print("2. Lemma 4.1 (j=0,2,4,8): largest relative difference %.1e"%mx)
# 3. sphere centre c e3, radius rc; surface z>=zc; k_G from the gauge function of the sphere, computed from the geometry (implicit G)
c=5.; rc=.93; cp=c/rc; b=np.sqrt(cp**2-1); vc=cp*1.02
def Gs(v):   # point rho(1,v) on the sphere, far intersection: rho^2+(rho v-c)^2=rc^2
    A=1+v*v; rho=(c*v+np.sqrt(np.maximum(c*c*v*v-A*(c*c-rc*rc),0)))/A; n=np.array([rho,rho*v-c])/rc; s=n[0]*rho+n[1]*rho*v; N=n[0]/s; g1=n[1]/s; return 1/rho,N,g1,rho
def ks(r,v):
    g,N,g1,rho=Gs(v)
    # G'' from the curvature of the meridian: D^2Gamma[tau,tau]=kappa|grad Gamma| for a unit tangent tau of the level curve
    gn=np.hypot(N,g1); tau=np.array([-g1,N])/gn; g2=(gn/rc)*g**-1*0+ (gn/rc)/((-v*tau[0]+tau[1])**2)*rho; return (N+r*g2)/(g*g+r*(N*N+g1*g1))**1.5
def Lam(P,dP,af,m=24):   # dP=P-vc, passed separately to avoid cancellation
    # geometric panels in v (the integrand has the two scales v~vc and v~P); the last panel ends at the root singularity v=P: v=P-(P-v0)t^2
    e=[vc]
    while e[-1]*1.35*1.3<P: e.append(e[-1]*1.35)   # the last panel has at least the relative width 0.23, so no other panel comes near v=P
    x,w=leggauss(m); tot=0.; F=lambda v,r:(1+P*P)*ks(r,v)*af(v)*(8*(v/P)**4-8*(v/P)**2+1)
    for lo,hi in zip(e[:-1],e[1:]):
        n=max(1,int((hi-lo)/2.)); n=min(n,400); ed=np.linspace(lo,hi,n+1); v=(ed[:-1,None]+(ed[1:]-ed[:-1])[:,None]*(x+1)/2).ravel(); ww=((ed[1:]-ed[:-1])[:,None]*w/2).ravel(); r=P*P-v*v; tot+=(F(v,r)/np.sqrt(r)*ww).sum()
    v0=e[-1]; D0=dP if len(e)==1 else P-v0; n=min(400,max(1,int(D0/2.))); ed=np.linspace(0,1,n+1); t=(ed[:-1,None]+(x+1)/2/n).ravel(); ww=np.tile(w/2/n,n); d=D0*t*t; v=P-d; r=d*(P+v); return tot+(F(v,r)/np.sqrt(P+v)*2*np.sqrt(D0)*ww).sum()
for name,af in (("a=1",lambda v:1+0*v),("a=v",lambda v:v),("a=cos(3v)exp(-(v-7)^2/8)",lambda v:np.cos(3*v)*np.exp(-(v-7)**2/8)),("a=1/v",lambda v:1/v)):
  for nx in (40,80,160):
    x,w=leggauss(nx); z=(x+1)/2; xx=(b/vc)*np.sin(np.pi*z/2)**2; ww=w/2*b/vc*np.pi*np.sin(np.pi*z/2)*np.cos(np.pi*z/2); W=lambda i:xx**(2*i)*np.sqrt(1-xx**2)*b*b/(xx**2+b*b); val=np.array([Lam(vc/np.sin(np.pi*q/2)**2,vc/np.tan(np.pi*q/2)**2,af) for q in z])
    print("3. Lemma 8.2, %-26s %3d nodes: relative moments i=0,1 (must vanish): %.1e %.1e ; i=2 (need not): %.1e"%(name,nx,*[(W(i)*val*ww).sum()/(abs(W(i)*val)*ww).sum() for i in (0,1,2)]))
# 4. cylinder: a(v)=sum c_k phi_k(v), phi_k = T_k((v^2-1)/(v^2+1))/(1+v^2)^(3/2) (even, decay v^-3)
K=110; P=np.geomspace(.03,200,700); x,w=leggauss(200); th=(x+1)*np.pi/4; w=w*np.pi/4
M=np.zeros((len(P),K)); 
for i,p in enumerate(P):
    # split the angle where the kernel (1+P^2 sin^2)^(-3/2) is sharp: substitute sin(th)=sinh(s)/P
    S=np.arcsinh(p); s=(x+1)*S/2; ws=w*0+leggauss(200)[1]*S/2; sn=np.sinh(s)/p; cs=np.sqrt(np.maximum(1-sn**2,1e-300)); v=p*cs
    # last part of the substitution has an endpoint singularity 1/cs; use s=S sin(q)
    q=(x+1)*np.pi/4; s=S*np.sin(q); jac=S*np.cos(q)*w; sn=np.sinh(s)/p; cs=np.sqrt(np.maximum(1-sn**2,1e-300)); v=p*cs; T4=8*sn**4-8*sn**2+1; g=np.cosh(s)/p/cs*jac*T4/np.cosh(s)**3
    y=(v*v-1)/(v*v+1); Ph=np.cos(np.arange(K)[:,None]*np.arccos(np.clip(y,-1,1)))/(1+v*v)**1.5; M[i]=(Ph*g).sum(1)
sc=np.linalg.norm(M,axis=1); U,sv,Vt=np.linalg.svd(M/sc[:,None]); print("4. cylinder: smallest singular values",np.array2string(sv[-5:],precision=2))
B=Vt[-2:]; vv=np.linspace(0,8,8001); y=(vv**2-1)/(vv**2+1); Ph=np.cos(np.arange(K)[:,None]*np.arccos(np.clip(y,-1,1)))/(1+vv**2)**1.5; A=B@Ph
xq,wq=leggauss(400); tq=(xq+1)*np.pi/4; vq=np.tan(tq); yq=(vq**2-1)/(vq**2+1); Pq=np.cos(np.arange(K)[:,None]*np.arccos(np.clip(yq,-1,1)))/(1+vq**2)**1.5; m=(B@Pq)@(wq*np.pi/4*(1+vq**2))
As=m[1]*A[0]-m[0]*A[1]; As/=As[0]; z=vv[np.where(np.sign(As[1:])!=np.sign(As[:-1]))[0]]
print("   integrals of a basis: %.6f %.6f ; A_*: zeros on (0,8):"%tuple(m),z,"; values at 0.5,1,2,4,6:",np.array2string(As[[500,1000,2000,4000,6000]],precision=4))
