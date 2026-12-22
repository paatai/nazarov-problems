# Curated by Paata Ivanisvili
"""Second verification of the inequalities (6.3), i.e. of Proposition 6.1 (not needed for the proof).  It differs from verify_point.cpp in the arithmetic (midpoint-radius
intervals with numpy), in the variables (rho and X=x^2) and in the treatment of the cells.
Method.  All functions in (4.5), (4.6) are sums of terms P(rho) f(X,q), q=cos^2(psi) (times sin cos for g_12).  The functions f are evaluated at 128 nodes in psi; for
|Im 2 psi| <= log 2 one has |cos^2|,|sin^2| <= 9/8 and Re(1+Xq) >= 1-X/8, which bounds the omitted frequencies and the aliasing.  On a cell [rho_i,rho_{i+1}] x [X_j,X_{j+1}]
the left sides are computed at the four corners.  Inside, a point is a convex combination of the corners with bilinear weights w_c; a C^2 function differs from its bilinear
interpolation by at most h_rho^2/8 sup|f_rhorho| + h_X^2/8 sup|f_XX| (bounded with Taylor arithmetic), and for the product of delta and k=(|D|g)^- one uses the convexity of
( )^- and (sum w_c delta_c)(sum w_c k_c) = sum w_c delta_c k_c - (1/2) sum w_c w_e (delta_c-delta_e)(k_c-k_e).  The integral over phi uses 1024 intervals and the exact integral
of the product of two linear functions; 91 directions omega in [0,pi/2].  delta is replaced by a larger function, affine in rho and piecewise linear in t=a^2 (node values
shifted by one node, because A^+ decreases in t); log D(mu,sqrt t) is bounded from below in ball arithmetic.
usage: verify_point_2.py [first interval] [last interval]"""
import os
from flint import arb, ctx
import numpy as np, sys, time
u=2.0**-53; UP=1+16*u; TINY=1e-290
class R:
    __slots__=('m','r')
    def __init__(s,m,r=0.): s.m=np.asarray(m,float); s.r=np.asarray(r,float)
    def __add__(a,b):
        b=as_(b); m=a.m+b.m; return R(m,(a.r+b.r+u*np.abs(m))*UP+TINY)
    __radd__=__add__
    def __neg__(a): return R(-a.m,a.r)
    def __sub__(a,b): return a+(-as_(b))
    def __rsub__(a,b): return as_(b)+(-a)
    def __mul__(a,b):
        b=as_(b); m=a.m*b.m; return R(m,(np.abs(a.m)*b.r+np.abs(b.m)*a.r+a.r*b.r+u*np.abs(m))*UP+TINY)
    __rmul__=__mul__
    def inv(b):
        am=np.abs(b.m); assert np.all(am>b.r*(1+1e-9)),'division by an interval containing 0'; m=1/b.m; return R(m,(b.r/(am*(am-b.r)*(1-8*u))+u*np.abs(m))*UP+TINY)
    def __truediv__(a,b): return a*as_(b).inv()
    def __rtruediv__(a,b): return as_(b)*a.inv()
    def sqrt(a):
        assert np.all(a.m>a.r*(1+1e-9)); m=np.sqrt(a.m); return R(m,(a.r/(np.sqrt(a.m-a.r)*(1-8*u))+u*m)*UP+TINY)
    def __pow__(a,n):
        if n==0: return R(np.ones_like(a.m))
        x=a
        for _ in range(n-1): x=x*a
        return x
    def __getitem__(s,k): return R(s.m[k],np.broadcast_to(s.r,s.m.shape)[k])
    def hi(s): return (s.m+s.r)+u*np.abs(s.m)*2+TINY
    def lo(s): return (s.m-s.r)-u*np.abs(s.m)*2-TINY
    def mag(s): return (np.abs(s.m)+s.r)*UP+TINY
def as_(x): return x if isinstance(x,R) else R(x)          # floats are exact
def dec(x): x=np.asarray(x,float); return R(x,np.abs(x)*2*u+TINY)      # decimal constants: nearest double
def matmul(A,B):
    n=A.m.shape[-1]; m=A.m@B.m; g=(n+4)*u*1.01; aA,aB=np.abs(A.m),np.abs(B.m); Ar=np.broadcast_to(A.r,A.m.shape); Br=np.broadcast_to(B.r,B.m.shape)
    return R(m,(aA@Br+Ar@(aB+Br)+g*(aA@aB))*(1+4*n*u)*UP+TINY)
