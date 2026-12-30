# Curated by Paata Ivanisvili
"""N034 paper audit 1: own rigorous check of (C1) (Lemma 3.3).  Unit T=sqrt3-a, e=sqrt3-T y, b=a+theta(e-a), eta=(1-y)/2.
R_b(a,h)=h^2 q, q=N/(2 d^2 V); R_bb=h(q+h q_h/2), R_ab=h(h q_a-q-h q_h/2); P(a,b)=R(b,a) (h -> -h).  All half-lengths are written as eta times a quotient."""
import numpy as np
from own_tree import I,J_,S3,dn,up
def ab(T,Y,k):
    """alpha=R_ab/(T h), beta=R_bb/(T h), nu/(2 d^2 V) for the first point with coordinate Y and signed scaled half-length k"""
    a=S3-T*Y; h=T*k; h2=h.sq(); d=1.+h2; V=1.-a*h; a2=a.sq(); c=1./(2.*d.sq()*V)
    nu=a*Y*(S3+a)-5.*(a2-1.)*k-4.*a*T*k.sq()-(2.*a2-4.)*T.sq()*k*k.sq()-4.*a*T*T.sq()*k.sq().sq(); q=T*nu*c
    Na=3.-3.*a2-10.*a*h-4.*h2-4.*a*h*h2-4.*h2.sq(); Nh=-5.*(a2-1.)-8.*a*h-3.*(2.*a2-4.)*h2-16.*a*h*h2
    s=.5*k*(Nh*c+q*(a/V-4.*h/d)); w=nu*c; return k*(Na*c+q*h/V)-w-s,w+s,w
def M(T,Y1,k):
    """M_a, M_b, M_ab, and mu/(r(1+r)) for the pair with left coordinate Y1 and scaled half-length k>=0"""
    a=S3-T*Y1; h=T*k; mu=a+h; d=1.+h.sq(); r=d.sqrt(); return (d+mu*h)/(2.*d*r),(d-mu*h)/(2.*d*r),mu*(1.-2.*h.sq())/(4.*d.sq()*r),mu/(r*(1.+r))
def AB(T,y,t):
    e=(1.-y)*.5; one=1.; Ma,Mb,Mab,ra=M(T,J_(1.),e); kab=t*e; ma,mb,_,r1=M(T,J_(1.),kab); Yb=1.-2.*kab; kbe=(1.-t)*e; na,nb,_,r2=M(T,Yb,kbe)
    # quotients of half-lengths
    u=.5*((1.+t)-T*r2*(1.-t).sq()*e); v=.5*((1.-t)+T*e*(r1*t.sq()-ra)); x=.5*((2.-t)+T*r1*t.sq()*e); z=.5*(t+T*e*(ra-r2*(1.-t).sq()))
    Yab=1.-kab+T*r1*kab.sq(); Yae=1.-e+T*ra*e.sq(); Ybe=y+kbe+T*r2*kbe.sq()
    a1=ab(T,J_(1.),e)[0]; a2=ab(T,J_(1.),u*e)[0]; a3,b3,w3=ab(T,Yab,v*e)
    A=-a1+a2*u*nb-(a3*ma+b3*Ma)*Mb*v-T*v.sq()*e*w3*Mab
    p1=ab(T,y,-e)[0]; p2=ab(T,y,-(x*e))[0]; p3,q3,s3=ab(T,Ybe,-(z*e))
    B=-p1+p2*x*ma-(q3*Mb+p3*nb)*Ma*z+T*z.sq()*e*s3*Mab
    return A,B
def test():
    """comparison with difference quotients of the definitions (50 digits) at random points"""
    from mpmath import mp,mpf,sqrt,log,diff; import random
    mp.dps=50; random.seed(1); Mm=lambda a,b:(a+b)/sqrt(4+(b-a)**2)
    def R(a,b): h=(b-a)/2; d=1+h*h; m=(a+b)/2/sqrt(d); return log(1-a*h)-mpf(3)/2*log(d)+(b*b-m*m)/2
    P=lambda a,b: R(b,a)
    for _ in range(6):
        T,y,t=random.uniform(.05,.73),random.random()*.9,random.random(); a=sqrt(3)-mpf(T); e=sqrt(3)-mpf(T)*mpf(y); b=a+mpf(t)*(e-a)
        TR=lambda a_,e_: R(a_,e_)+R(Mm(a_,b),Mm(a_,e_))-R(a_,Mm(b,e_))-R(b,e_); TP=lambda a_,e_: P(a_,b)+P(Mm(a_,b),e_)-P(a_,e_)-P(Mm(a_,e_),Mm(b,e_)); n=mpf(T)*(e-a)/2
        x=(-diff(TR,(a,e),(1,1))/n,-diff(TP,(a,e),(1,1))/n); v=AB(I(np.array([float(sqrt(3)-a)])),I(np.array([y])),I(np.array([t]))); print("   test: %.8f %.8f | %.8f %.8f"%(x[0],x[1],v[0].l[0],v[1].l[0]))
if __name__=="__main__":
    test(); import sys
    n=(16,12,12); g=np.meshgrid(*[np.arange(m) for m in n],indexing='ij'); L=[I(v.ravel()/m*s,(v.ravel()+1)/m*s) for v,m,s in zip(g,n,(.7321,1.,1.))]; cnt=0; mA=mB=9.; pt=[None,None]
    for lev in range(30):
        N=len(L[0].l); ok=np.zeros(N,bool); cnt+=N
        for p in range(0,N,200000):
            A,B=AB(*[I(v.l[p:p+200000],v.u[p:p+200000]) for v in L]); ok[p:p+200000]=(A.l>=.16)&(B.l>=.17); mA=min(mA,A.u.min()); mB=min(mB,B.u.min())
        L=[I(v.l[~ok],v.u[~ok]) for v in L]; print("depth %d: %d boxes, %d left"%(lev,N,len(L[0].l)),flush=True)
        if len(L[0].l)==0: break
        assert len(L[0].l)<4e6
        k=lev%3; c=.5*(L[k].l+L[k].u); lo=[np.concatenate([v.l,c if j==k else v.l]) for j,v in enumerate(L)]; hi=[np.concatenate([c if j==k else v.u,v.u]) for j,v in enumerate(L)]; L=[I(a,b) for a,b in zip(lo,hi)]
    assert len(L[0].l)==0; print("(C1) holds: A>=0.16, B>=0.17 on all %d boxes; the minima are at most %.4f and %.4f"%(cnt,mA,mB))
