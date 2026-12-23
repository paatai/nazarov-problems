# Curated by Paata Ivanisvili
# N114, constructor_A4.md: rigorous verification of the inequalities (Q0), (Q1), (Q2) on the whole region.
# Midpoint-radius interval arithmetic in double precision: every number is an array (m,r) with |x-m|<=r, and r contains the rounding errors.
# usage: python3 verify_q.py certificate_file table_file [h_rho h_X [EU EO [lo:hi:h_rho:h_X ...]]]     (U = table + EU, L = table - EO; the last
#        arguments divide the range of rho into parts with different grids)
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
# ------------------------------------------------------------------ constants
MU=None      # lower end of the range of rho = first node of the table
def tables(fn):
    l=[x for x in open(fn) if x[0]!='#']; T=np.array(l[0].split(),float); A=np.array([x.split() for x in l[1:]],float); return T,A[:,0],A[:,1],A[:,2:]
EU,EO=.01,.02
class Cert:
    """coefficients: mu ; h_i ; g_ij (i, then j=1..gj) ; P_ij ; e_ij ; the multipliers are polynomials in v and X/(1+X), where v=w=rho-1 or v=y=log(rho).
    Two formats: a line "# dh gi gj pi pj ei ej: ..." (variable w), or (code_Q2/) a line "y|w dh gj gi pi pj ei ej"."""
    def __init__(s,fn):
        L=open(fn).read().split('\n'); h=[t for t in L if t[:1] in ('y','w')]; s.var='w'
        if h: t=h[0].split(); s.var=t[0]; dh,gj,gi,pi_,pj,ei,ej=[int(a) for a in t[1:]]
        else: dh,gi,gj,pi_,pj,ei,ej=[int(t) for t in L[1].split(':')[1].split()]
        x=[float(t) for t in L if t.strip() and t[0] not in '#yw']; s.x=np.array(x); s.mu=x[0]; k=1; s.h=np.array(x[k:k+dh+1]); k+=dh+1
        s.g=np.array(x[k:k+(gi+1)*gj]).reshape(gi+1,gj); k+=(gi+1)*gj; s.P=np.array(x[k:k+(pi_+1)*(pj+1)]).reshape(pi_+1,pj+1); k+=(pi_+1)*(pj+1); s.e=np.array(x[k:k+(ei+1)*(ej+1)]).reshape(ei+1,ej+1); k+=(ei+1)*(ej+1); assert k==len(x)
        s.gj=gj; s.pj=pj; s.ej=ej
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
def basis(X,q,gj):
    """X,q: Taylor objects (or R for plain values).  returns the functions of rows 0,11,22 (even), 12 (factor sc removed), d, and the means needed in l"""
    one=1.; D=X*q+one; C=D.sqrt(); s2=q*(-1.)+one; iC=C.inv(); iD=D.inv(); C1=C+one; i1=C1.inv(); iC3=iC*iD
    f={}
    f['a0']=s2*iC*(-1.)                      # rho
    f['mu']=q*i1                             # mu rho
    f['h0p']=X*s2*q*.5                       # h'
    f['h0']=X*s2*q*2.+q*(X*s2+one)*(-.5)     # h
    f['h11']=s2*q*(-1.5); f['h22']=s2*q*2.+q*q*.5
    f['a22']=s2*iC3*(-2.); f['b12']=iC3*(-2.); f['h12']=(q*2.-one)*2.-q   # (c^2-s^2)*2 - c^2, times sc
    f['ad']=q*(C1+D)*iC3*i1*(-1.)
    xi2=X*q; 
    for j in range(1,gj+1):
        iDj=iD**j; ga=q*(xi2**(j-1))*(iDj*float(2*j+1)-xi2*iDj*iD*float(2*j))
        f['gp%d'%j]=q*(xi2**j)*iDj; f['g0%d'%j]=ga*D; f['g11%d'%j]=ga*q*(-1.); f['g22%d'%j]=ga*s2*(-1.); f['g12%d'%j]=ga*(-2.)
    f['k1']=q*(C+2.)*iC*i1*i1; f['g0']=iC*i1*2.; f['k2']=q*(C*2.+one)*iC3*i1*i1
    return f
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
def terms(ce):
    """list of (row, polynomial in rho, name of function of (X,q)) for z ; and (row, polynomial, name of function of X) for l"""
    rho=RHO; mul=lambda a,b:a*b; z=[]; l=[]; h=poly(ce.h,ce.var); hp=h.dy(); rw=rho*W; lin=lambda a,b:rho*b+ONE*a
    z+=[(0,rho,'a0'),(0,ce.mu*rho,'mu'),(0,hp,'h0p'),(0,h,'h0'),(1,h,'h11'),(2,rho,'a22'),(2,h,'h22'),(3,rho,'b12'),(3,h,'h12'),(4,rho,'ad')]
    l+=[(0,rw,'m:a0'),(0,ce.mu*rw,'m:mu'),(0,mul(W,hp)/16,'X'),(0,mul(W,h)/16,'4+3X'),(0,.5*mul(rho,lin(-2.,3.)),'1')]
    l+=[(1,-.5*rw,'m:k1'),(1,-3/16*mul(W,h),'1'),(2,-.5*rw,'m:k1'),(2,.5*mul(rho,lin(-3.,4.)),'m:g0'),(2,-rw,'(1+X)m:k2'),(2,rw,'m:a22'),(2,-1/16*mul(W,h),'1')]
    for j in range(1,ce.gj+1):
        g=poly(ce.g[:,j-1],ce.var); gp=g.dy()
        z+=[(0,gp,'gp%d'%j),(0,g,'g0%d'%j),(1,g,'g11%d'%j),(2,g,'g22%d'%j),(3,g,'g12%d'%j)]
        l+=[(0,mul(W,gp),'m:gp%d'%j),(0,mul(W,g),'m:g0%d'%j),(1,mul(W,g),'m:g11%d'%j),(2,mul(W,g),'m:g22%d'%j)]
    for j in range(ce.pj+1):
        F=poly(ce.P[:,j],ce.var); Fy=F.dy(); l+=[(0,Fy,'X S^%d'%j),(0,F,'PhiA%d'%j),(1,F,'PhiB%d'%j),(2,-F,'S^%d'%j)]
    for j in range(ce.ej+1):
        e=poly(ce.e[:,j],ce.var); ey=e.dy(); l+=[(1,.5*e,'S^%d'%j),(2,e,'eA%d'%j),(2,.5*ey,'X S^%d'%j),(4,e,'eD%d'%j)]
    return z,l
