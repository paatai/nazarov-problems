# Curated by Paata Ivanisvili
"""Own floating point computation of the tree (written from the definitions (4.5), (5.2), (5.6), (6.1) only, not from the programs of the paper).
Scaled unit T; coordinates Y=(sqrt3-x)/T; T=0 means the polynomial limit.  Output: arcs of one zone and the margins of Prop. 6.3, Lemma 7.3 case I."""
import numpy as np, sys
from scipy.interpolate import CubicSpline
from scipy.special import erfc
LD=np.float64; s3=np.sqrt(3.); ph3=np.exp(-1.5)
Phi=lambda x: np.sqrt(np.pi/2)*erfc(x/np.sqrt(2))
gx,gw=np.polynomial.legendre.leggauss(40); gx=(gx+1)/2; gw=gw/2
class Sc:
    def __init__(s,T): s.T=T
    def w(s,Y): return np.exp(s.T*Y*(s3-s.T*Y/2))
    def lch(s,l): return l if s.T==0 else -np.expm1(-l*s.T**4)/s.T**4
    def that(s,Y):   # (Phi(x)-Phi(sqrt3))/(phi(sqrt3)T) = int_0^Y w
        Y=np.asarray(Y,float); return Y*sum(b*s.w(Y*a) for a,b in zip(gx,gw))
    def Rh(s,Y1,Y2): # int_{Y2}^{Y1} -R_a/T^3 dY at (Y,Y2); integrand k^2 n/(2 d^2 V), n=mu(3-mu^2+3h^2)/T
        r=0
        for a,b in zip(gx,gw):
            Y=Y2+(Y1-Y2)*a; k=(Y-Y2)/2; C=(Y+Y2)/2; mu=s3-s.T*C; h=s.T*k; d=1+h*h; r=r+b*k*k*mu*(C*(s3+mu)+3*s.T*k*k)/(2*d*d*(d-mu*h))
        return r*(Y1-Y2)
    def Ph(s,Y1,Y2):
        r=0
        for a,b in zip(gx,gw):
            Y=Y2+(Y1-Y2)*a; k=(Y1-Y)/2; C=(Y1+Y)/2; mu=s3-s.T*C; h=s.T*k; d=1+h*h; r=r+b*k*k*mu*(C*(s3+mu)+3*s.T*k*k)/(2*d*d*(d+mu*h))
        return -r*(Y1-Y2)
    def psi(s,Y1,Y2):
        r=0
        for a,b in zip(gx,gw):
            Y=Y2+(Y1-Y2)*a; q=s.Rh(Y1,Y); r=r+b*s.w(Y)*(q if s.T==0 else np.expm1(q*s.T**4)/s.T**4)
        return r*(Y1-Y2)/2
    def M(s,Y1,Y2):
        k=(Y1-Y2)/2; C=(Y1+Y2)/2; h=s.T*k; r=np.sqrt(1+h*h); return C+s.T*(s3-s.T*C)*k*k/(r*(1+r))
def bis(f,lo,hi,n=70):
    lo=np.array(lo,float); hi=np.array(hi,float); fl=f(lo)
    for _ in range(n):
        m=(lo+hi)/2; fm=f(m); L=np.sign(fm)==np.sign(fl); lo=np.where(L,m,lo); hi=np.where(L,hi,m)
    return (lo+hi)/2
class Zone:
    """prev=None: a=1 fixed, G=G0; otherwise prev=(Y-spline of lambda, spline of G) near coordinate 1"""
    def __init__(s,T,G0,prev,z0,zE,nz=6001):
        s.S=S=Sc(T); s.prev=prev; z=np.linspace(z0,zE,nz); Yb=1-2*z
        if prev is None: Ya=np.ones(nz); Ga=np.full(nz,G0)
        else:
            lam,G,lo,hi=prev; f=lambda Y: lam(Y)-(S.Rh(Y,Yb)-S.Ph(Y,Yb)); Ya=bis(f,np.full(nz,lo),np.full(nz,hi)); Ga=G(Ya)
        s.z=z; s.Ya=Ya; s.x=S.M(Ya,Yb); s.lam=S.Rh(Ya,Yb); s.G=Ga/2-S.psi(Ya,Yb); s.Yb=Yb; s.Ga=Ga
        s.lamS=CubicSpline(s.x[::-1],s.lam[::-1]); s.GS=CubicSpline(s.x[::-1],s.G[::-1]); s.XS=CubicSpline(s.lam[::-1],s.x[::-1]) if (np.diff(s.lam)<0).all() else None
    def next(s,rho,lo,hi):   # splines for the next zone in its own unit
        return (lambda Y: s.lamS(Y*rho)/rho**4, lambda Y: s.GS(Y*rho)/rho**5, lo,hi)
    def tree(s,xis,L,G0,x0=None):
        S=s.S; x=xis; X={};D={}
        if s.prev is None: X[0.]=lambda q: np.ones_like(q); D[0.]=lambda q: S.lch(q)*S.that(1.)-G0
        else:
            lam,G,lo,hi=s.prev; Y=np.linspace(lo,hi,4001); l=lam(Y); inv=CubicSpline(l,Y); X[0.]=lambda q: inv(np.clip(q,l[0],l[-1])); D[0.]=lambda q: S.lch(q)*S.that(X[0.](q))-G(X[0.](q))
        X[1.]=lambda q: s.XS(np.clip(q,s.lam[-1],s.lam[0])); D[1.]=lambda q: S.lch(q)*S.that(X[1.](q))-s.GS(X[1.](q))
        s.val={0.:D[0.](x),1.:D[1.](x)}; s.Xv={0.:X[0.](x),1.:X[1.](x)}; s.sol={}
        for n in range(1,L+1):
            for k in range(1,2**n,2):
                u=k/2**n; m=u-2.**-n; p=u+2.**-n; A=s.Xv[m].copy(); B=s.Xv[p].copy()
                for _ in range(200):
                    A1=X[m](x-S.Ph(A,B)); B1=X[p](x-S.Rh(A,B)); e=max(abs(A1-A).max(),abs(B1-B).max()); A=A1;B=B1
                    if e<1e-14: break
                xa=x-S.Ph(A,B); xb=x-S.Rh(A,B); ps=S.psi(A,B); Xu=S.M(A,B)
                Gu=(S.lch(xa)*S.that(A)-D[m](xa)+S.lch(xb)*S.that(B)-D[p](xb))/2-ps
                s.Xv[u]=Xu; s.val[u]=S.lch(x)*S.that(Xu)-Gu; s.sol[u]=(A,B,ps)
                c1=CubicSpline(x,Xu); c2=CubicSpline(x,s.val[u]); X[u]=c1; D[u]=c2
        s.X=X; s.D=D; return s
