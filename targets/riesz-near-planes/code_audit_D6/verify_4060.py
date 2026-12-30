# Curated by Paata Ivanisvili
# (s,d)=(40,60): factor nu_1=H^2 on {x in R^3: one coordinate 0, the two others in [a,b] or [-b,-a]}, 20-fold product.
# Theta/(2 pi)=al1 al2 be3+al1 be2 al3+be1 al2 al3 (al_i=al(z_i,t), be_i=exp(-z_i^2/2t)); F0=3(2g)^2.
# T=n2 int M w^{n2-1}dt/t, w=(A^2+2 A B)/(3 (2g)^2)*..., see report.
import numpy as np
from math import *
from scipy.special import erf, erfc
from verify_T_3060 import ABf
from zero_and_noninteger import setup
def T3(a,n2,step=0.1,lo=-50,hi=12):
    b,g=setup(a); L=np.arange(lo,hi+step/2,step); A,A1,B,B1=ABf(a,b,g,L,60,16); F0=3*(2*g)**2
    # x in plane {1,2}: y in the same plane: A^2 ; y in the two other planes: common axis A, other axes B
    w=(A*A+2*A*B)/F0; M=(2*A*A1+2*(A1*B+A*B1))/F0; f=M*w**(n2-1)
    return n2*f.sum()*step,b,F0
def al(z,t,a,b): r=np.sqrt(2*t); return 0.5*(erf((b-z)/r)-erf((a-z)/r)+erf((b+z)/r)-erf((a+z)/r))
def bnb3(a,b,F0,zm=4.0,t0=0.004,t1=5.0,maxb=2.5e8):
    C1=0.3989422804;C2=0.48395;C3=0.24198
    l0,l1=log(t0),log(t1); nx=40;nl=70
    xs=(np.arange(nx)+0.5)*zm/nx; ls=l0+(np.arange(nl)+0.5)*(l1-l0)/nl; hx=zm/2/nx;hl=(l1-l0)/2/nl
    g=np.meshgrid(xs,xs,xs,ls,indexing='ij'); X,Y,Z,LL=[q.ravel() for q in g]; k=(X>=Y-1e-12)&(Y>=Z-1e-12); X,Y,Z,LL=X[k],Y[k],Z[k],LL[k]
    tot=0; sg=np.array(np.meshgrid(*[[-1,1]]*4,indexing='ij')).reshape(4,-1).T
    for lev in range(9):
        keepall=[]; tot+=len(X)
        for i in range(0,len(X),2000000):
            x,y,z,l=X[i:i+2000000],Y[i:i+2000000],Z[i:i+2000000],LL[i:i+2000000]
            t=np.exp(l);tlo=np.exp(l-hl);thi=np.exp(l+hl); cor=C1/np.sqrt(tlo)*hx+C2*hl
            Ax,Ay,Az=[al(q,t,a,b) for q in (x,y,z)]; bx,by,bz=[np.exp(-q*q/(2*t)) for q in (x,y,z)]
            cen=Ax*Ay*bz+Ax*by*Az+bx*Ay*Az
            inside=(x+hx<=0.25)&(abs(l)+hl<=0.2)
            if np.max(np.where((x<=0.25)&(abs(l)<=0.2),0,cen))>F0: j=np.argmax(np.where((x<=0.25)&(abs(l)<=0.2),0,cen)); return False,tot,(cen[j],x[j],y[j],z[j],l[j])
            Bx,By,Bz=[np.exp(-np.maximum(q-hx,0)**2/(2*thi)) for q in (x,y,z)]
            Ux,Uy,Uz=[np.minimum(1,q+cor) for q in (Ax,Ay,Az)]
            ub=Ux*Uy*Bz+Ux*By*Uz+Bx*Uy*Uz
            keepall.append((ub>F0-1e-7)&~inside)
        k=np.concatenate(keepall); X,Y,Z,LL=X[k],Y[k],Z[k],LL[k]
        print('  level',lev,'boxes left',len(X),flush=True)
        if len(X)==0: return True,tot,F0
        if len(X)*16>maxb: return False,tot,'too many boxes'
        hx/=2;hl/=2
        X,Y,Z,LL=[(q[:,None]+sg[:,j]*h_).ravel() for j,(q,h_) in enumerate(zip((X,Y,Z,LL),(hx,hx,hx,hl)))]
    return False,tot,'levels'
if __name__=="__main__":
    for a in (0.40,0.41,0.42,0.425,0.43,0.434):
        q=T3(a,20); print('a %.3f b %.6f F0 %.5f T(40,60)=%.5f'%(a,q[1],q[2],q[0]),' n2=19: %.5f'%T3(a,19)[0],' n2=24 (48,72): %.5f'%T3(a,24)[0])
    a=0.43; T,b,F0=T3(a,20)
    from scipy.integrate import quad
    worst=0
    for l in np.linspace(-0.2,0.2,401):
        t=exp(l); m2=quad(lambda x:x*x*exp(-x*x/2/t),a,b)[0]/quad(lambda x:exp(-x*x/2/t),a,b)[0]; kap=m2*cosh(0.25*b/t)/(2*t*t)
        worst=max(worst,(2*kap+kap*kap*0.0625)/(3/(2*t)))
    print('near (0,1): ratio %.4f < 1'%worst)
    dl=0.5*exp(-a*a/(4*0.004)); print('t<=0.004: 1+2 sqrt(delta)=%.5f < F0=%.5f'%(1+2*sqrt(dl),F0))
    print('t>=5: 3*(2(b-a))^2/(2 pi 5)=%.4f'%(3*(2*(b-a))**2/(2*pi*5)),' x>=4, t<=5: 2*al(4,5)+exp(-1.6)=%.3f (al, be<=1)'%(2*al(4.0,5.0,a,b)+exp(-1.6)))
    print('T(40,60) at a=0.43: %.7f, step 0.05: %.7f'%(T,T3(a,20,step=0.05)[0]))
    print('(2.1):',bnb3(a,b,F0))