def xfun(name,X,one):
    """functions of X alone: X is R, or a Taylor object"""
    inv=(X+1.).inv(); S=X*inv
    if name=='1': return one
    if name=='X': return X
    if name=='4+3X': return X*3.+4.
    j=int(name[-1]); Sj=S**j
    XSx=Sj*inv*float(j)              # X d/dX S^j = j S^j/(1+X)
    if name.startswith('X S^'): return X*Sj
    if name.startswith('S^'): return Sj
    if name.startswith('PhiA'): return (X+2.)*Sj+(X+1.)*(Sj+XSx)*2.
    if name.startswith('PhiB'): return Sj*(-3.)-XSx*2.
    if name.startswith('eA'): return Sj*.5+X*Sj+(X+1.)*(Sj+XSx)
    if name.startswith('eD'): return Sj*(-2.)-XSx
    raise ValueError(name)
# ------------------------------------------------------------------ main verification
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
def verify(certfile,tabfile,h_rho=.005,h_X=.01,N=128,NF=1024,NB=90,verbose=True,part=None):
    global MU
    t0=time.time(); ce=Cert(certfile); TX,RN,LN,UN=tables(tabfile); MU=float(RN[0]); z,l=terms(ce)
    # nodes
    rn=[]
    for a,b in zip(RN[:-1],RN[1:]): k=int(np.ceil((b-a)/h_rho-1e-9)); rn+=[a+(b-a)*i/k for i in range(k)]
    rn=np.array(rn+[RN[-1]]); assert rn[0]<=MU and rn[-1]>=np.sqrt(np.pi**2/4-1)+1e-9
    if part: rn=np.unique(np.concatenate([[part[0],part[1]],rn[(rn>part[0]+1e-9)&(rn<part[1]-1e-9)]]))
    def Xm(a,b):
        x=b*b/MU**2-1
        if a>=1: x=min(x,b*b/beta_lower(a)**2)
        return x*(1+1e-12)+1e-12
    XM=np.array([Xm(a,b) for a,b in zip(rn[:-1],rn[1:])]); Xtop=XM.max(); nX=int(np.ceil(Xtop/h_X)); XN=np.linspace(0,Xtop*(1+1e-12),nX+1); hX=(XN[1]-XN[0])*(1+1e-12)
    # Fourier coefficients of the basis functions at the nodes XN
    n=np.arange(N); q=(1+np.cos((2*n+1)*np.pi/N))/2; Q=R(q[None,:]+0*XN[:,None],4*u); X=R(XN[:,None]+0*q[None,:]); f=basis(X,Q,ce.gj); MM=N//2-1; m=np.arange(0,MM+1)
    ang=(m[:,None]*(2*n[None,:]+1))%(2*N); CT=R(np.cos(ang*np.pi/N),6*u); ST=R(np.sin(ang*np.pi/N),6*u); s2=R(np.sin((2*n+1)*np.pi/N),6*u)
    names=[t[2] for t in z]; coef={}
    for nm in f:
        g=f[nm]; g=R(np.broadcast_to(g.m,X.m.shape),np.broadcast_to(g.r,X.m.shape))
        if nm in ('b12','h12') or nm.startswith('g12'): g=g*s2*.5; A=matmul(g,R(ST.m.T,ST.r))*(2./N)
        else: A=matmul(g,R(CT.m.T,CT.r))*(2./N)
        coef[nm]=A
    means={nm:R(coef[nm].m[:,0]/2,coef[nm].r[:,0]) for nm in f}
    # bound for the truncation error (functions are analytic in |Im 2psi|<=log 2)
    qM=1.125; iD=1/(1-Xtop/8); iC=np.sqrt(iD); DM=1+qM*Xtop; CMx=np.sqrt(DM); rat=1+iD; assert Xtop<7
    fb={'a0':qM*iC,'mu':qM,'h0p':Xtop*qM*qM/2,'h0':2*Xtop*qM*qM+.5*qM*(1+Xtop*qM),'h11':1.5*qM*qM,'h22':2*qM*qM+qM*qM/2,'a22':2*qM*iC*iD,'b12':2*iC*iD,'h12':3*qM+2,'ad':qM*(1+CMx+DM)*iC*iD}
    for j in range(1,ce.gj+1):
        ga=qM*iD*rat**(j-1)*((2*j+1)+2*j*rat); fb.update({'gp%d'%j:qM*rat**j,'g0%d'%j:ga*DM,'g11%d'%j:ga*qM,'g22%d'%j:ga*qM,'g12%d'%j:2*ga})
    # transforms on the phi grid
    phi_n=np.arange(NF+1); mm=m[1:]; ang=(2*mm[:,None]*phi_n[None,:])%(2*NF); CF=R(np.cos(ang*np.pi/NF)*mm[:,None],8*u*mm[:,None]); SF=R(np.sin(ang*np.pi/NF)*mm[:,None],8*u*mm[:,None]); d=np.pi/NF*(1+1e-15)
    hat={}; sec={}
    for nm in set(names):
        S=SF if (nm in('b12','h12') or nm.startswith('g12')) else CF; A=R(coef[nm].m[:,1:],coef[nm].r[:,1:]); hat[nm]=matmul(A,S); sec[nm]=(A.mag()*(4.*mm**3)).sum(1)*(1+1e-12)
    # functions of X alone at the nodes
    XR=R(XN); one=R(np.ones_like(XN)); lx={}
    for (_,_,nm) in l:
        if nm not in lx:
            if nm.startswith('m:'): lx[nm]=means[nm[2:]]
            elif nm.startswith('(1+X)m:'): lx[nm]=(XR+1.)*means[nm[7:]]
            else: lx[nm]=xfun(nm,XR,one)
    # bounds for derivatives on the X-cells
    xc=(XN[1:]+XN[:-1])/2; xr=(XN[1]-XN[0])/2*(1+1e-12)+1e-15; nq=64; qc=(np.arange(nq)+.5)/nq; sh=(len(xc),nq); o=np.ones(sh); zz=R(np.zeros(sh))
    TXx=T({(0,0):R(xc[:,None]*o,xr),(1,0):R(o),(2,0):zz,(0,1):zz,(1,1):zz,(2,1):zz}); TQ=T({(0,0):R(qc[None,:]*o,.5/nq*(1+1e-12)),(1,0):zz,(2,0):zz,(0,1):R(o),(1,1):zz,(2,1):zz}); ft=basis(TXx,TQ,ce.gj)
    mx=lambda r:r.mag().max(1); S1={};S2={};F0={};F2={}
    for nm in f:
        c_=ft[nm].c
        if nm in('b12','h12') or nm.startswith('g12'): S1[nm]=(c_[(0,0)].mag()+.5*c_[(0,1)].mag()).max(1)*UP; S2[nm]=(c_[(2,0)].mag()+.5*c_[(2,1)].mag()).max(1)*UP
        else: S1[nm]=mx(c_[(0,1)]); S2[nm]=mx(c_[(2,1)])
        F0['m:'+nm]=mx(c_[(0,0)]); F2['m:'+nm]=mx(c_[(2,0)])
    k2=ft['k2']*(TXx+1.); F0['(1+X)m:k2']=mx(k2.c[(0,0)]); F2['(1+X)m:k2']=mx(k2.c[(2,0)])
    for nm in lx:
        if nm not in F0: g=xfun(nm,TXx,const(1.,TXx)); F0[nm]=mx(g.c[(0,0)]); F2[nm]=mx(g.c[(2,0)])
    # the table of U: concavity defect and slopes in t
    sl=np.diff(UN,axis=1)/np.diff(TX); cmax=max(0.,(sl[:,:-1]-sl[:,1:]).max())*(1+1e-12)+1e-13; slmax=np.abs(sl).max(); 
    if verbose: print('nodes: rho',len(rn),' X',len(XN),' Xtop %.4f'%Xtop,' cells',int(sum((XN[:-1]<x).sum() for x in XM)),' concavity defect of U_table in t: %.2e'%cmax,' setup %.1fs'%(time.time()-t0),flush=True)
    be=np.arange(NB+1)*np.pi/2/NB; dbe=np.pi/2/NB*(1+1e-15); c2,s2b,scb=np.cos(be)**2,np.sin(be)**2,np.sin(be)*np.cos(be)
    cos2=np.cos(phi_n*np.pi/NF)**2; ROWS=range(5)
    def node(i,jm):
        """values at (rn[i],XN[0..jm])"""
        rho=R(rn[i]); J=slice(0,jm+1); a=int(np.clip(np.searchsorted(RN,rn[i],side='right')-1,0,len(RN)-2)); w=(rn[i]-RN[a])/(RN[a+1]-RN[a]); t=np.outer(XN[J],cos2)
        B=(1-w)*np.interp(t,TX,UN[a])+w*np.interp(t,TX,UN[a+1])+EU-((1-w)*LN[a]+w*LN[a+1]-EO); Bh=np.maximum(B+1e-13,0)
        ep=d*d/8*2*XN[J]*slmax+cmax*XN[J]*d/4; Zm=[None]*5; Zr=[None]*5; ab=[0]*5; se=[0]*5; tr=[0.]*5; cf=[None]*5
        for (r,p,nm) in z:
            P=peval(p,rho); pm,pr=float(P.m),float(P.r); h=hat[nm]; ah=np.abs(h.m[J]); q_=pm*h.m[J]
            Zm[r]=q_ if Zm[r] is None else Zm[r]+q_; e=(abs(pm)*h.r[J]+pr*(ah+h.r[J])+20*u*abs(pm)*ah)*UP; Zr[r]=e if Zr[r] is None else (Zr[r]+e)*UP
            se[r]=se[r]+(abs(pm)+pr)*sec[nm][J]; tr[r]+=(abs(pm)+pr)*fb[nm]; c_=pm*coef[nm].m[J,1:]; cf[r]=c_ if cf[r] is None else cf[r]+c_
        lv=[0]*5; lr=[0]*5
        for (r,p,nm) in l:
            P=peval(p,rho); v=lx[nm]; pm,pr=float(P.m),float(P.r); av=np.abs(v.m[J]); lv[r]=lv[r]+pm*v.m[J]; lr[r]=lr[r]+(abs(pm)*np.broadcast_to(v.r,v.m.shape)[J]+pr*(av+np.broadcast_to(v.r,v.m.shape)[J])+60*u*abs(pm)*av)
        epsF=max(tr)*6*66*2.0**(-(N//2))*4+1e-13; assert epsF<1e-6
        def I(Zm_,Zr_,se_): # upper bound of (1/pi) int B * zhat_-
            qh=np.maximum(-Zm_,0)+(Zr_+epsF+(d*d/8*se_*UP)[...,None]); return upint(Bh+ep[:,None],qh,d)/np.pi*(1+1e-14)
        R0=lv[0]-lr[0]-I(Zm[0],Zr[0],se[0]); Rd=lv[4]-lr[4]-I(Zm[4],Zr[4],se[4]); Rb=np.empty((jm+1,NB+1)); se12=np.maximum(se[1],se[2])+.5*se[3]; zr=np.maximum(Zr[1],Zr[2])+.5*Zr[3]+40*u*(np.abs(Zm[1])+np.abs(Zm[2])+np.abs(Zm[3])); lrr=np.maximum(lr[1],lr[2])+1e-14
        qadd=zr+epsF*2.5+(d*d/8*se12*UP)[:,None]; BB=Bh+ep[:,None]
        for b in range(NB+1): Rb[:,b]=c2[b]*lv[1]+s2b[b]*lv[2]-lrr-upint(BB,np.maximum(-(c2[b]*Zm[1]+s2b[b]*Zm[2]+scb[b]*Zm[3]),0)+qadd,d)/np.pi*(1+1e-14)
        # error of the beta grid: |q''|<=2(|a-b|+|c|)
        qa2=2*qadd   # |zhat_11-zhat_22| and |zhat_12| are convex functions of the transforms: interpolation error and radii as before
        Dab=np.abs(lv[1]-lv[2])+2*lrr+upint(BB,np.abs(Zm[1]-Zm[2])+qa2,d)/np.pi*(1+1e-14); Dc=upint(BB,np.abs(Zm[3])+qa2,d)/np.pi*(1+1e-14)
        return R0,Rb.min(1)-dbe**2/8*2*(Dab+Dc)*(1+1e-12),Rd,Bh,cf
    worst=[9.,9.,9.]; wh=[None]*3; prev=None; ncell=0; mm_=mm.astype(float); errmax=0
    nrm=lambda A:np.sqrt(((A*mm_)**2).sum(-1))*np.pi/np.sqrt(2)*(1+1e-10)+1e-10
    for i in range(len(rn)-1):
        jm=int(np.searchsorted(XN,XM[i])); jm=min(max(jm,1),len(XN)-1)
        A=node(i,jm) if prev is None or prev[1]<jm else prev[0]; C_=node(i+1,max(jm,min(int(np.searchsorted(XN,XM[i+1])) if i+1<len(XM) else jm,len(XN)-1))); prev=(C_,C_[0].shape[0]-1); j=np.arange(jm); hr=(rn[i+1]-rn[i])*(1+1e-14)
        rc=R((rn[i]+rn[i+1])/2,hr/2*(1+1e-12)); Zrr=np.zeros((5,jm));Zxx=np.zeros((5,jm));Lrr=np.zeros((5,jm));Lxx=np.zeros((5,jm))
        for (r,p,nm) in z: P0=float(peval(p,rc).mag()); P2=float(peval(p.d2(),rc).mag()); Zrr[r]+=P2*S1[nm][j]; Zxx[r]+=P0*S2[nm][j]
        for (r,p,nm) in l: P0=float(peval(p,rc).mag()); P2=float(peval(p.d2(),rc).mag()); Lrr[r]+=P2*F0[nm][j]; Lxx[r]+=P0*F2[nm][j]
        BA,BC=A[3],C_[3]; supB=np.maximum(np.maximum(BA[j].max(1),BA[j+1].max(1)),np.maximum(BC[j].max(1),BC[j+1].max(1)))
        dBr=np.abs(BA[:jm+1]-BC[:jm+1]).max(1); dBx=np.maximum(np.abs(np.diff(BA[:jm+1],axis=0)).max(1),np.abs(np.diff(BC[:jm+1],axis=0)).max(1)); dB=np.maximum(dBr[j],dBr[j+1])+dBx+2e-13
        def cross(r): Ar,Cr=A[4][r][:jm+1],C_[4][r][:jm+1]; dr=nrm(Ar-Cr); dx=np.maximum(nrm(np.diff(Ar,axis=0)),nrm(np.diff(Cr,axis=0))); return np.maximum(dr[j],dr[j+1])+dx
        eU=cmax*hX/4
        def err(rows,cr,zb): 
            if len(rows)==1: r=rows[0]; Zr_,Zx_,Lr_,Lx_=Zrr[r],Zxx[r],Lrr[r],Lxx[r]
            else: Zr_=np.maximum(Zrr[1],Zrr[2])+.5*Zrr[3]; Zx_=np.maximum(Zxx[1],Zxx[2])+.5*Zxx[3]; Lr_=np.maximum(Lrr[1],Lrr[2]); Lx_=np.maximum(Lxx[1],Lxx[2])
            return (hr*hr/8*Lr_+hX*hX/8*Lx_+(supB+eU)*.5*(hr*hr/8*Zr_+hX*hX/8*Zx_)+3/8/np.pi*dB*cr+eU*zb)*(1+1e-11)
        c0,c1,c2_,c3,c4=[cross(r) for r in ROWS]; 
        def zn(r): v=np.maximum(nrm(A[4][r][:jm+1]),nrm(C_[4][r][:jm+1]))/np.pi+1e-6; return np.maximum(v[j],v[j+1])
        E=[err([0],c0,zn(0)),err([1,2,3],np.maximum(c1,c2_)+.5*c3,np.maximum(zn(1),zn(2))+.5*zn(3)),err([4],c4,zn(4))]
        cor=lambda k:np.minimum(np.minimum(A[k][j],A[k][j+1]),np.minimum(C_[k][j],C_[k][j+1]))
        # (1+mu)(rho-1)^2/X is jointly convex, so it is at least its tangent plane at the centre of the cell, an affine function of the corner values
        rcm,xcm=(rn[i]+rn[i+1])/2,(XN[j]+XN[j+1])/2; wc=rcm-1; g0=(1+ce.mu)*wc*wc/xcm; gr=2*(1+ce.mu)*wc/xcm; gx=-(1+ce.mu)*wc*wc/xcm**2
        tan=lambda a,b:g0+gr*(rn[a]-rcm)+gx*(XN[b]-xcm)-1e-12*(1+np.abs(g0)+np.abs(gr)+np.abs(gx))
        v0=np.minimum(np.minimum(A[0][j]+tan(i,j),A[0][j+1]+tan(i,j+1)),np.minimum(C_[0][j]+tan(i+1,j),C_[0][j+1]+tan(i+1,j+1)))
        wmin=0. if rn[i]<=1<=rn[i+1] else min(abs(rn[i]-1),abs(rn[i+1]-1))*(1-1e-12); v0=np.maximum(v0,cor(0)+(1+ce.mu)*wmin**2/XN[j+1]*(1-1e-12))
        V=[v0-E[0],cor(1)-E[1],cor(2)-E[2]]; ncell+=jm; errmax=max(errmax,max(e.max() for e in E))
        for k in range(3):
            a=int(V[k].argmin()); 
            if V[k][a]<worst[k]: worst[k]=float(V[k][a]); wh[k]=(round(float(rn[i]),4),round(float(XN[a]),3),'error term %.5f'%E[k][a])
        if verbose and i%20==0: print('  rho %.3f  minima so far '%rn[i],np.round(worst,5),' %.0fs'%(time.time()-t0),flush=True)
    print('cells',ncell,' largest error term %.5f'%errmax); 
    for k,nm in enumerate(('Q0 (t)','Q1','Q2')): print(nm,'lower bound %.6f'%worst[k],'at',wh[k])
    ok=worst[0]>0 and worst[1]>=0 and worst[2]>=0 and ce.mu>=-1; print('VERIFIED' if ok else 'NOT VERIFIED','  time %.0fs'%(time.time()-t0)); return ok,worst
if __name__=="__main__":
    a=sys.argv; tab=a[2] if len(a)>2 else 'planar_tables.txt'
    if len(a)>6: EU,EO=float(a[5]),float(a[6])      # safety terms: U_table+EU, L_table-EO
    if len(a)>7:
        P=[[float(t) for t in x.split(':')] for x in a[7:]]; rt=tables(tab)[1]; assert P[0][0]<=rt[0] and P[-1][1]>=rt[-1] and all(p[1]==q[0] for p,q in zip(P,P[1:])); P[-1][1]=float(rt[-1])
        V=[]
        for p in P: print('part %.4f <= rho <= %.4f, h_rho %g, h_X %g'%tuple(p)); V.append(verify(a[1],tab,p[2],p[3],part=p[:2]))
        w=np.min([v[1] for v in V],axis=0); print('all parts: Q0 %.6f  Q1 %.6f  Q2 %.6f '%tuple(w),'VERIFIED' if all(v[0] for v in V) else 'NOT VERIFIED')
    else: verify(a[1],tab,float(a[3]) if len(a)>3 else .005,float(a[4]) if len(a)>4 else .01)