PI=R(np.pi,2.3e-16)
# ------------------------------------------------------------------ functions of (X,q), q=c^2, with derivatives: Taylor objects T[a][b]=d_X^a d_q^b, a<=2, b<=1
class T:
    def __init__(s,c): s.c=c
    def __add__(s,o):
        if not isinstance(o,T): o=const(o,s)
        return T({k:s.c[k]+o.c[k] for k in KEYS})
    __radd__=__add__
    def __neg__(s): return T({k:-s.c[k] for k in KEYS})
    def __sub__(s,o): return s+(-o if isinstance(o,T) else -o)
    def __rsub__(s,o): return (-s)+o
    def __mul__(s,o):
        if not isinstance(o,T): return T({k:s.c[k]*o for k in KEYS})
        r={}
        for (a,b) in KEYS:
            v=None
            for i in range(a+1):
                for j in range(b+1):
                    t=s.c[(i,j)]*o.c[(a-i,b-j)]; f=BIN[a][i]
                    if f!=1: t=t*float(f)
                    v=t if v is None else v+t
            r[(a,b)]=v
        return T(r)
    __rmul__=__mul__
    def inv(s):
        g={(0,0):s.c[(0,0)].inv()}
        for (a,b) in KEYS[1:]:
            v=None
            for i in range(a+1):
                for j in range(b+1):
                    if (i,j)==(0,0): continue
                    t=s.c[(i,j)]*g[(a-i,b-j)]; f=BIN[a][i]
                    if f!=1: t=t*float(f)
                    v=t if v is None else v+t
            g[(a,b)]=-(v*g[(0,0)])
        return T(g)
    def sqrt(s):
        g={(0,0):s.c[(0,0)].sqrt()}; h=(g[(0,0)]*2.).inv()
        for (a,b) in KEYS[1:]:
            v=s.c[(a,b)]
            for i in range(a+1):
                for j in range(b+1):
                    if (i,j) in ((0,0),(a,b)): continue
                    v=v-g[(i,j)]*g[(a-i,b-j)]*float(BIN[a][i])
            g[(a,b)]=v*h
        return T(g)
    def __pow__(s,n):
        x=const(1.,s)
        for _ in range(n): x=x*s
        return x
KEYS=[(0,0),(1,0),(2,0),(0,1),(1,1),(2,1)]; BIN=[[1],[1,1],[1,2,1]]
def const(v,like):
    z=np.zeros_like(like.c[(0,0)].m); return T({k:(as_(v)+R(z) if k==(0,0) else R(z)) for k in KEYS})
# ------------------------------------------------------------------ functions of rho : sums of c rho^a y^b, y=log(rho) (a may be negative)
class Fn:
    def __init__(s,c): s.c={k:v for k,v in c.items() if v!=0}
    def __add__(s,o):
        c=dict(s.c)
        for k,v in o.c.items(): c[k]=c.get(k,0.)+v
        return Fn(c)
    def __mul__(s,o):
        if not isinstance(o,Fn): return Fn({k:v*o for k,v in s.c.items()})
        c={}
        for (a,b),v in s.c.items():
            for (a2,b2),v2 in o.c.items(): c[(a+a2,b+b2)]=c.get((a+a2,b+b2),0.)+v*v2
        return Fn(c)
    __rmul__=__mul__
    def __neg__(s): return s*(-1.)
    def __truediv__(s,x): return s*(1./x)
    def dy(s):                       # rho d/drho
        c={}
        for (a,b),v in s.c.items():
            if a: c[(a,b)]=c.get((a,b),0.)+a*v
            if b: c[(a,b-1)]=c.get((a,b-1),0.)+b*v
        return Fn(c)
    def d2(s): f=s.dy(); return (f.dy()+(-f))*Fn({(-2,0):1.})         # (d/drho)^2
