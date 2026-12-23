# Curated by Paata Ivanisvili
# NOTE_A5.md, Section 2: how large may the oscillation of the nonlocal term be at the point rho=1, X->0 ?  (floating point linear programs)
#   n=4: unknown multipliers mu', g_a, g_b, F, e, e2 ;  n=3: mu, h, g_a, g_b, F, e.   The largest admissible range is found by bisection.
import numpy as np, sympy as sp
from scipy.optimize import linprog
from scipy.sparse import lil_matrix

# ---------------------------------------------------------------- the rows for n=4 from Lemma 1 of constructor_A3.md, expanded to order X
u=sp.symbols('u1:4'); a=sp.symbols('a1:4'); U=sp.Matrix(u); e1=sp.Matrix([1,0,0]); one=sum(x*x for x in u)          # |u|=1
def lap(p):                                       # Laplacian on S^2 of the restriction of a polynomial
    E=lambda f:sum(x*sp.diff(f,x) for x in u); return sp.expand(sum(sp.diff(p,x,2) for x in u)-E(E(p))-E(p))
s2=1-u[0]**2; An=sum(x*y for x,y in zip(u,a)); t1=a[0]-u[0]*An
cr=U.cross(e1); crm=sum(cr[i]*a[i] for i in range(3))
z0={'base':-2*s2,'mu':s2/2,'ga':4*s2,'gb':2*u[0]**2}
zQ={'base':s2*(1+An**2)/2+s2*An**2+t1**2,'ga':-s2*(1-An**2)-2*t1**2,'gb':-u[0]**2*(1-An**2)-2*u[0]*An*t1}
zP={'base':-s2*(1-An**2)/2-crm**2}
fz=lambda d:{k:sp.lambdify(u+a,lap(sp.expand(v)),'numpy') for k,v in d.items()}
f0,fQ,fP=fz(z0),fz(zQ),fz(zP)

# check of the expansion against the exact density of Lemma 1 (random Q>=0, small X)
def density(Q,X,uu,Psi):
    """density of (Delta_u+3) I[rho^2 theta] or of div(G) at rho=1, v=sqrt(X) e1; Q=g+vv-H"""
    v=np.array([np.sqrt(X),0,0]); H=np.eye(3)+np.outer(v,v)-Q; yn=v@uu; vu=v-yn*uu; C=np.sqrt(1+vu@vu); Pr=np.eye(3)-np.outer(uu,uu); Hn=Pr@H@uu; Hnn=uu@H@uu
    if Psi=='theta':
        th=1+vu@vu/2-C; Dth=vu*(1-1/C); D2=(1-1/C)*Pr+np.outer(vu,vu)/C**3; M=2
        return M*M*th*yn**2+2*M*yn*(Dth@Hn)+Hn@D2@Hn+yn**2*np.trace(D2)+(M*th-M*(Dth@vu)-np.sum(D2*H))*Hnn+3*th
    if Psi=='ga': return (vu@vu)*np.sum(Pr*H)+2*vu@H@vu
    if Psi=='gb': return yn**2*np.sum(Pr*H)+2*yn*(Hn@vu)
rng=np.random.default_rng(1); err=0
F0={k:sp.lambdify(u+a,v,'numpy') for k,v in z0.items()}; FQ={k:sp.lambdify(u+a,v,'numpy') for k,v in zQ.items()}; FP={k:sp.lambdify(u+a,v,'numpy') for k,v in zP.items()}
for _ in range(20):
    B=rng.normal(size=(3,3)); Q=B@B.T/3; P=np.linalg.det(Q)*np.linalg.inv(Q); uu=rng.normal(size=3); uu/=np.linalg.norm(uu); X=1e-7
    lq,Vq=np.linalg.eigh(Q); lp,Vp=np.linalg.eigh(P)
    for nm,key in (('theta','base'),('ga','ga'),('gb','gb')):
        val=F0[key](*uu,0,0,0)+sum(lq[i]*FQ[key](*uu,*Vq[:,i]) for i in range(3))+(sum(lp[i]*FP[key](*uu,*Vp[:,i]) for i in range(3)) if key=='base' else 0)
        err=max(err,abs(density(Q,X,uu,nm)/X-val))
print('n=4: expansion of the densities to order X, largest deviation %.1e'%err)

# ---------------------------------------------------------------- linear programs
def solve(rows,nv,R,bounds):
    """rows: (local part: vector of length nv+1 (last: constant), matrix D (points x (nv+1)), weights, factor, tflag): local - R*factor*sum w (D x)_+ >= t*tflag ; maximize t"""
    N=sum(len(r[2]) for r in rows); n=nv+1+N; A=lil_matrix((len(rows)+N,n)); b=np.zeros(len(rows)+N); k=0
    for i,(loc,D,w,fac,tf) in enumerate(rows):
        A[i,:nv]=-loc[:nv]; A[i,nv]=tf; A[i,nv+1+k:nv+1+k+len(w)]=R*fac*w; b[i]=loc[nv]
        for j in range(len(w)): A[len(rows)+k+j,:nv]=D[j,:nv]; A[len(rows)+k+j,nv+1+k+j]=-1; b[len(rows)+k+j]=-D[j,nv]
        k+=len(w)
    c=np.zeros(n); c[nv]=-1; r=linprog(c,A_ub=A.tocsr(),b_ub=b,bounds=bounds+[(None,1)]+[(0,None)]*N,method='highs'); return r.x[nv],r.x[:nv]
