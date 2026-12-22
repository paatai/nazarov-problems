# Curated by Paata Ivanisvili
# Independent floating-point test of the certificates (evidence only; the proof uses verify.cpp and check_cover.py).
# Test 0: smallest eigenvalues of the matrices in (S) (after scaling to unit diagonal).  Test 1: Psi < 0 at random admissible points (rho,h,c,y,z,s).  Test 2: E Psi >= 0 for non-solutions: isotropic convex bodies of revolution, with b := R p.
import sys, numpy as np
from math import pi
def read(fn):
    tok=' '.join(l for l in open(fn) if not l.startswith('#')).split(); i=0; L=[]
    def f(k):
        nonlocal i; q=[float(x) for x in tok[i:i+k]]; i+=k; return np.array(q)
    while i<len(tok):
        n,k,near,no,nt=[int(x) for x in f(5)]; c1,c2,r,R=f(4); a=f(k); T0=f(k*k).reshape(k,k); T1=f(k*k).reshape(k,k); s2=f(k); s3=f(k); eta,ze,m1,m2,m1b,m2b=f(6)
        om=f(3*no).reshape(no,3); ha=f(2*nt).reshape(nt,2); L.append(dict(n=n,near=near,c1=c1,c2=c2,r=r,R=R,a=a,T0=T0,T1=T1,s2=s2,s3=s3,eta=eta,Z=-ze,mu=(m1,m1b,m2,m2b),om=om,ha=ha))
    return L
def Psi(C,rho,b,c,y,z,s):
    g=rho[:,None]**C['a']-1; dg=C['a']*rho[:,None]**C['a']; n=C['n']; m1,m1b,m2,m2b=C['mu']
    v=np.einsum('pi,ij,pj->p',g,C['T0'],g)+y*np.einsum('pi,ij,pj->p',dg,C['T1'],dg)+2*(b-1)*(g@C['s2'])-2*b*s*(dg@C['s3'])+C['eta']*(b-1)**2-C['Z']*b*b*z
    for al,ka,w in C['om']: v=v+w*(g[:,0]-al*g[:,1]+ka)**2
    for t,k in C['ha']: v=v+k*((n-1)*np.maximum(t-rho,0)/rho-y*(rho<t))
    return v-(m1+m1b*(c-1))*g[:,0]-(m2+m2b*(c-1))*(b-1)
def test0(L,lm=2000):
    w=9; k=4; e=np.eye(k)[0]
    def sm(M): d=np.sqrt(np.diag(M)); return np.linalg.eigvalsh(M/np.outer(d,d)).min() if (np.diag(M)>0).all() else -9
    for C in L:
        n=C['n']; nu=1.0; w=min(w,sm(C['T0'][1:,1:]))
        for l in range(2,lm+1,2):
            nu*=-(l-1)/(n-3+l); la=l*(l+n-2); M=C['T0']+la*C['T1']+nu*(np.outer(e,C['s2'])+np.outer(C['s2'],e))+la*nu*(np.outer(e,C['s3'])+np.outer(C['s3'],e))+(C['eta']*nu**2-C['Z']*la*nu**2)*np.outer(e,e)
            if l==2: M=(M+C['om'][:,2].sum()*np.outer(e,e))[np.ix_([0,2,3],[0,2,3])]
            w=min(w,sm(M))
    return w
def test1(L,N=4000,seed=1):
    rng=np.random.default_rng(seed); w=-9
    for C in L:
        r,R=C['r'],C['R']; rho=r+(R-r)*rng.random(N); H=r*r/rho+np.sqrt(np.maximum(0,(1-r*r/rho**2)*(R*R-r*r))); h=rho+(H-rho)*rng.random(N)**2*(rng.random(N)>.2); c=C['c1']+(C['c2']-C['c1'])*rng.random(N)
        D=1-rho/h; A2=rho**2/r**2-1; b=c/h
        for u in (np.ones(N),rng.random(N),rng.random(N)**4):
            y=np.maximum(A2*u,1e-12)
            for q in (0*D,rng.random(N)*.02,rng.random(N)*.3,rng.random(N)*2):
                z=D*D/y+q*y; S=np.sqrt(y*z)
                for s in (D,S,D+(S-D)*rng.random(N)): w=max(w,Psi(C,rho,b,c,y,z,s).max())
    return w