def logR(x): m=np.log(x.m); return R(m,(x.r/((x.m-x.r)*(1-8*u))+16*u*np.abs(m)+u)*UP)
def peval(p,x,coef_err=1e-13):       # interval evaluation; coefficients carry a relative error for their own computation
    v=R(np.zeros_like(x.m)); y=logR(x); xi=x.inv(); pr={0:R(np.ones_like(x.m))}; py={0:pr[0]}
    for a in range(1,9): pr[a]=pr[a-1]*x; pr[-a]=pr[1-a]*xi; py[a]=py[a-1]*y
    for (a,b),c in p.c.items(): v=v+pr[a]*py[b]*R(c,abs(c)*coef_err+1e-15)
    return v
RHO=Fn({(1,0):1.}); W=Fn({(1,0):1.,(0,0):-1.}); ONE=Fn({(0,0):1.})
def poly(c,var):
    r=Fn({}); q=ONE; v=W if var=='w' else Fn({(0,1):1.})
    for a in c: r=r+q*float(a); q=q*v
    return r

MJ=[(m,j) for m in (0,1,3) for j in (1,2)]
def basis(X,q,S,s,i,i1,one):
    """functions of the rows 0,11,22,12 (without the factor sin cos),d for every multiplier; X, q=cos^2, S=sin^2, s=sqrt(1+Xq), i=1/s, i1=1/(1+s)"""
    a2=X*q; s2=one+a2; i2=i*i; i3=i2*i; k={1:q*i*i1,3:q*(one+s+s2)*i3*i1}; im={0:one,1:i,3:i3}; s2m={0:s2,1:s,3:i}; f={}
    def rows(nm,al=None,be=None,ga=None):      # be: coefficient of Q_{n tau}/(X sin cos)
        r11=[];r22=[];r12=[]
        if al is not None: r11.append(al*q); r22.append(al*S); r12.append(al)
        if be is not None: r11.append(be*(S*q)*(-1.)); r22.append(be*(S*q)); r12.append(be*(q+S*(-1.))*.5)
        if ga is not None: r11.append(ga*S); r22.append(ga*q); r12.append(ga*(-1.))
        for r,l in ((1,r11),(2,r22),(3,r12)):
            v=l[0]
            for t in l[1:]: v=v+t
            f['%s|%d'%(nm,r)]=v
    f['rho|0']=(S*(one*2.+a2*3.)*i+q*2.)*(-1.); f['c2|0']=q*i1; rows('rho',k[3]+S*i3*(-1.),(i+i3)*(-2.)); f['rho|4']=k[3]*(-1.)
    for m in (1,3): f['h%d|0'%m]=(s2*k[m]+q*im[m]*float(m))*(-1.); f['h%dp|0'%m]=a2*k[m]*(-1.); rows('h%d'%m,k[m]+q*im[m]*i2*float(m))
    for m,j in MJ:
        B=S if j==1 else X*S*S; E=one if j==1 else X*S; nm='h%d%d'%(m,j)
        f[nm+'|0']=B*(s2m[m]+a2*im[m]*float(2*j-m)); f[nm+'p|0']=B*a2*im[m]; rows(nm,B*(im[m]+a2*im[m]*i2*float(-m))*(-1.),E*im[m]*float(2*j))
    f['F2|0']=X*S*q; f['F1|0']=q*(-1.); rows('F1',None,one*4.,q)
    return f
def full(X,q):                                  # R or Taylor objects
    one=1.; D=X*q+one; s=D.sqrt(); O=(X*0.+one) if not isinstance(X,T) else const(1.,X)
    return basis(X,q,q*(-1.)+one,s,s.inv(),(s+one).inv(),O)
class Mj(float):                                # upper bounds of absolute values
    def __add__(a,b): return Mj(float(a)+abs(float(b)))
    __radd__=__add__
    def __mul__(a,b): return Mj(float(a)*abs(float(b)))
    __rmul__=__mul__
def majorants(Xtop):
    qM=1.125; i=1/np.sqrt(1-Xtop/8)*(1+1e-12); return basis(Mj(Xtop),Mj(qM),Mj(qM),Mj(np.sqrt(1+qM*Xtop)*(1+1e-12)),Mj(i),Mj(1.),Mj(1.))
def readcert(fn):
    C={}
    for l in open(fn):
        if l.strip() and l[0]!='#': a,v=l.split(); k,_,j=a.partition('_'); C.setdefault(k,{})[int(j or 0)]=int(v)/2**22
    return {k:poly([v.get(j,0.) for j in range(max(v)+1)],'w') for k,v in C.items()}