def critical(rowsf,nv,bounds,lo,hi):
    for _ in range(12):
        m=(lo+hi)/2; t,x=solve(rowsf,nv,m,bounds)
        if t>=0: lo=m; best=x
        else: hi=m
    return lo,best
def n4(nz=14,nf=16,nb=10):
    gz,gw=np.polynomial.legendre.leggauss(nz); gz=(gz+1)/2; gw=gw/2; f=(np.arange(nf)+.5)*np.pi/nf                 # u1>0, half of the circle: factor 4 in total
    Z,Fi=np.meshgrid(gz,f,indexing='ij'); W=(gw[:,None]*np.ones(nf)*np.pi/nf*4).ravel(); Z=Z.ravel(); Fi=Fi.ravel(); r=np.sqrt(1-Z*Z); uu=(Z,r*np.cos(Fi),r*np.sin(Fi))
    names=['mu','ga','gb','F','e','e2']; nv=6; full=lambda g:np.broadcast_to(np.asarray(g,float),Z.shape); rows=[]; fac=1/(8*np.pi)          # N(z) = -(R/8pi) int (Delta z)_+ , R = range of B/(2 pi)
    col=lambda d,args:np.stack([full(d[k](*uu,*args)) if k in d else 0*Z for k in names+['base']],1)
    rows.append((np.array([0,0,0,5,0,0,1.]),col(f0,(0,0,0)),W,fac,1.))
    for be in np.arange(nb+1)*np.pi/2/nb:
        d=(np.cos(be),np.sin(be),0.); n2=d[0]**2
        rows.append((np.array([0,0,0,-(1+2*n2),-4+2*n2,0,.5*(1-n2)]),col(fQ,d),W,fac,0.)); rows.append((np.array([0,0,0,0,4-2*n2,-(1+2*n2),0.]),col(fP,d),W,fac,0.))
    return names,critical(rows,nv,[(3,60),(-30,30),(-30,30),(-30,30),(-30,30),(0,30)],.2,2.)
def n3(nf=240,nb=18):
    N=256; ps=(np.arange(N)+.5)*np.pi/N; c,s=np.cos(ps),np.sin(ps); ph=(np.arange(nf)+.5)*np.pi/nf; m=np.arange(1,9)
    H=lambda z:-(np.cos(2*np.outer(ph,m))@(m*(2/N*(np.cos(2*np.outer(m,ps))@z)))+np.sin(2*np.outer(ph,m))@(m*(2/N*(np.sin(2*np.outer(m,ps))@z))))       # -zhat
    names=['mu','h','ga','gb','F','e']; nv=6
    r0={'base':-s*s,'mu':c*c/2,'h':-c*c/2,'ga':3*c*c,'gb':s*s}; r1={'h':-1.5*s*s*c*c,'ga':-3*c**4,'gb':-3*s*s*c*c}; r2={'base':-2*s*s,'h':2*s*s*c*c+.5*c**4,'ga':-3*c*c*s*s,'gb':-s**4+2*s*s*c*c}
    r12={'base':-2*s*c,'h':2*s*c*(c*c-s*s)-c**3*s,'ga':-6*c**3*s,'gb':-2*s**3*c+2*s*c*(c*c-s*s)}; rd={'base':-1.5*c*c}
    def col(ds): return np.stack([sum(co*(H(d[k]) if k in d else 0*ph) for co,d in ds) for k in names+['base']],1)
    W=np.full(nf,np.pi/nf); rows=[(np.array([0,0,0,0,4,0,.5]),col([(1,r0)]),W,1/np.pi,1.),(np.array([0,0,0,0,0,-2,0.]),col([(1,rd)]),W,1/np.pi,0.)]
    for be in np.arange(nb+1)*np.pi/2/nb:
        cb,sb=np.cos(be),np.sin(be); rows.append((np.array([0,0,0,0,-3*cb**2-sb**2,.5*cb**2+1.5*sb**2,.5*sb**2]),col([(cb*cb,r1),(sb*sb,r2),(sb*cb,r12)]),W,1/np.pi,0.))
    out={}
    for lab,bd in (('without g_b',(0,0)),('with g_b',(-30,30))): out[lab]=critical(rows,nv,[(-1,60),(-30,30),(-30,30),bd,(-30,30),(-30,30)],.3,4.)
    return names,out
names,out=n3()
for k,(R,x) in out.items(): print('n=3, rho=1, X=0, %-12s largest admissible range of A_theta: %.3f'%(k,R),dict(zip(names,np.round(x,3))))
for g in ((10,12,8),(14,16,10)):
    names,(R,x)=n4(*g); print('n=4, rho=1, X=0, grid',g,'  largest admissible range of B/(2 pi): %.3f'%R,dict(zip(names,np.round(x,3))))
# ---------------------------------------------------------------- the real ranges at rho0=1, slope 0
M=np.sqrt(np.pi**2/4-1); R=np.sqrt((np.sqrt(17)-1)/2); print('n=3: rhombus a = %.4f ;  n=4: double cone with apex at distance 1 and surface area 4 pi: radius %.4f, b/(2 pi) = %.4f'%(2*np.log(M/2),R,2*np.log(R/2)))
