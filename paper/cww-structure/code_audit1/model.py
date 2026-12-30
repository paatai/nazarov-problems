# Curated by Paata Ivanisvili
"""N034 paper audit 1: own floating point model of the paper (numpy, double precision), written from the definitions, not from the programs of the paper.
Zone with unit T (T=0 allowed): points x=sqrt3-T*Y.  Rh=R/T^4 etc. are computed by Gauss-Legendre quadrature of the derivatives (no cancellation), and the
quadrature formulas themselves are tested against the definitions with 60 digits in model_test().  Functions are stored as cubic splines."""
import numpy as np
from scipy.interpolate import CubicSpline
S3=np.sqrt(3.0); NODES={}
def nodes(n):
    if n not in NODES: x,w=np.polynomial.legendre.leggauss(n); NODES[n]=((x+1)/2,w/2)
    return NODES[n]
class Unit:
    def __init__(s,T,n=40): s.T=T; s.gx,s.gw=nodes(n)
    def core(s,Y1,Y2,sg):                       # -R_a/T^3 (sg=1, pair (Y1,Y2)) resp. -P_b/T^3 (sg=-1)
        T=s.T; k=(Y1-Y2)/2; C=(Y1+Y2)/2; mu=S3-T*C; h=T*k; d=1+h*h; return k*k*mu*(C*(S3+mu)+3*T*k*k)/(2*d*d*(d-sg*mu*h))
    def Rh(s,Y1,Y2): Y1,Y2=np.broadcast_arrays(np.asarray(Y1,float),np.asarray(Y2,float)); D=Y1-Y2; return sum(w*s.core(Y2+D*x,Y2,1) for x,w in zip(s.gx,s.gw))*D
    def Ph(s,Y1,Y2): Y1,Y2=np.broadcast_arrays(np.asarray(Y1,float),np.asarray(Y2,float)); D=Y1-Y2; return -sum(w*s.core(Y1,Y2+D*x,-1) for x,w in zip(s.gx,s.gw))*D
    def gh(s,Y1,Y2): return s.Rh(Y1,Y2)-s.Ph(Y1,Y2)
    def yM(s,Y1,Y2): T=s.T; k=(Y1-Y2)/2; C=(Y1+Y2)/2; h=T*k; r=np.sqrt(1+h*h); return C+T*(S3-T*C)*k*k/(r*(1+r))
    def w(s,Y): return np.exp(s.T*Y*(S3-s.T*Y/2))
    def ex(s,x): T4=s.T**4; return x if T4==0 else np.expm1(T4*x)/T4       # (e^{T^4 x}-1)/T^4
    def lch(s,l): return -s.ex(-l)
    def psih(s,Y1,Y2): Y1,Y2=np.broadcast_arrays(np.asarray(Y1,float),np.asarray(Y2,float)); D=Y1-Y2; return .5*D*sum(q*s.w(Y2+D*x)*s.ex(s.Rh(Y1,Y2+D*x)) for x,q in zip(s.gx,s.gw))
    def th(s,Y): Y=np.asarray(Y,float); return Y*sum(q*s.w(Y*x) for x,q in zip(s.gx,s.gw))                                   # (Phi(x)-Phi(sqrt3))/(phi(sqrt3)T)
    def em(s,xi): return np.exp(-xi*s.T**4)
class ZoneM:
    """H0 given by a spline Lam0(Y), G0(Y) near Y=1 (or None: only the point Y=1 with G=G1)."""
    def __init__(s,T,z,G1,Lam0=None,G0=None,zc=None,zE=None,n=4001):
        s.u=u=Unit(T); s.z=z; s.G1=G1; s.L0=Lam0; s.G0=G0; zc=zc if zc is not None else z-.17; zE=zE if zE is not None else z+.004
        ze=np.concatenate([np.linspace(zc,z-.004,n),np.linspace(z-.004,zE,n)[1:]]); Yb=1-2*ze; Y=np.ones_like(ze)
        if Lam0 is not None:
            for _ in range(60): Y=Y-(Lam0(Y)-u.gh(Y,Yb))/(Lam0(Y,1)+3)
        Ga=np.full_like(ze,G1) if G0 is None else G0(Y); s.Ya=Y; s.ze=ze; x=u.yM(Y,Yb); lam=u.Rh(Y,Yb); G=Ga/2-u.psih(Y,Yb)
        s.x,s.lam,s.G=x,lam,G; o=np.argsort(x); s.Lam1=CubicSpline(x[o],lam[o]); s.G1s=CubicSpline(x[o],G[o]); o=np.argsort(lam); s.X1=CubicSpline(lam[o],x[o])
        assert np.all(np.diff(x)<0) and np.all(np.diff(lam)<0)
    def next(s,rho): return (lambda Y,d=0: s.Lam1(Y*rho,d)*rho**d/rho**4),(lambda Y: s.G1s(Y*rho)/rho**5)
    def tree(s,xg,depth):
        """labels k/2^depth: arrays X_s(xi), D_s(xi) on the grid xg of lambda-values (scaled)"""
        u=Unit(s.u.T,12); xg=np.asarray(xg); N=2**depth; s.xg=xg; X={}; D={}
        if s.L0 is None: f0=lambda q: np.ones_like(q)
        else:                                   # inverse of lambda_i on the window N_i (constant outside)
            yy=np.linspace(.9972,1.0007,4001); ll=s.L0(yy); inv=CubicSpline(ll,yy); f0=lambda q: inv(np.clip(q,ll[0],ll[-1]))
        f1=lambda q: s.X1(np.clip(q,s.lam.min(),s.lam.max()))
        d0=lambda q: u.lch(q)*u.th(f0(q))-(s.G1 if s.G0 is None else s.G0(f0(q))); d1=lambda q: u.lch(q)*u.th(f1(q))-s.G1s(f1(q))
        X[0],D[0],X[N],D[N]=f0(xg),d0(xg),f1(xg),d1(xg); s.sol={}
        sp=lambda k:(CubicSpline(xg,X[k]),CubicSpline(xg,D[k]))
        S={0:(f0,d0),N:(f1,d1)}; st=N//2
        while st:
            for k in range(st,N,2*st):
                A=X[k-st].copy(); B=X[k+st].copy()
                for _ in range(400):
                    A1=S[k-st][0](xg-u.Ph(A,B)); B1=S[k+st][0](xg-u.Rh(A,B)); e=max(abs(A1-A).max(),abs(B1-B).max()); A,B=.35*A+.65*A1,.35*B+.65*B1
                    if e<1e-14: break
                xa=xg-u.Ph(A,B); xb=xg-u.Rh(A,B); X[k]=u.yM(A,B)
                Ga=u.lch(xa)*u.th(A)-S[k-st][1](xa); Gb=u.lch(xb)*u.th(B)-S[k+st][1](xb)
                D[k]=.5*(u.lch(xg)*u.th(A)-Ga)+.5*(u.lch(xg)*u.th(B)-Gb)+u.em(xg)*u.psih(A,B); S[k]=sp(k); s.sol[k]=(A,B)
            st//=2
        s.X,s.D,s.S,s.N=X,D,S,N; return X,D