def terms(C):
    rho=RHO; c2=C['c2']; F=C['F']; F1=F.dy(); F2=F1.dy(); w0=(rho*W+(F*W)*(-2.)+(C['nud']*W*W)*(-1.))*.5; u0=w0+F*W*2.+C['nuq']*W*W*(-.5); z=[(0,rho,'rho|0'),(0,c2*rho,'c2|0'),(4,rho,'rho|4'),(0,F2+F1*3.,'F2|0'),(0,F1,'F1|0')]
    z+=[(r,rho,'rho|%d'%r) for r in (1,2,3)]+[(r,F1,'F1|%d'%r) for r in (1,2,3)]
    for nm in ['h1','h3']+['h%d%d'%mj for mj in MJ]: z+=[(0,C[nm],nm+'|0'),(0,C[nm].dy(),nm+'p|0')]+[(r,C[nm],nm+'|%d'%r) for r in (1,2,3)]
    l=[(r,W*p,'m:'+nm) for r,p,nm in z if r!=3]+[(0,u0+u0.dy()+(rho*2.+ONE*(-1.))*F*(-1.),'1'),(2,(W*2.+rho)*F+w0*2.+w0.dy(),'1')]
    for j in (1,2,3):
        P,Q=C['phi%d'%j],C['th%d'%j]; l+=[(0,P+P.dy(),'P%d'%j),(0,P,'A%d'%j),(1,P,'B%d'%j),(1,Q,'P/X%d'%j),(2,Q*2.+Q.dy(),'P%d'%j),(2,Q,'C%d'%j),(2,P*(-1.),'P/X%d'%j),(4,Q,'D%d'%j)]
    return z,l,(C['c2']+C['nud']*(-1.)+C['nuq']*(-1.),C['nuq']*.5,C['nud'])
def xfun(nm,X,one):
    if nm=='1': return one
    io=(X+1.).inv(); r=(X+1.).sqrt(); ir=r.inv(); j=int(nm[-1]); PX={1:io,2:X*io*io,3:ir*(r+1.).inv()}[j]; P=X*PX; dP={1:io*io,2:X*io*io*io*2.,3:ir*io*.5}[j]; k=nm[:-1]     # P_j/X, P_j, P_j'
    if k=='P': return P
    if k=='P/X': return PX
    if k=='A': return (X+1.)*dP*2.+PX*2.
    if k=='B': return dP*(-2.)+PX*(-1.)
    if k=='C': return (X+1.)*dP*2.+PX
    if k=='D': return (PX+dP)*(-2.)
    raise ValueError(nm)
def upint(p,q,d):
    """upper bound of the integral of a product of two nonnegative functions that lie below the linear interpolants of p,q (last axis: nodes)"""
    s=((p[...,:-1]*q[...,:-1]+p[...,1:]*q[...,1:])/3+(p[...,:-1]*q[...,1:]+p[...,1:]*q[...,:-1])/6).sum(-1); return s*d*(1+1e-11)
# ------------------------------------------------------------------ the planar bounds
ctx.prec=80
def logD_low(mu,tn):
    """lower bounds of log D(mu,sqrt(t)) at the nodes tn[k] (ball arithmetic): dD/dt = sinh(mu sqrt(t/(1+t)))/sqrt(t) =: s(t) = mu/sqrt(1+t) * Sh(mu^2 t/(1+t)), Sh(z)=sum z^n/(2n+1)!"""
    pi=arb.pi(); Wm=[pi,arb(2)]
    for m in range(2,42): Wm.append(Wm[m-2]*(m-1)/m)
    mu=arb(mu); D=arb(0); c=mu
    for k in range(40): D+=c*Wm[k+1]; c=c*mu/(k+1)
    def s(a,b):                                   # enclosure on [a,b]
        t=arb((a+b)/2,(b-a)/2*(1+1e-12)+1e-300); th=mu*mu*t/(1+t); x=arb(1); v=arb(0)
        for n in range(20): v+=x; x=x*th/((2*n+2)*(2*n+3))
        return mu/(1+t).sqrt()*(v+arb(0,'1e-12'))
    out=[D.log()]
    for a,b in zip(tn[:-1],tn[1:]): D+=s(float(a),float(b))*(arb(float(b))-arb(float(a))); out.append(D.log())
    return np.array([float(o.mid())-float(o.rad())-1e-13 for o in out])
