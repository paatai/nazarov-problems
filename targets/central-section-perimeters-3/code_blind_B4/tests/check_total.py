# total identity: for a smooth (not necessarily convex) even function rho=1+w, int_{S^2} L_theta dsigma = int k(u) [ c2 (per(u)-2pi) - Delta_u per(u) ] dsigma(u),  k=R^{-1}w,
# with L_theta computed from the arrays of certf.comp for a RANDOM multiplier vector.   (floating point test)
import numpy as np, sys
import certf as cf
from certf import comp,absD,N,n,names,OM,NO
from numpy.polynomial.legendre import leggauss
from numpy.polynomial import legendre as Lg
from scipy.special import eval_legendre
rng=np.random.default_rng(5)
dirs=[(rng.normal(size=3)) for _ in range(4)]; dirs=[d/np.linalg.norm(d) for d in dirs]; deg=[2,4,2,4]; co=np.array([.16,-.05,.09,.04])
def leg(k): c=np.zeros(k+1); c[k]=1; return c
def w_all(P):
    I=np.eye(3)-P[...,:,None]*P[...,None,:]; f=0; g=0; H=0
    for c,d,k in zip(co,dirs,deg):
        t=P@d; L=leg(k); dt=d-t[...,None]*P; f=f+c*Lg.legval(t,L); g1=Lg.legval(t,Lg.legder(L)); g2=Lg.legval(t,Lg.legder(L,2))
        g=g+c*g1[...,None]*dt; H=H+c*(g2[...,None,None]*dt[...,:,None]*dt[...,None,:]-(g1*t)[...,None,None]*I)
    return f,g,H
k_of=lambda P:sum(c*Lg.legval(P@d,leg(k))/(2*np.pi*eval_legendre(k,0.)) for c,d,k in zip(co,dirs,deg))
def y_all(P):
    f,g,H=w_all(P); r=1+f; v=g/r[...,None]; return r,v,H/r[...,None,None]-v[...,:,None]*v[...,None,:]
def quad(nz):
    gx,gw=leggauss(nz); nph=2*nz; ph=np.arange(nph)*2*np.pi/nph
    P=np.array([[np.sqrt(1-z*z)*np.cos(t),np.sqrt(1-z*z)*np.sin(t),z] for z in gx for t in ph]); return P,np.repeat(gw,nph)*2*np.pi/nph
z=np.r_[1.,rng.normal(size=n)] if len(sys.argv)<2 else np.load(sys.argv[1])
def rhs(nz):
    P,W=quad(nz); M=240; ts=np.arange(M)*2*np.pi/M; tot=0; c2=z[1+names.index('c2')]
    for u,wi in zip(P,W):
        e=np.array([1.,0,0]) if abs(u[0])<.8 else np.array([0,1.,0]); e=e-(e@u)*u; e/=np.linalg.norm(e); f=np.cross(u,e)
        th=np.cos(ts)[:,None]*e+np.sin(ts)[:,None]*f; ta=-np.sin(ts)[:,None]*e+np.cos(ts)[:,None]*f; r,v,H=y_all(th)
        a=np.einsum('ij,ij->i',v,ta); b=v@u; q=lambda p,s:np.einsum('ij,ijk,ik->i',p,H,s); uu=np.broadcast_to(u,th.shape)
        Qtt=1+a*a-q(ta,ta); Qnt=a*b-q(uu,ta); Qnn=1+b*b-q(uu,uu); s=np.sqrt(1+a*a)
        per=np.sum(r*s)*2*np.pi/M; lap=np.sum(r*(b*b*(2+3*a*a)/s+(1+b*b)/s**3*Qtt-2*a*b*(1/s+1/s**3)*Qnt-(Qtt*Qnn-Qnt**2)/s**3))*2*np.pi/M
        tot+=wi*k_of(u[None])[0]*(c2*(per-2*np.pi)-lap)
    return tot
gl,gwl=leggauss(40); rr=(gl+1)*np.pi/2; rw=gwl*np.pi/2
def lhs(nz):
    P,W=quad(nz); tot=0; r,v,H=y_all(P); i0,i1,i2=0,(NO-1)//2,NO-1; ab=0
    for p,wi,rh,vv,HH in zip(P,W,r,v,H):
        x=np.linalg.norm(vv); e1=vv/x; e2=np.cross(p,e1); Qm=np.eye(3)+np.outer(vv,vv)-HH; Q11=e1@Qm@e1; Q22=e2@Qm@e2; Q12=e1@Qm@e2; dQ=Q11*Q22-Q12**2
        ta=np.cos(cf.ps)[:,None]*e1+np.sin(cf.ps)[:,None]*e2
        pts=np.cos(rr)[None,:,None]*p+np.sin(rr)[None,:,None]*ta[:,None,:]; A=np.sum((w_all(pts)[0]-(rh-1))/np.sin(rr)*rw,-1)
        v0,l,g=comp(rh,x); X=x*x; T=rh-1; K=absD(g)/(2*np.pi)*(np.pi/N); sel=np.r_[0,np.full(NO,1),2]
        c=z@(v0[:,sel]*T*T+X*(l+K@A)); c=c
        val=c[0]+Q11*c[1+i0]+Q22*c[1+i2]+Q12*(2*c[1+i1]-c[1+i0]-c[1+i2])+c[-1]*dQ; tot+=wi*val; ab+=wi*abs(val)
    return tot,ab
for nz in (12,16,20): print(nz,'lhs, int|L|',lhs(nz),' rhs',rhs(nz),flush=True)
