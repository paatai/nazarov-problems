# Curated by Paata Ivanisvili
# bodies of revolution with (min(rho,x0)^{n-1})_2 = 0: the relations with the sections, tested by one-dimensional quadrature
import sys
from p8_extended import *
from scipy.optimize import brentq
def geg(n,t,L):
    P=[np.ones_like(t),t]
    for j in range(1,L): P.append(((2*j+n-2)*t*P[-1]-j*P[-2])/(j+n-2))
    return P
def make(n,eps,k,x0rel,L=60,M=20001):
    ph=np.linspace(0,np.pi/2,M); th=ph.copy(); w=np.sin(th)**(n-2); w[0]*=.5; w[-1]*=.5; w/=w.sum(); t=np.cos(th); PP=geg(n,t,L); nrm=[(w*P*P).sum() for P in PP]
    def body(d):
        h=1+eps*PP[k]+d*PP[2]; dt=th[1]-th[0]; h1=np.gradient(h,dt,edge_order=2); r1=h+np.gradient(h1,dt,edge_order=2); sn=np.sin(th); r2=np.where(sn>1e-9,h+h1*np.cos(th)/np.maximum(sn,1e-9),r1)
        # point with normal angle th (from the axis): X = h u + h' u'
        X=h*np.cos(th)-h1*np.sin(th); Y=h*np.sin(th)+h1*np.cos(th); x=np.hypot(X,Y); ang=np.arctan2(Y,X); rho=np.interp(th,ang,x); s=r1*r2**(n-2); return h,h1,x,rho,s,r1.min()
    def deg2(d):
        h,h1,x,rho,s,_=body(d); N=(w*rho**n).sum()**(1/n); X0=x0rel*N; return (w*np.minimum(rho,X0)**(n-1)*PP[2]).sum()
    ds=np.linspace(-.12,.12,25); v=[deg2(d) for d in ds]; i=[j for j in range(24) if v[j]*v[j+1]<0][0]; d=brentq(deg2,ds[i],ds[i+1]); h,h1,x,rho,s,mr=body(d); c=(w*rho**n).sum()**(-1/n); h,h1,x,rho=h*c,h1*c,x*c,rho*c; s=s*c**(n-1); return th,w,PP,nrm,h,h1,x,rho,s,mr,d
