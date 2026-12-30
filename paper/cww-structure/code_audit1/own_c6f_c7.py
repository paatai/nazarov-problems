# Curated by Paata Ivanisvili
"""N034 paper audit 1: own rigorous checks of (C6f) and (C7) (inequalities (8.2), (8.3)); interval class of own_tree.py, own formulas.
(C6f): with t=sqrt3-a, b=a+2 t zeta:  g/t^4 = 2 int_0^zeta k^2 N(k)/(UV) dk, N(k)=a(sqrt3+a)-4k(a^2-1)-4 a k^2 t decreasing in k; so sup over zeta is
at most the integral of the positive part.  exp and erfc: library values, widened by the relative factor 1e-13."""
import numpy as np
from scipy.special import erfc
from own_tree import I,J_,S3,grid,box,dn,up
W=1e-13
def Exp(x): return I(np.exp(x.l)*(1-W),np.exp(x.u)*(1+W))
C0=float(np.sqrt(np.pi/2))
def PhiI(x): return I(C0*erfc(x.u/np.sqrt(2))*(1-W),C0*erfc(x.l/np.sqrt(2))*(1+W))      # decreasing
def c6f(nt=660,nk=1200):
    t0,t1=grid(0.,.327,nt); t=I(t0,t1); a=S3-t; tot=I(0.); half=None
    for j in range(nk):
        k=I(j/nk,(j+1)/nk)*I(.9); kt=k*t; V=1.-a*kt; U=1.+(a+2.*kt)*kt; N=a*(S3+a)-4.*k*(a.sq()-1.)-4.*a*k*kt
        pos=N.u>0; assert np.all(V.l[pos]>0)
        f=2.*k.sq()*I(np.maximum(N.l,0),np.maximum(N.u,0))/(U*I(np.where(pos,V.l,1.),np.where(pos,V.u,1.))); tot=tot+f*(I(.9)/float(nk))
        if half is None and (j+1)/nk*.9>=.5: half=tot.max()
    assert np.all(N.u<0)                      # N<0 at k=0.9: the maximum lies before
    print("(C6f) sup g/t^4 <= %.4f < 0.48 ; for b<=sqrt3: <= %.4f < 0.3"%(tot.max(),half)); assert tot.max()<.48 and half<.3
cs=I(1.2861124774389389,1.2861124774389391); T0=S3-1.; T1=I(.32454429068278476,.32454429068278478); G1=I(.128879948622,.128879948624)
pmin=cs*Exp(-(I(.1686)*T0.sq().sq())); ph=lambda x: Exp(-(x.sq()*.5))
def mM(a,b): h=(b-a)*.5; d=1.+h.sq(); return (a+b)*.5/d.sqrt(),h,d
def refine(test,A0,B0,name,depth=16):
    a,b=A0,B0; n=0
    for lev in range(depth):
        ok=test(a,b); n+=len(ok); a=I(a.l[~ok],a.u[~ok]); b=I(b.l[~ok],b.u[~ok])
        if len(a.l)==0: print(name,"holds: %d boxes, depth %d"%(n,lev)); return
        am=(a.l+a.u)/2; bm=(b.l+b.u)/2; a,b=(I(np.concatenate([a.l,am,a.l,am]),np.concatenate([am,a.u,am,a.u])),I(np.concatenate([b.l,b.l,bm,bm]),np.concatenate([bm,bm,b.u,b.u])))
    raise SystemExit(name+" NOT proved")
def g1(s,b):
    ib=1./b; a=ib+s*(1.-ib); a=I(np.maximum(a.l,dn(1/b.u)),np.minimum(a.u,1.)); m,h,d=mM(a,b)
    # upper bound of m: monotone in a (U>0); m^2=1+(ab-1)/d
    m2=1.+s*(b-1.)/d; return (pmin*Exp(-(m2*.5))*(1.+b*h)/(d*d.sqrt())-2.*a/(1.+a.sq()).sq()).l>0
def g2(s,b):
    ib=1./b; a=ib+s*(1.-ib); a=I(np.maximum(a.l,dn(1/b.u)),np.minimum(a.u,1.)); h=(b-a)*.5; d=1.+h.sq(); m=(1.+s*(b-1.)/d).sqrt()
    return (a.sq()/(1.+a.sq())-2.*pc*(PhiI(I(1.))-PhiI(m))-cs*PhiI(b)).l>0
if __name__=="__main__":
    c6f(); print("p_min in [%.6f,%.6f]"%(pmin.l,pmin.u)); a1=S3-T1; Ba1=cs*(PhiI(a1)-ph(S3)*T1*T1.sq().sq()*G1); pc=(.5-Ba1)/(PhiI(I(1.))-PhiI(a1)); print("B(a_1) in [%.7f,%.7f], p_c in [%.6f,%.6f]"%(Ba1.l,Ba1.u,pc.l,pc.u))
    m0,_,_=mM(I(1.),I(3.5)); print("M(1,3.5) <= %.6f < a_1 = %.6f"%(m0.u,a1.l)); assert m0.u<a1.l
    refine(g1,*box((0.,1.),(1.,3.5),40,40),"(8.2), 1<=b<=3.5:"); refine(g2,*box((0.,1.),(3.5,20.),40,160),"(8.3), 3.5<=b<=20:")
