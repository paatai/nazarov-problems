# Curated by Paata Ivanisvili
"""Program L.  One side with start point (cos tau,-sin tau), sg=sin tau, YT=(k+sg)/2, segment slope angle phi, E=YT^2/2-mu sin(phi),
eta=k+mu+sqrt((k+mu)^2-k^2+2E)=sin(phiU), Y(psi)=sqrt(YT^2+2mu(sin psi-sin phi)):
 D(phi)=cos tau-(3/2)(k+sg)tan(phi)-cos(phiU)-int_phi^phiU mu sin(psi)/Y dpsi          (closure; strictly decreasing in phi)
 R(phi)=(k+sg)cos(tau)cos(phi) I3/(4mu)-sin(tau+phi),  I3=int_phi^phiU mu/(Y cos(psi)^2) dpsi   (sign of d phi_T/d tau at D=0)
Shows on Q x [-tm,tm]: D(pa)>0>D(pb) and R<0 for all phi in [pa,pb].   usage: prog_L.py k1 k2 mu1 mu2 tm pa pb"""
import sys,time
from flint import arb,ctx
ctx.prec=64
def ball(a,b): a,b=arb(a),arb(b); return arb((a+b)/2,(b-a)/2)
def DR(k,mu,tau,phi,N=40):
    sg=tau.sin(); YT=(k+sg)/2; sp=phi.sin(); E=YT*YT/2-mu*sp; eta=k+mu+((k+mu)*(k+mu)-k*k+2*E).sqrt(); pU=eta.asin(); w=(pU-phi)/N
    I1=arb(0); I3=arb(0)
    for i in range(N):
        psi=phi+(pU-phi)*arb(arb(2*i+1)/(2*N),arb(1)/(2*N)); s=psi.sin(); Y=(YT*YT+2*mu*(s-sp)).sqrt(); I1+=mu*s/Y; I3+=mu/(Y*(1-s*s))
    return tau.cos()-3*(k+sg)*phi.tan()/2-pU.cos()-I1*w, (k+sg)*tau.cos()*phi.cos()*I3*w/(4*mu)-(tau+phi).sin()
def split(b,j):
    a=list(b); lo,hi=a[j]; m=(lo+hi)/2; return [tuple(a[:j]+[(lo,m)]+a[j+1:]),tuple(a[:j]+[(m,hi)]+a[j+1:])]
def check(box,test,wmin=1e-4):
    st=[box]; n=0
    while st:
        b=st.pop(); n+=1
        if test(*[ball(*x) for x in b]): continue
        w=[(x[1]-x[0])*g for x,g in zip(b,(8,1,2,1))]; j=w.index(max(w))
        if w[j]<wmin: return False,n,b
        st+=split(b,j)
    return True,n,None
if __name__=="__main__":
    k1,k2,m1,m2,tm,pa,pb=map(float,sys.argv[1:8]); t=time.time(); Q=((k1,k2),(m1,m2),(-tm,tm)); A,B=arb(pa),arb(pb)
    r1=check(Q,lambda k,m,ta: bool(DR(k,m,ta,A)[0]>0)); r2=check(Q,lambda k,m,ta: bool(DR(k,m,ta,B)[0]<0))
    r3=check(Q+((pa,pb),),lambda k,m,ta,p: bool(DR(k,m,ta,p)[1]<0))
    print("D(%g)>0:"%pa,r1," D(%g)<0:"%pb,r2," R<0 on [%g,%g]:"%(pa,pb),r3,"boxes",r1[1]+r2[1]+r3[1],"time %.1f s"%(time.time()-t))