for n,eps,k,x0 in ((7,.03,4,1.008),(7,-.03,4,1.004),(7,.012,6,1.003),(9,.02,4,1.003)):
    th,w,PP,nrm,h,h1,x,rho,s,mr,d=make(n,eps,k,x0); L=len(PP)-1; proj=lambda f: np.array([(w*f*PP[l]).sum()/nrm[l]**.5 for l in range(L+1)])      # coefficients
    lam=np.zeros(L+1); v=1.; lam[0]=1.
    for l in range(2,L+1,2): v*=-(l-1)/(n-3+l); lam[l]=v
    p=rho**(n-1.); cp=proj(p); e0=(w*s**(1/(n+1))).sum(); m=(w*p).sum(); g=e0/m; A=sum(g*lam[l]*cp[l]*PP[l]/nrm[l]**.5 for l in range(0,L+1,2)); J=s*h*x**(-float(n))
    ph=np.minimum(rho,x0); wf=(w*np.maximum(rho**(n+2.)-x0**(n+2),0)).sum(); lh=(w*ph**(n+2.)).sum(); eta=(w*h).sum()
    q=ExtN.__new__(ExtN); G=Geo(n); fk=FK(n); q.__dict__.update(n=n,G=G,fk=fk,x0=x0,T=wf,eps=.12,lamh=lh,lam=lh+wf,m=m,e=e0,eta=eta,pos='P',use=('sign','l4','fk'),mus=[],r=h.min(),R=x.max(),rp=(n-1)/(n+2)*x0**-3.,rv=n/(n+2)*x0**-2.,ks=[n-1,-3.,n+2],k=4,ix2=list(cwr(range(4),2)))
    q.nG=len(q.ix2); q.nv=2*q.nG+4; nu=1.; q.nu={}
    for kk in range(2,16,2): nu*=(kk-1)/(n-3+kk); q.nu[kk]=nu
    # true Gram matrices of (phat,vhat,What,h) in degrees 2,4 ; gamma ; D_t
    F=[ph**float(a) for a in q.ks]+[h]; cf=np.array([proj(f) for f in F]); G2,G4=np.outer(cf[:,2],cf[:,2]),np.outer(cf[:,4],cf[:,4]); dt=th[1]-th[0]; gr=np.array([np.gradient(f,dt,edge_order=2) for f in F]); gam=[(w*gr[i]*gr[3]).sum() for i in range(3)]
    cpt=proj(p-F[0]); Dt=g*g*sum(lam[l]**2*cpt[l]**2 for l in range(2,L+1,2)); z=np.r_[[G2[a,b] for a,b in q.ix2],[G4[a,b] for a,b in q.ix2],gam,Dt]
    # evaluate rows: the class builds phi on (h,x,A) and chi on (pair,rho); here every sample is its own pair: use a small wrapper
    q.h,q.x,q.A=h,x,s**(1/(n+1)); q.ng,q.na=1,1
    viol=[]; names=[]
    def le(phi,chi,c,b): 
        val=(w*phi).sum() if phi is not None else 0.
        if chi is not None: val+=(w*chi).sum()
        if c is not None: val+=np.dot(c,z)
        viol.append(val-b)
    rng=np.random.default_rng(0)
    # cuts with random u, and the sign relation
    e1,g1=e0,g; aa=abs(q.nu[6]-q.nu[8]); 
    for trial in range(300):
        u=rng.normal(size=5)/np.array([np.std(f)+1e-3 for f in F]+[np.std(A)+1e-3]); u/=np.abs(u).max(); u4z=u.copy(); 
        FF=sum(a*f for a,f in zip(u,F))+u[4]*A; F0=(w*FF).sum(); u2=u[:4].copy(); u2[0]+=u[4]*g*(-q.nu[2]); uu4=u[:4].copy(); uu4[0]+=u[4]*g*q.nu[4]
        le(None,-(1+q.eps)*(FF-F0)**2,q.quad(u2,0)+q.quad(uu4,q.nG)-np.r_[np.zeros(q.nv-1),(1+1/q.eps)*u[4]**2],0)
        F4=sum(a*f for a,f in zip(u[:4],F)); mu=(w*F4).sum(); g4=sum(a*f for a,f in zip(u[:4],gr)); E2,E4,E6=2*n,4*(n+2),6*(n+4); le(None,-(g4**2)+E6*(F4-mu)**2,np.r_[(E2-E6)*q.quad(u[:4],0)[:q.nG],(E4-E6)*q.quad(u[:4],q.nG)[q.nG:2*q.nG],np.zeros(4)],0)
    nu2,nu4,nu6,nu8=(q.nu[a] for a in (2,4,6,8)); a1,a2=nu6-nu8,nu6*nu8; ka=.1*nu6; ep=q.eps; zz=np.zeros(q.nv); zz[0]=-(nu2**2+a1*(-nu2)-a2); zz[q.nG]=-(nu4**2+a1*nu4-a2); zz[-1]=-(1/ep-1+aa/(2*ka))/g**2; mh=(w*F[0]).sum()
    le((1-ep)*(A-e0)**2/g**2,a1*(A-e0)*(F[0]-mh)/g-(a2+aa*ka/2)*(F[0]-mh)**2,zz,0); sv=viol[-1]
    # same without the loss for the tail (x0 large)
    gh=[(w*gr[i]/np.maximum(F[i],1e-9)/a*F[i]*h1*(rho<x0)).sum() for i,a in enumerate(q.ks)]; lowg=[(w*a*rho**a*(h-rho)*(rho<x0)).sum() for a in q.ks]
    print('n',n,'eps',eps,'k',k,'x0',x0,'d2 shift %.4f'%d,'min radius %.2f'%mr,'T %.4f'%wf,'p2 %.1e'%cf[0,2],'max violation S,E: %.1e'%max(viol[:-1]),'sign relation %.2e (Var A/g^2 %.2e)'%(sv,(w*(A-e0)**2).sum()/g**2),'gamma-lower %.1e'%min((a-b)*(1 if k_>0 else -1) for a,b,k_ in zip(gam,lowg,q.ks)),'AM-GM with F(rho): %.1e'%min(((w*((n-1)*np.maximum(rho-t,0)*(h-s**(1/(n-1)))-rho*(rho>t)*(h-rho))).sum()) for t in (.9,.97,1.,1.03)))
