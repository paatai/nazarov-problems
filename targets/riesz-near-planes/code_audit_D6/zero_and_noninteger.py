# Curated by Paata Ivanisvili
# (1) the parameter a0 with matrix 0 for (30,60) and the check of (2.1) there; (2) real s: measure H^{2 n2} on the same kind of set, exponent s<=2 n2.
import numpy as np
from math import *
from scipy.special import erf, erfc
from scipy.optimize import brentq
from verify_T_3060 import ABf
Ph=lambda u:0.5*(1+erf(u/sqrt(2)))
def setup(a,m=1.0):
    # b with E x^2=m for the density exp(-x^2/2) on [a,b]:  int (x^2-m)e^{-x^2/2}=0
    def F(b): return a*exp(-a*a/2)-b*exp(-b*b/2)+(1-m)*sqrt(2*pi)*(Ph(b)-Ph(a))
    b=brentq(F,max(1.0,a+1e-6),12,xtol=1e-15,rtol=1e-15) if F(max(1.0,a+1e-6))*F(12)<0 else None
    return b,(Ph(b)-Ph(a) if b else None)
def Tval(a,n2,s,step=0.1,lo=-50,hi=12):
    m=s/(2*n2); b,g=setup(a,m); L=np.arange(lo,hi+step/2,step); A,A1,B,B1=ABf(a,b,g,L,60,16); F0=2*(2*g)**2
    w=(A*A+B*B)/F0; M=2*(A*A1+B*B1)/F0; f=M*w**(n2-1)*np.exp(L*(2*n2-s)/2)
    return n2*f.sum()*step,b,F0
def bnb(a,b,th=0.0,verbose=False,exact_t1=0.3):
    """validated check of t^{th} F(x,y,t)<=F(0,0,1); th=(2 n2-s)/(2 n2) per factor (factor t^{(k-s1)/2}, k=2)"""
    g=Ph(b)-Ph(a);F0=2*(2*g)**2
    al=lambda z,t:0.5*(erf((b-z)/np.sqrt(2*t))-erf((a-z)/np.sqrt(2*t))+erf((b+z)/np.sqrt(2*t))-erf((a+z)/np.sqrt(2*t)))
    Q=lambda u:0.5*erfc(u/sqrt(2))
    t0=0.04
    while (t0**th)*(1+(2*Q(a/sqrt(t0)))**2)>=F0*(1-1e-4): t0*=0.9
    t1=3.5
    while t1**th*2*(2*(b-a))**2/(2*pi*t1)>=F0*(1-1e-4): t1*=1.05
    zm=4.0
    assert t1**th*(Q((zm-b)/sqrt(t1))+exp(-zm**2/2/t1))<F0
    # neighbourhood of (0,0,1): al(0,t)t^{th/2} is maximal at t=1 (one variable, unimodal: checked on a grid) and kappa inequality
    from scipy.integrate import quad
    worst=0
    for l in np.linspace(-exact_t1,exact_t1,301):
        t=exp(l); m2=quad(lambda x:x*x*exp(-x*x/2/t),a,b)[0]/quad(lambda x:exp(-x*x/2/t),a,b)[0]
        kap=m2*cosh(0.3*b/t)/(2*t*t); worst=max(worst,(kap+kap**2*0.09/2)*t)
    assert worst<1
    C1=0.3989422804;C2=0.48395;C3=0.24198
    l0,l1=log(t0),log(t1); nx=40;nl=45
    xs=(np.arange(nx)+0.5)*zm/nx; ls=l0+(np.arange(nl)+0.5)*(l1-l0)/nl
    X,Y,LL=[q.ravel() for q in np.meshgrid(xs,xs,ls,indexing='ij')]; hx=zm/2/nx;hl=(l1-l0)/nl/2
    k=Y<=X+1e-12;X,Y,LL=X[k],Y[k],LL[k];tot=0
    for lev in range(14):
        tot+=len(X); t=np.exp(LL);tlo=np.exp(LL-hl);thi=np.exp(LL+hl)
        cen=(al(X,t)*al(Y,t)+np.exp(-(X*X+Y*Y)/(2*t))*al(0*X,t)**2)*t**th
        if np.max(np.where((X<=0.3)&(Y<=0.3)&(abs(LL)<=exact_t1),0,cen))>F0: return False,tot,F0
        A=np.minimum(1,al(X,t)+C1/np.sqrt(tlo)*hx+C2*hl);B=np.minimum(1,al(Y,t)+C1/np.sqrt(tlo)*hx+C2*hl)
        E=np.exp(-(np.maximum(X-hx,0)**2+np.maximum(Y-hx,0)**2)/(2*thi)); D=al(0*X,t)+C3*hl
        ub=(A*B+E*D*D)*thi**th
        inside=(X+hx<=0.3)&(Y+hx<=0.3)&(abs(LL)+hl<=exact_t1)
        keep=(ub>F0-1e-7)&~inside
        X,Y,LL=X[keep],Y[keep],LL[keep]
        if len(X)==0: return True,tot,F0
        if len(X)>4e6: return False,tot,F0
        hx/=2;hl/=2; s=np.array([(i,j,q) for i in (-1,1) for j in (-1,1) for q in (-1,1)])
        X=(X[:,None]+s[:,0]*hx).ravel();Y=(Y[:,None]+s[:,1]*hx).ravel();LL=(LL[:,None]+s[:,2]*hl).ravel()
    return False,tot,F0
if __name__=="__main__":
    a0=brentq(lambda a:Tval(a,15,30.0)[0],0.25,0.3,xtol=1e-14); b0,g0=setup(a0)
    print('(30,60): a0=%.12f b0=%.12f F0=%.9f  T(a0)=%.2e'%(a0,b0,2*(2*g0)**2,Tval(a0,15,30.0)[0]),' (2.1) verified:',bnb(a0,b0),flush=True)
    print('real s, d=4 n2: smallest T under (2.1) over a grid of a')
    for n2 in (15,16,18,20):
        for s in (2*n2-0.25,2*n2-0.5,2*n2-0.75,2*n2-1.0,2*n2-1.5,2*n2-2.0):
            m=s/(2*n2); best=None
            for a in np.arange(0.36,0.2,-0.005):
                b,g=setup(a,m)
                if b is None: continue
                T,b,F0=Tval(a,n2,s)
                if T>=0: break
                ok=bnb(a,b,th=(2*n2-s)/(2*n2))
                if ok[0]:
                    best=(T,a,b,F0); break
            print('n2',n2,'s',s,'d',4*n2,'->',('T=%.5f a=%.3f b=%.5f F0=%.4f (2.1) verified'%best if best else 'no negative admissible value'),flush=True)