def beta_lower(v):
    """lower bound for beta(v), v>=1: alpha-sin(alpha)=(pi/2)(1-1/b)"""
    b2=np.pi**2/4-v*v
    if b2<=1: return 1-1e-9 if b2>1-1e-7 else 1.0
    b=np.sqrt(b2)*(1-1e-14); K=np.pi/2*(1-1/(b*(1+3e-14)))*(1+1e-13)+1e-15; lo,hi=0.,2.5
    for _ in range(200):
        m=(lo+hi)/2
        if m-np.sin(m)>K+1e-14: hi=m
        else: lo=m
    return b*np.cos(hi)*(1-1e-13)-1e-14
def upint(p,q,d):
    """upper bound of the integral of a product of two nonnegative functions that lie below the linear interpolants of p,q (last axis: nodes)"""
    s=((p[...,:-1]*q[...,:-1]+p[...,1:]*q[...,1:])/3+(p[...,:-1]*q[...,1:]+p[...,1:]*q[...,:-1])/6).sum(-1); return s*d*(1+1e-11)
# ------------------------------------------------------------------ main verification
HERE=os.path.dirname(os.path.abspath(__file__)); ANC=os.path.join(HERE,'..'); T0=2.0**-9
rows_=lambda fn:[[float(t) for t in l.split()] for l in open(os.path.join(ANC,fn)) if l.strip() and l[0]!='#']
N,NF,NB=128,1024,90
class Grid:
    """everything that depends only on the grid in X"""
    def __init__(g,Xtop,h_X,names,lnames):
        nX=int(np.ceil(Xtop/h_X)); g.XN=XN=np.linspace(0,Xtop*(1+1e-12),nX+1); g.hX=(XN[1]-XN[0])*(1+1e-12); assert XN[-1]<7
        n=np.arange(N); q=(1+np.cos((2*n+1)*np.pi/N))/2; f=full(R(XN[:,None]+0*q[None,:]),R(q[None,:]+0*XN[:,None],4*u)); g.m=m=np.arange(0,N//2)
        ang=(m[:,None]*(2*n[None,:]+1))%(2*N); CT=R(np.cos(ang*np.pi/N),6*u); ST=R(np.sin(ang*np.pi/N),6*u); s2=R(np.sin((2*n+1)*np.pi/N),6*u); coef={}
        for nm in names:
            v=f[nm]; v=R(np.broadcast_to(v.m,(nX+1,N)),np.broadcast_to(v.r,(nX+1,N)))
            coef[nm]=matmul(v*s2*.5,R(ST.m.T,ST.r))*(2./N) if nm[-1]=='3' else matmul(v,R(CT.m.T,CT.r))*(2./N)
        g.coef=coef; g.fb={k:float(v) for k,v in majorants(XN[-1]).items()}
        phi=np.arange(NF+1); mm=m[1:]; ang=(2*mm[:,None]*phi[None,:])%(2*NF); CF=R(np.cos(ang*np.pi/NF)*mm[:,None],8*u*mm[:,None]); SF=R(np.sin(ang*np.pi/NF)*mm[:,None],8*u*mm[:,None]); g.hat={}; g.sec={}
        for nm in names: A=R(coef[nm].m[:,1:],coef[nm].r[:,1:]); g.hat[nm]=matmul(A,SF if nm[-1]=='3' else CF); g.sec[nm]=(A.mag()*(4.*mm**3)).sum(1)*(1+1e-12)
        XR=R(XN); one=R(np.ones_like(XN)); g.lx={nm:(R(coef[nm[2:]].m[:,0]/2,coef[nm[2:]].r[:,0]) if nm.startswith('m:') else xfun(nm,XR,one)) for nm in lnames}
        # bounds for derivatives on the X-cells (Taylor objects in X and q)
        xc=(XN[1:]+XN[:-1])/2; xr=(XN[1]-XN[0])/2*(1+1e-12)+1e-15; nq=64; qc=(np.arange(nq)+.5)/nq; sh=(len(xc),nq); o=np.ones(sh); zz=R(np.zeros(sh))
        TX=T({(0,0):R(xc[:,None]*o,xr),(1,0):R(o),(2,0):zz,(0,1):zz,(1,1):zz,(2,1):zz}); TQ=T({(0,0):R(qc[None,:]*o,.5/nq*(1+1e-12)),(1,0):zz,(2,0):zz,(0,1):R(o),(1,1):zz,(2,1):zz}); ft=full(TX,TQ); mx=lambda r:r.mag().max(1); g.S1={};g.S2={};g.F0={};g.F2={}
        for nm in names:
            c_=ft[nm].c
            if nm[-1]=='3': g.S1[nm]=(c_[(0,0)].mag()+.5*c_[(0,1)].mag()).max(1)*UP; g.S2[nm]=(c_[(2,0)].mag()+.5*c_[(2,1)].mag()).max(1)*UP
            else: g.S1[nm]=mx(c_[(0,1)]); g.S2[nm]=mx(c_[(2,1)])
            g.F0['m:'+nm]=mx(c_[(0,0)]); g.F2['m:'+nm]=mx(c_[(2,0)])
        for nm in lnames:
            if not nm.startswith('m:'): v=xfun(nm,TX,const(1.,TX)); g.F0[nm]=mx(v.c[(0,0)]); g.F2[nm]=mx(v.c[(2,0)])
CO2=np.cos(np.arange(NF+1)*np.pi/NF)**2; be=np.arange(NB+1)*np.pi/2/NB; dbe=np.pi/2/NB*(1+1e-15); c2b,s2b,scb=np.cos(be)**2,np.sin(be)**2,np.sin(be)*np.cos(be); d=np.pi/NF*(1+1e-15)
def run_bin(g,z,l,nu,b,mu,nsub,TX,LD):
    """lower bounds of the left sides of (6.3) on the bin b=(r0,r1,c,ell,k)"""
    r0,r1,c,ell,k=b; XN,hX=g.XN,g.hX; rn=np.linspace(r0,r1,nsub+1); UN=np.array([mu*np.pi-2*r*LD for r in (r0,r1)])+1e-12
    H=.577
    if r0>=1: mb=beta_lower(min(r0,1.2113633)); H=max(H,(1/r0**2+1/mb**2)**-.5*(1-1e-12))
    Xm=(r1*r1/H**2-1)*(1+1e-12)+1e-12; jm=min(max(int(np.searchsorted(XN,Xm)),1),len(XN)-1); assert XN[-1]>=Xm and TX[-1]>=XN[jm]
    sl=np.diff(UN,axis=1)/np.diff(TX); cmax=max(0.,(sl[:,:-1]-sl[:,1:]).max())*(1+1e-12)+1e-13; slmax=np.abs(sl).max(); J=slice(0,jm+1); tt=np.outer(XN[J],CO2); I0,I1=np.interp(tt,TX,UN[0]),np.interp(tt,TX,UN[1]); mm_=g.m.astype(float)
    def node(r):
        rho=R(r); w=(r-r0)/(r1-r0); Bh=np.maximum((1-w)*I0+w*I1-(ell+k*(r-c))+1e-11,0); ep=d*d/8*2*XN[J]*slmax+cmax*XN[J]*d/4; Zm=[0.]*5; Zr=[0.]*5; se=[0]*5; tr=[0.]*5; cf=[0.]*5
        for (q,p,nm) in z:
            P=peval(p,rho); pm,pr=float(P.m),float(P.r); h=g.hat[nm]; ah=np.abs(h.m[J]); Zm[q]=Zm[q]+pm*h.m[J]; Zr[q]=(Zr[q]+(abs(pm)*h.r[J]+pr*(ah+h.r[J])+80*u*abs(pm)*ah)*UP)*UP
            se[q]=se[q]+(abs(pm)+pr)*g.sec[nm][J]; tr[q]+=(abs(pm)+pr)*g.fb[nm]; cf[q]=cf[q]+pm*g.coef[nm].m[J,1:]
        lv=[0.]*5; lr=[1e-13]*5
        for (q,p,nm) in l: P=peval(p,rho); v=g.lx[nm]; pm,pr=float(P.m),float(P.r); av=np.abs(np.broadcast_to(v.m,XN.shape)[J]); vr=np.broadcast_to(v.r,XN.shape)[J]; lv[q]=lv[q]+pm*np.broadcast_to(v.m,XN.shape)[J]; lr[q]=lr[q]+(abs(pm)*vr+pr*(av+vr)+120*u*abs(pm)*av)
        epsF=max(tr)*6*66*2.0**(-(N//2))*4+1e-13; assert epsF<1e-6; BB=Bh+ep[:,None]
        S=lambda Zm_,Zr_,se_:upint(BB,np.maximum(-Zm_,0)+(Zr_+epsF+(d*d/8*se_*UP)[...,None]),d)/np.pi*(1+1e-14)
        R0=lv[0]-lr[0]-S(Zm[0],Zr[0],se[0]); Rd=lv[4]-lr[4]-S(Zm[4],Zr[4],se[4]); Rb=np.empty((jm+1,NB+1)); se12=np.maximum(se[1],se[2])+.5*se[3]; zr=np.maximum(Zr[1],Zr[2])+.5*Zr[3]+40*u*(np.abs(Zm[1])+np.abs(Zm[2])+np.abs(Zm[3])); lrr=np.maximum(lr[1],lr[2])+1e-14
        qadd=zr+epsF*2.5+(d*d/8*se12*UP)[:,None]
        for o in range(NB+1): Rb[:,o]=c2b[o]*lv[1]+s2b[o]*lv[2]-lrr-upint(BB,np.maximum(-(c2b[o]*Zm[1]+s2b[o]*Zm[2]+scb[o]*Zm[3]),0)+qadd,d)/np.pi*(1+1e-14)
        Dab=np.abs(lv[1]-lv[2])+2*lrr+upint(BB,np.abs(Zm[1]-Zm[2])+2*qadd,d)/np.pi*(1+1e-14); Dc=upint(BB,np.abs(Zm[3])+2*qadd,d)/np.pi*(1+1e-14)
        return R0,Rb.min(1)-dbe**2/8*2*(Dab+Dc)*(1+1e-12),Rd,Bh,cf
    nrm=lambda A:np.sqrt(((A*mm_[1:])**2).sum(-1))*np.pi/np.sqrt(2)*(1+1e-10)+1e-10
    worst=[9.]*3; wh=[None]*3; A=node(rn[0]); j=np.arange(jm); hr=(rn[1]-rn[0])*(1+1e-13)
    for i in range(nsub):
        C_=node(rn[i+1]); rc=R((rn[i]+rn[i+1])/2,hr/2*(1+1e-12)); Zrr=np.zeros((5,jm));Zxx=np.zeros((5,jm));Lrr=np.zeros((5,jm));Lxx=np.zeros((5,jm))
        for (r,p,nm) in z: P0=float(peval(p,rc).mag()); P2=float(peval(p.d2(),rc).mag()); Zrr[r]+=P2*g.S1[nm][j]; Zxx[r]+=P0*g.S2[nm][j]
        for (r,p,nm) in l: P0=float(peval(p,rc).mag()); P2=float(peval(p.d2(),rc).mag()); Lrr[r]+=P2*g.F0[nm][j]; Lxx[r]+=P0*g.F2[nm][j]
        BA,BC=A[3],C_[3]; supB=np.maximum(np.maximum(BA[j].max(1),BA[j+1].max(1)),np.maximum(BC[j].max(1),BC[j+1].max(1)))
        dBr=np.abs(BA-BC).max(1); dBx=np.maximum(np.abs(np.diff(BA,axis=0)).max(1),np.abs(np.diff(BC,axis=0)).max(1)); dB=np.maximum(dBr[j],dBr[j+1])+dBx+2e-13
        def cross(r): Ar,Cr=A[4][r],C_[4][r]; dr=nrm(Ar-Cr); dx=np.maximum(nrm(np.diff(Ar,axis=0)),nrm(np.diff(Cr,axis=0))); return np.maximum(dr[j],dr[j+1])+dx
        eU=cmax*hX/4
        def err(rows,cr,zb):
            if len(rows)==1: q=rows[0]; Zr_,Zx_,Lr_,Lx_=Zrr[q],Zxx[q],Lrr[q],Lxx[q]
            else: Zr_=np.maximum(Zrr[1],Zrr[2])+.5*Zrr[3]; Zx_=np.maximum(Zxx[1],Zxx[2])+.5*Zxx[3]; Lr_=np.maximum(Lrr[1],Lrr[2]); Lx_=np.maximum(Lxx[1],Lxx[2])
            return (hr*hr/8*Lr_+hX*hX/8*Lx_+(supB+eU)*.5*(hr*hr/8*Zr_+hX*hX/8*Zx_)+3/8/np.pi*dB*cr+eU*zb)*(1+1e-11)
        c0,c1,c2_,c3,c4=[cross(r) for r in range(5)]
        def zn(r): v=np.maximum(nrm(A[4][r]),nrm(C_[4][r]))/np.pi+1e-6; return np.maximum(v[j],v[j+1])
        E=[err([0],c0,zn(0)),err([1,2,3],np.maximum(c1,c2_)+.5*c3,np.maximum(zn(1),zn(2))+.5*zn(3)),err([4],c4,zn(4))]
        cor=lambda q:np.minimum(np.minimum(A[q][j],A[q][j+1]),np.minimum(C_[q][j],C_[q][j+1])); tm=0. if rn[i]<=1<=rn[i+1] else min(abs(rn[i]-1),abs(rn[i+1]-1))*(1-1e-12)
        for q in range(3):
            nl=float(peval(nu[q],rc).lo()); assert nl>=0,'nu < 0'
            V=cor(q)+nl*tm*tm/XN[j+1]*(1-1e-12)-E[q]; a=int(V.argmin())
            if V[a]<worst[q]: worst[q]=float(V[a]); wh[q]=(round(float(rn[i]),4),round(float(XN[a]),3),round(float(E[q][a]),5))
        A=C_
    return worst,wh,jm*nsub
if __name__=='__main__':
    C=readcert(os.path.join(ANC,'certificate.txt')); z,l,nu=terms(C); names=sorted(set(t[2] for t in z)); lnames=sorted(set(t[2] for t in l)); B=rows_('lower_table.txt'); MU=[r[0] for r in rows_('mu_table.txt')]; i0,i1=(int(sys.argv[1]),int(sys.argv[2])) if len(sys.argv)>2 else (0,len(B)-1)
    TX=np.arange(0,2.96,.004); fine=np.linspace(0,TX[-1],4*(len(TX)-1)+1); t0=time.time(); grids={}; allok=True; best=[9.]*3; ncell=0
    def grid(Xtop,h):
        if (Xtop,h) not in grids: grids.clear(); grids[(Xtop,h)]=Grid(Xtop,h,names,lnames)
        return grids[(Xtop,h)]
    for i in range(i0,i1+1):
        b=tuple(B[i]); LD=logD_low(MU[i],fine)[::4]; LD=np.concatenate([LD[:1],LD[:-1]])      # shift by one node
        xm2=b[1]**2/.577**2-1 if b[0]<1 else 2.93; Xtop=[x for x in (.02,.05,.1,.2,.4,.8,1.4,2.1,2.94) if x>=min(xm2*1.0001,2.93)][0]; ok=False
        for nsub,h in ((3,min(.005,Xtop/60)),(6,min(.0025,Xtop/100)),(10,min(.0015,Xtop/200))):
            w,wh,nc=run_bin(grid(Xtop,h),z,l,nu,b,MU[i],nsub,TX,LD); ncell+=nc; ok=w[0]>T0 and w[1]>0 and w[2]>0
            if ok: break
        allok&=ok; best=[min(p,q) for p,q in zip(best,w)]
        if i%5==0 or not ok or i==i1: print('interval %3d rho [%.4f,%.4f] mu %.3f  %s  bounds %.5f %.5f %.5f  nsub %d h_X %.4f  %.0fs'%(i,b[0],b[1],MU[i],'ok' if ok else 'NOT PROVED '+str(wh),*w,nsub,h,time.time()-t0),flush=True)
    print('%s: intervals %d-%d, cells %d, smallest bounds of the left sides of (6.3): %.5f (needed %.5f)  %.5f  %.5f'%('VERIFIED' if allok else 'NOT VERIFIED',i0,i1,ncell,best[0],T0,best[1],best[2]))