def test1near(L,N=200000,seed=2):
    rng=np.random.default_rng(seed); w=-9
    for C in L:
        if not C['near']: continue
        for sc in (1e-1,1e-2,1e-3,1e-4):
            rho=1+sc*rng.normal(size=N); c=1+min(sc,C['c2']-1)*rng.random(N); h=rho*(1+sc*rng.random(N)**3*(rng.random(N)>.3)); r,R=C['r'],C['R']; ok=(rho>r)&(rho<R)&(h<=r*r/rho+np.sqrt(np.maximum(0,(1-r*r/rho**2)*(R*R-r*r)))); rho,c,h=rho[ok],c[ok],h[ok]; b=c/h; D=1-rho/h
            for u in (np.ones(len(rho)),rng.random(len(rho))**3):
                y=np.maximum((rho**2/r**2-1)*u,1e-12)
                for q in (0*D,rng.random(len(rho))**4*.1):
                    z=D*D/y+q*y; S=np.sqrt(y*z)
                    for s in (D,S): w=max(w,(Psi(C,rho,b,c,y,z,s)/((rho-1)**2+(b-1)**2+(c-1)**2)).max())
    return w
def body(n,kind,M=3000):
    th=(np.arange(M)+.5)*pi/2/M; w=np.sin(th)**(n-2); w/=w.sum(); x,y=np.cos(th),np.sin(th)
    def gauge(lam):
        X=x*lam
        if kind==0: return np.max([X*np.cos(a)/d+y*np.sin(a)/d for a,d in ((0,1.1),(.6,.95),(1.1,.97),(pi/2,1.0))],axis=0)
        if kind==1: return np.maximum(np.hypot(X,y),X/np.cos(.5))
        if kind==2: return (X**3+y**3)**(1/3)
        if kind==3: return np.maximum(X,y)
        if kind==4: return np.hypot(X,y)+.15*X
        if kind==5: return np.max([np.hypot(X,y),(X*np.cos(.8)+y*np.sin(.8))/.93],axis=0)
    lo,hi=.3,3.0
    for _ in range(60):   # isotropic position
        m=(lo+hi)/2; rho=1/gauge(m); q=(w*rho**(n+2)*(n*x*x-1)).sum(); lo,hi=(m,hi) if q>0 else (lo,m)
    rho=rho/((w*rho**(n-1)).sum())**(1/(n-1)); p=rho**(n-1); a=(np.arange(1500)+.5)*pi/1500; wa=np.sin(a)**(n-3); wa/=wa.sum()
    b=np.array([(wa*np.interp(np.arccos(np.minimum(1,np.abs(np.sin(t)*np.cos(a)))),th,p)).sum() for t in th]); phi=np.log(rho); psi=-np.log(b); d1=np.gradient(phi,th); d2=np.gradient(psi,th)
    return w,rho,b,d1**2,d2**2,d1*d2
if __name__=="__main__":
    L=read(sys.argv[1]); n=L[0]['n']; print("n=%d, %d certificates"%(n,len(L))); print("test 0: smallest scaled eigenvalue in (S), l <= 2000: %.3e"%test0(L)); print("test 1: largest value of Psi at random points: %.3e"%test1(L)); print("test 1 near the ball: largest value of Psi/((rho-1)^2+(b-1)^2+(c-1)^2): %.3e"%test1near(L))
    for k in range(6):
        w,rho,b,y,z,s=body(n,k); v=[(w*Psi(C,rho,b,C['c2'],y,z,s)).sum() for C in L]; print("test 2: body %d  rho in [%.3f,%.3f], Var p %.4f, E(b)=%.6f : least E Psi over all certificates %.3e"%(k,rho.min(),rho.max(),(w*(rho**(n-1)-1)**2).sum(),(w*b).sum(),min(v)))