def chain(n=16):
    """contact chain by relaxation"""
    z=[1.12,.91,.829,.806,.801]+[.79948]*(n-4)
    for sweep in range(80):
        T=[S3-1]
        for j in range(n): T.append(T[j]*float(Unit(T[j]).yM(1.,1-2*z[j])))
        m=0
        for j in range(n-1,-1,-1):
            tg=float(Unit(T[j+1]).gh(1.,1-2*z[j+1]))*(T[j+1]/T[j])**4; u=Unit(T[j]); y=z[j]
            for _ in range(30): f=float(u.Rh(1.,1-2*y))-tg; df=(float(u.Rh(1.,1-2*y-2e-6))-float(u.Rh(1.,1-2*y+2e-6)))/2e-6; y-=f/df
            m=max(m,abs(y-z[j])); z[j]=y
        if m<1e-15: break
    T=[S3-1]
    for j in range(n+1): T.append(T[j]*float(Unit(T[j]).yM(1.,1-2*z[min(j,n)])))
    G=[None]*(n+2); G[n+1]=.081972
    for j in range(n,-1,-1): G[j]=2*float(Unit(T[j]).psih(1.,1-2*z[j]))+2*(T[j+1]/T[j])**5*G[j+1]
    return T,z,G
def model_test():
    from mpmath import mp,mpf,sqrt,log,exp,erfc,pi
    mp.dps=60; rng=np.random.default_rng(1); s3=sqrt(mpf(3)); Phi=lambda x: sqrt(pi/2)*erfc(x/sqrt(2)); e=np.zeros(5)
    for T in (.732,.3245,.0987,.0226,1e-3,1e-6):
        u=Unit(T); t=mpf(T)
        for _ in range(12):
            Y1=rng.uniform(.3,1.001); Y2=rng.uniform(-1.3,Y1); a=s3-t*mpf(Y1); b=s3-t*mpf(Y2); h=(b-a)/2; d=1+h*h; m=(a+b)/2/sqrt(d); U=1+b*h; V=1-a*h
            if V<.12: continue
            R=log(V)-1.5*log(d)+(b*b-m*m)/2; P=log(U)-1.5*log(d)+(a*a-m*m)/2; ps=(Phi(a)+Phi(b))/2-Phi(m)
            v=[R/t**4,P/t**4,(s3-m)/t,ps/(exp(-mpf(3)/2)*t**5),(Phi(a)-Phi(s3))/(exp(-mpf(3)/2)*t)]; w=[u.Rh(Y1,Y2),u.Ph(Y1,Y2),u.yM(Y1,Y2),u.psih(Y1,Y2),u.th(Y1)]
            e=np.maximum(e,[abs(float(p)-float(q)) for p,q in zip(v,w)])
    print("model against the definitions (60 digits), largest errors of Rh,Ph,yM,psih,th:"," ".join("%.1e"%x for x in e))
if __name__=="__main__":
    model_test(); T,z,G=chain(); from math import erfc,sqrt,pi,exp
    print("T",["%.10f"%t for t in T[:6]]); print("z",["%.10f"%t for t in z[:6]],z[12]); print("G",["%.6f"%t for t in G[:6]])
    print("c_* = %.14f"%(1/(2*(sqrt(pi/2)*erfc(1/sqrt(2))-exp(-1.5)*T[0]**5*G[0]))))
    print("Lambda",["%.6f"%float(Unit(T[j]).gh(1.,1-2*z[j])) for j in range(6)])
