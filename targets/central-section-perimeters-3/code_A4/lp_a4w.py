# Curated by Paata Ivanisvili
# N114, note A4: planar bounds and the pointwise inequalities (floating point, no rigorous error bounds)
import numpy as np, sys, time
from scipy.optimize import linprog
import scipy.sparse as sp
MU,M=.56,1.2114          # a priori bounds (1.3), (1.4) of constructor_A2.md
# ---------- beta(v): if |V|=v, V in the boundary of K, then rho_K(e)>=beta(v) for all e orthogonal to V
_v=np.linspace(1.,1.2114,400); _b=np.sqrt(np.maximum(np.pi**2/4-_v*_v,1.0)); _k=(np.pi/2)*(1-1/_b); _al=np.linspace(0,np.pi/2,4000)
_be=_b*np.cos(np.interp(_k,_al-np.sin(_al),_al))
def beta(v): return np.interp(v,_v,_be,left=0.)
# ---------- upper bound
def zeta(lam,ze,n=3000):
    """solve backwards (sin z)' = cos z - 1/(lam sin r), z(pi/2)=ze ; returns r grid (decreasing) and zeta"""
    r=np.linspace(np.pi/2,.02,n); h=r[1]-r[0]; z=np.zeros(n); z[0]=ze
    f=lambda r,z:1-1/(lam*np.sin(r)*np.cos(z))
    for i in range(n-1):
        k1=f(r[i],z[i]); k2=f(r[i]+h/2,z[i]+h/2*k1); k3=f(r[i]+h/2,z[i]+h/2*k2); k4=f(r[i]+h,z[i]+h*k3); z[i+1]=z[i]+h*(k1+2*k2+2*k3+k4)/6
        if abs(z[i+1])>1.45: return r[:i+1],z[:i+1]
    return r,z
def up_table(xs,lams=np.linspace(.8,2.6,37),zes=np.linspace(-.6,.6,13)):
    """returns list of (lam, ell(x)) with up(rho0,x)=min lam*pi+rho0*ell"""
    out=[]
    cache={}
    def ell(lam,ze,x):   # ln(1/(2(cot r* - x))), r*+atan(x)... tangent slope of support line at r: angle r+atan(x)
        r,z=cache[(lam,round(float(ze),6)+0.)]; g=z-(r+np.arctan(x)); k=np.where((g[:-1]<0)&(g[1:]>=0))[0]
        if len(k)==0: return np.inf
        k=k[0]; t=g[k]/(g[k]-g[k+1]); rs=r[k]+t*(r[k+1]-r[k]); d=1/np.tan(rs)-x
        return np.log(1/(2*d)) if d>1e-6 else np.inf
    for lam in lams:
        for ze in zes: cache[(lam,round(float(ze),6)+0.)]=zeta(lam,ze)
    for lam in lams:
        L=np.array([min(ell(lam,ze,x)+ell(lam,-ze,-x) for ze in zes) for x in xs]); out.append((lam,L))
    return out
