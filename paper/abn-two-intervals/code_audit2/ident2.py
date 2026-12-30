# Curated by Paata Ivanisvili
"""N131 paper audit 2: numerical test of the identity (6.2) for a union Sigma of two intervals; the integral over R is computed in the variable y=m(xi)."""
import numpy as np
from ident import *
def gauss(ed,n=12):
    x,w=leggauss(n); a,b=ed[:-1],ed[1:]; return ((a+b)/2)[:,None]+((b-a)/2)[:,None]*x,((b-a)/2)[:,None]*w
def test(c,S,x1,x2,seed):
    rng=np.random.default_rng(seed); be=sum(r-l for l,r in S)/2; o=Obj(c,be); L=np.array([s[0] for s in S]); R=np.array([s[1] for s in S]); A=np.poly(L); B=np.poly(R); mu=np.roots(np.polysub(A,B)).real; mu.sort()
    t,w=leggauss(500); u=(t+1)/2; wu=w*c/2; bump=(u*(1-u))**4*256; co=rng.normal(size=(2,4))+1j*rng.normal(size=(2,4)); g=[bump*np.polyval(q,2*u-1) for q in co]; X=[x1-c+c*u,x2+c*u]; F=[lambda xi,k=k: np.exp(-2j*pi*np.multiply.outer(xi,X[k])) @ (wu*g[k]) for k in (0,1)]
    n2=sum(np.sum(wu*abs(q)**2) for q in g); xs,ws=[np.concatenate(v) for v in zip(*[((l+r)/2+(r-l)/2*leggauss(80)[0],(r-l)/2*leggauss(80)[1]) for l,r in S])]; lhs=o.lam*n2-np.sum(ws*abs(F[0](xs)+F[1](xs))**2)
    Y=240.; gr=.5**np.arange(0,46); near=np.concatenate([be-min(be,.5)*gr,be+.5*gr[::-1]]); ed=np.unique(np.concatenate([near,-near,np.arange(be+.5,Y,.12),-np.arange(be+.5,Y,.12),[0.,Y,-Y]])); y,wy=[v.ravel() for v in gauss(ed)]
    far=abs(y)>be+.4; bt=np.empty(len(y),complex); bt[~far]=o.bt(y[~far]); yy=y[far]; bt[far]=np.array([np.sum(o.wy*o.Psi*e(-c*(v-o.y))/(v-o.y)) for v in yy])/(2j*pi*o.lam); b=o.b(y); D=o.lam-(abs(y)<be)+2*o.lam*(bt/b).real; th=b.conj()/b
    rhs=0.; N=len(S); brk=np.concatenate([[-np.inf],mu,[np.inf]])
    for j in range(N):                                                       # branch of the inverse of m on (mu_{j-1},mu_j), by bisection and Newton's method on beta(A+B)-y(A-B)=0
        lo=np.full(len(y),max(brk[j],-Y-50)); hi=np.full(len(y),min(brk[j+1],Y+50)); f=lambda xi: be*(np.polyval(A,xi)+np.polyval(B,xi))/(np.polyval(A,xi)-np.polyval(B,xi))-y
        for _ in range(200): mi=(lo+hi)/2; q=f(mi)>0; hi=np.where(q,mi,hi); lo=np.where(q,lo,mi)
        xi=(lo+hi)/2; dA=np.polyder(A); dB=np.polyder(B); a_,b_=np.polyval(A,xi),np.polyval(B,xi); da,db=np.polyval(dA,xi),np.polyval(dB,xi); mp=2*be*(a_*db-b_*da)/(a_-b_)**2; mp=abs(mp); h=D*abs(F[0](xi)-th*F[1](xi))**2; rhs+=np.sum(wy/mp*h)
    for k,m0 in enumerate(mu):                                               # rest near the poles: c_k/Y times the mean over one period 1/c at both ends
        ck=-2*be*np.polyval(A,m0)/np.polyval(np.polyder(np.polysub(A,B)),m0); a1,a2=F[0](np.array([m0])),F[1](np.array([m0]))
        for sg in (1,-1): p=(sg*y>Y-round((Y*.3)*c)/c)&(sg*y<Y); rhs+=ck/Y*np.sum(wy[p]*D[p]*abs(a1-th[p]*a2)**2)/np.sum(wy[p])
    print("c=%.2f Sigma=%s x1=%.2f x2=%.2f lambda=%.6f: left side %.8f, right side %.8f"%(c,S,x1,x2,o.lam,lhs,rhs))
test(.5,[(0.,.7),(1.1,1.6)],0.,0.,1); test(.5,[(0.,.7),(1.1,1.6)],0.,.3,2); test(.4,[(-1.,-.6),(0.,.7),(.9,1.3)],-.2,1.,3); test(.6,[(.2,1.)],0.,.5,4)