def up(rho0,tab): return np.min([lam*np.pi+rho0*L for lam,L in tab],axis=0)
# ---------- lower bound: sup of -A_half+lam*length over convex arcs, by chains with vertices on the boundary of the admissible region
LAMS=np.linspace(.6,2.4,13)
def J2(r0,re,t0,te,Mx,lams,n=40,below=None):
    """sup of -A_half+lam*len over convex arcs in R(t0,te,Mx) with rho(below[0])>=below[1]"""
    th=np.linspace(0,np.pi/2,n+1)[1:-1]; sn,cs=np.sin(th),np.cos(th); a=cs-t0*sn; b=sn-te*cs
    rad=np.minimum(Mx,np.minimum(np.where(a>1e-9,r0/np.maximum(a,1e-9),9),np.where(b>1e-9,re/np.maximum(b,1e-9),9)))
    z=np.append(rad*sn,re); s=np.append(rad*cs,0.); k=len(z); lam=lams[:,None]; ang=np.append(th,np.pi/2)
    def edge(z1,s1,z2,s2):
        dz=z2-z1
        with np.errstate(divide='ignore',invalid='ignore'): I=np.where(np.abs(dz)<1e-7,(s1-s2)/z1,(s1*z2-s2*z1)/dz*np.log(z2/z1))
        return I,np.hypot(dz,s2-s1)
    I,D=edge(z[:,None],s[:,None],z[None,:],s[None,:]); I0=r0*np.log(z/(2*r0)); D0=np.hypot(z,s-r0)
    if below is not None and 1e-6<below[0]<np.pi/2-1e-6 and below[1]>0:
        u=(np.sin(below[0]),np.cos(below[0])); a_=u[1]-t0*u[0]; b_=u[0]-te*u[1]; rb=min(Mx,r0/a_ if a_>1e-9 else 9,re/b_ if b_>1e-9 else 9)
        if rb<below[1]*(1-1e-3): return None
        qz,qs=below[1]*u[0],below[1]*u[1]
        zi,zj,si,sj=z[:,None],z[None,:],s[:,None],s[None,:]
        with np.errstate(divide='ignore',invalid='ignore'):
            rc=(zi*sj-zj*si)/(u[0]*(sj-si)-u[1]*(zj-zi)); rc0=(-z*r0)/(u[0]*(s-r0)-u[1]*z)
        cr=(ang[:,None]<below[0])&(ang[None,:]>below[0])&(rc<below[1]); cr0=(ang>below[0])&(rc0<below[1])
        I1,D1=edge(z,s,qz,qs); I2,D2=edge(qz,qs,z,s); I=np.where(cr,I1[:,None]+I2[None,:],I); D=np.where(cr,D1[:,None]+D2[None,:],D)
        I0=np.where(cr0,r0*np.log(qz/(2*r0))+I2,I0); D0=np.where(cr0,np.hypot(qz,qs-r0)+D2,D0)
    W=np.full((len(lams),k),-1e9); W[:,-1]=0.
    for i in range(k-2,-1,-1): W[:,i]=(-I[i,i+1:]+lam*D[i,i+1:]+W[:,i+1:]).max(1)
    return (-I0+lam*D0+W).max(1)
def bfun(v): return np.sqrt(np.pi**2/4-v*v)
def lo2(r0,nre=16,nR=5,nr=10,ntau=6,lams=LAMS,n=36,Rsplit=1.08,verbose=False):
    """partition by R*=max rho over S"""
    tam=np.sqrt(max((r0/MU)**2-1,1e-12)); hi=min(M,bfun(r0)); b0=max(MU,float(beta(r0))); best=(9.,None); TAU=np.linspace(-1,1,ntau+1); LP=lams*np.pi
    edges=np.concatenate([[r0],np.linspace(max(Rsplit,r0+1e-3),M,nR+1)]) if r0<M-2e-3 else np.array([r0,M])
    for a in range(len(edges)-1):
        R0,R1=edges[a],edges[a+1]; be=float(beta(R0)) if R0>1.06 else 0.
        rs=[None] if be<=MU else list(np.linspace(-1,1,2*nr+1)[:-1]*np.pi/2+np.pi/2/(2*nr))   # direction of V*, right side >0
        rs=[None] if be<=MU else list((np.arange(nr)+.5)*np.pi/2/nr)
        for r in rs:
            for re in np.linspace(b0,min(hi,R1),nre):
                tm=min(np.sqrt(max((re/MU)**2-1,0)),re/r0); t0m=min(tam,r0/re)
                for q in range(ntau):
                    if r is None: A=J2(r0,re,t0m,TAU[q+1]*tm,R1,lams,n); B=J2(r0,re,t0m,-TAU[q]*tm,R1,lams,n)
                    else:
                        A=J2(r0,re,t0m,TAU[q+1]*tm,R1,lams,n,below=(r,R0)); B=J2(r0,re,t0m,-TAU[q]*tm,R1,lams,n,below=(np.pi/2-r,be))
                    if A is None or B is None: continue
                    v=(LP-A-B).max()
                    if v<best[0]: best=(v,(round(R0,3),None if r is None else round(r*180/np.pi,1),round(re,3),round(TAU[q]*tm,2)))
    return best
# ---------- the pointwise inequalities (a=1, w=rho-1, everything divided by X)
class Bas:
    def __init__(b,dh=2,gi=2,gj=3,pi_=2,pj=2,ei=2,ej=2):
        b.dh,b.gi,b.gj,b.pi_,b.pj,b.ei,b.ej=dh,gi,gj,pi_,pj,ei,ej
        b.names=[('mu',)]+[('h',i) for i in range(dh+1)]+[('g',i,j) for i in range(gi+1) for j in range(1,gj+1)]+[('P',i,j) for i in range(pi_+1) for j in range(pj+1)]+[('e',i,j) for i in range(ei+1) for j in range(ej+1)]; b.nv=len(b.names)
def grid_psi(N):
    psi=(np.arange(N)+.5)*np.pi/N; Mop=sum(m*2/N*np.cos(2*m*(psi[:,None]-psi[None,:])) for m in range(1,min(N//2,24))); return psi,Mop
def red(b,y,X,psi):
    """returns L (5 x (nv+1)): rows 1,11,22,12,det ; Z (5 x (nv+1) x N).  last column = constant part"""
    c,s=np.cos(psi),np.sin(psi); nv=b.nv; K=nv; rho=np.exp(y); w=rho-1; rw=rho*w; rwy=rho*(2*rho-1); S=X/(1+X); SX=1/(1+X)**2; xi2=X*c*c; q=1+xi2; C=np.sqrt(q); m=np.mean
    L=np.zeros((5,nv+1)); Z=np.zeros((5,nv+1,len(psi)))
    g0=m(2/(C*(1+C))); k1=m(c*c*(C+2)/(C*(1+C)**2)); k2=m(c*c*(2*C+1)/(C**3*(1+C)**2))
    # constants
    Z[0,K]=-rho*s*s/C; pos=w*w/X if X>1e-9 else 0.; L[0,K]=w*m(Z[0,K])+.5*rwy+.5*rw+pos
    L[1,K]=-.5*rw*k1
    Z[2,K]=-2*rho*s*s/C**3; L[2,K]=-.5*rw*k1+.5*(2*rw*g0+rwy*g0)-(1+X)*rw*k2+w*m(Z[2,K])
    Z[3,K]=-2*rho*s*c/C**3
    Z[4,K]=-rho*c*c*(1+C+C*C)/(C**3*(1+C))
    for k,nm in enumerate(b.names):
        if nm[0]=='mu': Z[0,k]=rho*c*c/(1+C); L[0,k]=w*m(Z[0,k])+pos
        elif nm[0]=='h':
            i=nm[1]; h=w**i; h1=i*w**(i-1)*rho if i else 0.
            Z[0,k]=.5*h1*X*(s*c)**2+2*h*X*(s*c)**2-.5*h*c*c*(1+X*s*s); L[0,k]=w*(h1*X/16+h*(4+3*X)/16)
            Z[1,k]=-1.5*h*(s*c)**2; L[1,k]=-3*w*h/16
            Z[2,k]=2*h*(s*c)**2+.5*h*c**4; L[2,k]=-w*h/16
            Z[3,k]=2*h*s*c*(c*c-s*s)-h*c**3*s
        elif nm[0]=='g':
            i,j=nm[1:]; Y=w**i; Y1=i*w**(i-1)*rho if i else 0.; p=xi2**(j-1); gx=c*c*p*((2*j+1)/q**j-2*j*xi2/q**(j+1))   # gamma_j'/X
            Z[0,k]=Y1*c*c*xi2**j/q**j+Y*gx*q; Z[1,k]=-Y*gx*c*c; Z[2,k]=-Y*gx*s*s; Z[3,k]=-2*Y*gx*c*s
            for r in range(3): L[r,k]=w*m(Z[r,k])
        elif nm[0]=='P':
            i,j=nm[1:]; F=w**i*S**j; Fy=(i*w**(i-1)*rho if i else 0.)*S**j; FX=w**i*(j*S**(j-1)*SX if j else 0.)
            L[0,k]=X*Fy+F*(2+X)+2*(F+X*FX)*(1+X); L[1,k]=-F-2*(F+X*FX); L[2,k]=-F
        elif nm[0]=='e':
            i,j=nm[1:]; F=w**i*S**j; Fy=(i*w**(i-1)*rho if i else 0.)*S**j; FX=w**i*(j*S**(j-1)*SX if j else 0.)
            L[1,k]=.5*F; L[2,k]=.5*F+.5*X*(2*F+Fy)+(1+X)*(F+X*FX); L[4,k]=-(2*F+X*FX)
    return L,Z
def dirs(nb): return [np.array([1.,0,0,0,0])]+[np.array([0,np.cos(t)**2,np.sin(t)**2,np.cos(t)*np.sin(t),0]) for t in np.arange(nb)*np.pi/nb]+[np.array([0,0,0,0,1.])]
def solve(b,pts,box,N=32,nb=6,sl=.3,Lmax=None):
    psi,Mop=grid_psi(N); nv=b.nv; it=nv; nvt=nv+1; rows=[]; D_=dirs(nb)
    for y,X in pts:
        L,Z=red(b,y,X,psi); Zt=Z@Mop.T; up,lo=box(y,X,psi); Ab=.5*(up+lo)/np.pi; D=(up-lo)/np.pi
        for q,co in enumerate(D_): 
            z=np.einsum('q,qkn->kn',co,Zt); rows.append((co@L+(z*Ab).sum(1)*np.pi/N,z,D,1. if q==0 else sl))
    nr=len(rows); R=[];C=[];V=[];bb=[];r=0
    for a,(l,z,D,tt) in enumerate(rows):
        off=nvt+a*N; lk=np.concatenate([-l[:nv],[tt]]); nz=np.nonzero(lk)[0]; R.append(np.full(len(nz)+N,r)); C.append(np.concatenate([nz,np.arange(off,off+N)])); V.append(np.concatenate([lk[nz],.5*D*np.pi/N])); bb.append(l[nv]); r+=1
        for sg in (1,-1):
            for n in range(N):
                zz=sg*z[:nv,n]; nz=np.nonzero(zz)[0]; R.append(np.full(len(nz)+1,r)); C.append(np.concatenate([nz,[off+n]])); V.append(np.concatenate([zz[nz],[-1.]])); bb.append(-sg*z[nv,n]); r+=1
    A=sp.csr_matrix((np.concatenate(V),(np.concatenate(R),np.concatenate(C))),shape=(r,nvt+nr*N)); cst=np.zeros(nvt+nr*N); cst[it]=-1
    bd=[(-1.,None)]+[(None,None) if Lmax is None else (-Lmax,Lmax)]*(nv-1)+[(None,1.)]+[(0,None)]*(nr*N)
    res=linprog(cst,A_ub=A,b_ub=np.array(bb),bounds=bd,method='highs')
    return (None,res.message) if res.x is None else (-res.fun,res.x[:nv])
def margins(b,x,pts,box,N=64,nb=48):
    psi,Mop=grid_psi(N); D_=dirs(nb); xx=np.append(x,1.); out=[]
    for y,X in pts:
        L,Z=red(b,y,X,psi); l=L@xx; z=np.einsum('qkn,k->qn',Z,xx)@Mop.T; up,lo=box(y,X,psi); Ab=.5*(up+lo)/np.pi; D=(up-lo)/np.pi
        v=[co@l+(((co@z)*Ab).sum()-.5*(D*np.abs(co@z)).sum())*np.pi/N for co in D_]; out.append((v[0],min(v[1:-1]),v[-1]))
    return np.array(out)
